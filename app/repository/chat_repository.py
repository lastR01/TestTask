from datetime import datetime
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.chat import Chat


class ChatRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create(self, title: str) -> Chat:
        chat = Chat(title=title, created_at=datetime.utcnow())
        self.db.add(chat)
        await self.db.commit()
        await self.db.refresh(chat)
        return chat

    async def get(self, chat_id: int) -> Chat | None:
        return await self.db.get(Chat, chat_id)

    async def delete(self, chat: Chat) -> None:
        await self.db.delete(chat)
        await self.db.commit()
