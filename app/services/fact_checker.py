import wikipediaapi

wiki = wikipediaapi.Wikipedia(
    language="en",
    user_agent="PersonalizedNetworkingAssistant/1.0"
)


def verify_topic(topic: str):
    page = wiki.page(topic)

    if page.exists():
        return {
            "topic": topic,
            "summary": page.summary[:600]
        }

    return {
        "topic": topic,
        "summary": "No reliable Wikipedia article found."
    }