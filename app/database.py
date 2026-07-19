from fastapi import Depends
from sqlalchemy.ext.asyncio import (create_async_engine,
                                    async_sessionmaker)
import os
from typing import Annotated

DATABASE_URL = os.environ.get("DATABASE_URL")

engine = create_async_engine(DATABASE_URL, echo=False)
AsyncSession = async_sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)

async def get_async_session():
    async with AsyncSession() as session:
        yield session

SessionDep = Annotated[AsyncSession, Depends(get_async_session)]

