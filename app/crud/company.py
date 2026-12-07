
from sqlalchemy.orm import Session

from app.models.company import Company
from app.schemas.company import CompanyCreate

# CREATE COMPANY
def create_company(db: Session, company: CompanyCreate):
    db_company = Company(
        company_name=company.company_name,
        company_owner_name=company.company_owner_name,
        company_starting_date=company.company_starting_date,
        employee_strength=company.employee_strength
    )

    db.add(db_company)
    db.commit()
    db.refresh(db_company)

    return db_company


# GET ALL COMPANIES
def get_companies(db: Session):
    return db.query(Company).all()


# GET COMPANY BY ID
def get_company(db: Session, company_id: int):
    return db.query(Company).filter(
        Company.id == company_id
    ).first()


# UPDATE COMPANY
def update_company(
    db: Session,
    company_id: int,
    company_data: CompanyCreate
):
    db_company = get_company(db, company_id)

    if db_company is None:
        return None

    db_company.company_name = company_data.company_name
    db_company.company_owner_name = company_data.company_owner_name
    db_company.company_starting_date = company_data.company_starting_date
    db_company.employee_strength = company_data.employee_strength

    db.commit()
    db.refresh(db_company)

    return db_company


# DELETE COMPANY
def delete_company(db: Session, company_id: int):
    db_company = get_company(db, company_id)

    if db_company is None:
        return None

    db.delete(db_company)
    db.commit()

    return db_company
