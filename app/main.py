
from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text
from app.models.company import Company
from app.models.employee import Employee
from app.models.product import Product
from app.models.feedback import Feedback
from app.models.ai_analysis import AIAnalysis

from app.core.database import get_db
from app.routers.auth import auth_router
from app.routers import employees, products, feedbacks,ai_analyses,analytics

app = FastAPI(
    title="Customer Feedback Management Platform",
    description="Backend application for managing and analyzing customer feedback using AI.",
    version="1.0.0"
)

app.include_router(auth_router)
app.include_router(employees.router)
app.include_router(products.router)
app.include_router(feedbacks.router)
app.include_router(ai_analyses.router)
app.include_router(analytics.router)

@app.get("/")
def home():
    return {
        "message": "Customer Feedback Platform is running!"
    }


@app.get("/db-test")
def test_database(db: Session = Depends(get_db)):
    result = db.execute(text("SELECT 1"))
    return {
        "database": "Connected",
        "result": result.scalar()
    }
