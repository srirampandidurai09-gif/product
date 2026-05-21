import os
import asyncio
from app.core.database import get_pool, init_pool

SCHEMA_PATH = os.path.join(os.path.dirname(__file__), "..", "db", "schema")

# Explicit execution order to respect foreign key dependencies
SQL_FILES_ORDER = [
    "product.sql",
]


async def init_db():
    await init_pool()  # ensure pool is ready before acquiring

    async with get_pool().acquire() as conn:
        async with conn.transaction():
            for file in SQL_FILES_ORDER:
                path = os.path.join(SCHEMA_PATH, file)
                print(f"🚀 Applying schema: {file} - init_db.py:20")
                with open(path, "r", encoding="utf-8") as f:
                    sql = f.read()
                    for statement in sql.split(";"):
                        stmt = statement.strip()
                        if stmt:
                            await conn.execute(stmt)

        print("✅ All tables created successfully. - init_db.py:28")


if __name__ == "__main__":
    asyncio.run(init_db())