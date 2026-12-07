
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core.dependencies import get_current_user
from app.database import get_db
from app.models.user import User
from app.schemas.auth import LoginRequest, TokenResponse
from app.core.security import verify_password, create_access_token


router = APIRouter(prefix="/auth", tags=["Authentication"])


# USER LOGIN
@router.post("/login", response_model=TokenResponse)
def login(user_data: LoginRequest, db: Session = Depends(get_db)):

    # STEP 1: Find user by email
    db_user = db.query(User).filter(
        User.email == user_data.email
    ).first()

    # STEP 2: Check whether user exists
    if db_user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )

    # STEP 3: Verify password
    if not verify_password(
        user_data.password,
        db_user.hashed_password
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )

    # STEP 4: Create JWT token
    access_token = create_access_token(
        data={"sub": str(db_user.id)}
    )

    # STEP 5: Return token
    return {
        "access_token": access_token,
        "token_type": "bearer"
    }
# GET LOGGED-IN USER
@router.get("/me")
def get_logged_in_user(
    current_user: User = Depends(get_current_user)
):
    return {
        "id": current_user.id,
        "username": current_user.username,
        "email": current_user.email,
        "role_id": current_user.role_id,
        "employee_id": current_user.employee_id
    }