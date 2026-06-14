from typing import Optional

from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware # Add this

from embeddings import get_embedding
from qdrant_db import search_qdrant

app = FastAPI()

# In-memory session memory store.
# This is fast and simple, but it will not persist across app restarts.
memory_store = {}

# Add this block to fix the "Failed to fetch" error
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Query(BaseModel):
    query: str
    session_id: Optional[str] = None

@app.post("/rag")
def rag(request: Query):
    try:
        vector = get_embedding(request.query)
        results = search_qdrant(vector)

        return {
            "query": request.query,
            "result": results
        }
    except Exception as e:
        return {"error": str(e)}