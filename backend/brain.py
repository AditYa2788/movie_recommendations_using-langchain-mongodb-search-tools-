# brain.py
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.tools import tool
from tavily import TavilyClient
import os
import json
from dotenv import load_dotenv

load_dotenv()

# 1. Setup the Model
google_api_key = os.getenv("GOOGLE_API_KEY")
if not google_api_key:
    raise ValueError("GOOGLE_API_KEY environment variable is not set!")

llm = ChatGoogleGenerativeAI(model="gemini-2.0-flash", google_api_key=google_api_key)

# 2. Define the tool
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
        search_query = f"upcoming {genre} movies 2025 2026"
        results = client.search(search_query, max_results=5)
        
        return json.dumps({
            "success": True,
            "genre": genre,
            "search_query": search_query,
            "movies": results["results"]
        })
    except Exception as e:
        return json.dumps({"success": False, "error": str(e)})

def get_movie_recommendation(user_query):
    """
    Get movie recommendations based on user query using tools.
    """
    # Step 1: Ask LLM what genre the user is asking about
    genre_prompt = f"Based on: '{user_query}', what movie genre is the user interested in? Answer with just one word - the genre name."
    genre_response = llm.invoke(genre_prompt)
    genre = str(genre_response.content).strip().lower()
    
    # Step 2: Call the tool to get real upcoming movies
    tool_result = get_upcoming_movies_by_genre.invoke({"genre": genre})
    
    # Step 3: Ask LLM to format the results nicely
    format_prompt = f"Based on this movie data: {tool_result}, provide a SHORT (2-3 sentences) summary of upcoming {genre} movies. Be concise. Do NOT use asterisks."
    final_response = llm.invoke(format_prompt)
    
    return str(final_response.content)