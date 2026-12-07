
from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

from app.database import Base


class Employee(Base):
    __tablename__ = "employees"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(150), nullable=False)
    email = Column(String(150), nullable=False, unique=True)
    address = Column(String(255), nullable=True)
    mobile_number = Column(String(20), nullable=True)

    company_id = Column(
        Integer,
        ForeignKey("companies.id"),
        nullable=False
    )

    department_id = Column(
        Integer,
        ForeignKey("departments.id"),
        nullable=False
    )

    role_id = Column(
        Integer,
        ForeignKey("roles.id"),
        nullable=False
    )

    company = relationship(
        "Company",
        back_populates="employees"
    )

    department = relationship(
        "Department",
        back_populates="employees"
    )

    role = relationship(
        "Role",
        back_populates="employees"
    )

    user = relationship(
        "User",
        back_populates="employee",
        uselist=False
    )
