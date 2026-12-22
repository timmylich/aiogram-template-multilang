from aiogram_translation.models import BaseTranslationBuilder


class BaseTranslation(BaseTranslationBuilder):
    start: str
    ask_name: str
    greeting: str


class English(BaseTranslation):
    key: str = "en"
    name: str = "English"

    start: str = "Hi! Send /name to introduce yourself."
    ask_name: str = "What is your name?"
    greeting: str = "Nice to meet you, {name}!"


class Russian(BaseTranslation):
    key: str = "ru"
    name: str = "Русский"

    start: str = "Привет! Отправь /name, чтобы представиться."
    ask_name: str = "Как тебя зовут?"
    greeting: str = "Приятно познакомиться, {name}!"
