import asyncio
import unittest
from datetime import datetime

from aiogram import Bot
from aiogram.client.default import DefaultBotProperties
from aiogram.client.session.base import BaseSession
from aiogram.types import Chat, Message, Update, User

from db.database import Database
from main import create_dispatcher


class FakeSession(BaseSession):
    """Records outgoing messages instead of calling Telegram."""

    def __init__(self):
        super().__init__()
        self.sent = []

    async def make_request(self, bot, method, timeout=None):
        self.sent.append(method.text)

    async def stream_content(self, *args, **kwargs):
        yield b""

    async def close(self):
        pass


class BotTest(unittest.TestCase):
    def talk(self, language, *texts):
        async def run():
            session = FakeSession()
            bot = Bot("1:test", session=session, default=DefaultBotProperties(parse_mode="HTML"))
            async with Database(":memory:") as db:
                dp = create_dispatcher(db)
                for i, text in enumerate(texts):
                    await dp.feed_update(bot, Update(update_id=i, message=Message(
                        message_id=i, date=datetime.now(), text=text, chat=Chat(id=1, type="private"),
                        from_user=User(id=1, is_bot=False, first_name="T", language_code=language),
                    )))
                return session.sent, await db.fetch_all("SELECT id, name FROM users")

        return asyncio.run(run())

    def test_name_dialog(self):
        sent, users = self.talk("ru", "/start", "/name", "<b>Вася", "/start")
        self.assertEqual(sent, [
            "Привет! Отправь /name, чтобы представиться.",
            "Как тебя зовут?",
            "Приятно познакомиться, &lt;b&gt;Вася!",
            "Привет! Отправь /name, чтобы представиться.",
        ])
        self.assertEqual(users, [(1, "<b>Вася")])

    def test_unknown_language_falls_back_to_english(self):
        for language in ("de", None):
            self.assertEqual(self.talk(language, "hi")[0], ["Hi! Send /name to introduce yourself."])


if __name__ == "__main__":
    unittest.main()
