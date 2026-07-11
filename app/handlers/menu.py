from aiogram import Router
from aiogram.types import Message


router = Router()


@router.message()
async def menu_handler(
    message: Message
):
    if message.text == "🎓 Мой профиль":
        await message.answer(
            "Раздел профиля пока в разработке."
        )

    elif message.text == "📝 Моё поступление":
        await message.answer(
            "Раздел поступления пока в разработке."
        )

    elif message.text == "📚 Университеты":
        await message.answer(
            "Раздел университетов пока в разработке."
        )

    elif message.text == "⚙️ Настройки":
        await message.answer(
            "Настройки пока в разработке."
        )