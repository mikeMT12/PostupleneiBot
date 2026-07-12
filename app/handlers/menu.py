from aiogram import Router
from aiogram.types import Message

from app.services.user_service import (
    get_user_by_telegram_id,
)

from app.services.tracking_service import (
    get_user_trackings,
)


router = Router()


@router.message(lambda message: message.text == "👤 Мои данные")
async def profile(
    message: Message
):

    user = await get_user_by_telegram_id(
        message.from_user.id
    )


    if user is None:

        await message.answer(
            "Пользователь не найден.\n"
            "Используй /start"
        )

        return



    trackings = await get_user_trackings(
        user.id
    )


    text = (
        "👤 Мои данные\n\n"
        f"Имя: {user.name}\n"
        f"ID поступления: {user.applicant_id}\n\n"
        "📚 Направления:\n\n"
    )


    if not trackings:

        text += "Нет добавленных направлений."


    else:

        for index, tracking in enumerate(
            trackings,
            start=1
        ):

            text += (
                f"{index}. "
                f"{tracking.university or 'Вуз не определён'}\n"
                f"{tracking.direction or 'Направление не определено'}\n"
                f"🔗 {tracking.url}\n\n"
            )


    await message.answer(
        text
    )



@router.message(lambda message: message.text == "🔗 Ссылка для просмотра")
async def view_link(
    message: Message
):

    user = await get_user_by_telegram_id(
        message.from_user.id
    )


    if user is None:

        await message.answer(
            "Пользователь не найден."
        )

        return



    if not user.share_token:

        await message.answer(
            "Ссылка ещё не создана."
        )

        return



    await message.answer(
        "🔗 Твоя ссылка для просмотра:\n\n"
        f"https://t.me/PostupleneiHelper_bot?start=view_{user.share_token}\n\n"
        "Отправь её родителям или друзьям."
    )