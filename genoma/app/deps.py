''' Dependencias reutilizables para FastAPI. '''

from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session

from .database import get_db
from .security import verify_jwt_token


def get_db_session(db: Session = Depends(get_db)) -> Session:
    """Alias legible para inyectar la sesión de BD."""
    return db


def require_auth(token_payload=Depends(verify_jwt_token)):
    """
    Dependency que fuerza a que haya un JWT válido.
    No devuelve nada especial, solo lanza 401 si es inválido.
    """
    if token_payload is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication credentials",
        )
    return token_payload
