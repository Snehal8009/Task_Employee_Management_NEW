
from app.database import SessionLocal
from app.models.company import Company
from app.schemas.department import DepartmentCreate

from app.crud.department import (
    create_department,
    get_departments,
    get_department,
    update_department,
    delete_department
)

db = SessionLocal()

try:
    # CREATE A TEST COMPANY
    test_company = Company(
        company_name="Department Test Company",
        company_owner_name="Test Owner",
        company_starting_date="2022-01-01",
        employee_strength=20
    )

    db.add(test_company)
    db.commit()
    db.refresh(test_company)

    # 1. CREATE DEPARTMENT
    department_data = DepartmentCreate(
        name="IT",
        company_id=test_company.id
    )

    new_department = create_department(db, department_data)

    print(
        "Created department:",
        new_department.id,
        new_department.name
    )

    # 2. GET ALL DEPARTMENTS
    departments = get_departments(db)

    print(
        "All departments:",
        [d.name for d in departments]
    )

    # 3. GET DEPARTMENT BY ID
    department = get_department(db, new_department.id)

    print(
        "Department found:",
        department.name if department else None
    )

    # 4. UPDATE DEPARTMENT
    updated_data = DepartmentCreate(
        name="Human Resources",
        company_id=test_company.id
    )

    updated_department = update_department(
        db,
        new_department.id,
        updated_data
    )

    print("Updated department:", updated_department.name)

    # 5. DELETE DEPARTMENT
    deleted_department = delete_department(
        db,
        new_department.id
    )

    print(
        "Deleted department:",
        deleted_department.name if deleted_department else None
    )

    # CLEAN UP TEST COMPANY
    db.delete(test_company)
    db.commit()

finally:
    db.close()
