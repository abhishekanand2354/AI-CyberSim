"""
Risk Models

Data models for risk scoring.
"""

from pydantic import BaseModel
from enum import Enum


class ImpactLevel(str, Enum):
    """Impact level enumeration."""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class RiskScores(BaseModel):
    """Risk score model."""
    threatSeverity: int  # 1-10
    dataLossRiskPercent: float  # 0-100
    financialImpact: ImpactLevel
    downtimeRisk: ImpactLevel
    reputationImpact: ImpactLevel
    notes: str = ""
