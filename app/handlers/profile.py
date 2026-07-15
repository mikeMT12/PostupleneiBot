from aiogram import Router
from aiogram.types import Message
from aiogram.fsm.context import FSMContext

from app.states.profile import ProfileState

from app.services.user_service import (
    get_user_by_telegram_id,
    update_user_name,
    update_user_applicant_id,
)

from app.services.tracking_service import (
    create_tracking,
    delete_all_trackings,
)

from app.parser.postupashkin import PostupashkinParser

from app.keyboards.main_menu import main_menu
from app.keyboards.profile_menu import profile_menu


router = Router()

parser = PostupashkinParser()


@router.message(lambda message: message.text == "✏️ Имя")
async def edit_name(
        message: Message,
        state: FSMContext,
):

    await message.answer(
        "Отправь новое имя."
    )

    await state.set_state(
        ProfileState.waiting_name
    )


@router.message(ProfileState.waiting_name)
async def save_name(
        message: Message,
        state: FSMContext,
):

    user = await get_user_by_telegram_id(
        message.from_user.id
    )

    await update_user_name(
        user.id,
        message.text.strip()
    )

    await message.answer(
        "✅ Имя обновлено.",
        reply_markup=profile_menu
    )

    await state.clear()


@router.message(lambda message: message.text == "🆔 ID поступления")
async def edit_applicant_id(
        message: Message,
        state: FSMContext,
):

    await message.answer(
        "Отправь новый ID поступления."
    )

    await state.set_state(
        ProfileState.waiting_applicant_id
    )


@router.message(ProfileState.waiting_applicant_id)
async def save_applicant_id(
        message: Message,
        state: FSMContext,
):

    user = await get_user_by_telegram_id(
        message.from_user.id
    )

    await update_user_applicant_id(
        user.id,
        message.text.strip()
    )

    await message.answer(
        "✅ ID обновлён.",
        reply_markup=profile_menu
    )

    await state.clear()


@router.message(lambda message: message.text == "➕ Добавить направление")
async def add_tracking(
        message: Message,
        state: FSMContext,
):

    await message.answer(
        "Отправь одну или несколько ссылок.\n\n"
        "Каждая ссылка с новой строки."
    )

    await state.set_state(
        ProfileState.waiting_new_links
    )


@router.message(ProfileState.waiting_new_links)
async def save_new_tracking(
        message: Message,
        state: FSMContext,
):

    user = await get_user_by_telegram_id(
        message.from_user.id
    )

    links = [
        link.strip()
        for link in message.text.splitlines()
        if link.strip()
    ]

    added = 0

    for link in links:

        parsed = await parser.parse(
            link,
            user.applicant_id
        )

        await create_tracking(
            user_id=user.id,
            url=link,
            university=parsed["university"] if parsed else None,
            direction=parsed["direction"] if parsed else None,
        )

        added += 1

    await message.answer(
        f"✅ Добавлено направлений: {added}",
        reply_markup=profile_menu
    )

    await state.clear()


@router.message(lambda message: message.text == "🔗 Заменить все направления")
async def replace_trackings(
        message: Message,
        state: FSMContext,
):

    await message.answer(
        "Все текущие направления будут удалены.\n\n"
        "Отправь новый список ссылок.\n\n"
        "Каждая ссылка с новой строки."
    )

    await state.set_state(
        ProfileState.waiting_replace_links
    )


@router.message(ProfileState.waiting_replace_links)
async def save_replace_tracking(
        message: Message,
        state: FSMContext,
):

    user = await get_user_by_telegram_id(
        message.from_user.id
    )

    await delete_all_trackings(
        user.id
    )

    links = [
        link.strip()
        for link in message.text.splitlines()
        if link.strip()
    ]

    added = 0

    for link in links:

        parsed = await parser.parse(
            link,
            user.applicant_id
        )

        await create_tracking(
            user_id=user.id,
            url=link,
            university=parsed["university"] if parsed else None,
            direction=parsed["direction"] if parsed else None,
        )

        added += 1

    await message.answer(
        f"✅ Обновлено направлений: {added}",
        reply_markup=profile_menu
    )

    await state.clear()


@router.message(lambda message: message.text == "⬅️ Назад")
async def back(
        message: Message,
):

    await message.answer(
        "Главное меню",
        reply_markup=main_menu
    )