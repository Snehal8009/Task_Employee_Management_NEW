
from app.database import SessionLocal
from app.models.role import Role
from app.schemas.user import UserCreate

from app.crud.user import (
    create_user,
    get_users,
    get_user,
    update_user,
    delete_user
)

from app.core.security import verify_password


db = SessionLocal()

try:
    # 1. CREATE TEST ROLE
    test_role = Role(
        role_name="User CRUD Test Role"
    )

    db.add(test_role)
    db.commit()
    db.refresh(test_role)

    # 2. CREATE USER
    user_data = UserCreate(
        username="testuser",
        email="testuser.crud@example.com",
        password="TestPassword123",
        role_id=test_role.id,
        employee_id=None
    )

    new_user = create_user(db, user_data)

    print("Created user:", new_user.id, new_user.username)

    # 3. VERIFY PASSWORD
    password_valid = verify_password(
        "TestPassword123",
        new_user.hashed_password
    )

    print("Password verification:", password_valid)

    # 4. GET ALL USERS
    users = get_users(db)

    print("All users:", [user.username for user in users])

    # 5. GET USER BY ID
    user = get_user(db, new_user.id)

    print("User found:", user.username if user else None)

    # 6. UPDATE USER
    updated_data = UserCreate(
        username="updatedtestuser",
        email="updatedtestuser.crud@example.com",
        password="NewPassword123",
        role_id=test_role.id,
        employee_id=None
    )

    updated_user = update_user(
        db,
        new_user.id,
        updated_data
    )

    print("Updated user:", updated_user.username)

    # 7. VERIFY UPDATED PASSWORD
    updated_password_valid = verify_password(
        "NewPassword123",
        updated_user.hashed_password
    )

    print("Updated password verification:", updated_password_valid)

    # 8. DELETE USER
    deleted_user = delete_user(db, new_user.id)

    print(
        "Deleted user:",
        deleted_user.username if deleted_user else None
    )

    # 9. CLEAN UP TEST ROLE
    db.delete(test_role)
    db.commit()

finally:
    db.close()
