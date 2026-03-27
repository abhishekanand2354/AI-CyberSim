"""
Script to create a test user in the database.
"""
import asyncio
from datetime import datetime
from app.db.mongodb import connect_to_mongo, close_mongo_connection, get_database
from app.utils.security import hash_password


async def create_test_user():
    """Create a test user for development."""
    await connect_to_mongo()
    
    db = get_database()
    
    # Delete existing test user if exists
    await db.users.delete_many({"email": "testuser@example.com"})
    
    # Create new test user
    user_doc = {
        "email": "testuser@example.com",
        "passwordHash": hash_password("password123"),
        "role": "student",
        "fullName": "Test User",
        "organization": "Test Organization",
        "isActive": True,
        "lastLoginAt": None,
        "createdAt": datetime.utcnow(),
        "updatedAt": datetime.utcnow()
    }
    
    result = await db.users.insert_one(user_doc)
    print(f"✅ Test user created successfully!")
    print(f"   Email: testuser@example.com")
    print(f"   Password: password123")
    print(f"   User ID: {result.inserted_id}")
    
    await close_mongo_connection()


if __name__ == "__main__":
    asyncio.run(create_test_user())
