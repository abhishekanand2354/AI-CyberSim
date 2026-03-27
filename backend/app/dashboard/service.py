"""
Dashboard Service

Business logic for dashboard analytics and aggregation.
"""

from typing import Dict, List
from datetime import datetime, timedelta

from app.db.mongodb import get_database


async def get_attack_type_distribution() -> List[Dict]:
    """
    Get distribution of attack types from scenarios.
    
    Returns:
        List of attack type counts
    """
    db = get_database()
    
    pipeline = [
        {"$group": {
            "_id": "$attackType",
            "count": {"$sum": 1}
        }},
        {"$project": {
            "attackType": "$_id",
            "count": 1,
            "_id": 0
        }}
    ]
    
    results = await db.scenarios.aggregate(pipeline).to_list(length=100)
    return results


async def get_risk_level_trends() -> List[Dict]:
    """
    Get risk level trends over time from simulations.
    
    Returns:
        List of daily risk metrics
    """
    db = get_database()
    
    # Get simulations from last 30 days
    thirty_days_ago = datetime.utcnow() - timedelta(days=30)
    
    pipeline = [
        {"$match": {
            "createdAt": {"$gte": thirty_days_ago}
        }},
        {"$group": {
            "_id": {
                "$dateToString": {"format": "%Y-%m-%d", "date": "$createdAt"}
            },
            "averageThreatSeverity": {"$avg": "$riskScores.threatSeverity"},
            "highRiskSimulations": {
                "$sum": {
                    "$cond": [{"$gte": ["$riskScores.threatSeverity", 7]}, 1, 0]
                }
            }
        }},
        {"$project": {
            "date": "$_id",
            "averageThreatSeverity": 1,
            "highRiskSimulations": 1,
            "_id": 0
        }},
        {"$sort": {"date": 1}}
    ]
    
    results = await db.simulations.aggregate(pipeline).to_list(length=100)
    return results


async def get_user_performance_summary() -> List[Dict]:
    """
    Get user performance summary from simulations.
    
    Returns:
        List of user performance metrics
    """
    db = get_database()
    
    pipeline = [
        {"$group": {
            "_id": "$userId",
            "totalSimulations": {"$sum": 1},
            "averageScorePercent": {"$avg": "$userPerformance.scorePercent"}
        }},
        {"$project": {
            "userId": "$_id",
            "totalSimulations": 1,
            "averageScorePercent": 1,
            "_id": 0
        }},
        {"$sort": {"totalSimulations": -1}},
        {"$limit": 10}
    ]
    
    results = await db.simulations.aggregate(pipeline).to_list(length=100)
    return results
