import logging

from fastapi import APIRouter, HTTPException

from app.models.schemas import FeedbackRequest
from app.services.feedback_logger import save_feedback

router = APIRouter()

logger = logging.getLogger(__name__)


@router.post(
    "/feedback",
    tags=["Feedback"]
)
def feedback(request: FeedbackRequest):

    try:

        logger.info(
            f"Feedback received: {request.rating}"
        )

        save_feedback(
            request.conversation,
            request.rating
        )

        logger.info("Feedback saved successfully.")

        return {
            "message": "Feedback saved successfully!"
        }

    except Exception as e:

        logger.exception("Error while saving feedback.")

        raise HTTPException(
            status_code=500,
            detail=f"Internal Server Error: {str(e)}"
        )