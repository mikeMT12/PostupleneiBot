from datetime import datetime

from sqlalchemy import (
    Integer,
    DateTime,
    ForeignKey,
    UniqueConstraint,
)

from sqlalchemy.orm import (
    Mapped,
    mapped_column,
)

from app.database.base import Base



class ViewerSession(Base):

    __tablename__ = "viewer_sessions"


    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True
    )


    viewer_telegram_id: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )


    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        nullable=False
    )


    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow
    )


class SavedApplicant(Base):

    __tablename__ = "saved_applicants"


    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True
    )


    viewer_telegram_id: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )


    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        nullable=False
    )


    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow
    )


    __table_args__ = (
        UniqueConstraint(
            "viewer_telegram_id",
            "user_id",
            name="uq_viewer_applicant"
        ),
    )