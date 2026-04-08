# src/api/auth.py
"""
Module d'authentification JWT pour l'API Gait Recognition.
Conforme Section 4.3 PDF : "JWT tokens with expiration"
"""

from datetime import datetime, timedelta
from typing import Optional
from jose import JWTError, jwt
from fastapi import HTTPException, status, Depends
from fastapi.security import OAuth2PasswordBearer
from pydantic import BaseModel

# Configuration JWT (⚠️ À déplacer dans un fichier .env en production)
SECRET_KEY = "f3c8a2e5b7d1f9c4e2b6a8d3f1c7e5b9d2f6a3c8e1b4d7f9c2e5a8b3d6f1c9e4b7a2d5f8c3"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 15

# Schéma OAuth2 pour extraire le token du header Authorization
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/token")

class TokenData(BaseModel):
    username: Optional[str] = None

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    """
    Crée un token JWT avec expiration.
    
    Args:
        data: Données à encoder dans le token (ex: {"sub": "demo"})
        expires_delta: Durée de validité du token
        
    Returns:
        str: Token JWT encodé
    """
    to_encode = data.copy()
    
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

async def get_current_user(token: str = Depends(oauth2_scheme)) -> dict:
    """
    Vérifie le token JWT extrait automatiquement par OAuth2PasswordBearer.
    
    Args:
        token: Token extrait du header "Authorization: Bearer <token>"
        
    Returns:
        dict: {"username": str, "token_data": payload}
        
    Raises:
        HTTPException: 401 si token invalide ou expiré
    """
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Token d'authentification invalide ou expiré",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    try:
        # Décoder et vérifier le token
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise credentials_exception
            
        return {"username": username, "token_data": payload}
        
    except JWTError:
        raise credentials_exception