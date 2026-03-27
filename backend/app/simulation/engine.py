"""
Simulation Engine

SAFE simulation engine using NetworkX for graph-based attack simulation.
NO REAL NETWORK ACTIVITY - PURELY EDUCATIONAL SIMULATION.
"""

from fastapi import APIRouter, Depends, HTTPException, status
from bson import ObjectId
from datetime import datetime
import random
import networkx as nx
from typing import Dict, List

from app.db.mongodb import get_database
from app.auth.dependencies import get_current_active_user
from app.scenarios.service import get_scenario_by_id
from app.risk.engine import calculate_risk_scores
from app.ai.service import generate_defense_strategy

router = APIRouter()


def generate_network_graph(network_size: str) -> Dict:
    """
    Generate a simulated network graph using NetworkX.
    NO REAL NETWORK INTERACTION - THIS IS PURELY IN-MEMORY SIMULATION.
    
    Args:
        network_size: small, medium, or large
    
    Returns:
        Network graph as nodes and edges
    """
    # Determine number of nodes based on size
    node_count = {"small": 8, "medium": 20, "large": 50}.get(network_size, 10)
    
    # Create graph
    G = nx.random_tree(node_count)
    
    # Generate nodes
    nodes = []
    for i in range(node_count):
        node_types = ["endpoint", "server", "database", "cloud", "user"]
        criticality_levels = ["low", "medium", "high"]
        
        nodes.append({
            "id": f"node_{i}",
            "label": f"System-{i}",
            "type": random.choice(node_types),
            "isCompromised": False,
            "criticality": random.choice(criticality_levels)
        })
    
    # Generate edges
    edges = []
    for edge in G.edges():
        edges.append({
            "source": f"node_{edge[0]}",
            "target": f"node_{edge[1]}",
            "label": "network_connection"
        })
    
    return {"nodes": nodes, "edges": edges}


def simulate_attack_phases(network_graph: Dict, attack_type: str) -> tuple:
    """
    Simulate attack progression through phases.
    GENERATES FAKE LOGS AND TIMELINE - NO REAL ATTACKS.
    
    Args:
        network_graph: Network topology
        attack_type: Type of attack
    
    Returns:
        Tuple of (phases, logs, compromised_nodes)
    """
    phases = []
    logs = []
    current_time = 0.0
    
    phase_names = [
        "reconnaissance",
        "scanning",
        "exploitation",
        "privilege_escalation",
        "lateral_movement",
        "data_exfiltration"
    ]
    
    compromised_nodes = []
    
    for phase_name in phase_names:
        start_time = current_time
        duration = random.uniform(10, 30)  # seconds
        end_time = start_time + duration
        
        # Add phase
        phases.append({
            "name": phase_name,
            "startTimeOffset": start_time,
            "endTimeOffset": end_time,
            "description": f"Simulated {phase_name} phase for {attack_type}",
            "success": True
        })
        
        # Generate fake logs for this phase
        log_count = random.randint(3, 7)
        for i in range(log_count):
            log_time = start_time + (duration * (i / log_count))
            node_idx = random.randint(0, len(network_graph["nodes"]) - 1)
            node = network_graph["nodes"][node_idx]
            
            logs.append({
                "timestampOffset": log_time,
                "phase": phase_name,
                "source": node["label"],
                "eventType": f"{phase_name}_event",
                "severity": random.choice(["low", "medium", "high"]),
                "message": f"SIMULATED: {phase_name} activity detected on {node['label']}",
                "nodeId": node["id"]
            })
            
            # Mark some nodes as compromised
            if phase_name in ["exploitation", "lateral_movement"] and not node["isCompromised"]:
                if random.random() < 0.3:  # 30% chance
                    node["isCompromised"] = True
                    compromised_nodes.append(node["id"])
        
        current_time = end_time
    
    return phases, logs, compromised_nodes


@router.post("/{scenario_id}/run")
async def run_simulation(
    scenario_id: str,
    current_user: dict = Depends(get_current_active_user)
):
    """
    Run a SAFE simulation for a scenario.
    NO REAL NETWORK TRAFFIC - PURELY EDUCATIONAL SIMULATION.
    
    Args:
        scenario_id: ID of the scenario to simulate
    
    Returns:
        Simulation results
    """
    db = get_database()
    
    # Get scenario
    scenario = await get_scenario_by_id(scenario_id)
    if not scenario:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Scenario not found"
        )
    
    # Check permissions
    if current_user["role"] != "admin" and str(scenario["createdBy"]) != str(current_user["_id"]):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to run this scenario"
        )
    
    # Generate network graph
    network_graph = generate_network_graph(scenario["networkSize"])
    
    # Simulate attack phases
    phases, logs, compromised_nodes = simulate_attack_phases(
        network_graph,
        scenario["attackType"]
    )
    
    # Calculate risk scores
    risk_scores = calculate_risk_scores({
        "attackType": scenario["attackType"],
        "compromisedNodes": compromised_nodes,
        "networkGraph": network_graph,
        "difficulty": scenario["difficulty"]
    })
    
    # Generate defense plan
    defense_plan = await generate_defense_strategy({
        "attackType": scenario["attackType"],
        "compromisedNodes": compromised_nodes
    })
    
    # Create simulation document
    simulation_doc = {
        "scenarioId": ObjectId(scenario_id),
        "userId": current_user["_id"],
        "status": "completed",
        "startedAt": datetime.utcnow(),
        "completedAt": datetime.utcnow(),
        "durationSeconds": phases[-1]["endTimeOffset"] if phases else 0,
        "phases": phases,
        "networkGraph": network_graph,
        "logs": logs,
        "riskScores": risk_scores,
        "defensePlan": defense_plan,
        "userPerformance": {
            "answeredQuestions": 0,
            "correctAnswers": 0,
            "responseTimeSeconds": 0.0,
            "scorePercent": 0.0
        },
        "createdAt": datetime.utcnow(),
        "updatedAt": datetime.utcnow()
    }
    
    result = await db.simulations.insert_one(simulation_doc)
    simulation_doc["_id"] = result.inserted_id
    
    # Update scenario with latest simulation
    await db.scenarios.update_one(
        {"_id": ObjectId(scenario_id)},
        {"$set": {"latestSimulationId": result.inserted_id}}
    )
    
    return {
        "id": str(simulation_doc["_id"]),
        "status": "completed",
        "message": "SAFE simulation completed successfully - no real attacks performed",
        "riskScores": risk_scores,
        "phases": phases,
        "compromisedNodeCount": len(compromised_nodes)
    }


@router.get("/{simulation_id}")
async def get_simulation(
    simulation_id: str,
    current_user: dict = Depends(get_current_active_user)
):
    """
    Get simulation results.
    
    Args:
        simulation_id: Simulation ID
    
    Returns:
        Simulation details
    """
    db = get_database()
    
    try:
        simulation = await db.simulations.find_one({"_id": ObjectId(simulation_id)})
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Simulation not found"
        )
    
    if not simulation:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Simulation not found"
        )
    
    # Check permissions
    if current_user["role"] != "admin" and simulation["userId"] != current_user["_id"]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to view this simulation"
        )
    
    # Convert ObjectIds to strings
    simulation["_id"] = str(simulation["_id"])
    simulation["scenarioId"] = str(simulation["scenarioId"])
    simulation["userId"] = str(simulation["userId"])
    
    return simulation
