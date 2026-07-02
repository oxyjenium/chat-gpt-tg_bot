from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine

from src.config import cfg
from src.database.models import Base


engine = create_async_engine(
    cfg.DATABASE_URL,
    future=True
)


async_session = async_sessionmaker(engine)


async def create_tables():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


async def close_db():
    await engine.dispose()
