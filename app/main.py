
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import text, select

from app.core.database import get_db
from app.core.dependencies import require_role
from app.models.company import Company
from app.models.feedback import Feedback
from app.schemas.feedback import FeedbackCreate
from app.routers.auth import auth_router
from app.routers import employees, products

app = FastAPI(
    title="Customer Feedback Management Platform",
    description="Backend application for managing and analyzing customer feedback using AI.",
    version="1.0.0"
)

app.include_router(auth_router)
app.include_router(employees.router)
app.include_router(products.router)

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


@app.post("/feedbacks")
def create_feedback(
    feedback: FeedbackCreate,
    db: Session = Depends(get_db)
):
    new_feedback = Feedback(**feedback.model_dump())

    db.add(new_feedback)
    db.commit()
    db.refresh(new_feedback)

    return {
        "message": "Feedback submitted successfully",
        "feedback_id": new_feedback.id
    }


@app.get("/feedbacks")
def get_feedbacks(
    db: Session = Depends(get_db),
    current_employee = Depends(require_role("Admin", "Manager"))
):
    result = db.scalars(select(Feedback)).all()

    return result


@app.get("/feedbacks/{feedback_id}")
def get_feedback_by_id(
    feedback_id: int,
    db: Session = Depends(get_db)
):
    result = db.get(Feedback, feedback_id)

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Feedback not found"
        )

    return result
