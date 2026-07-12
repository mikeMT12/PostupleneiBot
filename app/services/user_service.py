import secrets

from sqlalchemy import select

from app.database import async_session
from app.database.models import User



async def get_user_by_telegram_id(
    telegram_id: int,
):

    async with async_session() as session:

        result = await session.execute(
            select(User).where(
                User.telegram_id == telegram_id
            )
        )

        return result.scalar_one_or_none()



async def create_user(
    telegram_id: int,
    name: str,
    applicant_id: str,
):

    async with async_session() as session:

        user = User(
            telegram_id=telegram_id,
            name=name,
            applicant_id=applicant_id,
            share_token=secrets.token_urlsafe(8),
        )


        session.add(user)

        await session.commit()

        await session.refresh(user)

        return user



async def get_user_by_share_token(
    token: str,
):

    async with async_session() as session:

        result = await session.execute(
            select(User).where(
                User.share_token == token
            )
        )

        return result.scalar_one_or_none()