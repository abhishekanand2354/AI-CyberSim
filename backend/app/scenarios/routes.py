"""
Scenario Routes

Endpoints for scenario management.
"""

from fastapi import APIRouter, Depends, HTTPException, status
from typing import List

from app.auth.dependencies import get_current_active_user, require_admin
from app.scenarios.schemas import CreateScenarioRequest, ScenarioResponse, AIScenarioResponse
from app.scenarios.service import (
    create_scenario,
    get_scenarios_by_user,
    get_all_scenarios,
    get_scenario_by_id,
    delete_scenario
)

router = APIRouter()


@router.post("/", response_model=ScenarioResponse, status_code=status.HTTP_201_CREATED)
async def create_scenario_endpoint(
    scenario_data: CreateScenarioRequest,
    current_user: dict = Depends(get_current_active_user)
):
    """
    Create a new attack scenario with AI-generated content.
    
    Args:
        scenario_data: Scenario configuration
    
    Returns:
        Created scenario
    """
    scenario = await create_scenario(scenario_data, str(current_user["_id"]))
    
    return ScenarioResponse(
        id=str(scenario["_id"]),
        name=scenario["name"],
        description=scenario.get("description"),
        attackType=scenario["attackType"],
        networkSize=scenario["networkSize"],
        targetSystem=scenario["targetSystem"],
        difficulty=scenario["difficulty"],
        mode=scenario["mode"],
        createdBy=str(scenario["createdBy"]),
        aiScenario=AIScenarioResponse(**scenario["aiScenario"]),
        createdAt=scenario["createdAt"],
        updatedAt=scenario["updatedAt"]
    )


@router.get("/", response_model=List[ScenarioResponse])
async def list_scenarios(current_user: dict = Depends(get_current_active_user)):
    """
    List scenarios.
    
    For students: returns own scenarios.
    For admins: returns all scenarios.
    
    Returns:
        List of scenarios
    """
    if current_user["role"] == "admin":
        scenarios = await get_all_scenarios()
    else:
        scenarios = await get_scenarios_by_user(str(current_user["_id"]))
    
    return [
        ScenarioResponse(
            id=str(s["_id"]),
            name=s["name"],
            description=s.get("description"),
            attackType=s["attackType"],
            networkSize=s["networkSize"],
            targetSystem=s["targetSystem"],
            difficulty=s["difficulty"],
            mode=s["mode"],
            createdBy=str(s["createdBy"]),
            aiScenario=AIScenarioResponse(**s["aiScenario"]),
            createdAt=s["createdAt"],
            updatedAt=s["updatedAt"]
        )
        for s in scenarios
    ]


@router.get("/{scenario_id}", response_model=ScenarioResponse)
async def get_scenario(
    scenario_id: str,
    current_user: dict = Depends(get_current_active_user)
):
    """
    Get a scenario by ID.
    
    Args:
        scenario_id: Scenario ID
    
    Returns:
        Scenario details
    """
    scenario = await get_scenario_by_id(scenario_id)
    
    if not scenario:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Scenario not found"
        )
    
    # Check permissions: students can only view their own scenarios
    if current_user["role"] != "admin" and str(scenario["createdBy"]) != str(current_user["_id"]):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to view this scenario"
        )
    
    return ScenarioResponse(
        id=str(scenario["_id"]),
        name=scenario["name"],
        description=scenario.get("description"),
        attackType=scenario["attackType"],
        networkSize=scenario["networkSize"],
        targetSystem=scenario["targetSystem"],
        difficulty=scenario["difficulty"],
        mode=scenario["mode"],
        createdBy=str(scenario["createdBy"]),
        aiScenario=AIScenarioResponse(**scenario["aiScenario"]),
        createdAt=scenario["createdAt"],
        updatedAt=scenario["updatedAt"]
    )


@router.delete("/{scenario_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_scenario_endpoint(
    scenario_id: str,
    current_user: dict = Depends(get_current_active_user)
):
    """
    Delete a scenario.
    
    Args:
        scenario_id: Scenario ID
    """
    deleted = await delete_scenario(scenario_id, str(current_user["_id"]))
    
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Scenario not found or not authorized"
        )
