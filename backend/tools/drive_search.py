from typing import Type, List, Dict, Any
from langchain.tools import BaseTool
from pydantic import BaseModel, Field
from backend.services.google_drive import drive_service
from backend.utils.helpers import setup_logger

logger = setup_logger(__name__)

class DriveSearchInput(BaseModel):
    query: str = Field(description="The Google Drive API 'q' parameter string. E.g., name contains 'report' and mimeType='application/pdf'")

class DriveSearchTool(BaseTool):
    name = "google_drive_search"
    description = (
        "Use this tool to search for files in Google Drive. "
        "Input MUST be a valid Google Drive API 'q' string. "
        "Examples:\n"
        "- name contains 'invoice' and mimeType='application/pdf'\n"
        "- modifiedTime > '2023-01-01T12:00:00' and fullText contains 'revenue'\n"
        "- mimeType='application/vnd.google-apps.spreadsheet'\n"
    )
    args_schema: Type[BaseModel] = DriveSearchInput
    
    # Store the actual files found in the last search
    last_search_results: List[Dict[str, Any]] = []

    def _run(self, query: str) -> str:
        """Execute the search query against Google Drive."""
        logger.info(f"DriveSearchTool invoked with query: {query}")
        try:
            results = drive_service.search_files(q_query=query, page_size=5)
            # Store the raw Pydantic models (converted to dict) to be picked up by the agent runner later
            self.last_search_results = [res.model_dump() for res in results]
            
            if not results:
                return "No files found matching the query."
            
            # Format a string response for the LLM to understand what was found
            response_str = f"Found {len(results)} files:\n"
            for i, res in enumerate(results):
                response_str += f"{i+1}. {res.name} (Type: {res.mimeType}, ID: {res.id})\n"
            
            return response_str
        except Exception as e:
            logger.error(f"DriveSearchTool error: {e}")
            return f"Error executing search: {str(e)}"

    async def _arun(self, query: str) -> str:
        """Async execution not strictly necessary as googleapiclient is sync, but wrapped."""
        return self._run(query)
