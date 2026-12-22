from aiogram import Router
from aiogram.types import Message

from locales import BaseTranslation


async def start(message: Message, language: BaseTranslation):
    await message.answer(language.start)


def build() -> Router:
    router = Router(name="common")
    router.message.register(start)
    return router
