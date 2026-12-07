
from datetime import date

from pydantic import BaseModel, ConfigDict, Field


class CompanyBase(BaseModel):
    company_name: str = Field(min_length=2, max_length=150)
    company_owner_name: str = Field(min_length=2, max_length=150)
    company_starting_date: date
    employee_strength: int = Field(ge=1)


class CompanyCreate(CompanyBase):
    pass


class CompanyResponse(CompanyBase):
    id: int

    model_config = ConfigDict(from_attributes=True)
