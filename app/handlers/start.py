from aiogram import Router
from aiogram.filters import Command, CommandObject
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from app.states import RegistrationState


router = Router()


@router.message(Command("start"))
async def start_command(
    message: Message,
    state: FSMContext,
    command: CommandObject
):

    if command.args:
        await message.answer(
            "Открыта ссылка общего доступа.\n"
            "Функция просмотра будет добавлена следующим шагом."
        )
        return


    await message.answer(
        "Привет! 👋\n\n"
        "Как тебя зовут?"
    )

    await state.set_state(
        RegistrationState.waiting_name
    )