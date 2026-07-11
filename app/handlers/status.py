from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

from app.services.status_service import get_user_status
from app.services.share_service import create_share_token


router = Router()


@router.message(Command("status"))
async def status_command(
    message: Message
):

    data = await get_user_status(
        telegram_id=message.from_user.id
    )


    if not data:
        await message.answer(
            "Ты ещё не зарегистрирован.\n"
            "Используй /start"
        )

        return


    user = data["user"]
    applicant = data["applicant"]
    links = data["links"]


    text = (
        "📊 Твои данные\n\n"
        f"Имя: {user.first_name}\n\n"
    )


    if applicant:
        text += (
            f"ID абитуриента: "
            f"{applicant.applicant_id}\n\n"
        )
    else:
        text += (
            "ID абитуриента не указан\n\n"
        )


    text += "🔗 Списки:\n"


    if links:
        for index, link in enumerate(
            links,
            start=1
        ):
            text += (
                f"{index}. {link.url}\n"
            )

    else:
        text += "Нет ссылок\n"


    token = await create_share_token(
        user_id=user.id
    )


    text += (
        "\n👨‍👩‍👦 Ссылка для родителей:\n"
        f"https://t.me/PostupleneiHelper_bot?start=share_{token}"
    )


    await message.answer(
        text
    )