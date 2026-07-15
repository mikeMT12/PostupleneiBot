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
        [
            KeyboardButton(
                text="👥 Сохраненные абитуриенты"
            )
        ],
    ],
    resize_keyboard=True,
)