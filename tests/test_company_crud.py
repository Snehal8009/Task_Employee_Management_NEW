
from app.database import SessionLocal
from app.schemas.company import CompanyCreate
from app.crud.company import (
    create_company,
    get_companies,
    get_company,
    update_company,
    delete_company
)

db = SessionLocal()

try:
    # 1. CREATE COMPANY
    company_data = CompanyCreate(
        company_name="ABC Technologies",
        company_owner_name="Rahul Sharma",
        company_starting_date="2020-01-15",
        employee_strength=50
    )

    new_company = create_company(db, company_data)
    print("Created company:", new_company.id, new_company.company_name)

    # 2. GET ALL COMPANIES
    companies = get_companies(db)
    print("All companies:", [c.company_name for c in companies])

    # 3. GET COMPANY BY ID
    company = get_company(db, new_company.id)
    print("Company found:", company.company_name if company else None)

    # 4. UPDATE COMPANY
    updated_data = CompanyCreate(
        company_name="ABC Technologies Updated",
        company_owner_name="Rahul Sharma",
        company_starting_date="2020-01-15",
        employee_strength=75
    )

    updated_company = update_company(
        db,
        new_company.id,
        updated_data
    )

    print("Updated company:", updated_company.company_name)
    print("Updated employee strength:", updated_company.employee_strength)

    # 5. DELETE COMPANY
    deleted_company = delete_company(db, new_company.id)
    print("Deleted company:", deleted_company.company_name if deleted_company else None)

finally:
    db.close()
