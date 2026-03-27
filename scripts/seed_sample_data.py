"""
Sample Data Seeding Script

Seeds the database with sample users, scenarios, and configurations.
"""

import asyncio
from datetime import datetime
from motor.motor_asyncio import AsyncIOMotorClient
from passlib.context import CryptContext

# MongoDB connection
MONGODB_URI = "mongodb://localhost:27017"
DB_NAME = "cyber_sim_db"

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


async def seed_database():
    """Seed the database with sample data."""
    client = AsyncIOMotorClient(MONGODB_URI)
    db = client[DB_NAME]
    
    print("🌱 Seeding database...")
    
    # Clear existing data
    await db.users.delete_many({})
    await db.scenarios.delete_many({})
    await db.api_keys.delete_many({})
    
    # Create admin user
    admin_user = {
        "email": "admin@example.com",
        "passwordHash": pwd_context.hash("admin123"),
        "role": "admin",
        "fullName": "Admin User",
        "organization": "CyberSim Corp",
        "isActive": True,
        "lastLoginAt": None,
        "createdAt": datetime.utcnow(),
        "updatedAt": datetime.utcnow()
    }
    await db.users.insert_one(admin_user)
    print("✅ Created admin user: admin@example.com / admin123")
    
    # Create student user
    student_user = {
        "email": "student@example.com",
        "passwordHash": pwd_context.hash("student123"),
        "role": "student",
        "fullName": "Student User",
        "organization": "University",
        "isActive": True,
        "lastLoginAt": None,
        "createdAt": datetime.utcnow(),
        "updatedAt": datetime.utcnow()
    }
    await db.users.insert_one(student_user)
    print("✅ Created student user: student@example.com / student123")
    
    # Create API key configuration
    api_config = {
        "name": "default_llm_config",
        "config": {
            "provider": "mock",
            "model": "mock-model",
            "isEnabled": True,
            "rateLimitPerMinute": 10
        },
        "createdAt": datetime.utcnow(),
        "updatedAt": datetime.utcnow()
    }
    await db.api_keys.insert_one(api_config)
    print("✅ Created API configuration (mock provider)")
    
    print("🎉 Database seeded successfully!")
    
    client.close()


if __name__ == "__main__":
    asyncio.run(seed_database())
