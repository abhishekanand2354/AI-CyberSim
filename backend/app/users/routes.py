"""
User Routes

Endpoints for user management (admin only).
"""

from fastapi import APIRouter, Depends, HTTPException, status
from typing import List

from app.auth.dependencies import require_admin, get_current_active_user
from app.users.schemas import UserResponse, UpdateUserRequest
from app.users.service import get_all_users, get_user_by_id, update_user, delete_user

router = APIRouter()


@router.get("/", response_model=List[UserResponse])
async def list_users(admin_user: dict = Depends(require_admin)):
    """
    Get all users (admin only).
    
    Returns:
        List of all users
    """
    users = await get_all_users()
    
    return [
        UserResponse(
            id=str(user["_id"]),
            email=user["email"],
            role=user["role"],
            fullName=user.get("fullName"),
            organization=user.get("organization"),
            isActive=user.get("isActive", True),
            lastLoginAt=user.get("lastLoginAt"),
            createdAt=user["createdAt"]
        )
        for user in users
    ]


@router.get("/me", response_model=UserResponse)
async def get_current_user_info(current_user: dict = Depends(get_current_active_user)):
    """
    Get current user information.
    
    Returns:
        Current user details
    """
    return UserResponse(
        id=str(current_user["_id"]),
        email=current_user["email"],
        role=current_user["role"],
        fullName=current_user.get("fullName"),
        organization=current_user.get("organization"),
        isActive=current_user.get("isActive", True),
        lastLoginAt=current_user.get("lastLoginAt"),
        createdAt=current_user["createdAt"]
    )


@router.get("/{user_id}", response_model=UserResponse)
async def get_user(user_id: str, admin_user: dict = Depends(require_admin)):
    """
    Get a user by ID (admin only).
    
    Args:
        user_id: User ID
    
    Returns:
        User details
    """
    user = await get_user_by_id(user_id)
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    return UserResponse(
        id=str(user["_id"]),
        email=user["email"],
        role=user["role"],
        fullName=user.get("fullName"),
        organization=user.get("organization"),
        isActive=user.get("isActive", True),
        lastLoginAt=user.get("lastLoginAt"),
        createdAt=user["createdAt"]
    )


@router.put("/{user_id}", response_model=UserResponse)
async def update_user_endpoint(
    user_id: str,
    update_data: UpdateUserRequest,
    admin_user: dict = Depends(require_admin)
):
    """
    Update a user (admin only).
    
    Args:
        user_id: User ID
        update_data: Update fields
    
    Returns:
        Updated user details
    """
    user = await update_user(user_id, update_data.model_dump(exclude_unset=True))
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    return UserResponse(
        id=str(user["_id"]),
        email=user["email"],
        role=user["role"],
        fullName=user.get("fullName"),
        organization=user.get("organization"),
        isActive=user.get("isActive", True),
        lastLoginAt=user.get("lastLoginAt"),
        createdAt=user["createdAt"]
    )


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user_endpoint(user_id: str, admin_user: dict = Depends(require_admin)):
    """
    Delete a user (admin only).
    
    Args:
        user_id: User ID
    """
    deleted = await delete_user(user_id)
    
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
