from langchain_community.tools import DuckDuckGoSearchRun
from config import config

def search_sports_news(sport: str, max_results: int = 3) -> str:
    """
    Performs a web search to fetch the latest news, records, and events for a given sport.
    """
    try:
        if config.SEARCH_PROVIDER == "tavily" and config.TAVILY_API_KEY:
            # Fallback to Tavily if requested and key is present
            from langchain_community.tools.tavily_search import TavilySearchResults
            tavily_search = TavilySearchResults(max_results=max_results)
            return tavily_search.invoke(f"latest news records events in {sport}")
        else:
            # Default to DuckDuckGo (Free, no API key required)
            search = DuckDuckGoSearchRun()
            # Wrap query to target sports facts
            query = f"latest {sport} sports records, championships, and winners"
            return search.invoke(query)
    except Exception as e:
        print(f"Web search failed: {e}")
        return ""
