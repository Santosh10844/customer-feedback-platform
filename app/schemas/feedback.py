
from pydantic import BaseModel, EmailStr


class FeedbackCreate(BaseModel):
    customer_name: str
    customer_email: EmailStr
    message: str
    company_id: int
    product_id: int | None = None


class FeedbackResponse(BaseModel):
    id: int
    customer_name: str
    customer_email: EmailStr
    message: str
    company_id: int
    product_id: int | None
    status: str
    assigned_to: int | None

    model_config = {
        "from_attributes": True
    }

class FeedbackAssignment(BaseModel):
    employee_id: int

class FeedbackStatusUpdate(BaseModel):
    status: str