"""
MongoDB Connection Manager

Handles connection to MongoDB using Motor (async driver).
"""

from motor.motor_asyncio import AsyncIOMotorClient
from app.config import settings

# Global MongoDB client and database instances
mongodb_client: AsyncIOMotorClient = None
mongodb: AsyncIOMotorClient = None


async def connect_to_mongo():
    """Connect to MongoDB on application startup."""
    global mongodb_client, mongodb
    mongodb_client = AsyncIOMotorClient(settings.MONGODB_URI)
    mongodb = mongodb_client[settings.MONGODB_DB_NAME]
    print(f"Connected to MongoDB: {settings.MONGODB_DB_NAME}")


async def close_mongo_connection():
    """Close MongoDB connection on application shutdown."""
    global mongodb_client
    if mongodb_client:
        mongodb_client.close()
        print("Closed MongoDB connection")


def get_database():
    """Get the MongoDB database instance."""
    return mongodb
