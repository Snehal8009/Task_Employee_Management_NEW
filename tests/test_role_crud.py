from app.database import SessionLocal
from app.schemas.role import RoleCreate

from app.crud.role import (
    create_role,
    get_roles,
    get_role,
    update_role,
    delete_role
)

db = SessionLocal()

try:
    # 1. CREATE ROLE
    role_data = RoleCreate(
        role_name="Temporary CRUD Test Role"
    )

    new_role = create_role(db, role_data)
    print("Created role:", new_role.id, new_role.role_name)

    # 2. GET ALL ROLES
    roles = get_roles(db)
    print("All roles:", [r.role_name for r in roles])

    # 3. GET ROLE BY ID
    role = get_role(db, new_role.id)
    print("Role found:", role.role_name if role else None)

    # 4. UPDATE ROLE
    updated_data = RoleCreate(
        role_name="Temporary CRUD Test Role Updated"
    )

    updated_role = update_role(db, new_role.id, updated_data)
    print("Updated role:", updated_role.role_name)

    # 5. DELETE ROLE
    deleted_role = delete_role(db, new_role.id)
    print("Deleted role:", deleted_role.role_name if deleted_role else None)

finally:
    db.close()