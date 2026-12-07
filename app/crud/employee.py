
from sqlalchemy.orm import Session, joinedload

from app.models.employee import Employee
from app.models.company import Company
from app.models.department import Department
from app.models.role import Role

from app.schemas.employee import EmployeeCreate


# CREATE EMPLOYEE
def create_employee(db: Session, employee: EmployeeCreate):

    # STEP 1: Find or create Company
    db_company = db.query(Company).filter(
        Company.company_name == employee.company_name
    ).first()

    if db_company is None:
        db_company = Company(
            company_name=employee.company_name,
            company_owner_name=employee.company_owner_name,
            company_starting_date=employee.company_starting_date,
            employee_strength=employee.employee_strength
        )

        db.add(db_company)
        db.flush()

    # STEP 2: Find or create Department
    db_department = db.query(Department).filter(
        Department.name == employee.department_name,
        Department.company_id == db_company.id
    ).first()

    if db_department is None:
        db_department = Department(
            name=employee.department_name,
            company_id=db_company.id
        )

        db.add(db_department)
        db.flush()

    # STEP 3: Find or create Role
    db_role = db.query(Role).filter(
        Role.role_name == employee.role_name
    ).first()

    if db_role is None:
        db_role = Role(
            role_name=employee.role_name
        )

        db.add(db_role)
        db.flush()

    # STEP 4: Create Employee
    db_employee = Employee(
        name=employee.name,
        email=employee.email,
        address=employee.address,
        mobile_number=employee.mobile_number,
        company_id=db_company.id,
        department_id=db_department.id,
        role_id=db_role.id
    )

    db.add(db_employee)
    db.commit()
    db.refresh(db_employee)

    return db_employee


# GET ALL EMPLOYEES
def get_employees(db: Session):
    return (
        db.query(Employee)
        .options(
            joinedload(Employee.company),
            joinedload(Employee.department),
            joinedload(Employee.role)
        )
        .all()
    )


# GET EMPLOYEE BY ID
def get_employee(db: Session, employee_id: int):
    return (
        db.query(Employee)
        .options(
            joinedload(Employee.company),
            joinedload(Employee.department),
            joinedload(Employee.role)
        )
        .filter(Employee.id == employee_id)
        .first()
    )


# UPDATE EMPLOYEE
def update_employee(
    db: Session,
    employee_id: int,
    employee_data: EmployeeCreate
):
    db_employee = get_employee(db, employee_id)

    if db_employee is None:
        return None

    # STEP 1: Find or create Company
    db_company = db.query(Company).filter(
        Company.company_name == employee_data.company_name
    ).first()

    if db_company is None:
        db_company = Company(
            company_name=employee_data.company_name,
            company_owner_name=employee_data.company_owner_name,
            company_starting_date=employee_data.company_starting_date,
            employee_strength=employee_data.employee_strength
        )

        db.add(db_company)
        db.flush()

    # STEP 2: Find or create Department
    db_department = db.query(Department).filter(
        Department.name == employee_data.department_name,
        Department.company_id == db_company.id
    ).first()

    if db_department is None:
        db_department = Department(
            name=employee_data.department_name,
            company_id=db_company.id
        )

        db.add(db_department)
        db.flush()

    # STEP 3: Find or create Role
    db_role = db.query(Role).filter(
        Role.role_name == employee_data.role_name
    ).first()

    if db_role is None:
        db_role = Role(
            role_name=employee_data.role_name
        )

        db.add(db_role)
        db.flush()

    # STEP 4: Update Employee
    db_employee.name = employee_data.name
    db_employee.email = employee_data.email
    db_employee.address = employee_data.address
    db_employee.mobile_number = employee_data.mobile_number

    db_employee.company_id = db_company.id
    db_employee.department_id = db_department.id
    db_employee.role_id = db_role.id

    db.commit()
    db.refresh(db_employee)

    return db_employee


# DELETE EMPLOYEE
def delete_employee(db: Session, employee_id: int):
    db_employee = get_employee(db, employee_id)

    if db_employee is None:
        return None

    db.delete(db_employee)
    db.commit()

    return db_employee
