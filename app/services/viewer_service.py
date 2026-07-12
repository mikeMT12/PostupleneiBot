from sqlalchemy import select

from app.database import async_session

from app.database.models_viewer import ViewerSession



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