from pydantic import BaseModel, field_validator
from datetime import datetime
from typing import Optional

class EventBase(BaseModel):
    title: str
    description: str
    location: str
    date: datetime
    category: Optional[str] = "Загальне"

    @field_validator('date')
    @classmethod
    def check_future_date(cls, v):
        if v.replace(tzinfo=None) < datetime.now():
            raise ValueError('Дата не може бути в минулому')
        return v

class EventCreate(EventBase):
    pass

class EventResponse(EventBase):
    id: int
    class Config:
        from_attributes = True
