"""
Risk Scoring Engine

Calculates risk scores based on simulation data.
"""

from typing import Dict
import random


def calculate_risk_scores(simulation_data: Dict) -> Dict:
    """
    Calculate risk scores from simulation data.
    
    Args:
        simulation_data: Simulation results
    
    Returns:
        Dictionary containing risk scores
    """
    attack_type = simulation_data.get("attackType", "")
    compromised_count = len(simulation_data.get("compromisedNodes", []))
    network_graph = simulation_data.get("networkGraph", {})
    total_nodes = len(network_graph.get("nodes", []))
    difficulty = simulation_data.get("difficulty", "beginner")
    
    # Calculate compromise percentage
    compromise_percent = (compromised_count / total_nodes * 100) if total_nodes > 0 else 0
    
    # Base threat severity on attack type and difficulty
    threat_base = {
        "phishing": 5,
        "ransomware": 9,
        "ddos": 6,
        "sql_injection": 7,
        "insider_threat": 8,
        "mitm": 7
    }.get(attack_type, 5)
    
    difficulty_multiplier = {
        "beginner": 0.8,
        "intermediate": 1.0,
        "advanced": 1.2
    }.get(difficulty, 1.0)
    
    threat_severity = min(10, int(threat_base * difficulty_multiplier))
    
    # Data loss risk based on compromise
    data_loss_risk = min(100, compromise_percent * 1.5)
    
    # Financial impact
    if threat_severity >= 8:
        financial_impact = "high"
    elif threat_severity >= 5:
        financial_impact = "medium"
    else:
        financial_impact = "low"
    
    # Downtime risk
    if attack_type in ["ransomware", "ddos"]:
        downtime_risk = "high"
    elif attack_type in ["sql_injection", "mitm"]:
        downtime_risk = "medium"
    else:
        downtime_risk = "low"
    
    # Reputation impact
    if attack_type in ["ransomware", "insider_threat"]:
        reputation_impact = "high"
    elif attack_type in ["phishing", "sql_injection"]:
        reputation_impact = "medium"
    else:
        reputation_impact = "low"
    
    return {
        "threatSeverity": threat_severity,
        "dataLossRiskPercent": round(data_loss_risk, 2),
        "financialImpact": financial_impact,
        "downtimeRisk": downtime_risk,
        "reputationImpact": reputation_impact,
        "notes": f"Risk assessment based on {attack_type} attack with {compromised_count}/{total_nodes} compromised nodes"
    }
