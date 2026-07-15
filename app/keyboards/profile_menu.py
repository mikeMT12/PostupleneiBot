from aiogram.types import (
    ReplyKeyboardMarkup,
    KeyboardButton,
)


profile_menu = ReplyKeyboardMarkup(

    keyboard=[

        [
            KeyboardButton(
                text="✏️ Имя"
            ),

            KeyboardButton(
                text="🆔 ID поступления"
            ),
        ],

        [
            KeyboardButton(
                text="➕ Добавить направление"
            ),
        ],

        [
            KeyboardButton(
                text="🔗 Заменить все направления"
            ),
        ],

        [
            KeyboardButton(
                text="⬅️ Назад"
            ),
        ],

    ],

    resize_keyboard=True,

)