from app.services.topic_generator import generate_conversation


def test_generate_conversation():

    conversations = generate_conversation(
        "AI for Sustainable Cities",
        ["Climate Change"],
        ["Artificial Intelligence", "Sustainability"]
    )

    assert isinstance(conversations, list)
    assert len(conversations) == 3