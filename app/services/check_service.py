from sqlalchemy import select, desc

from app.database import async_session

from app.database.models import User
from app.database.models_links import AdmissionLink
from app.database.models_position import ApplicantPosition
from app.database.models_applicant import Applicant

from app.parser.postupashkin import PostupashkinParser


async def check_user_positions(
    telegram_id: int
):

    async with async_session() as session:

        user_result = await session.execute(
            select(User)
            .where(
                User.telegram_id == telegram_id
            )
        )

        user = user_result.scalar_one_or_none()


        if not user:
            return None


        applicant_result = await session.execute(
            select(Applicant)
            .where(
                Applicant.user_id == user.id
            )
            .order_by(
                desc(Applicant.id)
            )
        )


        applicant = (
            applicant_result
            .scalars()
            .first()
        )


        if not applicant:
            return None


        links_result = await session.execute(
            select(AdmissionLink)
            .where(
                AdmissionLink.user_id == user.id
            )
        )


        links = (
            links_result
            .scalars()
            .all()
        )


        if not links:
            return None


        results = []


        for link in links:

            parser = PostupashkinParser(
                url=link.url,
                applicant_id=applicant.applicant_id
            )


            parser_result = (
                await parser.parse_position()
            )


            position = (
                parser_result["position"]
            )


            title = (
                parser_result["title"]
            )


            saved_position_result = await session.execute(
                select(ApplicantPosition)
                .where(
                    ApplicantPosition.user_id == user.id,
                    ApplicantPosition.link_id == link.id
                )
            )


            saved_position = (
                saved_position_result
                .scalar_one_or_none()
            )


            if saved_position:

                saved_position.position = position


            else:

                new_position = ApplicantPosition(
                    user_id=user.id,
                    link_id=link.id,
                    position=position,
                )

                session.add(
                    new_position
                )


            results.append(
                {
                    "title": title,
                    "position": position,
                    "url": link.url,
                }
            )


        await session.commit()


        return results