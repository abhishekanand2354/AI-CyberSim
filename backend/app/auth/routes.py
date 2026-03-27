"""
Authentication Routes

Endpoints for user registration and login.
"""

from fastapi import APIRouter, HTTPException, status

from app.auth.schemas import RegisterRequest, LoginRequest, TokenResponse
from app.auth.service import register_user, authenticate_user

router = APIRouter()


@router.post("/register", response_model=TokenResponse, status_code=status.HTTP_201_CREATED)
async def register(register_data: RegisterRequest):
    """
    Register a new user.
    
    Args:
        register_data: User registration information
    
    Returns:
        JWT token and user information
    """
    try:
        user = await register_user(register_data)
        
        # Automatically log in the user after registration
        login_data = LoginRequest(email=register_data.email, password=register_data.password)
        token_response = await authenticate_user(login_data)
        
        return token_response
    
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )


@router.post("/login", response_model=TokenResponse)
async def login(login_data: LoginRequest):
    """
    Authenticate a user and return JWT token.
    
    Args:
        login_data: User login credentials
    
    Returns:
        JWT token and user information
    """
    try:
        token_response = await authenticate_user(login_data)
        return token_response
    
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(e)
        )
