from sqlalchemy import select

from app.database import async_session
from app.database.models_links import AdmissionLink


async def create_link(
    user_id: int,
    url: str,
):

    async with async_session() as session:

        link = AdmissionLink(
            user_id=user_id,
            url=url,
        )

        session.add(link)

        await session.commit()

        await session.refresh(link)

        return link


async def get_links(
    user_id: int
):

    async with async_session() as session:

        result = await session.execute(
            select(AdmissionLink)
            .where(
                AdmissionLink.user_id == user_id
            )
        )

        return result.scalars().all()