from html import escape

from aiogram import F, Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import Message

from db.database import Database
from locales import BaseTranslation


class NameForm(StatesGroup):
    name = State()


async def ask_name(message: Message, language: BaseTranslation, state: FSMContext):
    await state.set_state(NameForm.name)
    await message.answer(language.ask_name)


async def save_name(message: Message, language: BaseTranslation, state: FSMContext, db: Database):
    await db.execute(
        "INSERT INTO users (id, name) VALUES (?, ?) ON CONFLICT (id) DO UPDATE SET name = excluded.name",
        (message.from_user.id, message.text),
    )
    await state.clear()
    await message.answer(language.greeting.format(name=escape(message.text)))


def build() -> Router:
    router = Router(name="name")
    router.message.register(ask_name, Command("name"))
    router.message.register(save_name, NameForm.name, F.text)
    return router
