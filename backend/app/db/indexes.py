"""
MongoDB Indexes

Creates indexes for all collections based on the schema in mongodbschma.js
"""

from app.db.mongodb import get_database


async def create_indexes():
    """
    Create indexes for all collections.
    Based on the schema defined in mongodbschma.js
    """
    db = get_database()
    
    # Users collection indexes
    await db.users.create_index("email", unique=True)
    await db.users.create_index("role")
    await db.users.create_index([("createdAt", -1)])
    
    # Scenarios collection indexes
    await db.scenarios.create_index([("createdBy", 1), ("createdAt", -1)])
    await db.scenarios.create_index("attackType")
    await db.scenarios.create_index("difficulty")
    await db.scenarios.create_index("mode")
    
    # Simulations collection indexes
    await db.simulations.create_index([("scenarioId", 1), ("startedAt", -1)])
    await db.simulations.create_index([("userId", 1), ("startedAt", -1)])
    await db.simulations.create_index([("riskScores.threatSeverity", -1)])
    
    # Reports collection indexes
    await db.reports.create_index("simulationId", unique=True)
    await db.reports.create_index([("createdAt", -1)])
    
    # Dashboard metrics collection indexes
    await db.dashboard_metrics.create_index("key", unique=True)
    
    # API keys collection indexes
    await db.api_keys.create_index("name", unique=True)
    
    print("MongoDB indexes created successfully")
