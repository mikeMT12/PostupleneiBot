from aiogram import Router
from aiogram.types import (
    Message,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
    CallbackQuery,
)

from app.services.user_service import (
    get_user_by_telegram_id,
    get_user_by_id,
)

from app.services.tracking_service import (
    get_user_trackings,
)

from app.services.viewer_service import (
    get_saved_applicants,
    create_viewer_session,
    delete_saved_applicant,
)

from app.keyboards.profile_menu import profile_menu
from app.keyboards.view_menu import view_menu
from app.utils.position import format_position_change


router = Router()


@router.message(lambda message: message.text == "👤 Мои данные")
async def profile(
        message: Message,
):

    user = await get_user_by_telegram_id(
        message.from_user.id
    )

    if user is None:

        await message.answer(
            "Пользователь не найден.\n"
            "Используй /start"
        )

        return

    trackings = await get_user_trackings(
        user.id
    )

    text = (
        "👤 Мои данные\n\n"
        f"Имя: {user.name}\n"
        f"ID поступления: {user.applicant_id}\n\n"
        "📚 Направления:\n\n"
    )

    if not trackings:

        text += "Нет добавленных направлений."

    else:

        for index, tracking in enumerate(
                trackings,
                start=1
        ):

            pos_change = format_position_change(tracking.last_position, tracking.position)
            text += (
                f"{index}.\n"
                f"🏛 {tracking.university or 'Не определён'}\n"
                f"📚 {tracking.direction or 'Не определено'}\n"
                f"📍 Место: {pos_change}\n\n"
            )

    await message.answer(
        text,
        reply_markup=profile_menu,
    )


@router.message(lambda message: message.text == "🔗 Ссылка для просмотра")
async def view_link(
        message: Message,
):

    user = await get_user_by_telegram_id(
        message.from_user.id
    )

    if user is None:

        await message.answer(
            "Пользователь не найден."
        )

        return

    await message.answer(
        "🔗 Твоя ссылка для просмотра:\n\n"
        f"https://t.me/PostupleneiHelper_bot?start=view_{user.share_token}\n\n"
        "Отправь её родителям или друзьям."
    )


@router.message(lambda message: message.text == "👥 Сохраненные абитуриенты")
async def show_saved_applicants(
    message: Message,
):
    saved = await get_saved_applicants(
        message.from_user.id
    )

    if not saved:
        await message.answer(
            "У вас нет сохранённых абитуриентов.\n\n"
            "Чтобы добавить кого-то в этот список, просто перейдите по его ссылке для просмотра."
        )
        return

    keyboard = []
    for user in saved:
        keyboard.append([
            InlineKeyboardButton(
                text=f"👤 {user.name}",
                callback_data=f"view_applicant:{user.id}"
            ),
            InlineKeyboardButton(
                text="❌",
                callback_data=f"delete_applicant:{user.id}"
            )
        ])

    markup = InlineKeyboardMarkup(inline_keyboard=keyboard)

    await message.answer(
        "👥 Список сохранённых абитуриентов:\n"
        "Выберите пользователя для просмотра результатов:",
        reply_markup=markup
    )


@router.callback_query(lambda c: c.data.startswith("view_applicant:"))
async def process_view_applicant(
    callback: CallbackQuery,
):
    user_id = int(callback.data.split(":")[1])

    user = await get_user_by_id(user_id)
    if user is None:
        await callback.answer("❌ Пользователь не найден", show_alert=True)
        return

    await create_viewer_session(
        viewer_telegram_id=callback.from_user.id,
        user_id=user.id
    )

    await callback.answer(f"Выбран абитуриент: {user.name}")
    await callback.message.delete()

    await callback.message.answer(
        f"📊 Режим просмотра результатов: {user.name}\n\n"
        "Вы можете обновить его результаты или вернуться в свое меню.",
        reply_markup=view_menu
    )


@router.callback_query(lambda c: c.data.startswith("delete_applicant:"))
async def process_delete_applicant(
    callback: CallbackQuery,
):
    user_id = int(callback.data.split(":")[1])

    await delete_saved_applicant(
        viewer_telegram_id=callback.from_user.id,
        user_id=user_id
    )

    await callback.answer("Удалено из сохранённых")

    # Refresh list
    saved = await get_saved_applicants(
        callback.from_user.id
    )

    if not saved:
        await callback.message.edit_text(
            "Список сохранённых абитуриентов пуст."
        )
        return

    keyboard = []
    for user in saved:
        keyboard.append([
            InlineKeyboardButton(
                text=f"👤 {user.name}",
                callback_data=f"view_applicant:{user.id}"
            ),
            InlineKeyboardButton(
                text="❌",
                callback_data=f"delete_applicant:{user.id}"
            )
        ])

    markup = InlineKeyboardMarkup(inline_keyboard=keyboard)
    await callback.message.edit_reply_markup(reply_markup=markup)