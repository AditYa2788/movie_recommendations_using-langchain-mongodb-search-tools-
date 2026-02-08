from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from tools import get_upcoming_movies_by_genre

load_dotenv()

def recommend_movies(movie_name: str):
    """
    Recommend upcoming movies based on a query movie.
    """
    llm = ChatGoogleGenerativeAI(model="gemini-2.0-flash", temperature=0)
    
    # Step 1: Ask LLM what genre is this movie
    genre_prompt = f"What is the genre of the movie '{movie_name}'? Answer with just one word - the genre name."
    genre_response = llm.invoke(genre_prompt)
    genre = str(genre_response.content).strip().lower()
    print(f"Detected genre: {genre}")
    
    # Step 2: We call the tool with that genre
    tool_result = get_upcoming_movies_by_genre.invoke({"genre": genre})
    
    # Step 3: Ask LLM to format the results nicely (but keep it SHORT)
    format_prompt = f"Based on this movie data: {tool_result}, provide a SHORT (2-3 sentences) summary of upcoming {genre} movies for someone interested in {movie_name}. Be concise. Do NOT use asterisks or markdown formatting."
    final_response = llm.invoke(format_prompt)
    return str(final_response.content)

if __name__ == "__main__":
    result = recommend_movies("The Dark Knight")
    print(result)
