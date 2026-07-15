from aiogram import Router
from aiogram.types import Message

from app.services.user_service import (
    get_user_by_telegram_id,
)

from app.services.tracking_service import (
    get_user_trackings,
)
from app.utils.position import format_position_change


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

        pos_change = format_position_change(tracking.last_position, tracking.position)

        text += (
            f"🏛 {tracking.university or 'Не определён'}\n"
            f"📖 {tracking.direction or 'Не определено'}\n"
            f"📍 Место: {pos_change}\n\n"
        )



    await message.answer(
        text
    )