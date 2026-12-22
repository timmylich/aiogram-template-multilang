import aiosqlite

SCHEMA = """
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL
);
"""


class Database:
    def __init__(self, path):
        self._path = path
        self._connection = None

    async def __aenter__(self):
        self._connection = await aiosqlite.connect(self._path)
        await self._connection.execute("PRAGMA foreign_keys = ON")
        await self._connection.executescript(SCHEMA)
        return self

    async def __aexit__(self, *_):
        await self._connection.close()

    async def execute(self, query: str, parameters: tuple = ()) -> int:
        """Run INSERT, UPDATE or DELETE and return the number of affected rows."""
        async with self._connection.execute(query, parameters) as cursor:
            await self._connection.commit()
            return cursor.rowcount

    async def fetch_one(self, query: str, parameters: tuple = ()):
        async with self._connection.execute(query, parameters) as cursor:
            return await cursor.fetchone()

    async def fetch_all(self, query: str, parameters: tuple = ()):
        async with self._connection.execute(query, parameters) as cursor:
            return await cursor.fetchall()
