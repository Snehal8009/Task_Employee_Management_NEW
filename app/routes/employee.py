
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.employee import EmployeeCreate, EmployeeResponse
from app.crud.employee import (
    create_employee,
    get_employees,
    get_employee,
    update_employee,
    delete_employee
)
from app.core.dependencies import get_current_user
from app.models.user import User


router = APIRouter(
    prefix="/employees",
    tags=["Employees"]
)


# CREATE EMPLOYEE
@router.post(
    "/",
    response_model=EmployeeResponse,
    status_code=status.HTTP_201_CREATED
)
def create_employee_route(
    employee: EmployeeCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return create_employee(db, employee)


# GET ALL EMPLOYEES
@router.get(
    "/",
    response_model=list[EmployeeResponse]
)
def get_employees_route(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return get_employees(db)


# GET EMPLOYEE BY ID
@router.get(
    "/{employee_id}",
    response_model=EmployeeResponse
)
def get_employee_route(
    employee_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    db_employee = get_employee(db, employee_id)

    if db_employee is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Employee not found"
        )

    return db_employee


# UPDATE EMPLOYEE
@router.put(
    "/{employee_id}",
    response_model=EmployeeResponse
)
def update_employee_route(
    employee_id: int,
    employee_data: EmployeeCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    db_employee = update_employee(db, employee_id, employee_data)

    if db_employee is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Employee not found"
        )

    return db_employee


# DELETE EMPLOYEE
@router.delete("/{employee_id}")
def delete_employee_route(
    employee_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    db_employee = delete_employee(db, employee_id)

    if db_employee is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Employee not found"
        )

    return {
        "message": "Employee deleted successfully"
    }
