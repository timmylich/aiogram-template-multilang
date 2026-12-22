# aiogram-template-multilang

Starter for a multilingual Telegram bot: [aiogram 3](https://docs.aiogram.dev), [aiogram-translation](https://pypi.org/project/aiogram-translation/) and SQLite.

The language is taken from the user's Telegram settings, with English as the fallback.

## Run

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env        # put your token there
python main.py
```

## Structure

| Path | What it holds |
|---|---|
| `main.py` | bot start, dispatcher setup |
| `locales.py` | texts, one class per language |
| `app/handlers/` | handlers; `name.py` is an example of a dialog with FSM |
| `db/database.py` | SQLite wrapper and schema |
| `test_bot.py` | dialog tests without network |

To add a language, add a class to `locales.py` and pass it to `Translator` in `main.py`.

## Tests

```bash
python -m unittest
```
