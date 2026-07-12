from datetime import datetime

from sqlalchemy import (
    Integer,
    String,
    DateTime,
)

from sqlalchemy.orm import (
    Mapped,
    mapped_column,
)

from app.database.base import Base



class User(Base):

    __tablename__ = "users"


    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True
    )


    telegram_id: Mapped[int] = mapped_column(
        Integer,
        unique=True,
        nullable=False
    )


    name: Mapped[str] = mapped_column(
        String,
        nullable=False
    )


    applicant_id: Mapped[str] = mapped_column(
        String,
        nullable=False
    )


    share_token: Mapped[str] = mapped_column(
        String,
        unique=True,
        nullable=False
    )


    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow
    )