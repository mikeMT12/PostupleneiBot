import logging

from aiogram import Bot, Dispatcher

from config.settings import settings


logging.basicConfig(
    level=logging.INFO
)


bot = Bot(
    token=settings.bot_token
)

dp = Dispatcher()


async def start_bot():
    if not settings.bot_token:
        raise ValueError(
            "BOT_TOKEN не найден. Создайте файл .env и добавьте токен бота."
        )

    logging.info("Bot started")

    await dp.start_polling(bot)