
from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import get_current_employee
from app.models.feedback import Feedback
from app.models.ai_analysis import AIAnalysis
from app.schemas.ai_analysis import AIAnalysisOut, AIAnalysisReviewUpdate


router = APIRouter(
    prefix="/ai-analyses",
    tags=["AI Analysis"]
)


# Get AI analysis for a feedback record
@router.get("/{feedback_id}", response_model=AIAnalysisOut)
def get_ai_analysis(
    feedback_id: int,
    db: Session = Depends(get_db),
    current_employee=Depends(get_current_employee)
):
    feedback = db.scalar(
        select(Feedback).where(
            Feedback.id == feedback_id,
            Feedback.company_id == current_employee.company_id
        )
    )

    if not feedback:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Feedback not found"
        )

    analysis = db.scalar(
        select(AIAnalysis).where(
            AIAnalysis.feedback_id == feedback_id
        )
    )

    if not analysis:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="AI analysis not found"
        )

    return analysis


# Edit AI-generated response
@router.patch("/{feedback_id}/review", response_model=AIAnalysisOut)
def update_ai_response(
    feedback_id: int,
    review_data: AIAnalysisReviewUpdate,
    db: Session = Depends(get_db),
    current_employee=Depends(get_current_employee)
):
    feedback = db.scalar(
        select(Feedback).where(
            Feedback.id == feedback_id,
            Feedback.company_id == current_employee.company_id
        )
    )

    if not feedback:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Feedback not found"
        )

    if (
        current_employee.role == "Support"
        and feedback.assigned_to != current_employee.id
    ):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You can only edit responses for feedback assigned to you"
        )

    analysis = db.scalar(
        select(AIAnalysis).where(
            AIAnalysis.feedback_id == feedback_id
        )
    )

    if not analysis:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="AI analysis not found"
        )

    if analysis.approved_at is not None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Approved response cannot be edited"
        )

    analysis.final_response = review_data.final_response

    db.commit()
    db.refresh(analysis)

    return analysis


# Approve AI-generated response
@router.patch("/{feedback_id}/approve", response_model=AIAnalysisOut)
def approve_ai_response(
    feedback_id: int,
    db: Session = Depends(get_db),
    current_employee=Depends(get_current_employee)
):
    if current_employee.role not in ["Admin", "Manager"]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only Admin and Manager can approve responses"
        )

    feedback = db.scalar(
        select(Feedback).where(
            Feedback.id == feedback_id,
            Feedback.company_id == current_employee.company_id
        )
    )

    if not feedback:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Feedback not found"
        )

    analysis = db.scalar(
        select(AIAnalysis).where(
            AIAnalysis.feedback_id == feedback_id
        )
    )

    if not analysis:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="AI analysis not found"
        )

    if analysis.approved_at is not None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Response has already been approved"
        )

    analysis.approved_by = current_employee.id
    analysis.approved_at = datetime.now(timezone.utc)

    db.commit()
    db.refresh(analysis)

    return analysis
