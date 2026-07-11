import logging

from aiogram import Bot, Dispatcher

from app.database import init_database
from app.handlers import routers
from config.settings import settings


logging.basicConfig(
    level=logging.INFO
)


bot = Bot(
    token=settings.bot_token
)

dp = Dispatcher()


for router in routers:
    dp.include_router(router)


async def start_bot():
    if not settings.bot_token:
        raise ValueError(
            "BOT_TOKEN не найден. Создайте файл .env и добавьте токен бота."
        )

    await init_database()

    logging.info(
        "Database initialized"
    )

    logging.info(
        "Bot started"
    )

    await dp.start_polling(bot)