from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message
from aiogram.fsm.context import FSMContext

from app.services.user_service import (
    get_user_by_telegram_id,
    get_user_by_share_token,
)

from app.services.viewer_service import (
    create_viewer_session,
    save_applicant,
)

from app.states.registration import RegistrationState

from app.keyboards.main_menu import main_menu
from app.keyboards.view_menu import view_menu


router = Router()



@router.message(CommandStart())
async def start_command(
    message: Message,
    state: FSMContext
):

    args = message.text.split()


    # вход по ссылке просмотра
    if len(args) > 1:

        payload = args[1]


        if payload.startswith("view_"):

            token = payload.replace(
                "view_",
                ""
            )


            user = await get_user_by_share_token(
                token
            )


            if user is None:

                await message.answer(
                    "❌ Ссылка недействительна."
                )

                return

            if user.telegram_id == message.from_user.id:
                await message.answer(
                    "Это ваша ссылка для просмотра. Отправьте её другим пользователям, чтобы они могли видеть ваши результаты.",
                    reply_markup=main_menu
                )
                return

            await create_viewer_session(
                viewer_telegram_id=message.from_user.id,
                user_id=user.id,
            )

            await save_applicant(
                viewer_telegram_id=message.from_user.id,
                user_id=user.id,
            )

            await message.answer(
                f"📊 Просмотр поступления: {user.name}\n\n"
                "Здесь можно посмотреть текущие результаты.",
                reply_markup=view_menu
            )

            return



    # обычный пользователь

    user = await get_user_by_telegram_id(
        message.from_user.id
    )


    if user:

        await message.answer(
            f"С возвращением, {user.name} 👋",
            reply_markup=main_menu
        )

        return



    await message.answer(
        "Привет! 👋\n\n"
        "Как тебя зовут?"
    )


    await state.set_state(
        RegistrationState.waiting_name
    )