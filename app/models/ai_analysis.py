from sqlalchemy import String, ForeignKey, Text, DateTime, text
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime

from app.core.database import Base


class AIAnalysis(Base):
    __tablename__ = "ai_analyses"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)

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

    issue_summary: Mapped[str] = mapped_column(
        Text,
        nullable=False
    )

    suggested_response: Mapped[str] = mapped_column(
        Text,
        nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=text("CURRENT_TIMESTAMP")
    )