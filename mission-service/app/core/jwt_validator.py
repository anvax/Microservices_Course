from jose import JWTError, jwt
from typing import Dict, Optional
from app.core.config import settings

def validate_jwt_token(token: str) -> Optional[Dict]:
  
    try:
        payload = jwt.decode(
            token, 
            settings.SECRET_KEY, 
            algorithms=[settings.ALGORITHM]
        )
        return payload
    except JWTError:
        return None

def extract_user_from_token(token: str) -> Optional[Dict]:
    """Extract user information from validated token"""
    payload = validate_jwt_token(token)
    if not payload:
        return None
    
    return {
        "user_id": int(payload.get("sub")),
        "email": payload.get("email"),
        "role": payload.get("role"),
        "full_name": payload.get("full_name")
    }