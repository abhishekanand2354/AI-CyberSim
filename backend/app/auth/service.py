"""
Authentication Service

Business logic for user authentication and JWT management.
"""

from datetime import datetime, timedelta
from typing import Optional
from bson import ObjectId

from app.db.mongodb import get_database
from app.utils.security import hash_password, verify_password, create_access_token
from app.auth.schemas import RegisterRequest, LoginRequest, TokenResponse


async def register_user(register_data: RegisterRequest) -> dict:
    """
    Register a new user.
    
    Args:
        register_data: User registration data
    
    Returns:
        Created user document
    
    Raises:
        ValueError: If user already exists
    """
    db = get_database()
    
    # Check if user already exists
    existing_user = await db.users.find_one({"email": register_data.email})
    if existing_user:
        raise ValueError("User with this email already exists")
    
    # Create user document
    user_doc = {
        "email": register_data.email,
        "passwordHash": hash_password(register_data.password),
        "role": register_data.role,
        "fullName": register_data.fullName,
        "organization": register_data.organization,
        "isActive": True,
        "lastLoginAt": None,
        "createdAt": datetime.utcnow(),
        "updatedAt": datetime.utcnow()
    }
    
    result = await db.users.insert_one(user_doc)
    user_doc["_id"] = result.inserted_id
    
    return user_doc


async def authenticate_user(login_data: LoginRequest) -> TokenResponse:
    """
    Authenticate a user and return JWT token.
    
    Args:
        login_data: User login credentials
    
    Returns:
        Token response with JWT and user info
    
    Raises:
        ValueError: If credentials are invalid
    """
    db = get_database()
    
    # Find user by email
    user = await db.users.find_one({"email": login_data.email})
    if not user:
        raise ValueError("Invalid email or password")
    
    # Verify password
    if not verify_password(login_data.password, user["passwordHash"]):
        raise ValueError("Invalid email or password")
    
    # Check if user is active
    if not user.get("isActive", True):
        raise ValueError("User account is inactive")
    
    # Update last login time
    await db.users.update_one(
        {"_id": user["_id"]},
        {"$set": {"lastLoginAt": datetime.utcnow()}}
    )
    
    # Create JWT token
    token_data = {
        "sub": str(user["_id"]),
        "email": user["email"],
        "role": user["role"]
    }
    access_token = create_access_token(token_data)
    
    # Prepare user info
    user_info = {
        "id": str(user["_id"]),
        "email": user["email"],
        "role": user["role"],
        "fullName": user.get("fullName"),
        "organization": user.get("organization")
    }
    
    return TokenResponse(
        access_token=access_token,
        user=user_info
    )


async def get_user_by_id(user_id: str) -> Optional[dict]:
    """
    Get user by ID.
    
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
