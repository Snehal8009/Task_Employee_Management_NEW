
from sqlalchemy.orm import Session

from app.models.user import User
from app.schemas.user import UserCreate
from app.core.security import hash_password


# 1. CREATE USER
def create_user(db: Session, user: UserCreate):

    db_user = User(
        username=user.username,
        email=user.email,
        hashed_password=hash_password(user.password),
        role_id=user.role_id,
        employee_id=user.employee_id
    )

    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return db_user


# 2. GET ALL USERS
def get_users(db: Session):

    return db.query(User).all()


# 3. GET USER BY ID
def get_user(db: Session, user_id: int):

    return db.query(User).filter(
        User.id == user_id
    ).first()


# 4. UPDATE USER
def update_user(
    db: Session,
    user_id: int,
    user_data: UserCreate
):

    db_user = get_user(db, user_id)

    if db_user is None:
        return None

    db_user.username = user_data.username
    db_user.email = user_data.email
    db_user.hashed_password = hash_password(user_data.password)
    db_user.role_id = user_data.role_id
    db_user.employee_id = user_data.employee_id

    db.commit()
    db.refresh(db_user)

    return db_user


# 5. DELETE USER
def delete_user(db: Session, user_id: int):

    db_user = get_user(db, user_id)

    if db_user is None:
        return None

    db.delete(db_user)
    db.commit()

    return db_user
