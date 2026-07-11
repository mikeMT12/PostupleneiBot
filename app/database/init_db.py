from app.database.base import Base
from app.database.database import engine

from app.database import models
from app.database import models_applicant
from app.database import models_links
from app.database import models_share
from app.database import models_position


async def init_database():
    async with engine.begin() as connection:
        await connection.run_sync(
            Base.metadata.create_all
        )