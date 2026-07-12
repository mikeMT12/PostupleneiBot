from aiogram import Router
from aiogram.types import Message


from app.services.viewer_service import (
    get_viewer_user_id,
)

from app.services.tracking_service import (
    get_user_trackings,
)


router = Router()



@router.message(
    lambda message:
    message.text == "🔄 Обновить результаты"
)
async def update_view(
    message: Message,
):


    user_id = await get_viewer_user_id(
        message.from_user.id
    )


    if user_id is None:

        await message.answer(
            "❌ Ссылка просмотра устарела.\n"
            "Открой её заново."
        )

        return



    trackings = await get_user_trackings(
        user_id
    )


    if not trackings:

        await message.answer(
            "Нет направлений."
        )

        return



    text = (
        "📊 Результаты поступления:\n\n"
    )


    for index, tracking in enumerate(
        trackings,
        start=1
    ):

        text += (
            f"{index}. 🏛 "
            f"{tracking.university or '—'}\n"
            f"📚 "
            f"{tracking.direction or '—'}\n"
            f"📍 Место: "
            f"{tracking.position or '—'}\n\n"
        )


    await message.answer(
        text
    )