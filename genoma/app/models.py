''' Desde aquí mapeamos las tablas, alineado con el sql (PK, FK, tipos, timestamps, restricciones.)'''

from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    ForeignKey,
    DateTime,
    TIMESTAMP
)
from sqlalchemy.orm import relationship
from datetime import datetime

from .database import Base


class Gene(Base):
    __tablename__ = "genomics_gene"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    symbol = Column(String(50), nullable=False, unique=True)
    name = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)

    created_at = Column(TIMESTAMP, default=datetime.utcnow)
    updated_at = Column(
        TIMESTAMP,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )

    variants = relationship("GeneticVariant", back_populates="gene")


class GeneticVariant(Base):
    __tablename__ = "genomics_variant"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)

    gene_id = Column(Integer, ForeignKey("genomics_gene.id"), nullable=False)
    chromosome = Column(String(20), nullable=False)
    position = Column(Integer, nullable=False)
    reference = Column(String(50), nullable=False)
    alternative = Column(String(50), nullable=False)
    effect = Column(String(100), nullable=False)

    created_at = Column(TIMESTAMP, default=datetime.utcnow)
    updated_at = Column(
        TIMESTAMP,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )

    gene = relationship("Gene", back_populates="variants")
    reports = relationship("PatientVariantReport", back_populates="variant")


class PatientVariantReport(Base):
    __tablename__ = "genomics_patientreport"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)

    patient_id = Column(String(36), nullable=False)   # FK lógico hacia MS clínico
    variant_id = Column(Integer, ForeignKey("genomics_variant.id"), nullable=False)
    report_date = Column(DateTime, nullable=False)
    notes = Column(Text, nullable=True)

    created_at = Column(TIMESTAMP, default=datetime.utcnow)
    updated_at = Column(
        TIMESTAMP,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )

    variant = relationship("GeneticVariant", back_populates="reports")
