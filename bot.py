from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.fsm.state import State, StatesGroup
import logging
import asyncio

logging.basicConfig(level=logging.INFO)

TOKEN = "8411734952:AAEOOeh5PBE9f8zowkGHKqD_TMnp2CcDGJg"
ADMIN_ID = 8149359053

bot = Bot(token=TOKEN)
storage = MemoryStorage()
dp = Dispatcher(storage=storage)


class UserStates(StatesGroup):
    name = State()
    age = State()
    tech = State()
    telegram = State()
    region = State()
    price = State()
    job = State()
    availability = State()
    goal = State()


@dp.message(Command("start"))
async def start_handler(message: types.Message, state: FSMContext):
    await message.answer("Salom! Ismingizni kiriting:")
    await state.set_state(UserStates.name)


@dp.message(UserStates.name)
async def name_handler(message: types.Message, state: FSMContext):
    await state.update_data(name=message.text)
    await message.answer("Yoshingizni kiriting:")
    await state.set_state(UserStates.age)


@dp.message(UserStates.age)
async def age_handler(message: types.Message, state: FSMContext):
    await state.update_data(age=message.text)
    await message.answer("Texnologiyalarni kiriting (vergul bilan):")
    await state.set_state(UserStates.tech)


@dp.message(UserStates.tech)
async def tech_handler(message: types.Message, state: FSMContext):
    await state.update_data(tech=message.text)
    await message.answer("Telegram username'ingizni kiriting:")
    await state.set_state(UserStates.telegram)


@dp.message(UserStates.telegram)
async def telegram_handler(message: types.Message, state: FSMContext):
    await state.update_data(telegram=message.text)
    await message.answer("Hududingizni kiriting:")
    await state.set_state(UserStates.region)


@dp.message(UserStates.region)
async def region_handler(message: types.Message, state: FSMContext):
    await state.update_data(region=message.text)
    await message.answer("Narxingizni kiriting:")
    await state.set_state(UserStates.price)


@dp.message(UserStates.price)
async def price_handler(message: types.Message, state: FSMContext):
    await state.update_data(price=message.text)
    await message.answer("Kasbingizni kiriting:")
    await state.set_state(UserStates.job)


@dp.message(UserStates.job)
async def job_handler(message: types.Message, state: FSMContext):
    await state.update_data(job=message.text)
    await message.answer("Murojaat qilish vaqtingizni kiriting:")
    await state.set_state(UserStates.availability)


@dp.message(UserStates.availability)
async def availability_handler(message: types.Message, state: FSMContext):
    await state.update_data(availability=message.text)
    await message.answer("Maqsadingizni yozing:")
    await state.set_state(UserStates.goal)


@dp.message(UserStates.goal)
async def goal_handler(message: types.Message, state: FSMContext):
    await state.update_data(goal=message.text)
    data = await state.get_data()

    text = (
        f"👨‍💼 Xodim: {data['name']}\n"
        f"🕑 Yosh: {data['age']}\n"
        f"📚 Texnologiya: {data['tech']}\n"
        f"🇺🇿 Telegram: {data['telegram']}\n"
        f"🌐 Hudud: {data['region']}\n"
        f"💰 Narxi: {data['price']}\n"
        f"👨🏻‍💻 Kasbi: {data['job']}\n"
        f"🕰 Murojaat qilish vaqti: {data['availability']}\n"
        f"🔎 Maqsad: {data['goal']}"
    )
    await bot.send_message(chat_id=ADMIN_ID, text=text)
    await message.answer("Ma’lumotlaringiz adminga yuborildi! ✅")

    await state.clear()


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
