import json
import os
from datetime import datetime

FEEDBACK_FILE = "feedback.json"


def save_feedback(conversation, rating):
    feedback = []

    if os.path.exists(FEEDBACK_FILE):
        with open(FEEDBACK_FILE, "r") as file:
            feedback = json.load(file)

    feedback.append({
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "conversation": conversation,
        "rating": rating
    })

    with open(FEEDBACK_FILE, "w") as file:
        json.dump(feedback, file, indent=4)

        