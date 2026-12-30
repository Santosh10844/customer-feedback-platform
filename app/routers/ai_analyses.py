
from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import get_current_employee
from app.models.feedback import Feedback
from app.models.ai_analysis import AIAnalysis
from app.schemas.ai_analysis import AIAnalysisOut, AIAnalysisReviewUpdate.    AIAnalysisPriorityUpdate
from app.services.email_service import send_email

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


# Override AI-generated priority
@router.patch("/{feedback_id}/priority", response_model=AIAnalysisOut)
def update_ai_priority(
    feedback_id: int,
    priority_data: AIAnalysisPriorityUpdate,
    db: Session = Depends(get_db),
    current_employee=Depends(get_current_employee)
):
    if current_employee.role == "Support":
        feedback = db.scalar(
            select(Feedback).where(
                Feedback.id == feedback_id,
                Feedback.company_id == current_employee.company_id,
                Feedback.assigned_to == current_employee.id
            )
        )
    else:
        feedback = db.scalar(
            select(Feedback).where(
                Feedback.id == feedback_id,
                Feedback.company_id == current_employee.company_id
            )
        )

    if not feedback:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Feedback not found or you are not assigned to it"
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

    analysis.final_priority = priority_data.final_priority
    analysis.priority_updated_by = current_employee.id

    db.commit()
    db.refresh(analysis)

    return analysis


# Send approved response to customer
@router.post("/{feedback_id}/send", response_model=AIAnalysisOut)
def send_approved_response(
    feedback_id: int,
    db: Session = Depends(get_db),
    current_employee=Depends(get_current_employee)
):
    if current_employee.role not in ["Admin", "Manager"]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only Admin and Manager can send approved responses"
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

    if analysis.approved_at is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Response must be approved before sending"
        )

    if analysis.response_sent_at is not None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Response has already been sent"
        )

    response_body = analysis.final_response or analysis.suggested_response

    send_email(
        to_email=feedback.customer_email,
        subject="Response to Your Customer Feedback",
        body=response_body
    )

    analysis.response_sent_at = datetime.now(timezone.utc)
    db.commit()
    db.refresh(analysis)
    return analysis
