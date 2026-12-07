
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.department import DepartmentCreate, DepartmentResponse
from app.crud.department import (
    create_department,
    get_departments,
    get_department,
    update_department,
    delete_department
)
from app.core.dependencies import get_current_user
from app.models.user import User


router = APIRouter(
    prefix="/departments",
    tags=["Departments"]
)


# CREATE DEPARTMENT
@router.post(
    "/",
    response_model=DepartmentResponse,
    status_code=status.HTTP_201_CREATED
)
def create_department_route(
    department: DepartmentCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return create_department(db, department)


# GET ALL DEPARTMENTS
@router.get(
    "/",
    response_model=list[DepartmentResponse],
    status_code=status.HTTP_200_OK
)
def get_all_departments(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return get_departments(db)


# GET DEPARTMENT BY ID
@router.get(
    "/{department_id}",
    response_model=DepartmentResponse,
    status_code=status.HTTP_200_OK
)
def get_department_by_id(
    department_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    department = get_department(db, department_id)

    if department is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Department not found"
        )

    return department


# UPDATE DEPARTMENT
@router.put(
    "/{department_id}",
    response_model=DepartmentResponse,
    status_code=status.HTTP_200_OK
)
def update_department_by_id(
    department_id: int,
    department_data: DepartmentCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    updated_department = update_department(
        db,
        department_id,
        department_data
    )

    if updated_department is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Department not found"
        )

    return updated_department


# DELETE DEPARTMENT
@router.delete(
    "/{department_id}",
    status_code=status.HTTP_200_OK
)
def delete_department_by_id(
    department_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    deleted_department = delete_department(db, department_id)

    if deleted_department is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Department not found"
        )

    return {
        "message": "Department deleted successfully",
        "department_id": department_id
    }
