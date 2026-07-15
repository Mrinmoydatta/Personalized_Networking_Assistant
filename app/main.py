import logging

from fastapi import FastAPI

from app.routes.analyze import router as analyze_router
from app.routes.conversation import router as conversation_router
from app.routes.fact_check import router as fact_router
from app.routes.feedback import router as feedback_router

# --------------------------------------------------
# Logging Configuration
# --------------------------------------------------

logging.basicConfig(
    filename="logs/app.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger(__name__)

# --------------------------------------------------
# FastAPI Application
# --------------------------------------------------

app = FastAPI(
    title="Personalized Networking Assistant API",
    description="""
AI-powered backend that helps users prepare for networking events.

## Features

- 🤖 Event Theme Extraction using DistilBERT
- 💬 AI Conversation Starter Generation using GPT-2
- 📖 Wikipedia Fact Verification
- 📝 Conversation History Logging
- 👍 User Feedback Collection
- ⚡ FastAPI REST APIs
""",
    version="1.0.0",
    contact={
        "name": "Mrinmoy Datta"
    },
    license_info={
        "name": "MIT"
    }
)

# --------------------------------------------------
# Register Routes
# --------------------------------------------------

app.include_router(analyze_router)
app.include_router(conversation_router)
app.include_router(fact_router)
app.include_router(feedback_router)

# --------------------------------------------------
# Startup Event
# --------------------------------------------------

@app.on_event("startup")
async def startup_event():
    logger.info("Personalized Networking Assistant API Started")

# --------------------------------------------------
# Shutdown Event
# --------------------------------------------------

@app.on_event("shutdown")
async def shutdown_event():
    logger.info("Application Shut Down")

# --------------------------------------------------
# Home Route
# --------------------------------------------------

@app.get("/", tags=["General"])
def home():

    logger.info("Home endpoint accessed")

    return {
        "message": "Welcome to Personalized Networking Assistant API!"
    }

# --------------------------------------------------
# Health Check
# --------------------------------------------------

@app.get("/health", tags=["General"])
def health():

    logger.info("Health endpoint accessed")

    return {
        "status": "Running Successfully"
    }