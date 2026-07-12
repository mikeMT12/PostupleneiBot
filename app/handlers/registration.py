from aiogram import Router
from aiogram.types import Message
from aiogram.fsm.context import FSMContext

from app.states.registration import RegistrationState

from app.services.user_service import (
    get_user_by_telegram_id,
    create_user,
)

from app.services.tracking_service import (
    create_tracking,
)

from app.keyboards.main_menu import main_menu


router = Router()



@router.message(RegistrationState.waiting_name)
async def process_name(
    message: Message,
    state: FSMContext
):

    await state.update_data(
        name=message.text.strip()
    )


    await message.answer(
        "Отлично ✅\n\n"
        "Теперь отправь свой ID поступления."
    )


    await state.set_state(
        RegistrationState.waiting_applicant_id
    )



@router.message(RegistrationState.waiting_applicant_id)
async def process_applicant_id(
    message: Message,
    state: FSMContext
):

    await state.update_data(
        applicant_id=message.text.strip()
    )


    await message.answer(
        "ID сохранён ✅\n\n"
        "Теперь отправь ссылки на конкурсные списки.\n\n"
        "Можно отправить несколько ссылок сразу.\n"
        "Каждая ссылка с новой строки."
    )


    await state.set_state(
        RegistrationState.waiting_links
    )



@router.message(RegistrationState.waiting_links)
async def process_links(
    message: Message,
    state: FSMContext
):

    data = await state.get_data()


    telegram_id = message.from_user.id


    user = await get_user_by_telegram_id(
        telegram_id
    )


    if user is None:

        user = await create_user(
            telegram_id=telegram_id,
            name=data["name"],
            applicant_id=data["applicant_id"],
        )


    links = [
        link.strip()
        for link in message.text.splitlines()
        if link.strip()
    ]


    added = 0


    for link in links:

        await create_tracking(
            user_id=user.id,
            url=link,
        )

        added += 1



    await message.answer(
        f"Готово ✅\n\n"
        f"Добавлено направлений: {added}\n\n"
        f"Теперь я могу отслеживать твои списки.",
        reply_markup=main_menu
    )


    await state.clear()