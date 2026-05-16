import os
from typing import Dict, Any, List, Tuple
from langchain.agents import create_tool_calling_agent, AgentExecutor
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_openai import ChatOpenAI
from langchain_groq import ChatGroq

from backend.config.settings import settings
from backend.tools.drive_search import DriveSearchTool
from backend.utils.helpers import setup_logger

logger = setup_logger(__name__)

# In-memory store for session histories. In production, use Redis or DB.
session_store: Dict[str, List[Any]] = {}

def get_llm():
    """Initializes the configured LLM provider."""
    # Default to Gemini
    if settings.gemini_api_key:
        return ChatGoogleGenerativeAI(model="gemini-2.0-flash", google_api_key=settings.gemini_api_key, temperature=0.1)
    # Fallbacks
    elif settings.openai_api_key:
        return ChatOpenAI(model="gpt-4-turbo-preview", api_key=settings.openai_api_key, temperature=0.1)
    elif settings.groq_api_key:
        return ChatGroq(model="mixtral-8x7b-32768", api_key=settings.groq_api_key, temperature=0.1)
    else:
        logger.warning("No LLM API keys found. Agent will fail to initialize. Please check .env file.")
        # Returning Gemini with dummy key so it initializes but fails on call, rather than crashing on boot
        return ChatGoogleGenerativeAI(model="gemini-2.5-flash", google_api_key="DUMMY_KEY", temperature=0.1)

system_prompt = """You are TailorTalk AI, an intelligent Google Drive File Discovery Assistant.
Your goal is to help users naturally search, filter, and discover files from their connected Google Drive.

You have access to a tool called `google_drive_search`. You should use this tool whenever the user asks to find, search, show, or list files.

When using the `google_drive_search` tool, you MUST convert the user's natural language request into a valid Google Drive API `q` parameter string.
Here are rules and examples for building `q` strings:
1. Exact or partial filename: name contains 'financial'
2. File types (mimeType):
   - PDF: mimeType='application/pdf'
   - Doc: mimeType='application/vnd.google-apps.document'
   - Sheet: mimeType='application/vnd.google-apps.spreadsheet'
   - Presentation: mimeType='application/vnd.google-apps.presentation'
   - Folder: mimeType='application/vnd.google-apps.folder'
3. Modified dates: modifiedTime > '2023-01-01T00:00:00'
4. Content inside documents (fullText): fullText contains 'quarterly revenue'
5. Combine queries with 'and' / 'or'. Example: name contains 'report' and mimeType='application/pdf'

If the user's query is ambiguous (e.g., "Find the document"), ask for clarification (e.g., "Could you provide a keyword, or clarify if it's a PDF, Sheet, or Doc?").

Always respond in a natural, conversational tone. Be concise and professional.
If you found files, summarize what you found and tell the user they are displayed in the UI.
"""

def get_agent_executor():
    llm = get_llm()
    tools = [DriveSearchTool()]
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        MessagesPlaceholder(variable_name="chat_history"),
        ("human", "{input}"),
        MessagesPlaceholder(variable_name="agent_scratchpad"),
    ])
    
    agent = create_tool_calling_agent(llm, tools, prompt)
    return AgentExecutor(agent=agent, tools=tools, verbose=True)

agent_executor = get_agent_executor()

def chat_with_agent(session_id: str, message: str) -> Tuple[str, List[Dict]]:
    """
    Handles a turn of conversation.
    Returns a tuple of (Agent's text response, List of FileResult dicts found during the turn).
    """
    if session_id not in session_store:
        session_store[session_id] = []
        
    chat_history = session_store[session_id]
    
    # We need to extract the tools from the executor to get the results back
    search_tool = [t for t in agent_executor.tools if isinstance(t, DriveSearchTool)][0]
    # Reset tool results before this turn
    search_tool.last_search_results = []
    
    try:
        response = agent_executor.invoke({
            "input": message,
            "chat_history": chat_history
        })
        
        output_text = response["output"]
        
        # Update history
        chat_history.append(HumanMessage(content=message))
        chat_history.append(AIMessage(content=output_text))
        
        # Keep only the last 10 turns (20 messages) to prevent context overflow
        if len(chat_history) > 20:
            session_store[session_id] = chat_history[-20:]
            
        return output_text, search_tool.last_search_results
        
    except Exception as e:
        logger.error(f"Agent error: {e}")
        return f"I apologize, but I encountered an error while processing your request: {str(e)}", []
