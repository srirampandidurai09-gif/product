from fastapi import FastAPI
from contextlib import asynccontextmanager

from fastapi.staticfiles import StaticFiles

from app.routes.product_router import router as product_router

from app.core.database import init_pool, close_pool
from app.core.init_db import init_db


@asynccontextmanager
async def lifespan(app: FastAPI):

    print("🚀 Starting app... - main.py:15")

    await init_pool()

    print("✅ Database pool connected - main.py:19")

    await init_db()

    yield

    print("🛑 Closing database pool - main.py:25")

    await close_pool()


app = FastAPI(
    title="Product Listing Service",
    version="1.0.0",
    lifespan=lifespan
)

app.mount(
    "/media",
    StaticFiles(directory="media"),
    name="media"
)
app.include_router(product_router)


@app.get("/")
async def root():
    return {
        "message": "Product Service is running 🚀"
    }