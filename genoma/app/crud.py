'''Capa de CRUD: Create, Read, Update, Delete'''

from sqlalchemy.orm import Session
from typing import List, Optional

from . import models, schemas


# ---------- GENES ----------

def get_genes(db: Session, skip: int = 0, limit: int = 100) -> List[models.Gene]:
    return db.query(models.Gene).offset(skip).limit(limit).all()


def get_gene(db: Session, gene_id: int) -> Optional[models.Gene]:
    return db.query(models.Gene).filter(models.Gene.id == gene_id).first()


def create_gene(db: Session, gene_in: schemas.GeneCreate) -> models.Gene:
    gene = models.Gene(**gene_in.dict())
    db.add(gene)
    db.commit()
    db.refresh(gene)
    return gene


def update_gene(db: Session, gene: models.Gene, gene_in: schemas.GeneUpdate) -> models.Gene:
    for field, value in gene_in.dict(exclude_unset=True).items():
        setattr(gene, field, value)
    db.commit()
    db.refresh(gene)
    return gene


def delete_gene(db: Session, gene: models.Gene) -> None:
    db.delete(gene)
    db.commit()


# ---------- VARIANTS ----------

def get_variants(db: Session, skip: int = 0, limit: int = 100) -> List[models.GeneticVariant]:
    return db.query(models.GeneticVariant).offset(skip).limit(limit).all()


def get_variant(db: Session, variant_id: int) -> Optional[models.GeneticVariant]:
    return db.query(models.GeneticVariant).filter(models.GeneticVariant.id == variant_id).first()


def create_variant(db: Session, variant_in: schemas.VariantCreate) -> models.GeneticVariant:
    variant = models.GeneticVariant(**variant_in.dict())
    db.add(variant)
    db.commit()
    db.refresh(variant)
    return variant


def update_variant(
    db: Session,
    variant: models.GeneticVariant,
    variant_in: schemas.VariantUpdate,
) -> models.GeneticVariant:
    for field, value in variant_in.dict(exclude_unset=True).items():
        setattr(variant, field, value)
    db.commit()
    db.refresh(variant)
    return variant


def delete_variant(db: Session, variant: models.GeneticVariant) -> None:
    db.delete(variant)
    db.commit()


# ---------- PATIENT REPORTS ----------

def get_reports(db: Session, skip: int = 0, limit: int = 100) -> List[models.PatientVariantReport]:
    return db.query(models.PatientVariantReport).offset(skip).limit(limit).all()


def get_report(db: Session, report_id: int) -> Optional[models.PatientVariantReport]:
    return db.query(models.PatientVariantReport).filter(models.PatientVariantReport.id == report_id).first()


def create_report(
    db: Session,
    report_in: schemas.PatientReportCreate,
) -> models.PatientVariantReport:
    report_data = report_in.dict()
    report = models.PatientVariantReport(**report_data)
    db.add(report)
    db.commit()
    db.refresh(report)
    return report


def update_report(
    db: Session,
    report: models.PatientVariantReport,
    report_in: schemas.PatientReportUpdate,
) -> models.PatientVariantReport:
    for field, value in report_in.dict(exclude_unset=True).items():
        setattr(report, field, value)
    db.commit()
    db.refresh(report)
    return report


def delete_report(db: Session, report: models.PatientVariantReport) -> None:
    db.delete(report)
    db.commit()
