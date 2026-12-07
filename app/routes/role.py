
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.role import RoleCreate, RoleResponse
from app.crud.role import (
    create_role,
    get_roles,
    get_role,
    update_role,
    delete_role
)
from app.core.dependencies import get_current_user
from app.models.user import User


router = APIRouter(
    prefix="/roles",
    tags=["Roles"]
)


# CREATE ROLE
@router.post(
    "/",
    response_model=RoleResponse,
    status_code=status.HTTP_201_CREATED
)
def create_role_route(
    role: RoleCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return create_role(db, role)


# GET ALL ROLES
@router.get(
    "/",
    response_model=list[RoleResponse],
    status_code=status.HTTP_200_OK
)
def get_all_roles(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return get_roles(db)


# GET ROLE BY ID
@router.get(
    "/{role_id}",
    response_model=RoleResponse,
    status_code=status.HTTP_200_OK
)
def get_role_by_id(
    role_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    role = get_role(db, role_id)

    if role is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Role not found"
        )

    return role


# UPDATE ROLE
@router.put(
    "/{role_id}",
    response_model=RoleResponse,
    status_code=status.HTTP_200_OK
)
def update_role_by_id(
    role_id: int,
    role_data: RoleCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    updated_role = update_role(
        db,
        role_id,
        role_data
    )

    if updated_role is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Role not found"
        )

    return updated_role


# DELETE ROLE
@router.delete(
    "/{role_id}",
    status_code=status.HTTP_200_OK
)
def delete_role_by_id(
    role_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    deleted_role = delete_role(db, role_id)

    if deleted_role is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Role not found"
        )

    return {
        "message": "Role deleted successfully",
        "role_id": role_id
    }
