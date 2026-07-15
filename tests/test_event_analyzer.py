from app.services.event_analyzer import extract_themes


def test_extract_themes():

    themes = extract_themes(
        "AI for Sustainable Cities",
        ["Climate Change", "Urban Planning"]
    )

    assert isinstance(themes, list)
    assert len(themes) > 0