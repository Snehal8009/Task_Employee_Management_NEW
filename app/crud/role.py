
from sqlalchemy.orm import Session

from app.models.role import Role
from app.schemas.role import RoleCreate


# 1. CREATE ROLE
def create_role(db: Session, role: RoleCreate):

    db_role = Role(
        role_name=role.role_name
    )

    db.add(db_role)
    db.commit()
    db.refresh(db_role)

    return db_role


# 2. GET ALL ROLES
def get_roles(db: Session):

    return db.query(Role).all()


# 3. GET ROLE BY ID
def get_role(db: Session, role_id: int):

    return db.query(Role).filter(
        Role.id == role_id
    ).first()


# 4. UPDATE ROLE
def update_role(
    db: Session,
    role_id: int,
    role_data: RoleCreate
):

    db_role = get_role(db, role_id)

    if db_role is None:
        return None

    db_role.role_name = role_data.role_name

    db.commit()
    db.refresh(db_role)

    return db_role


# 5. DELETE ROLE
def delete_role(db: Session, role_id: int):

    db_role = get_role(db, role_id)

    if db_role is None:
        return None

    db.delete(db_role)
    db.commit()

    return db_role
