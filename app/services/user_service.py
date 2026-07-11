from sqlalchemy import select

from app.database import async_session
from app.database.models import User


async def get_or_create_user(
    telegram_id: int,
    username: str | None,
    first_name: str | None,
):
    async with async_session() as session:
        result = await session.execute(
            select(User).where(
                User.telegram_id == telegram_id
            )
        )

        user = result.scalar_one_or_none()

        if user:
            return user

        new_user = User(
            telegram_id=telegram_id,
            username=username,
            first_name=first_name,
        )

        session.add(new_user)

        await session.commit()

        await session.refresh(new_user)

        return new_user