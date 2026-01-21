from fastapi import HTTPException, Response

from app.core.logger import get_logger
from app.models.chat import Chat
from app.models.message import Message
from app.repository.chat_repository import ChatRepository
from app.repository.message_repository import MessageRepository

logger = get_logger(__name__)

class ChatService:
    def __init__(
            self,
            chat_repo: ChatRepository,
            message_repo: MessageRepository,
    ):
        self.chat_repo = chat_repo
        self.message_repo = message_repo

    async def create_chat(self, title: str) -> Chat:
        return await self.chat_repo.create(title=title)

    async def add_message(self, chat_id: int, text: str) -> Message:
        chat = await self.chat_repo.get(chat_id)
        if not chat:
            logger.warning(f"Chat {chat_id} doesn't exist (add message function).")
            raise HTTPException(status_code=404, detail="Chat not found")

        return await self.message_repo.add(chat_id=chat_id, text=text)

    async def get_chat(self, chat_id: int, limit: int):
        chat = await self.chat_repo.get(chat_id)
        if not chat:
            logger.warning(f"Chat {chat_id} doesn't exist (get chat function).")
            raise HTTPException(status_code=404, detail="Chat not found")

        messages = await self.message_repo.get(chat_id=chat_id, limit=limit)
        return chat, messages

    async def delete_chat(self, chat_id: int):
        chat = await self.chat_repo.get(chat_id)
        if not chat:
            logger.warning(f"Chat {chat_id} doesn't exist (delete chat function).")
            raise HTTPException(status_code=404, detail="Chat not found")

        await self.chat_repo.delete(chat)
        return Response(status_code=204)
