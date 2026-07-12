from aiogram import Router
from aiogram.types import Message

from app.services.user_service import get_user_by_telegram_id
from app.services.tracking_service import (
    get_user_trackings,
    update_tracking,
)

from app.parser.postupashkin import PostupashkinParser


router = Router()

parser = PostupashkinParser()


@router.message(
    lambda message: message.text == "🔄 Проверить списки"
)
async def check_lists(
    message: Message
):

    user = await get_user_by_telegram_id(
        message.from_user.id
    )


    if user is None:

        await message.answer(
            "Сначала зарегистрируйся через /start"
        )

        return



    trackings = await get_user_trackings(
        user.id
    )


    if not trackings:

        await message.answer(
            "У тебя нет добавленных направлений."
        )

        return



    await message.answer(
        "🔄 Проверяю списки..."
    )



    result_text = (
        "📊 Результаты проверки:\n\n"
    )



    for tracking in trackings:


        result = await parser.parse(
            tracking.url,
            user.applicant_id
        )



        if result is None:

            result_text += (
                f"🏛 {tracking.university or 'Неизвестный вуз'}\n"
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



        change = ""



        if old_position and result["position"]:

            diff = old_position - result["position"]


            if diff > 0:

                change = f" ⬆️ +{diff}"


            elif diff < 0:

                change = f" ⬇️ {diff}"



        result_text += (
            f"🏛 {result['university']}\n"
            f"📚 {result['direction']}\n"
            f"📍 Место: {result['position']}{change}\n\n"
        )



    await message.answer(
        result_text
    )