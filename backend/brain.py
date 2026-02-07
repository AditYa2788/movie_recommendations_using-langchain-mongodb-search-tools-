# brain.py
from langchain_google_genai import ChatGoogleGenerativeAI
import os

# 1. Setup the Model
# Get API key from environment variable instead of hardcoding it
google_api_key = os.getenv("GOOGLE_API_KEY")
if not google_api_key:
    raise ValueError("GOOGLE_API_KEY environment variable is not set!")

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", google_api_key=google_api_key)

def get_movie_recommendation(user_query):
    # 2. Ask the model directly
    # We are NOT using tools yet. Just asking the AI's brain.
    prompt = f"User wants movie recommendations based on: {user_query}. Give 5 names."
    response = llm.invoke(prompt)
    
    # 3. Return the text content
    return response.content