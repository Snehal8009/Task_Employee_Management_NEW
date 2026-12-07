
from sqlalchemy import Column, Integer, String, Date
from sqlalchemy.orm import relationship

from app.database import Base


class Company(Base):
    __tablename__ = "companies"

    id = Column(Integer, primary_key=True, index=True)
    company_name = Column(String(150), nullable=False, unique=True)
    company_owner_name = Column(String(150), nullable=False)
    company_starting_date = Column(Date, nullable=False)
    employee_strength = Column(Integer, nullable=False)

    departments = relationship(
        "Department",
        back_populates="company"
    )

    employees = relationship(
        "Employee",
        back_populates="company"
    )
