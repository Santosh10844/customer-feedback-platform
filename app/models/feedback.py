
from datetime import datetime

from sqlalchemy import (
    String,
    ForeignKey,
    Text,
    DateTime,
    text,
    CheckConstraint,
    Index
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Feedback(Base):
    __tablename__ = "feedbacks"

    __table_args__ = (
        CheckConstraint(
            "status IN ('Pending', 'In Progress', 'Resolved')",
            name="check_feedback_status"
        ),

        Index(
            "ix_feedbacks_assigned_to",
            "assigned_to"
        ),

        Index(
            "ix_feedbacks_product_id",
            "product_id"
        ),

        Index(
            "ix_feedbacks_status_created_at",
            "status",
            "created_at"
        ),
    )

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    customer_name: Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )

    customer_email: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    message: Mapped[str] = mapped_column(
        Text,
        nullable=False
    )

    company_id: Mapped[int] = mapped_column(
        ForeignKey("companies.id"),
        nullable=False
    )

    product_id: Mapped[int | None] = mapped_column(
        ForeignKey("products.id"),
        nullable=True
    )

    status: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        default="Pending",
        server_default=text("'Pending'")
    )

    assigned_to: Mapped[int | None] = mapped_column(
        ForeignKey("employees.id"),
        nullable=True
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=text("CURRENT_TIMESTAMP")
    )

    # Relationship with AIAnalysis
    ai_analysis: Mapped["AIAnalysis | None"] = relationship(
        back_populates="feedback",
        uselist=False
    )
