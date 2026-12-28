
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import get_current_employee
from app.models.feedback import Feedback
from app.models.ai_analysis import AIAnalysis
from app.schemas.ai_analysis import AIAnalysisOut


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