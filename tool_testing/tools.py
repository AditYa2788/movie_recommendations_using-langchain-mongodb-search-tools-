import json
import os
from dotenv import load_dotenv
from langchain_core.tools import tool
from tavily import TavilyClient

load_dotenv()

@tool
def get_upcoming_movies_by_genre(genre: str) -> str:
    """
    Search for upcoming movies by genre using web search.
    
    Args:
        genre: Movie genre (e.g., "action", "drama", "thriller")
        
    Returns:
        JSON string with upcoming movies in that genre
    """
    api_key = os.getenv("TAVILY_API_KEY")
    if not api_key:
        return json.dumps({"success": False, "error": "TAVILY_API_KEY not found"})
    
    try:
        client = TavilyClient(api_key=api_key)
        
        # Search for upcoming movies in the genre
        search_query = f"upcoming {genre} movies 2026 2027"
        results = client.search(search_query, max_results=5)
        
        return json.dumps({
            "success": True,
            "genre": genre,
            "search_query": search_query,
            "movies": results["results"]
        })
    except Exception as e:
        return json.dumps({"success": False, "error": str(e)})
