import asyncio
import os
import wikipedia
from dotenv import load_dotenv
from button import menu, natija
from aiogram.filters import Command

from aiogram import Bot, Dispatcher, F
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.storage.memory import MemoryStorage

load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher(storage=MemoryStorage())

users = {}
class Wiki(StatesGroup):
    chat=State()
class RegistratsiyaState(StatesGroup):
    ism = State()
    familiya = State()
    sinf = State()
wikipedia.set_lang("uz")
@dp.message(F.text == "wikipediya")
async def wikipediya(me1: Message, state: FSMContext):
    await me1.answer("Wikipediyadan nimani qidiryapsiz?")
    await state.set_state(Wiki.chat)


@dp.message(Wiki.chat)
async def wikipediya_chat(m2: Message, state: FSMContext):
    await state.update_data(chat=m2.text)
    try:
        await m2.answer(wikipedia.summary(m2.text))
    except:
        await m2.answer("bunday narsa haqida malumot yo'q")


@dp.message(F.text == "regestratsiya")
async def registratsiya(m1: Message, state: FSMContext):
    await m1.answer("Ismingizni kiriting (masalan: Humoyun)")
    await state.set_state(RegistratsiyaState.ism)


@dp.message(RegistratsiyaState.ism)
async def registratsiya_ism(m2: Message, state: FSMContext):
    await state.update_data(ism=m2.text)
    await m2.answer("Familiyangizni kiriting (masalan: Mardiyev)")
    await state.set_state(RegistratsiyaState.familiya)


@dp.message(RegistratsiyaState.familiya)
async def registratsiya_familiya(m3: Message, state: FSMContext):
    await state.update_data(familiya=m3.text)
    await m3.answer("Sinfingizni kiriting (masalan: 7-A)")
    await state.set_state(RegistratsiyaState.sinf)


@dp.message(RegistratsiyaState.sinf)
async def registratsiya_sinf(m4: Message, state: FSMContext):
    data = await state.get_data()

    users[m4.from_user.id] = {
        "ism": data["ism"],
        "familiya": data["familiya"],
        "sinf": m4.text
    }

    await m4.answer(
        f"✅ Ro'yhatdan o'tdingiz!\n\n"
        f"🙎Ism: {data['ism']}\n"
        f"🙎Familiya: {data['familiya']}\n"
        f"🙎Sinf: {m4.text}"
    )

    await state.clear()


async def main():
    await dp.start_polling(bot)

@dp.message(Command("start"))
async def start(message: Message):
    await message.answer(
        "Asosiy menyu",
        reply_markup=menu
    )


@dp.message(F.text == "Natija")
async def open_natija(message: Message):
    await message.answer(
        "Natija bo‘limi",
        reply_markup=natija
    )


@dp.message(F.text == "orqaga")
async def back_menu(message: Message):
    await message.answer(
        "Asosiy menyu",
        reply_markup=menu
    )

if __name__ == "__main__":
    asyncio.run(main())
