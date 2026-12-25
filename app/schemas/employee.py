from pydantic import BaseModel, EmailStr
from typing import Literal


class EmployeeCreate(BaseModel):
    employee_name: str
    email: EmailStr
    password: str
    role: Literal["Admin", "Manager", "Support"] = "Support"


class EmployeeUpdate(BaseModel):
    employee_name: str
    email: EmailStr
    role: Literal["Admin", "Manager", "Support"]


class EmployeeResponse(BaseModel):
    id: int
    employee_name: str
    email: EmailStr
    role: str
    is_active: bool
    company_id: int

    model_config = {
        "from_attributes": True
    }