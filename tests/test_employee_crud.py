
from datetime import date

from app.database import SessionLocal
from app.models.company import Company
from app.models.department import Department
from app.models.role import Role
from app.schemas.employee import EmployeeCreate

from app.crud.employee import (
    create_employee,
    get_employees,
    get_employee,
    update_employee,
    delete_employee
)


db = SessionLocal()

try:
    # 1. CREATE TEST COMPANY
    test_company = Company(
        company_name="Employee CRUD Test Company",
        company_owner_name="Test Owner",
        company_starting_date=date(2022, 1, 1),
        employee_strength=20
    )

    db.add(test_company)
    db.commit()
    db.refresh(test_company)

    # 2. CREATE TEST DEPARTMENT
    test_department = Department(
        name="Employee Test Department",
        company_id=test_company.id
    )

    db.add(test_department)
    db.commit()
    db.refresh(test_department)

    # 3. CREATE TEST ROLE
    test_role = Role(
        role_name="Employee CRUD Test Role"
    )

    db.add(test_role)
    db.commit()
    db.refresh(test_role)

    # 4. CREATE EMPLOYEE
    employee_data = EmployeeCreate(
        name="Rahul Sharma",
        email="rahul.crud.test@example.com",
        address="Pune",
        mobile_number="9876543210",
        company_id=test_company.id,
        department_id=test_department.id,
        role_id=test_role.id
    )

    new_employee = create_employee(db, employee_data)

    print(
        "Created employee:",
        new_employee.id,
        new_employee.name
    )

    # 5. GET ALL EMPLOYEES
    employees = get_employees(db)

    print(
        "All employees:",
        [employee.name for employee in employees]
    )

    # 6. GET EMPLOYEE BY ID
    employee = get_employee(db, new_employee.id)

    print(
        "Employee found:",
        employee.name if employee else None
    )

    # 7. UPDATE EMPLOYEE
    updated_data = EmployeeCreate(
        name="Rahul Kumar",
        email="rahul.updated.crud.test@example.com",
        address="Mumbai",
        mobile_number="9876501234",
        company_id=test_company.id,
        department_id=test_department.id,
        role_id=test_role.id
    )

    updated_employee = update_employee(
        db,
        new_employee.id,
        updated_data
    )

    print("Updated employee:", updated_employee.name)
    print("Updated address:", updated_employee.address)

    # 8. DELETE EMPLOYEE
    deleted_employee = delete_employee(
        db,
        new_employee.id
    )

    print(
        "Deleted employee:",
        deleted_employee.name if deleted_employee else None
    )

    # 9. CLEAN UP TEST RECORDS
    db.delete(test_department)
    db.delete(test_role)
    db.delete(test_company)
    db.commit()

finally:
    db.close()
