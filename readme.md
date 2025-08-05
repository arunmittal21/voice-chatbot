# Voice Chatbot with FastAPI and WebSockets

## Setup

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Run the backend

```bash
uvicorn backend.main:app --reload
```

## Run frontend
Open `frontend/index.html` in a browser.

Ensure mic access is allowed. Ask anything — it will transcribe, respond via LLM, and speak it back.
