import logging

from fastapi import APIRouter, HTTPException

from app.models.schemas import EventRequest, ThemeResponse
from app.services.event_analyzer import extract_themes

router = APIRouter()

logger = logging.getLogger(__name__)


@router.post(
    "/analyze-event",
    response_model=ThemeResponse,
    tags=["Event Analysis"]
)
def analyze_event(request: EventRequest):

    try:

        logger.info(
            f"Analyzing event: {request.event_description}"
        )

        themes = extract_themes(
            request.event_description,
            request.interests
        )

        logger.info("Event analyzed successfully.")

        return ThemeResponse(
            themes=themes
        )

    except Exception as e:

        logger.exception("Error while analyzing event.")

        raise HTTPException(
            status_code=500,
            detail=f"Internal Server Error: {str(e)}"
        )