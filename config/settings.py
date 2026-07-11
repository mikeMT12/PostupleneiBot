import os

from dotenv import load_dotenv
from pydantic_settings import BaseSettings


load_dotenv()


class Settings(BaseSettings):
    bot_token: str = os.getenv("BOT_TOKEN", "")

    database_url: str = os.getenv(
        "DATABASE_URL",
        "sqlite+aiosqlite:///database.db"
    )

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


settings = Settings()