from aiogram.fsm.state import State, StatesGroup


class MailingStates(StatesGroup):
    waiting_for_data = State()
