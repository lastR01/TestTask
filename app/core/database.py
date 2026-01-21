from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker

from app.core.base import Base
from app.core.config import settings

engine = create_async_engine(settings.database_url)
async_session = async_sessionmaker(engine, expire_on_commit=False)

async def get_db():
    async with async_session() as session:
        try:
            yield session
        except Exception:
            await session.rollback()
            raise

