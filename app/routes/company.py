
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.company import CompanyCreate, CompanyResponse
from app.crud.company import (
    create_company,
    get_companies,
    get_company,
    update_company,
    delete_company
)
from app.core.dependencies import get_current_user
from app.models.user import User


router = APIRouter(
    prefix="/companies",
    tags=["Companies"]
)


# CREATE COMPANY
@router.post(
    "/",
    response_model=CompanyResponse,
    status_code=status.HTTP_201_CREATED
)
def create_company_route(
    company: CompanyCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return create_company(db, company)


# GET ALL COMPANIES
@router.get(
    "/",
    response_model=list[CompanyResponse],
    status_code=status.HTTP_200_OK
)
def get_all_companies(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return get_companies(db)


# GET COMPANY BY ID
@router.get(
    "/{company_id}",
    response_model=CompanyResponse,
    status_code=status.HTTP_200_OK
)
def get_company_by_id(
    company_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    company = get_company(db, company_id)

    if company is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Company not found"
        )

    return company


# UPDATE COMPANY
@router.put(
    "/{company_id}",
    response_model=CompanyResponse,
    status_code=status.HTTP_200_OK
)
def update_company_by_id(
    company_id: int,
    company_data: CompanyCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    updated_company = update_company(
        db,
        company_id,
        company_data
    )

    if updated_company is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Company not found"
        )

    return updated_company


# DELETE COMPANY
@router.delete(
    "/{company_id}",
    status_code=status.HTTP_200_OK
)
def delete_company_by_id(
    company_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    deleted_company = delete_company(db, company_id)

    if deleted_company is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Company not found"
        )

    return {
        "message": "Company deleted successfully",
        "company_id": company_id
    }
