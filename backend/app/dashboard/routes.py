"""
Dashboard Routes

Endpoints for analytics and dashboard data.
"""

from fastapi import APIRouter, Depends

from app.auth.dependencies import get_current_active_user
from app.dashboard.service import (
    get_attack_type_distribution,
    get_risk_level_trends,
    get_user_performance_summary
)

router = APIRouter()


@router.get("/attack-distribution")
async def attack_distribution(current_user: dict = Depends(get_current_active_user)):
    """
    Get attack type distribution.
    
    Returns:
        Attack type counts
    """
    data = await get_attack_type_distribution()
    return {"data": data}


@router.get("/risk-trends")
async def risk_trends(current_user: dict = Depends(get_current_active_user)):
    """
    Get risk level trends over time.
    
    Returns:
        Daily risk metrics
    """
    data = await get_risk_level_trends()
    return {"data": data}


@router.get("/user-performance")
async def user_performance(current_user: dict = Depends(get_current_active_user)):
    """
    Get user performance summary.
    
    Returns:
        User performance metrics
    """
    # Only admins can see all user performance
    if current_user["role"] == "admin":
        data = await get_user_performance_summary()
    else:
        # Students can only see their own performance
        data = []
    
    return {"data": data}
