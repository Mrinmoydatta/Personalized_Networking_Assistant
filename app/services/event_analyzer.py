# from typing import List


# def extract_themes(event_description: str, interests: List[str]) -> List[str]:
#     """
#     Temporary version.
#     Later we'll replace this with DistilBERT.
#     """

#     text = (event_description + " " + " ".join(interests)).lower()

#     keywords = {
#         "ai": "Artificial Intelligence",
#         "artificial intelligence": "Artificial Intelligence",
#         "machine learning": "Machine Learning",
#         "healthcare": "Healthcare",
#         "blockchain": "Blockchain",
#         "finance": "Finance",
#         "climate": "Climate Change",
#         "sustainability": "Sustainability",
#         "urban": "Urban Planning",
#         "education": "Education",
#         "robotics": "Robotics",
#         "cloud": "Cloud Computing",
#     }

#     themes = []

#     for keyword, theme in keywords.items():
#         if keyword in text and theme not in themes:
#             themes.append(theme)

#     if not themes:
#         themes.append("General Networking")

#     return themes








from transformers import pipeline

# Load the model only once when the server starts
classifier = pipeline(
    "zero-shot-classification",
    model="facebook/bart-large-mnli"
)

CANDIDATE_LABELS = [
    "Artificial Intelligence",
    "Machine Learning",
    "Climate Change",
    "Sustainability",
    "Urban Planning",
    "Healthcare",
    "Blockchain",
    "Cloud Computing",
    "Cybersecurity",
    "Finance",
    "Education",
    "Robotics"
]


def extract_themes(event_description, interests):
    text = event_description + ". Interests: " + ", ".join(interests)

    result = classifier(
        text,
        candidate_labels=CANDIDATE_LABELS,
        multi_label=True
    )

    themes = []

    for label, score in zip(result["labels"], result["scores"]):
        if score >= 0.40:
            themes.append(label)

    if not themes:
        themes.append("General Networking")

    return themes


