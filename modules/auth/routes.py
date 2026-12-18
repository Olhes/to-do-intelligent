from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from typing import Optional
from .service import AuthService
from database.user_repository import UserRepository
from database.connection import get_db


router = APIRouter(prefix="/auth", tags=["auth"])


class OAuthRequest(BaseModel):
    provider: str
    token: str
    email: str
    name: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str
    user: dict


@router.post("/oauth", response_model=TokenResponse)
async def oauth_login(request: OAuthRequest):
    """Endpoint de login con OAuth (Google)"""
    db = next(get_db())
    user_repo = UserRepository(db)
    
    # Verificar si el usuario ya existe por email
    existing_user = user_repo.get_by_email(request.email)
    
    if existing_user:
        user_data = {
            "id": str(existing_user.id),
            "name": existing_user.name,
            "email": existing_user.email
        }
    else:
        # Crear nuevo usuario desde OAuth
        new_user = user_repo.create_user({
            "username": request.email.split("@")[0],
            "email": request.email,
            "name": request.name,
            "provider": request.provider,
            "provider_id": request.token
        })
        user_data = {
            "id": str(new_user.id),
            "name": new_user.name,
            "email": new_user.email
        }
    
    access_token = AuthService.create_access_token(user_data)
    return TokenResponse(
        access_token=access_token,
        token_type="bearer",
        user=user_data
    )


@router.get("/verify")
async def verify_token(token: str):
    """Verifica si un token JWT es válido"""
    payload = AuthService.decode_access_token(token)
    
    if not payload:
        raise HTTPException(status_code=401, detail="Token inválido o expirado")
    
    return {"valid": True, "user_id": payload.get("sub")}
