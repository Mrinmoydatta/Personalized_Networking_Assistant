from pydantic import BaseModel
from typing import List


class EventRequest(BaseModel):
    event_description: str
    interests: List[str]


class ThemeResponse(BaseModel):
    themes: List[str]


class ConversationRequest(BaseModel):
    event_description: str
    interests: List[str]


class ConversationResponse(BaseModel):
    conversation_starters: List[str]


class FactCheckRequest(BaseModel):
    topic: str


class FactCheckResponse(BaseModel):
    topic: str
    summary: str


class FeedbackRequest(BaseModel):
    conversation: str
    rating: str