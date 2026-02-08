# Movie Recommendation App

A full-stack movie recommendation app that uses AI to suggest upcoming movies based on your preferences.

## Tech Stack

- **Frontend:** React + Vite
- **Backend:** FastAPI (Python)
- **AI:** Google Gemini (LangChain)
- **Web Search:** Tavily API
- **Database:** MongoDB (coming soon)

## Features

- Enter a movie name and get recommendations for similar upcoming movies
- Uses real-time web search to find upcoming releases (2025-2026)
- AI-powered genre detection and response formatting

## Project Structure

```
v2/
├── backend/
│   ├── main.py          # FastAPI server
│   ├── brain.py         # LLM + Tool logic
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   └── App.jsx      # React frontend
│   └── package.json
└── tool_testing/        # Tool development sandbox
```

## Setup

### Backend

```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Create a `.env` file:
```
GOOGLE_API_KEY=your_google_api_key
TAVILY_API_KEY=your_tavily_api_key
MONGO_URI=your_mongodb_uri
```

Run the server:
```bash
fastapi dev main.py
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

## How It Works

1. User enters a movie name (e.g., "The Dark Knight")
2. LLM detects the genre (e.g., "crime/thriller")
3. Tavily searches the web for upcoming movies in that genre
4. LLM formats the results into a nice summary
5. Response is sent back to the user

## Coming Soon

- [ ] MongoDB integration to store conversation history
- [ ] Chat history display in the UI
- [ ] Multiple tool support (trailers, reviews, etc.)

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST   | /chat    | Send a movie query, get recommendations |

## License

MIT
