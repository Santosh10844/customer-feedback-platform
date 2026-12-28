
from pydantic import BaseModel, EmailStr
from app.schemas.ai_analysis import AIAnalysisOut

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
    ai_analysis: AIAnalysisOut | None = None
    model_config = {
        "from_attributes": True
    }

class FeedbackAssignment(BaseModel):
    employee_id: int

class FeedbackStatusUpdate(BaseModel):
    status: str