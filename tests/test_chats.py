import pytest
from httpx import AsyncClient, ASGITransport

from app.main import app


@pytest.mark.asyncio
async def test_create_chat():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        response = await client.post("/chats", json={"title": "Test chat"})
        assert response.status_code == 200
        assert response.json()["title"] == "Test chat"


@pytest.mark.asyncio
async def test_create_chat_empty_title():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        response = await client.post("/chats", json={"title": ""})
        assert response.status_code == 422
