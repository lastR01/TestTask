from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.logger import get_logger
from app.core.database import get_db
from app.schemas.chat import ChatCreate, ChatResponse
from app.schemas.message import MessageCreate, MessageResponse
from app.repository.chat_repository import ChatRepository
from app.repository.message_repository import MessageRepository
from app.services.chat_service import ChatService

logger = get_logger(__name__)
router = APIRouter(prefix='/chats', tags=['chats'])


@router.post("", response_model=ChatResponse)
async def create_chat(data: ChatCreate, db: AsyncSession = Depends(get_db)):
    logger.info(f"Create chat: {data.title}")
    service = ChatService(
        ChatRepository(db),
        MessageRepository(db),
    )
    return await service.create_chat(data.title)


@router.post("/{chat_id}/messages", response_model=MessageResponse)
async def add_message(chat_id: int, data: MessageCreate, db: AsyncSession = Depends(get_db)):
    service = ChatService(
        ChatRepository(db),
        MessageRepository(db),
    )
    return await service.add_message(chat_id, data.text)


@router.get("/{chat_id}")
async def get_chat(chat_id: int, limit: int = Query(ge=1, le=100, default=20), db: AsyncSession = Depends(get_db)):
    service = ChatService(
        ChatRepository(db),
        MessageRepository(db),
    )
    chat, messages = await service.get_chat(chat_id, limit)
    return {
        'chat': chat,
        'message': messages
    }


@router.delete("/{chat_id}")
async def delete_chat(chat_id: int, db: AsyncSession = Depends(get_db)):
    logger.info(f"Delete chat: {chat_id}")
    service = ChatService(
        ChatRepository(db),
        MessageRepository(db),
    )
    return await service.delete_chat(chat_id)
