import asyncpg
import os

from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

_pool = None


async def init_pool():

    global _pool

    _pool = await asyncpg.create_pool(
        DATABASE_URL,
        min_size=1,
        max_size=10,
        command_timeout=20,
        ssl="require"
    )

    print("✅ PostgreSQL connected - database.py:25")


async def close_pool():

    global _pool

    if _pool:
        await _pool.close()
        _pool = None


def get_pool():

    if _pool is None:
        raise RuntimeError("Pool is not initialized")

    return _pool


def _row_to_dict(row):
    return dict(row)


async def query(sql: str, params: list = None):

    params = params or []

    async with get_pool().acquire() as conn:

        row = await conn.fetchrow(sql, *params)

        return _row_to_dict(row) if row else None


async def query_all(sql: str, params: list = None):

    params = params or []

    async with get_pool().acquire() as conn:

        rows = await conn.fetch(sql, *params)

        return [_row_to_dict(r) for r in rows]


async def execute(
    sql: str,
    params: list = None,
    fetch_row: bool = False
):

    params = params or []

    async with get_pool().acquire() as conn:

        if fetch_row:

            row = await conn.fetchrow(sql, *params)

            return _row_to_dict(row) if row else None

        return await conn.execute(sql, *params)