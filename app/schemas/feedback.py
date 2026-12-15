from pydantic import BaseModel, EmailStr

class FeedbackCreate(BaseModel):
    customer_name: str
    customer_email: EmailStr
    message: str
    company_id: int