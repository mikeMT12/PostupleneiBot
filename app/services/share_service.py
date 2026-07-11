import secrets

from sqlalchemy import select

from app.database import async_session
from app.database.models_share import ShareToken


async def create_share_token(
    user_id: int
):
    async with async_session() as session:

        result = await session.execute(
            select(ShareToken)
            .where(
                ShareToken.user_id == user_id,
                ShareToken.active == True
            )
        )

        existing = result.scalar_one_or_none()

        if existing:
            return existing.token

        token = secrets.token_urlsafe(8)

        share = ShareToken(
            user_id=user_id,
            token=token,
        )

        session.add(share)

        await session.commit()

        return token