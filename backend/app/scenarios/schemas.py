"""
Scenario Schemas

Request and response models for scenario endpoints.
"""

from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime


class CreateScenarioRequest(BaseModel):
    """Create scenario request schema."""
    name: str
    description: Optional[str] = None
    attackType: str
    networkSize: str
    targetSystem: str
    difficulty: str
    mode: str


class AIScenarioResponse(BaseModel):
    """AI scenario content response."""
    story: str
    entryPoint: str
    timelineSummary: str
    vulnerabilitiesExploited: List[str]
    simulatedToolsUsed: List[str]
    targetedAssets: List[str]


class ScenarioResponse(BaseModel):
    """Scenario response schema."""
    id: str
    name: str
    description: Optional[str] = None
    attackType: str
    networkSize: str
    targetSystem: str
    difficulty: str
    mode: str
    createdBy: str
    aiScenario: AIScenarioResponse
    createdAt: datetime
    updatedAt: datetime
