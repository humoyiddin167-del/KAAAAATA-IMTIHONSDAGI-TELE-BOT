from aiogram.fsm.state import StatesGroup, State

class UserStates(StatesGroup):
    name = State()
    age = State()
    tech = State()
    telegram = State()
    region = State()
    salary = State()
    profession = State()
    contact_time = State()
    goal = State()
