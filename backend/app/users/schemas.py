"""
User Pydantic Schemas

Request and response models for user endpoints.
"""

from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime


class UserResponse(BaseModel):
    """User response schema."""
    id: str
    email: str
    role: str
    fullName: Optional[str] = None
    organization: Optional[str] = None
    isActive: bool
    lastLoginAt: Optional[datetime] = None
    createdAt: datetime


class UpdateUserRequest(BaseModel):
    """User update request schema."""
    fullName: Optional[str] = None
    organization: Optional[str] = None
    isActive: Optional[bool] = None
