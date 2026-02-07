from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from pymongo import MongoClient
import datetime
import os
from dotenv import load_dotenv

# Load environment variables from .env file FIRST, before importing brain
load_dotenv()

from brain import get_movie_recommendation

app = FastAPI()

# 2. Add this block immediately after creating 'app'
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Allows all frontend origins (for learning only)
    allow_credentials=True,
    allow_methods=["*"], # Allows all methods
    allow_headers=["*"], # Allows all headers
)

# 1. SETUP MONGODB
# Get MongoDB URI from environment variable
MONGO_URI = os.getenv("MONGO_URI")
if not MONGO_URI:
    raise ValueError("MONGO_URI environment variable is not set!")

client = MongoClient(MONGO_URI)
db = client["movie_app_db"]
collection = db["chats"]

# 2. DEFINE INPUT DATA MODEL
# This tells FastAPI: "Expect a JSON like { 'query': 'some text' }"
class ChatRequest(BaseModel):
    query: str

# 3. THE API ENDPOINT
@app.post("/chat")
def chat_endpoint(request: ChatRequest):
    # A. Call the brain
    # 'request.query' accesses the string the user sent
    ai_response = get_movie_recommendation(request.query)
    
    # B. Save to MongoDB (Commented out for now - MongoDB SSL issue)
    # chat_log = {
    #     "user_input": request.query,
    #     "ai_response": ai_response,
    #     "timestamp": datetime.datetime.now()
    # }
    # collection.insert_one(chat_log) 
    
    # C. Return result to Frontend
    return {"response": ai_response}