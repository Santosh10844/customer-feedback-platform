
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy import select, func
from sqlalchemy.orm import Session
from typing import Literal

from app.core.database import get_db
from app.core.dependencies import require_role
from app.models.feedback import Feedback
from app.models.employee import Employee
from app.models.ai_analysis import AIAnalysis
from app.services.ai_service import analyze_feedback
from app.schemas.feedback import (
    FeedbackCreate,
    FeedbackResponse,
    FeedbackAssignment,
    FeedbackStatusUpdate
)


router = APIRouter(
    prefix="/feedbacks",
    tags=["Feedbacks"]
)


# Create feedback
@router.post("/", response_model=FeedbackResponse, status_code=status.HTTP_201_CREATED)
def create_feedback(
    feedback_data: FeedbackCreate,
    db: Session = Depends(get_db)
):
    new_feedback = Feedback(**feedback_data.model_dump())

    db.add(new_feedback)
    db.commit()
    db.refresh(new_feedback)

    ai_result = analyze_feedback(new_feedback.message)

    new_analysis = AIAnalysis(
        feedback_id=new_feedback.id,
        **ai_result
    )

    db.add(new_analysis)
    db.commit()
    db.refresh(new_analysis)

    new_feedback.ai_analysis = new_analysis

    return new_feedback


# Get all feedbacks with filtering
@router.get("/", response_model=list[FeedbackResponse])
def get_feedbacks(
    feedback_status: Literal["Pending", "In Progress", "Resolved"] | None = Query(default=None, alias="status"),
    priority: Literal["Critical", "High", "Normal"] | None = Query(default=None),
    category: Literal[
        "Delivery",
        "Product Quality",
        "Payment",
        "Customer Support",
        "App & Technical Issues"
    ] | None = Query(default=None),

     sort_by: Literal["newest", "oldest"] = Query(default="newest"),
    limit: int = Query(default=10, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db),
    current_employee: Employee = Depends(require_role("Admin", "Manager"))
):
    query = (
        select(Feedback)
        .outerjoin(
            AIAnalysis,
            AIAnalysis.feedback_id == Feedback.id
        )
        .where(
            Feedback.company_id == current_employee.company_id
        )
    )

    if feedback_status is not None:
        query = query.where(
            Feedback.status == feedback_status
        )

    if priority is not None:
        query = query.where(
            func.coalesce(
                AIAnalysis.final_priority,
                AIAnalysis.priority
            ) == priority
        )

    if category is not None:
        query = query.where(
            AIAnalysis.category == category
        )
     # Sorting
    if sort_by == "newest":
        query = query.order_by(Feedback.created_at.desc())
    else:
        query = query.order_by(Feedback.created_at.asc())
     
    query = query.limit(limit).offset(offset)
    feedbacks = db.scalars(query).all()

    # Execute query
    feedbacks = db.scalars(query).all()

    return feedbacks

 
# Get feedback by ID
@router.get("/{feedback_id}", response_model=FeedbackResponse)
def get_feedback_by_id(
    feedback_id: int,
    db: Session = Depends(get_db),
    current_employee: Employee = Depends(require_role("Admin", "Manager"))
):
    feedback = db.scalar(
        select(Feedback).where(
            Feedback.id == feedback_id,
            Feedback.company_id == current_employee.company_id
        )
    )

    if feedback is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Feedback not found"
        )

    return feedback


# Assign feedback to employee
@router.patch("/{feedback_id}/assign", response_model=FeedbackResponse)
def assign_feedback(
    feedback_id: int,
    assignment_data: FeedbackAssignment,
    db: Session = Depends(get_db),
    current_employee: Employee = Depends(require_role("Admin", "Manager"))
):
    feedback = db.scalar(
        select(Feedback).where(
            Feedback.id == feedback_id,
            Feedback.company_id == current_employee.company_id
        )
    )

    if feedback is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Feedback not found"
        )

    employee = db.scalar(
        select(Employee).where(
            Employee.id == assignment_data.employee_id,
            Employee.company_id == current_employee.company_id,
            Employee.is_active == True
        )
    )

    if employee is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Active employee not found"
        )

    feedback.assigned_to = employee.id

    db.commit()
    db.refresh(feedback)

    return feedback


# Update feedback status
@router.patch("/{feedback_id}/status", response_model=FeedbackResponse)
def update_feedback_status(
    feedback_id: int,
    status_data: FeedbackStatusUpdate,
    db: Session = Depends(get_db),
    current_employee: Employee = Depends(require_role("Admin", "Manager"))
):
    feedback = db.scalar(
        select(Feedback).where(
            Feedback.id == feedback_id,
            Feedback.company_id == current_employee.company_id
        )
    )

    if feedback is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Feedback not found"
        )

    if status_data.status not in ["Pending", "In Progress", "Resolved"]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid feedback status"
        )

    feedback.status = status_data.status

    db.commit()
    db.refresh(feedback)

    return feedback
