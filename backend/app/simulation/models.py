"""
Simulation Models

Data models for simulation documents.
"""

from pydantic import BaseModel
from typing import List, Dict, Optional
from datetime import datetime
from enum import Enum


class SimulationStatus(str, Enum):
    """Simulation status enumeration."""
    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"


class Phase(str, Enum):
    """Attack phase enumeration."""
    RECONNAISSANCE = "reconnaissance"
    SCANNING = "scanning"
    EXPLOITATION = "exploitation"
    PRIVILEGE_ESCALATION = "privilege_escalation"
    LATERAL_MOVEMENT = "lateral_movement"
    DATA_EXFILTRATION = "data_exfiltration"


class NodeType(str, Enum):
    """Network node type enumeration."""
    ENDPOINT = "endpoint"
    SERVER = "server"
    DATABASE = "database"
    CLOUD = "cloud"
    USER = "user"


class Criticality(str, Enum):
    """Node criticality enumeration."""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
