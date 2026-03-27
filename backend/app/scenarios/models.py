"""
Scenario Models

Data models for attack scenario documents.
"""

from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
from enum import Enum


class AttackType(str, Enum):
    """Attack type enumeration."""
    PHISHING = "phishing"
    RANSOMWARE = "ransomware"
    DDOS = "ddos"
    SQL_INJECTION = "sql_injection"
    INSIDER_THREAT = "insider_threat"
    MITM = "mitm"


class NetworkSize(str, Enum):
    """Network size enumeration."""
    SMALL = "small"
    MEDIUM = "medium"
    LARGE = "large"


class TargetSystem(str, Enum):
    """Target system enumeration."""
    WINDOWS = "windows"
    LINUX = "linux"
    WEB_SERVER = "web_server"
    CLOUD = "cloud"


class Difficulty(str, Enum):
    """Difficulty enumeration."""
    BEGINNER = "beginner"
    INTERMEDIATE = "intermediate"
    ADVANCED = "advanced"


class Mode(str, Enum):
    """Mode enumeration."""
    TRAINING = "training"
    EVALUATION = "evaluation"


class AIScenario(BaseModel):
    """AI-generated scenario content."""
    story: str
    entryPoint: str
    timelineSummary: str
    vulnerabilitiesExploited: List[str]
    simulatedToolsUsed: List[str]
    targetedAssets: List[str]


class ScenarioModel(BaseModel):
    """Scenario database model."""
    name: str
    description: Optional[str] = None
    attackType: AttackType
    networkSize: NetworkSize
    targetSystem: TargetSystem
    difficulty: Difficulty
    mode: Mode
    createdBy: str  # ObjectId as string
    aiScenario: AIScenario
    createdAt: datetime
    updatedAt: datetime
