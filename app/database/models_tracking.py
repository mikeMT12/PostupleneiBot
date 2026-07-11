from datetime import datetime

from sqlalchemy import (
    Integer,
    String,
    DateTime,
    ForeignKey,
)

from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column

from app.database.models_base import Base


class Tracking(Base):

    __tablename__ = "tracking"


    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True
    )


    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        nullable=False
    )


    application_number: Mapped[str] = mapped_column(
        String,
        nullable=False
    )


    url: Mapped[str] = mapped_column(
        String,
        nullable=False
    )


    title: Mapped[str | None] = mapped_column(
        String,
        nullable=True
    )


    last_position: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True
    )


    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow
    )


    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )