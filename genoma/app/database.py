# app/database.py
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import os
from dotenv import load_dotenv

# Carga variables de entorno desde .env (en local)
load_dotenv()

DB_HOST = os.getenv("DB_HOST", "mysql")
DB_PORT = os.getenv("DB_PORT", "3306")
DB_USER = os.getenv("DB_USER", "genosentinel_user")
DB_PASSWORD = os.getenv("DB_PASSWORD", "genosentinel_pass")
DB_NAME = os.getenv("DB_NAME", "genosentinel_db")

# Igual que en el microservicio clínico: misma BD MySQL
DATABASE_URL = (
    f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def get_db():
    """
    Dependency de FastAPI para obtener una sesión de BD y cerrarla al terminar.
    Se usa con Depends(get_db) en los endpoints.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
