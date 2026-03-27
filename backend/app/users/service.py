"""
User Service

Business logic for user management.
"""

from typing import List, Optional
from bson import ObjectId
from datetime import datetime

from app.db.mongodb import get_database


async def get_all_users() -> List[dict]:
    """
    Get all users (admin only).
    
    Returns:
        List of user documents
    """
    db = get_database()
    users = await db.users.find().to_list(length=1000)
    return users


async def get_user_by_id(user_id: str) -> Optional[dict]:
    """
    Get a user by ID.
    
    Args:
        user_id: User ID string
    
    Returns:
        User document or None
    """
    db = get_database()
    try:
        user = await db.users.find_one({"_id": ObjectId(user_id)})
        return user
    except Exception:
        return None


async def update_user(user_id: str, update_data: dict) -> Optional[dict]:
    """
    Update a user.
    
    Args:
        user_id: User ID string
        update_data: Update fields
    
    Returns:
        Updated user document or None
    """
    db = get_database()
    try:
        update_data["updatedAt"] = datetime.utcnow()
        
        result = await db.users.find_one_and_update(
            {"_id": ObjectId(user_id)},
            {"$set": update_data},
            return_document=True
        )
        
        return result
    except Exception:
        return None


async def delete_user(user_id: str) -> bool:
    """
    Delete a user.
    
    Args:
        user_id: User ID string
    
    Returns:
        True if deleted, False otherwise
    """
    db = get_database()
    try:
        result = await db.users.delete_one({"_id": ObjectId(user_id)})
        return result.deleted_count > 0
    except Exception:
        return False
