from aiogram.types import (
    ReplyKeyboardMarkup,
    KeyboardButton,
)


view_menu = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(
                text="🔄 Обновить результаты"
            )
        ]
    ],
    resize_keyboard=True,
)