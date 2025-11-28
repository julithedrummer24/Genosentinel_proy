from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from .. import schemas, crud
from ..deps import get_db_session, require_auth

router = APIRouter(
    prefix="/api/genoma/variants",
    tags=["Variants"],
)


@router.get("/", response_model=List[schemas.VariantRead])
def list_variants(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db_session),
):
    return crud.get_variants(db, skip=skip, limit=limit)


@router.get("/{variant_id}", response_model=schemas.VariantRead)
def get_variant(
    variant_id: int,
    db: Session = Depends(get_db_session),
):
    variant = crud.get_variant(db, variant_id)
    if not variant:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Variant not found",
        )
    return variant


@router.post(
    "/",
    response_model=schemas.VariantRead,
    status_code=status.HTTP_201_CREATED,
)
def create_variant(
    variant_in: schemas.VariantCreate,
    db: Session = Depends(get_db_session),
):
    # Podrías validar que el gene_id exista antes de crear
    return crud.create_variant(db, variant_in)


@router.put("/{variant_id}", response_model=schemas.VariantRead)
def update_variant(
    variant_id: int,
    variant_in: schemas.VariantUpdate,
    db: Session = Depends(get_db_session),
):
    variant = crud.get_variant(db, variant_id)
    if not variant:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Variant not found",
        )
    return crud.update_variant(db, variant, variant_in)


@router.delete("/{variant_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_variant(
    variant_id: int,
    db: Session = Depends(get_db_session),
):
    variant = crud.get_variant(db, variant_id)
    if not variant:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Variant not found",
        )
    crud.delete_variant(db, variant)
