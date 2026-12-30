
from sqlalchemy import String, ForeignKey, Text, DateTime, text, CheckConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime

from app.core.database import Base


class AIAnalysis(Base):
    __tablename__ = "ai_analyses"
    __table_args__ = (
        CheckConstraint(
            "sentiment IN ('Positive', 'Negative', 'Neutral')",
            name="check_ai_sentiment"
        ),
        CheckConstraint(
            "category IN ('Delivery', 'Product Quality', 'Payment', 'Customer Support', 'App & Technical Issues')",
            name="check_ai_category"
        ),
        CheckConstraint(
            "priority IN ('Critical', 'High', 'Normal')",
            name="check_ai_priority"
        ),
        CheckConstraint(
            "final_priority IS NULL OR final_priority IN ('Critical', 'High', 'Normal')",
            name="check_ai_final_priority"
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True)

    feedback_id: Mapped[int] = mapped_column(
        ForeignKey("feedbacks.id"),
        nullable=False,
        unique=True
    )

    sentiment: Mapped[str] = mapped_column(
        String(20),
        nullable=False
    )

    category: Mapped[str] = mapped_column(
        String(50),
        nullable=False
    )

    priority: Mapped[str] = mapped_column(
        String(20),
        nullable=False
    )

    final_priority: Mapped[str | None] = mapped_column(
        String(20),
        nullable=True
    )

    priority_updated_by: Mapped[int | None] = mapped_column(
        ForeignKey("employees.id"),
        nullable=True
    )

    issue_summary: Mapped[str] = mapped_column(
        Text,
        nullable=False
    )

    suggested_response: Mapped[str] = mapped_column(
        Text,
        nullable=False
    )

    final_response: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    approved_by: Mapped[int | None] = mapped_column(
        ForeignKey("employees.id"),
        nullable=True
    )

    approved_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True
    )
    
    response_sent_at: Mapped[datetime | None] = mapped_column(
    DateTime(timezone=True),
    nullable=True
)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=text("CURRENT_TIMESTAMP")
    )

    # Relationship with Feedback
    feedback: Mapped["Feedback"] = relationship(
        back_populates="ai_analysis"
    )