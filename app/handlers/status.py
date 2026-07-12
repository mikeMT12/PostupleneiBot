from aiogram import Router
from aiogram.types import Message

from app.services.user_service import (
    get_user_by_telegram_id,
)

from app.services.tracking_service import (
    get_user_trackings,
)


router = Router()


@router.message(lambda message: message.text == "📊 Статус")
async def status_command(
    message: Message
):

    user = await get_user_by_telegram_id(
        message.from_user.id
    )


    if user is None:

        await message.answer(
            "Ты ещё не зарегистрирован.\n"
            "Используй /start"
        )

        return


    trackings = await get_user_trackings(
        user.id
    )


    if not trackings:

        await message.answer(
            "У тебя пока нет добавленных направлений."
        )

        return



    text = (
        f"👤 {user.name}\n"
        f"🆔 ID поступления: {user.applicant_id}\n\n"
        "📚 Твои направления:\n\n"
    )


    for tracking in trackings:

        text += (
            f"🏛 {tracking.university or 'Не определён'}\n"
            f"📖 {tracking.direction or 'Не определено'}\n"
            f"📍 Место: {tracking.position or '—'}\n"
        )


        if tracking.last_position:

            diff = (
                tracking.last_position
                - tracking.position
            )

            if diff > 0:

                text += (
                    f"📈 Поднялся на {diff} мест\n"
                )

            elif diff < 0:

                text += (
                    f"📉 Опустился на {abs(diff)} мест\n"
                )


        text += "\n"



    await message.answer(
        text
    )