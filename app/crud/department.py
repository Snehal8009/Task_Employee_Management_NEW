
from sqlalchemy.orm import Session

from app.models.department import Department
from app.schemas.department import DepartmentCreate


# 1. CREATE DEPARTMENT
def create_department(db: Session, department: DepartmentCreate):

    db_department = Department(
        name=department.name,
        company_id=department.company_id
    )

    db.add(db_department)
    db.commit()
    db.refresh(db_department)

    return db_department


# 2. GET ALL DEPARTMENTS
def get_departments(db: Session):

    return db.query(Department).all()


# 3. GET DEPARTMENT BY ID
def get_department(db: Session, department_id: int):

    return db.query(Department).filter(
        Department.id == department_id
    ).first()


# 4. UPDATE DEPARTMENT
def update_department(
    db: Session,
    department_id: int,
    department_data: DepartmentCreate
):

    db_department = get_department(db, department_id)

    if db_department is None:
        return None

    db_department.name = department_data.name
    db_department.company_id = department_data.company_id

    db.commit()
    db.refresh(db_department)

    return db_department


# 5. DELETE DEPARTMENT
def delete_department(db: Session, department_id: int):

    db_department = get_department(db, department_id)

    if db_department is None:
        return None

    db.delete(db_department)
    db.commit()

    return db_department
