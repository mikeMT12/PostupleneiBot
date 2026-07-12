from aiogram.types import (
    ReplyKeyboardMarkup,
    KeyboardButton,
)


main_menu = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(
                text="👤 Мои данные"
            )
        ],
        [
            KeyboardButton(
                text="🔄 Проверить списки"
            )
        ],
        [
            KeyboardButton(
                text="🔗 Ссылка для просмотра"
            )
        ],
    ],
    resize_keyboard=True,
)