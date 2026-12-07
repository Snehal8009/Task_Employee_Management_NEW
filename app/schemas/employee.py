
from pydantic import BaseModel, ConfigDict, EmailStr, Field
from datetime import date


# INPUT SCHEMA
class EmployeeCreate(BaseModel):
    name: str = Field(min_length=2, max_length=150)
    email: EmailStr
    address: str | None = None
    mobile_number: str | None = Field(default=None, max_length=20)

    # Company information
    company_name: str = Field(min_length=2, max_length=150)
    company_owner_name: str = Field(min_length=2, max_length=150)
    company_starting_date: date
    employee_strength: int = Field(ge=1)

    # Department and Role information
    department_name: str = Field(min_length=2, max_length=100)
    role_name: str = Field(min_length=2, max_length=100)


# RESPONSE SCHEMAS
class EmployeeCompanyResponse(BaseModel):
    company_name: str
    company_owner_name: str
    company_starting_date: date
    employee_strength: int

    model_config = ConfigDict(from_attributes=True)


class EmployeeDepartmentResponse(BaseModel):
    name: str

    model_config = ConfigDict(from_attributes=True)


class EmployeeRoleResponse(BaseModel):
    role_name: str

    model_config = ConfigDict(from_attributes=True)


class EmployeeResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    address: str | None = None
    mobile_number: str | None = None

    company: EmployeeCompanyResponse
    department: EmployeeDepartmentResponse
    role: EmployeeRoleResponse

    model_config = ConfigDict(from_attributes=True)
