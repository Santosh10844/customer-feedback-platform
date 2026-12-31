from fastapi import APIRouter, Depends
from sqlalchemy import select, func
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import require_role
from app.models.feedback import Feedback
from app.models.employee import Employee
from app.models.ai_analysis import AIAnalysis


router = APIRouter(
    prefix="/analytics",
    tags=["Analytics"]
)


@router.get("/")
def get_analytics(
    db: Session = Depends(get_db),
    current_employee: Employee = Depends(
        require_role("Admin", "Manager")
    )
):
    company_id = current_employee.company_id

    # Total feedback count
    total_feedback = db.scalar(
        select(func.count(Feedback.id)).where(
            Feedback.company_id == company_id
        )
    )

    # Feedback status distribution
    status_distribution = db.execute(
        select(
            Feedback.status,
            func.count(Feedback.id)
        )
        .where(Feedback.company_id == company_id)
        .group_by(Feedback.status)
    ).all()

    # Sentiment distribution
    sentiment_distribution = db.execute(
        select(
            AIAnalysis.sentiment,
            func.count(AIAnalysis.id)
        )
        .join(
            Feedback,
            Feedback.id == AIAnalysis.feedback_id
        )
        .where(Feedback.company_id == company_id)
        .group_by(AIAnalysis.sentiment)
    ).all()

    # Category distribution
    category_distribution = db.execute(
        select(
            AIAnalysis.category,
            func.count(AIAnalysis.id)
        )
        .join(
            Feedback,
            Feedback.id == AIAnalysis.feedback_id
        )
        .where(Feedback.company_id == company_id)
        .group_by(AIAnalysis.category)
    ).all()

    # Priority distribution using effective priority
    priority_distribution = db.execute(
        select(
            func.coalesce(
                AIAnalysis.final_priority,
                AIAnalysis.priority
            ),
            func.count(AIAnalysis.id)
        )
        .join(
            Feedback,
            Feedback.id == AIAnalysis.feedback_id
        )
        .where(Feedback.company_id == company_id)
        .group_by(
            func.coalesce(
                AIAnalysis.final_priority,
                AIAnalysis.priority
            )
        )
    ).all()

    return {
        "total_feedback": total_feedback,
        "status_distribution": {
            status: count
            for status, count in status_distribution
        },
        "sentiment_distribution": {
            sentiment: count
            for sentiment, count in sentiment_distribution
        },
        "category_distribution": {
            category: count
            for category, count in category_distribution
        },
        "priority_distribution": {
            priority: count
            for priority, count in priority_distribution
        }
    }