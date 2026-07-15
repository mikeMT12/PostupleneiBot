from app.database.base import Base
from app.database.database import engine

from app.database.models import User
from app.database.models_tracking import Tracking
from app.database.models_viewer import ViewerSession, SavedApplicant



async def init_database():

    async with engine.begin() as connection:

        await connection.run_sync(
            Base.metadata.create_all
        )