# TailorTalk AI

TailorTalk AI is a production-grade, intelligent file discovery assistant for Google Drive. It leverages a custom LangChain agent and Gemini 2.5 Flash to translate natural language queries into precise Google Drive API searches, providing a seamless conversational interface for asset triangulation.

## Features

- **Conversational Asset Discovery**: Find any file in your Google Drive using natural language.
- **The Luminal Void UI**: A high-fidelity, glassmorphism-inspired design system with neon accents.
- **Intelligent Triangulation**: AI-powered relevance scoring and metadata extraction for every result.
- **SaaS Analytics Dashboard**: Real-time monitoring of uplink status, system latency, and index confidence.
- **FastAPI Backend**: Robust, scalable API handling agent orchestration and tool execution.

## Tech Stack

- **Frontend**: Streamlit with custom CSS (The Luminal Void system)
- **Backend**: FastAPI
- **LLM**: Gemini 2.5 Flash
- **Agent Framework**: LangChain / LangGraph
- **Discovery Tooling**: Google Drive API v3

## Deployment

### Backend (Railway/Render)
The backend is a FastAPI application. Ensure the following environment variables are set:
- `GEMINI_API_KEY`: Your Google Gemini API key.
- `GOOGLE_APPLICATION_CREDENTIALS`: Path to your Google Service Account JSON.
- `DRIVE_SHARED_FOLDER_ID`: The ID of the Google Drive folder to index.

### Frontend (Streamlit Cloud/Render)
The frontend connects to the FastAPI backend. Set the `API_BASE_URL` to point to your deployed backend.

## Local Setup

1. **Clone the repository**:
   ```bash
   git clone https://github.com/yourusername/tailortalk-ai.git
   cd tailortalk-ai
   ```

2. **Backend Setup**:
   ```bash
   cd backend
   pip install -r requirements.txt
   python -m uvicorn main:app --host 0.0.0.0 --port 8000
   ```

3. **Frontend Setup**:
   ```bash
   cd frontend
   pip install -r requirements.txt
   streamlit run app.py
   ```

## License
MIT License
