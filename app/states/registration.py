from aiogram.fsm.state import State, StatesGroup


class RegistrationState(StatesGroup):
    waiting_name = State()
    waiting_applicant_id = State()
    waiting_links = State()