from fastapi import FastAPI

from app.routers.chats import router as chats_router
from app.core.logger import get_logger

app = FastAPI()
app.include_router(chats_router)
logger = get_logger(__name__)


@app.on_event("startup")
async def startup():
    logger.info("Starting up...")


@app.on_event("shutdown")
async def shutdown():
    logger.info("Shutting down...")