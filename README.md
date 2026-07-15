# 🤝 Personalized Networking Assistant

An AI-powered web application that helps users prepare for professional networking events by generating intelligent conversation starters, extracting event themes, verifying facts, and storing conversation history.

---

## 📌 Features

- 🎯 Event Theme Extraction using DistilBERT
- 💬 AI Conversation Starter Generation using GPT-2
- 📖 Wikipedia Fact Verification
- 📝 Conversation History Management
- 👍 User Feedback Collection
- ⚡ FastAPI REST API
- 🎨 Interactive Streamlit Interface
- 🧪 Unit Testing using Pytest

---

## 🏗️ System Architecture

```
                Streamlit Frontend
                       │
                       ▼
                 FastAPI Backend
          ┌────────────┼────────────┐
          ▼            ▼            ▼
   DistilBERT      GPT-2       Wikipedia API
          │            │
          └──────┬─────┘
                 ▼
          JSON Data Storage
      (History & Feedback)
```

---

## 🛠️ Tech Stack

### Frontend

- Streamlit

### Backend

- FastAPI

### AI Models

- DistilBERT
- GPT-2

### Database

- JSON Files

### APIs

- Wikipedia API

### Testing

- Pytest

### Programming Language

- Python 3.12

---

## 📂 Project Structure

```
PersonalizedNetworkingAssistant/
│
├── app/
│   ├── main.py
│   ├── routes/
│   ├── services/
│   └── models/
│
├── frontend/
│   └── streamlit_app.py
│
├── tests/
│
├── logs/
│
├── history.json
├── feedback.json
├── requirements.txt
├── pytest.ini
├── .env
├── .gitignore
└── README.md
```

---

## 🚀 Installation

### Clone Repository

```bash
git clone <repository-url>
cd PersonalizedNetworkingAssistant
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows

```bash
venv\Scripts\activate
```

Linux/macOS

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run Backend

```bash
uvicorn app.main:app --reload
```

Backend

```
http://127.0.0.1:8000
```

Swagger

```
http://127.0.0.1:8000/docs
```

---

## ▶️ Run Frontend

```bash
streamlit run frontend/streamlit_app.py
```

Frontend

```
http://localhost:8501
```

---

## 📡 API Endpoints

| Method | Endpoint | Description |
|---------|----------|-------------|
| POST | /analyze-event | Analyze event themes |
| POST | /generate-conversation | Generate networking conversation starters |
| POST | /fact-check | Verify topic using Wikipedia |
| POST | /feedback | Save user feedback |
| GET | /health | Health Check |

---

## 🧪 Testing

Run all tests

```bash
pytest
```

Current Status

```
5 Tests Passed
```

---

## 📸 Screenshots

Add screenshots here after running the project.

Suggested screenshots:

- Streamlit Home
- Conversation Generator
- Fact Checker
- History
- Feedback
- Swagger UI

---

## 🚀 Future Enhancements

- Google Gemini Integration
- User Authentication
- PostgreSQL Database
- Cloud Deployment
- Personalized AI Recommendations
- Multi-language Support

---

## 👨‍💻 Author

**Mrinmoy Datta**

B.Tech Computer Science Engineering

Aditya University
