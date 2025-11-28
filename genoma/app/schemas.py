'''
Anotación de EMMANUEL:
Aquí definimos los esquemas (schemas DTOS) Pydantic para validación y serialización de datos;
es decir, equivale a los DTOs en TS (typeScript), pero en Python usamos Pydantic.
'''

from datetime import datetime
from typing import Optional
from pydantic import BaseModel


# ===== GENES =====

class GeneBase(BaseModel):
    symbol: str
    name: str
    description: Optional[str] = None


class GeneCreate(GeneBase):
    pass


class GeneUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None


class GeneRead(GeneBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


# ===== VARIANTS =====

class VariantBase(BaseModel):
    gene_id: int
    chromosome: str
    position: int
    reference: str
    alternative: str
    effect: str


class VariantCreate(VariantBase):
    pass


class VariantUpdate(BaseModel):
    chromosome: Optional[str] = None
    position: Optional[int] = None
    reference: Optional[str] = None
    alternative: Optional[str] = None
    effect: Optional[str] = None


class VariantRead(VariantBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


# ===== PATIENT REPORTS =====

class PatientReportBase(BaseModel):
    patient_id: str                 # VARCHAR(36) → UUID string
    variant_id: int
    report_date: datetime
    notes: Optional[str] = None


class PatientReportCreate(PatientReportBase):
    pass


class PatientReportUpdate(BaseModel):
    notes: Optional[str] = None


class PatientReportRead(PatientReportBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

