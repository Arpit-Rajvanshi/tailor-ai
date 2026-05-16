from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

from backend.config.settings import settings
from backend.models.schemas import ChatRequest, ChatResponse, SearchRequest, SearchResponse, FileResult
from backend.agents.chat_agent import chat_with_agent
from backend.services.google_drive import drive_service
from backend.utils.helpers import setup_logger

logger = setup_logger(__name__)

app = FastAPI(
    title="TailorTalk AI Backend",
    description="Backend API for Google Drive File Discovery Assistant",
    version="1.0.0"
)

# CORS configuration to allow Streamlit to access the API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify the exact domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "ok", "app": settings.app_name}

@app.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    """
    Main conversational endpoint. 
    Processes user input via LangChain Agent and returns AI text reply + associated files.
    """
    logger.info(f"Received chat request for session {request.session_id}: {request.message}")
    
    reply, files_data = chat_with_agent(request.session_id, request.message)
    
    # Parse dicts back into Pydantic models for validation
    files = [FileResult(**f) for f in files_data]
    
    return ChatResponse(reply=reply, files=files)

@app.post("/search", response_model=SearchResponse)
async def search_endpoint(request: SearchRequest):
    """
    Direct search endpoint (bypasses Agent for raw Drive API queries).
    """
    try:
        results = drive_service.search_files(request.query)
        return SearchResponse(files=results, total_found=len(results))
    except Exception as e:
        logger.error(f"Search API error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    uvicorn.run("backend.main:app", host=settings.backend_host, port=settings.backend_port, reload=True)
