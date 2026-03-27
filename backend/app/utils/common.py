"""
Common Utilities

Shared utility functions used across the application.
"""

from datetime import datetime
from typing import Optional
from bson import ObjectId


def str_to_objectid(id_str: str) -> Optional[ObjectId]:
    """
    Convert a string to MongoDB ObjectId.
    
    Args:
        id_str: String representation of ObjectId
    
    Returns:
        ObjectId instance or None if invalid
    """
    try:
        return ObjectId(id_str)
    except Exception:
        return None


def objectid_to_str(obj_id: ObjectId) -> str:
    """Convert MongoDB ObjectId to string."""
    return str(obj_id)


def get_current_utc_time() -> datetime:
    """Get current UTC datetime."""
    return datetime.utcnow()
