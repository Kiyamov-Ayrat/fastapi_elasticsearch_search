from contextlib import asynccontextmanager

from fastapi import FastAPI
import uvicorn
import asyncio
from app.elastic import create_index, load_data, es_client
from app.database import engine
from app.models import Base
from app.routers import documents

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Создаем таблицы
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    # Ждем Elasticsearch
    for attempt in range(10):
        try:
            await create_index()
            print("Index created successfully!")
            break
        except Exception as e:
            print(f"ES not ready, attempt {attempt + 1}/10: {e}")
            await asyncio.sleep(5)

    await load_data()

    yield

    await es_client.close()
app = FastAPI(lifespan=lifespan)

@app.get("/")
async def info():
    return {"message": "Hello World"}

app.include_router(documents.router)


if __name__ == "__main__":
    uvicorn.run("app.main:app", host="localhost", port=8000, reload=True)
