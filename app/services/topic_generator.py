from transformers import pipeline
import re

# Load GPT-2 once
generator = pipeline(
    "text-generation",
    model="gpt2"
)


def generate_conversation(event_description, interests, themes):

    prompt = f"""
You are a professional networking coach.

Generate EXACTLY 3 short professional networking conversation starters.

Event:
{event_description}

Themes:
{", ".join(themes)}

User Interests:
{", ".join(interests)}

Rules:
- Each starter should be a question.
- Maximum 20 words.
- Be natural and professional.
- Do not write explanations.
- Do not write paragraphs.
- Number the questions.

Conversation Starters:

1.
"""

    result = generator(
        prompt,
        max_new_tokens=80,
        temperature=0.65,
        top_p=0.9,
        repetition_penalty=1.2,
        do_sample=True,
        num_return_sequences=1,
        eos_token_id=50256,
        pad_token_id=50256
    )

    generated = result[0]["generated_text"]

    # Remove prompt
    generated = generated.replace(prompt, "").strip()

    # Split into lines
    raw_lines = generated.split("\n")

    conversation = []

    for line in raw_lines:

        line = line.strip()

        # Remove numbering
        line = re.sub(r'^\d+\.\s*', '', line)

        # Remove bullets
        line = line.replace("-", "").strip()

        # Ignore empty lines
        if len(line) < 15:
            continue

        # Ignore overly long text
        if len(line) > 120:
            continue

        # Ignore repeated lines
        if line not in conversation:
            conversation.append(line)

        if len(conversation) == 3:
            break

    # Fallback if GPT-2 behaves badly
    if len(conversation) < 3:

        conversation = [
            f"What inspired your interest in {themes[0]}?",
            f"How do you see {themes[1] if len(themes)>1 else themes[0]} evolving in the future?",
            "Have you worked on any projects related to this topic?"
        ]

    return conversation