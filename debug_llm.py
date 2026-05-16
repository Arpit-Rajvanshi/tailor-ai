from langchain_google_genai import ChatGoogleGenerativeAI
import os
from dotenv import load_dotenv

load_dotenv()

llm = ChatGoogleGenerativeAI(model="gemini-1.5-pro", google_api_key=os.getenv("GEMINI_API_KEY"))
print(f"Has bind_tools: {hasattr(llm, 'bind_tools')}")
try:
    print(f"Type of bind_tools: {type(llm.bind_tools)}")
except Exception as e:
    print(f"Error accessing bind_tools: {e}")
