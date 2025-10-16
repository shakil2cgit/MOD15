import logging
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from . import ai_engine, cache

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

app = FastAPI(
    title="Scalable AI Chatbot",
    description="An AI Chatbot with FastAPI and Redis Caching",
    version="1.0.0"
)

# Add CORS middleware to allow cross-origin requests
# This is necessary for browser-based clients (like the /docs UI) to communicate with the API.
origins = [
    "http://localhost",
    "http://localhost:8000",
    "http://127.0.0.1",
    "http://127.0.0.1:8000",
]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    query: str

class ChatResponse(BaseModel):
    query: str
    response: str
    cached: bool

@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    """
    Receives a user query, checks for a cached response,
    and returns either the cached or a newly generated response.
    """
    query = request.query
    cache_key = f"query:{query.lower().strip()}"

    # 1. Check cache first
    cached_response = cache.get_from_cache(cache_key)
    if cached_response:
        logging.info(f"Cache HIT for query: '{query}'")
        return ChatResponse(query=query, response=cached_response, cached=True)

    # 2. If cache miss, generate response
    logging.info(f"Cache MISS for query: '{query}'")
    ai_response = ai_engine.generate_response(query)

    # 3. Store the new response in cache
    cache.set_in_cache(key=cache_key, value=ai_response)

    return ChatResponse(query=query, response=ai_response, cached=False)