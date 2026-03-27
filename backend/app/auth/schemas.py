"""
Authentication Pydantic Schemas

Request and response models for authentication endpoints.
"""

from pydantic import BaseModel, EmailStr
from typing import Optional


class RegisterRequest(BaseModel):
    """User registration request schema."""
    email: EmailStr
    password: str
    fullName: Optional[str] = None
    organization: Optional[str] = None
    role: str = "student"  # Default to student role


class LoginRequest(BaseModel):
    """User login request schema."""
    email: EmailStr
    password: str


class TokenResponse(BaseModel):
    """JWT token response schema."""
    access_token: str
    token_type: str = "bearer"
    user: dict


class UserInfo(BaseModel):
    """User information schema."""
    id: str
    email: str
    role: str
    fullName: Optional[str] = None
    organization: Optional[str] = None
