import json
import os
from datetime import datetime

HISTORY_FILE = "history.json"


def save_history(event_description, interests, themes, conversations):
    history = []

    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "r") as file:
            history = json.load(file)

    history.append({
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "event_description": event_description,
        "interests": interests,
        "themes": themes,
        "conversation_starters": conversations
    })

    with open(HISTORY_FILE, "w") as file:
        json.dump(history, file, indent=4)