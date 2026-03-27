"""
User Models

Data models for user documents in MongoDB.
"""

from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime
from enum import Enum


class UserRole(str, Enum):
    """User role enumeration."""
    ADMIN = "admin"
    STUDENT = "student"


class UserModel(BaseModel):
    """User database model."""
    email: EmailStr
    passwordHash: str
    role: UserRole
    fullName: Optional[str] = None
    organization: Optional[str] = None
    isActive: bool = True
    lastLoginAt: Optional[datetime] = None
    createdAt: datetime
    updatedAt: datetime
