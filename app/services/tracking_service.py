from sqlalchemy import select, delete

from app.database import async_session
from app.database.models_tracking import Tracking


async def create_tracking(
        user_id: int,
        url: str,
        university: str | None = None,
        direction: str | None = None,
):

    async with async_session() as session:

        tracking = Tracking(
            user_id=user_id,
            url=url,
            university=university,
            direction=direction,
        )

        session.add(tracking)

        await session.commit()

        await session.refresh(tracking)

        return tracking



async def get_user_trackings(
        user_id: int,
):

    async with async_session() as session:

        result = await session.execute(
            select(Tracking)
            .where(
                Tracking.user_id == user_id
            )
        )

        return result.scalars().all()



async def update_tracking(
        tracking_id: int,
        university: str,
        direction: str,
        position: int | None,
):

    async with async_session() as session:

        result = await session.execute(
            select(Tracking)
            .where(
                Tracking.id == tracking_id
            )
        )

        tracking = result.scalar_one_or_none()

        if tracking is None:
            return None

        tracking.university = university
        tracking.direction = direction

        tracking.last_position = tracking.position
        tracking.position = position

        await session.commit()

        await session.refresh(tracking)

        return tracking



async def delete_all_trackings(
        user_id: int,
):

    async with async_session() as session:

        await session.execute(
            delete(Tracking).where(
                Tracking.user_id == user_id
            )
        )

        await session.commit()