from pydantic import Field, BaseModel, field_validator
from datetime import datetime

class ChatCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)

    @field_validator('title')
    def title_validator(cls, value: str):
        return value.strip()

class ChatResponse(BaseModel):
    id: int
    title: str
    created_at: datetime

    class Config:
        from_attributes = True
