from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

from app.services.check_service import check_user_positions


router = Router()


@router.message(Command("check"))
async def check_command(
    message: Message
):

    await message.answer(
        "🔎 Проверяю списки..."
    )


    results = await check_user_positions(
        telegram_id=message.from_user.id
    )


    if not results:

        await message.answer(
            "❌ Не удалось найти данные.\n\n"
            "Проверь, что у тебя добавлен номер заявления "
            "и ссылка на конкурсный список."
        )

        return


    text = (
        "📊 Результат проверки:\n\n"
    )


    for item in results:

        title = item["title"]
        position = item["position"]


        text += (
            f"🎓 {title}\n"
        )


        if position:

            text += (
                f"📍 Твое место: {position}\n"
            )

        else:

            text += (
                "❌ Не найдено в списке\n"
            )


        text += "\n"


    await message.answer(
        text
    )