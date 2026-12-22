import asyncio
import logging

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram_translation import Translator

from app.handlers import get_router
from config import BOT_TOKEN, DB_PATH
from db.database import Database
from locales import English, Russian


def create_dispatcher(db: Database) -> Dispatcher:
    dp = Dispatcher(db=db)
    Translator(default_language_key="en", translations=[English(), Russian()]).register(dp)
    dp.include_router(get_router())
    return dp


async def main():
    if not BOT_TOKEN:
        raise SystemExit("BOT_TOKEN is not set, see .env.example")

    bot = Bot(BOT_TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    async with Database(DB_PATH) as db:
        await create_dispatcher(db).start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())
