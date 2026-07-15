import streamlit as st
import requests
import json

# -----------------------------
# Session State
# -----------------------------
if "conversation_starters" not in st.session_state:
    st.session_state.conversation_starters = []

from dotenv import load_dotenv
import os

load_dotenv()

API_URL = os.getenv("API_URL")

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Personalized Networking Assistant",
    page_icon="🤝",
    layout="wide"
)

# -----------------------------
# Sidebar
# -----------------------------
with st.sidebar:

    st.title("🤝 Networking Assistant")

    st.markdown(
        """
This AI-powered assistant helps users prepare for networking events.

### Features

- 🤖 AI Theme Extraction
- 💬 Conversation Starter Generation
- 📖 Wikipedia Fact Checking
- 📝 Conversation History
- 👍 Feedback Collection
"""
    )

    st.markdown("---")

    st.success("Backend : FastAPI")
    st.success("Frontend : Streamlit")
    st.success("Models : DistilBERT + GPT-2")

    st.markdown("---")

    st.info("Google Cloud Generative AI Internship Project")

# -----------------------------
# Main Title
# -----------------------------
st.title("🤝 Personalized Networking Assistant")

tab1, tab2, tab3, tab4 = st.tabs(
    [
        "💬 Conversation Generator",
        "📖 Fact Checker",
        "📝 History",
        "👍 Feedback"
    ]
)

# =====================================================
# Conversation Generator
# =====================================================

with tab1:

    st.subheader("Generate Professional Networking Starters")

    event_description = st.text_area(
        "📅 Event Description",
        placeholder="Example: AI for Sustainable Cities"
    )

    interests = st.text_input(
        "🎯 Interests (comma separated)",
        placeholder="AI, Climate Change, Urban Planning"
    )

    if st.button("🚀 Generate Conversation Starters", use_container_width=True):

        if event_description.strip() == "":
            st.warning("Please enter an event description.")

        elif interests.strip() == "":
            st.warning("Please enter at least one interest.")

        else:

            payload = {
                "event_description": event_description,
                "interests": [
                    x.strip()
                    for x in interests.split(",")
                    if x.strip()
                ]
            }

            with st.spinner("Generating conversation starters..."):

                response = requests.post(
                    f"{API_URL}/generate-conversation",
                    json=payload
                )

            if response.status_code == 200:

                data = response.json()

                st.session_state.conversation_starters = data["conversation_starters"]

            else:

                st.error("Unable to generate conversation starters.")

    if st.session_state.conversation_starters:

        st.metric(
            "Conversation Starters Generated",
            len(st.session_state.conversation_starters)
        )

        st.success("Conversation Starters")

        for i, starter in enumerate(
                st.session_state.conversation_starters,
                start=1):

            with st.container(border=True):

                st.markdown(f"### 💬 Starter {i}")

                st.write(starter)

                col1, col2 = st.columns(2)

                with col1:

                    if st.button(
                            "👍 Helpful",
                            key=f"up_{i}",
                            use_container_width=True):

                        requests.post(
                            f"{API_URL}/feedback",
                            json={
                                "conversation": starter,
                                "rating": "thumbs_up"
                            }
                        )

                        st.toast("👍 Feedback Saved!")

                with col2:

                    if st.button(
                            "👎 Not Helpful",
                            key=f"down_{i}",
                            use_container_width=True):

                        requests.post(
                            f"{API_URL}/feedback",
                            json={
                                "conversation": starter,
                                "rating": "thumbs_down"
                            }
                        )

                        st.toast("👎 Feedback Saved!")

# =====================================================
# Fact Checker
# =====================================================

with tab2:

    st.subheader("Wikipedia Fact Checker")

    topic = st.text_input(
        "Enter Topic",
        placeholder="Example: Blockchain"
    )

    if st.button("🔍 Verify Fact", use_container_width=True):

        if topic.strip() == "":

            st.warning("Please enter a topic.")

        else:

            with st.spinner("Searching Wikipedia..."):

                response = requests.post(
                    f"{API_URL}/fact-check",
                    json={
                        "topic": topic
                    }
                )

            if response.status_code == 200:

                result = response.json()

                st.success(f"Topic : {result['topic']}")

                with st.container(border=True):

                    st.write(result["summary"])

            else:

                st.error("Unable to fetch information.")

# =====================================================
# History
# =====================================================

with tab3:

    st.subheader("Conversation History")

    try:

        with open("history.json") as file:

            history = json.load(file)

        if len(history) == 0:

            st.info("No history available.")

        for item in reversed(history):

            with st.container(border=True):

                st.write(f"### 📅 {item['timestamp']}")

                st.write(f"**Event:** {item['event_description']}")

                st.write("### 🎯 Themes")

                for theme in item["themes"]:
                    st.success(theme)

                st.write("### 💬 Conversation Starters")

                for c in item["conversation_starters"]:
                    st.info(c)

    except:

        st.info("No history available.")

# =====================================================
# Feedback
# =====================================================

with tab4:

    st.subheader("User Feedback")

    try:

        with open("feedback.json") as file:

            feedback = json.load(file)

        if len(feedback) == 0:

            st.info("No feedback available.")

        for item in reversed(feedback):

            with st.container(border=True):

                emoji = "👍" if item["rating"] == "thumbs_up" else "👎"

                st.write(f"{emoji} {item['conversation']}")

                st.caption(item["timestamp"])

    except:

        st.info("No feedback available.")

# =====================================================
# Footer
# =====================================================

st.markdown("---")

st.caption(
    "Developed using FastAPI • Streamlit • DistilBERT • GPT-2 • Wikipedia API"
)