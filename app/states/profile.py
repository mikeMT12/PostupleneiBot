from aiogram.fsm.state import (
    StatesGroup,
    State,
)


class ProfileState(StatesGroup):

    waiting_name = State()

    waiting_applicant_id = State()

    waiting_new_links = State()

    waiting_replace_links = State()