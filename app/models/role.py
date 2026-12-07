
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship

from app.database import Base


class Role(Base):
    __tablename__ = "roles"

    id = Column(Integer, primary_key=True, index=True)

    role_name = Column(
        String(100),
        nullable=False,
        unique=True
    )

    employees = relationship(
        "Employee",
        back_populates="role"
    )

    users = relationship(
        "User",
        back_populates="role"
    )
