from config import config

def get_llm():
    """Initializes and returns the selected LLM based on configuration."""
    if config.LLM_PROVIDER == "openai":
        from langchain_openai import ChatOpenAI
        if not config.OPENAI_API_KEY:
            raise ValueError("OPENAI_API_KEY is not set in environment.")
        return ChatOpenAI(temperature=0.7, model="gpt-4o-mini", api_key=config.OPENAI_API_KEY)
    
    elif config.LLM_PROVIDER == "gemini":
        from langchain_google_genai import ChatGoogleGenerativeAI
        if not config.GOOGLE_API_KEY:
            raise ValueError("GOOGLE_API_KEY is not set in environment.")
        return ChatGoogleGenerativeAI(temperature=0.7, model="gemini-1.5-flash", google_api_key=config.GOOGLE_API_KEY)
    
    else:
        raise ValueError(f"Unsupported LLM Provider: {config.LLM_PROVIDER}")
