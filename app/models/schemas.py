from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional, List


class UserCreate(BaseModel):
    phone_number: str
    name: Optional[str] = None


class UserUpdate(BaseModel):
    name: Optional[str] = None
    current_day: Optional[int] = None
    status: Optional[str] = None


class User(BaseModel):
    id: str
    phone_number: str
    name: Optional[str] = None
    current_day: int = 1
    status: str = "active"  # active, paused, completed
    enrolled_at: datetime
    last_message_at: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class TopicCompletion(BaseModel):
    id: str
    user_id: str
    topic_id: int
    day: int
    completed: bool = False
    completed_at: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class DailyProgress(BaseModel):
    id: str
    user_id: str
    day: int
    topic_1_id: int
    topic_2_id: int
    topic_1_completed: bool = False
    topic_2_completed: bool = False
    message_sent_at: datetime
    follow_up_sent_at: Optional[datetime] = None
    user_response: Optional[str] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class MessageLog(BaseModel):
    id: str
    user_id: str
    message_type: str  # incoming, outgoing
    message_body: str
    direction: str  # sent, received
    created_at: datetime

    class Config:
        from_attributes = True