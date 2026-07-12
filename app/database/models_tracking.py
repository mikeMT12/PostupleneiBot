from datetime import datetime

from sqlalchemy import (
    Integer,
    String,
    DateTime,
    ForeignKey,
)

from sqlalchemy.orm import (
    Mapped,
    mapped_column,
)

from app.database.base import Base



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


    url: Mapped[str] = mapped_column(
        String,
        nullable=False
    )


    university: Mapped[str | None] = mapped_column(
        String,
        nullable=True
    )


    direction: Mapped[str | None] = mapped_column(
        String,
        nullable=True
    )


    position: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True
    )


    last_position: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True
    )


    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )