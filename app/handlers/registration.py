from aiogram import Router
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from sqlalchemy import select

from app.database import async_session
from app.database.models import User

from app.states import RegistrationState

from app.services.applicant_service import create_applicant
from app.services.link_service import create_link
from app.services.share_service import create_share_token


router = Router()


@router.message(RegistrationState.waiting_name)
async def process_name(
    message: Message,
    state: FSMContext
):
    async with async_session() as session:

        result = await session.execute(
            select(User).where(
                User.telegram_id == message.from_user.id
            )
        )

        user = result.scalar_one_or_none()

        if user:
            user.first_name = message.text
            user.username = message.from_user.username

            await session.commit()

        else:
            user = User(
                telegram_id=message.from_user.id,
                username=message.from_user.username,
                first_name=message.text,
            )

            session.add(user)

            await session.commit()

            await session.refresh(user)

    await state.update_data(
        user_id=user.id
    )

    await message.answer(
        "Отлично!\n\n"
        "Теперь отправь свой ID абитуриента."
    )

    await state.set_state(
        RegistrationState.waiting_applicant_id
    )


@router.message(RegistrationState.waiting_applicant_id)
async def process_applicant_id(
    message: Message,
    state: FSMContext
):
    data = await state.get_data()

    await create_applicant(
        user_id=data["user_id"],
        applicant_id=message.text,
    )

    await message.answer(
        "ID сохранён ✅\n\n"
        "Теперь отправь ссылку на конкурсный список."
    )

    await state.set_state(
        RegistrationState.waiting_links
    )


@router.message(RegistrationState.waiting_links)
async def process_link(
    message: Message,
    state: FSMContext
):
    data = await state.get_data()

    await create_link(
        user_id=data["user_id"],
        url=message.text,
    )

    token = await create_share_token(
        user_id=data["user_id"]
    )

    await message.answer(
        "Ссылка сохранена ✅\n\n"
        "Теперь я могу отслеживать твои списки.\n\n"
        "Ссылка для родителей:\n"
        f"https://t.me/PostupleneiHelper_bot?start=share_{token}"
    )

    await state.clear()