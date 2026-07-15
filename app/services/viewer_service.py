from sqlalchemy import select, delete

from app.database import async_session

from app.database.models_viewer import ViewerSession, SavedApplicant
from app.database.models import User



async def create_viewer_session(
    viewer_telegram_id: int,
    user_id: int,
):

    async with async_session() as session:

        old = await session.execute(
            select(ViewerSession)
            .where(
                ViewerSession.viewer_telegram_id
                == viewer_telegram_id
            )
        )


        old_session = old.scalar_one_or_none()


        if old_session:

            old_session.user_id = user_id

        else:

            session.add(
                ViewerSession(
                    viewer_telegram_id=viewer_telegram_id,
                    user_id=user_id,
                )
            )


        await session.commit()




async def get_viewer_user_id(
    viewer_telegram_id: int,
):

    async with async_session() as session:

        result = await session.execute(
            select(ViewerSession)
            .where(
                ViewerSession.viewer_telegram_id
                == viewer_telegram_id
            )
        )


        viewer = result.scalar_one_or_none()


        if viewer:

            return viewer.user_id


        return None


async def delete_viewer_session(
    viewer_telegram_id: int,
):
    async with async_session() as session:
        await session.execute(
            delete(ViewerSession).where(
                ViewerSession.viewer_telegram_id == viewer_telegram_id
            )
        )
        await session.commit()


async def save_applicant(
    viewer_telegram_id: int,
    user_id: int,
):
    async with async_session() as session:
        result = await session.execute(
            select(SavedApplicant).where(
                SavedApplicant.viewer_telegram_id == viewer_telegram_id,
                SavedApplicant.user_id == user_id
            )
        )
        existing = result.scalar_one_or_none()
        if not existing:
            session.add(
                SavedApplicant(
                    viewer_telegram_id=viewer_telegram_id,
                    user_id=user_id
                )
            )
            await session.commit()


async def get_saved_applicants(
    viewer_telegram_id: int,
):
    async with async_session() as session:
        result = await session.execute(
            select(User)
            .join(SavedApplicant, SavedApplicant.user_id == User.id)
            .where(SavedApplicant.viewer_telegram_id == viewer_telegram_id)
            .order_by(SavedApplicant.created_at.desc())
        )
        return result.scalars().all()


async def delete_saved_applicant(
    viewer_telegram_id: int,
    user_id: int,
):
    async with async_session() as session:
        await session.execute(
            delete(SavedApplicant).where(
                SavedApplicant.viewer_telegram_id == viewer_telegram_id,
                SavedApplicant.user_id == user_id
            )
        )
        await session.commit()