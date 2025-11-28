from fastapi import FastAPI

from .database import Base, engine
from .routers import genes, variants, reports
from . import models

# Crea las tablas en la BD si no existen.
# En producción, podrías usar migraciones (Alembic),
# pero para el proyecto esto es suficiente.
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="GenoSentinel - Microservicio Genómico",
    description="Gestión de genes, variantes genéticas y reportes de pacientes.",
    version="1.0.0",
)


# Incluir routers
app.include_router(genes.router)
app.include_router(variants.router)
app.include_router(reports.router)


@app.get("/health", tags=["Health"])
def health_check():
    return {"status": "ok", "service": "genomics"}
