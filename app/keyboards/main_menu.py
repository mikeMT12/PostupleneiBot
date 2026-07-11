from aiogram.types import KeyboardButton, ReplyKeyboardMarkup


main_menu = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(
                text="🎓 Мой профиль"
            ),
            KeyboardButton(
                text="📝 Моё поступление"
            ),
        ],
        [
            KeyboardButton(
                text="📚 Университеты"
            ),
            KeyboardButton(
                text="⚙️ Настройки"
            ),
        ],
    ],
    resize_keyboard=True,
    input_field_placeholder="Выберите действие",
)