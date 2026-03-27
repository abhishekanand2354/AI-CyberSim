"""
Scenario Service

Business logic for scenario management and AI generation.
"""

from typing import List, Optional
from bson import ObjectId
from datetime import datetime

from app.db.mongodb import get_database
from app.ai.service import generate_attack_scenario
from app.scenarios.schemas import CreateScenarioRequest


async def create_scenario(scenario_data: CreateScenarioRequest, user_id: str) -> dict:
    """
    Create a new scenario with AI-generated content.
    
    Args:
        scenario_data: Scenario configuration
        user_id: Creating user ID
    
    Returns:
        Created scenario document
    """
    db = get_database()
    
    # Generate AI scenario content
    ai_scenario = await generate_attack_scenario(scenario_data)
    
    # Create scenario document
    scenario_doc = {
        "name": scenario_data.name,
        "description": scenario_data.description,
        "attackType": scenario_data.attackType,
        "networkSize": scenario_data.networkSize,
        "targetSystem": scenario_data.targetSystem,
        "difficulty": scenario_data.difficulty,
        "mode": scenario_data.mode,
        "createdBy": ObjectId(user_id),
        "aiScenario": ai_scenario,
        "latestSimulationId": None,
        "stats": {
            "totalRuns": 0,
            "averageThreatSeverity": 0.0,
            "averageDataLossRisk": 0.0
        },
        "createdAt": datetime.utcnow(),
        "updatedAt": datetime.utcnow()
    }
    
    result = await db.scenarios.insert_one(scenario_doc)
    scenario_doc["_id"] = result.inserted_id
    
    return scenario_doc


async def get_scenarios_by_user(user_id: str) -> List[dict]:
    """
    Get scenarios created by a user.
    
    Args:
        user_id: User ID
    
    Returns:
        List of scenario documents
    """
    db = get_database()
    scenarios = await db.scenarios.find({"createdBy": ObjectId(user_id)}).to_list(length=1000)
    return scenarios


async def get_all_scenarios() -> List[dict]:
    """
    Get all scenarios (admin only).
    
    Returns:
        List of all scenarios
    """
    db = get_database()
    scenarios = await db.scenarios.find().to_list(length=1000)
    return scenarios


async def get_scenario_by_id(scenario_id: str) -> Optional[dict]:
    """
    Get a scenario by ID.
    
    Args:
        scenario_id: Scenario ID string
    
    Returns:
        Scenario document or None
    """
    db = get_database()
    try:
        scenario = await db.scenarios.find_one({"_id": ObjectId(scenario_id)})
        return scenario
    except Exception:
        return None


async def delete_scenario(scenario_id: str, user_id: str) -> bool:
    """
    Delete a scenario (only by creator).
    
    Args:
        scenario_id: Scenario ID string
        user_id: User ID (must be creator)
    
    Returns:
        True if deleted, False otherwise
    """
    db = get_database()
    try:
        result = await db.scenarios.delete_one({
            "_id": ObjectId(scenario_id),
            "createdBy": ObjectId(user_id)
        })
        return result.deleted_count > 0
    except Exception:
        return False
