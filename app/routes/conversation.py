import logging

from fastapi import APIRouter, HTTPException

from app.models.schemas import (
    ConversationRequest,
    ConversationResponse,
)

from app.services.event_analyzer import extract_themes
from app.services.topic_generator import generate_conversation
from app.services.history_logger import save_history

router = APIRouter()

logger = logging.getLogger(__name__)


@router.post(
    "/generate-conversation",
    response_model=ConversationResponse,
    tags=["Conversation"]
)
def conversation(request: ConversationRequest):

    try:

        logger.info(
            f"Generating conversation for event: {request.event_description}"
        )

        themes = extract_themes(
            request.event_description,
            request.interests
        )

        conversations = generate_conversation(
            request.event_description,
            request.interests,
            themes
        )

        save_history(
            request.event_description,
            request.interests,
            themes,
            conversations
        )

        logger.info("Conversation generated successfully.")
        logger.info("Conversation saved to history.")

        return ConversationResponse(
            conversation_starters=conversations
        )

    except Exception as e:

        logger.exception("Error while generating conversation.")

        raise HTTPException(
            status_code=500,
            detail=f"Internal Server Error: {str(e)}"
        )