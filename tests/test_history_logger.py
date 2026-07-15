import os

from app.services.history_logger import save_history


def test_history_logger():

    save_history(
        "AI Event",
        ["Python"],
        ["Artificial Intelligence"],
        ["Hello"]
    )

    assert os.path.exists("history.json")