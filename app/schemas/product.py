from pydantic import BaseModel
from typing import Optional


class ProductCreate(BaseModel):
    product_name: str
    description: Optional[str] = None


class ProductUpdate(BaseModel):
    product_name: str
    description: Optional[str] = None


class ProductResponse(BaseModel):
    id: int
    product_name: str
    description: Optional[str]
    is_active: bool
    company_id: int

    model_config = {
        "from_attributes": True
    }