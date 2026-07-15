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
        ],
        [
            KeyboardButton(
                text="⬅️ Вернуться к себе"
            )
        ]
    ],
    resize_keyboard=True,
)