from sqlalchemy import select

from app.database import async_session
from app.database.models_position import ApplicantPosition


async def get_position(
    user_id: int,
    link_id: int,
):
    async with async_session() as session:

        result = await session.execute(
            select(ApplicantPosition)
            .where(
                ApplicantPosition.user_id == user_id,
                ApplicantPosition.link_id == link_id,
            )
        )

        return result.scalar_one_or_none()



async def save_position(
    user_id: int,
    link_id: int,
    position: int,
):

    async with async_session() as session:

        existing = await get_position(
            user_id,
            link_id
        )


        if existing:

            old_position = existing.position

            existing.position = position

            await session.commit()

            return old_position


        new_position = ApplicantPosition(
            user_id=user_id,
            link_id=link_id,
            position=position,
        )

        session.add(new_position)

        await session.commit()

        return None