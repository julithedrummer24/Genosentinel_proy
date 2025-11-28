from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from .. import schemas, crud
from ..deps import get_db_session, require_auth

router = APIRouter(
    prefix="/api/genoma/reports",
    tags=["Patient Reports"],
)


@router.get("/", response_model=List[schemas.PatientReportRead])
def list_reports(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db_session),
):
    return crud.get_reports(db, skip=skip, limit=limit)


@router.get("/{report_id}", response_model=schemas.PatientReportRead)
def get_report(
    report_id: int,
    db: Session = Depends(get_db_session),
):
    report = crud.get_report(db, report_id)
    if not report:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Report not found",
        )
    return report


@router.post(
    "/",
    response_model=schemas.PatientReportRead,
    status_code=status.HTTP_201_CREATED,
)
def create_report(
    report_in: schemas.PatientReportCreate,
    db: Session = Depends(get_db_session),
):
    return crud.create_report(db, report_in)


@router.put("/{report_id}", response_model=schemas.PatientReportRead)
def update_report(
    report_id: int,
    report_in: schemas.PatientReportUpdate,
    db: Session = Depends(get_db_session),
):
    report = crud.get_report(db, report_id)
    if not report:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Report not found",
        )
    return crud.update_report(db, report, report_in)


@router.delete("/{report_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_report(
    report_id: int,
    db: Session = Depends(get_db_session),
):
    report = crud.get_report(db, report_id)
    if not report:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Report not found",
        )
    crud.delete_report(db, report)
