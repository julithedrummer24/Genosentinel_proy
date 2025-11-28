from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from .. import schemas, crud
from ..deps import get_db_session

router = APIRouter(
    prefix="/api/genoma/genes",
    tags=["Genes"],
)


@router.get("/", response_model=List[schemas.GeneRead])
def list_genes(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db_session),
):
    return crud.get_genes(db, skip=skip, limit=limit)


@router.get("/{gene_id}", response_model=schemas.GeneRead)
def get_gene(
    gene_id: int,
    db: Session = Depends(get_db_session),
):
    gene = crud.get_gene(db, gene_id)
    if not gene:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Gene not found",
        )
    return gene


@router.post(
    "/",
    response_model=schemas.GeneRead,
    status_code=status.HTTP_201_CREATED,
)
def create_gene(
    gene_in: schemas.GeneCreate,
    db: Session = Depends(get_db_session),
):
    return crud.create_gene(db, gene_in)


@router.put("/{gene_id}", response_model=schemas.GeneRead)
def update_gene(
    gene_id: int,
    gene_in: schemas.GeneUpdate,
    db: Session = Depends(get_db_session),
):
    gene = crud.get_gene(db, gene_id)
    if not gene:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Gene not found",
        )
    return crud.update_gene(db, gene, gene_in)


@router.delete("/{gene_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_gene(
    gene_id: int,
    db: Session = Depends(get_db_session),
):
    gene = crud.get_gene(db, gene_id)
    if not gene:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Gene not found",
        )
    crud.delete_gene(db, gene)
