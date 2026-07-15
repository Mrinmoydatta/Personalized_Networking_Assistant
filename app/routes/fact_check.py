import logging

from fastapi import APIRouter, HTTPException

from app.models.schemas import (
    FactCheckRequest,
    FactCheckResponse
)

from app.services.fact_checker import verify_topic

router = APIRouter()

logger = logging.getLogger(__name__)


@router.post(
    "/fact-check",
    response_model=FactCheckResponse,
    tags=["Fact Checker"]
)
def fact_check(request: FactCheckRequest):

    try:

        logger.info(
            f"Fact checking topic: {request.topic}"
        )

        result = verify_topic(request.topic)

        logger.info(
            f"Fact check completed for: {request.topic}"
        )

        return FactCheckResponse(**result)

    except Exception as e:

        logger.exception("Error while performing fact check.")

        raise HTTPException(
            status_code=500,
            detail=f"Internal Server Error: {str(e)}"
        )