from sqlalchemy import select

from app.database import async_session
from app.database.models_applicant import Applicant


async def create_applicant(
    user_id: int,
    applicant_id: str,
):
    async with async_session() as session:

        applicant = Applicant(
            user_id=user_id,
            applicant_id=applicant_id,
        )

        session.add(applicant)

        await session.commit()

        await session.refresh(applicant)

        return applicant


async def get_applicant(
    user_id: int
):
    async with async_session() as session:

        result = await session.execute(
            select(Applicant)
            .where(
                Applicant.user_id == user_id
            )
        )

        return result.scalar_one_or_none()