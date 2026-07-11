from sqlalchemy import select

from app.database import async_session
from app.database.models import User
from app.database.models_applicant import Applicant
from app.database.models_links import AdmissionLink


async def get_user_status(
    telegram_id: int
):
    async with async_session() as session:

        user_result = await session.execute(
            select(User).where(
                User.telegram_id == telegram_id
            )
        )

        user = user_result.scalar_one_or_none()

        if not user:
            return None


        applicant_result = await session.execute(
            select(Applicant).where(
                Applicant.user_id == user.id
            )
        )

        applicant = applicant_result.scalar_one_or_none()


        links_result = await session.execute(
            select(AdmissionLink).where(
                AdmissionLink.user_id == user.id
            )
        )

        links = links_result.scalars().all()


        return {
            "user": user,
            "applicant": applicant,
            "links": links,
        }