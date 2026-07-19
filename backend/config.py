import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")
    LLM_PROVIDER = os.getenv("LLM_PROVIDER", "gemini").lower()
    SEARCH_PROVIDER = os.getenv("SEARCH_PROVIDER", "duckduckgo").lower()
    
    CHROMA_DB_DIR = "./chroma_db_store"
    DATA_PATH = "./data/sample_sports_data.json"

config = Config()
