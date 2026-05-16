from pydantic import BaseModel, Field
from typing import List, Optional, Any, Dict

class Message(BaseModel):
    role: str = Field(..., description="Role of the sender: 'user' or 'ai'")
    content: str = Field(..., description="Content of the message")

class ChatRequest(BaseModel):
    message: str = Field(..., description="The user's input message")
    session_id: str = Field(default="default", description="Session ID for tracking memory")

class FileResult(BaseModel):
    id: str
    name: str
    mimeType: str
    webViewLink: str
    iconLink: Optional[str] = None
    thumbnailLink: Optional[str] = None
    modifiedTime: Optional[str] = None
    size: Optional[str] = None
    relevance_score: Optional[float] = None

class ChatResponse(BaseModel):
    reply: str
    files: List[FileResult] = []

class SearchRequest(BaseModel):
    query: str = Field(..., description="The Drive API 'q' parameter string or natural language if specified")
    is_natural_language: bool = Field(default=False)

class SearchResponse(BaseModel):
    files: List[FileResult]
    total_found: int
