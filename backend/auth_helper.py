import os
import jwt
import requests
from datetime import datetime, timezone, timedelta
from typing import Optional, Dict
from fastapi import Request, HTTPException

JWT_SECRET = os.environ.get('JWT_SECRET', 'your-secret-key-change-in-production')
JWT_ALGORITHM = 'HS256'

def create_jwt_token(user_id: str, email: str, role: str) -> str:
    """Créer un JWT token"""
    payload = {
        'user_id': user_id,
        'email': email,
        'role': role,
        'exp': datetime.now(timezone.utc) + timedelta(days=7)
    }
    return jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALGORITHM)

def verify_jwt_token(token: str) -> Optional[Dict]:
    """Vérifier et décoder un JWT token"""
    try:
        payload = jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGORITHM])
        return payload
    except jwt.ExpiredSignatureError:
        return None
    except jwt.InvalidTokenError:
        return None

async def get_current_user(request: Request, db) -> Dict:
    """Extraire l'utilisateur actuel depuis le cookie ou header Authorization"""
    # Essayer cookie d'abord
    session_token = request.cookies.get('session_token')
    
    # Sinon essayer Authorization header
    if not session_token:
        auth_header = request.headers.get('Authorization')
        if auth_header and auth_header.startswith('Bearer '):
            session_token = auth_header.replace('Bearer ', '')
    
    if not session_token:
        raise HTTPException(status_code=401, detail="Non authentifié")
    
    # Vérifier la session en DB
    session_doc = await db.user_sessions.find_one(
        {"session_token": session_token},
        {"_id": 0}
    )
    
    if not session_doc:
        raise HTTPException(status_code=401, detail="Session invalide")
    
    # Vérifier expiration
    expires_at = session_doc["expires_at"]
    if isinstance(expires_at, str):
        expires_at = datetime.fromisoformat(expires_at)
    if expires_at.tzinfo is None:
        expires_at = expires_at.replace(tzinfo=timezone.utc)
    
    if expires_at < datetime.now(timezone.utc):
        raise HTTPException(status_code=401, detail="Session expirée")
    
    # Récupérer l'utilisateur
    user_doc = await db.users.find_one(
        {"user_id": session_doc["user_id"]},
        {"_id": 0}
    )
    
    if not user_doc:
        raise HTTPException(status_code=401, detail="Utilisateur non trouvé")
    
    return user_doc

async def get_optional_user(request: Request, db) -> Optional[Dict]:
    """Récupérer l'utilisateur s'il est connecté, sinon None"""
    try:
        return await get_current_user(request, db)
    except HTTPException:
        return None

async def exchange_google_session(session_id: str) -> Dict:
    """Échanger un session_id Google OAuth contre les données utilisateur"""
    try:
        response = requests.get(
            'https://demobackend.emergentagent.com/auth/v1/env/oauth/session-data',
            headers={'X-Session-ID': session_id},
            timeout=10
        )
        
        if response.status_code != 200:
            raise HTTPException(status_code=400, detail="Session ID invalide")
        
        return response.json()
    except requests.RequestException:
        raise HTTPException(status_code=500, detail="Erreur lors de l'authentification Google")

def require_admin(user: Dict):
    """Vérifier que l'utilisateur est admin"""
    if user.get('role') != 'admin':
        raise HTTPException(status_code=403, detail="Accès réservé aux administrateurs")
