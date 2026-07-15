import os

from app.services.feedback_logger import save_feedback


def test_feedback_logger():

    save_feedback(
        "Hello",
        "thumbs_up"
    )

    assert os.path.exists("feedback.json")