from aiogram import Router
from aiogram.types import Message

from app.services.viewer_service import (
    get_viewer_user_id,
    delete_viewer_session,
)

from app.services.user_service import (
    get_user_by_id,
)

from app.services.tracking_service import (
    get_user_trackings,
    update_tracking,
)

from app.parser.postupashkin import PostupashkinParser
from app.keyboards.main_menu import main_menu
from app.utils.position import format_position_change


router = Router()

parser = PostupashkinParser()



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

    user = await get_user_by_id(user_id)
    if user is None:
        await message.answer(
            "❌ Пользователь не найден."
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

    await message.answer(
        "🔄 Обновляю результаты..."
    )

    result_text = (
        "📊 Результаты поступления:\n\n"
    )

    for index, tracking in enumerate(
        trackings,
        start=1
    ):
        result = await parser.parse(
            tracking.url,
            user.applicant_id
        )

        if result is None:
            result_text += (
                f"{index}. 🏛 {tracking.university or 'Неизвестный вуз'}\n"
                f"📚 {tracking.direction or 'Не определено'}\n"
                "❌ Данные не найдены\n\n"
            )
            continue

        old_position = tracking.position

        await update_tracking(
            tracking_id=tracking.id,
            university=result["university"],
            direction=result["direction"],
            position=result["position"],
        )

        change = format_position_change(old_position, result["position"])

        result_text += (
            f"{index}. 🏛 {result['university']}\n"
            f"📚 {result['direction']}\n"
            f"📍 Место: {change}\n\n"
        )

    await message.answer(
        result_text
    )


@router.message(
    lambda message:
    message.text == "⬅️ Вернуться к себе"
)
async def exit_view(
    message: Message,
):
    await delete_viewer_session(
        message.from_user.id
    )

    await message.answer(
        "Вы вернулись к своим данным.",
        reply_markup=main_menu
    )