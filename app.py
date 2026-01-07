"""
Main FastAPI Application for AI-Powered Technical Support Assistant
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, StreamingResponse
from pydantic import BaseModel
from typing import Optional
import uvicorn
import os
from dotenv import load_dotenv

from src.rag_engine import RAGEngine

# Load environment variables
load_dotenv()

# Initialize FastAPI app
app = FastAPI(
    title="AI Technical Support Assistant",
    description="RAG-powered chatbot for technical documentation",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static files
app.mount("/static", StaticFiles(directory="frontend"), name="static")

# Initialize RAG Engine
try:
    rag_engine = RAGEngine()
    print("✅ RAG Engine initialized successfully")
except Exception as e:
    print(f"❌ Failed to initialize RAG Engine: {e}")
    rag_engine = None


# Request/Response Models
class ChatRequest(BaseModel):
    message: str
    conversation_id: Optional[str] = None


class ChatResponse(BaseModel):
    response: str
    sources: list[dict]
    conversation_id: str


# Routes
@app.get("/", response_class=HTMLResponse)
async def read_root():
    """Serve the main chat interface"""
    with open("frontend/index.html", "r", encoding="utf-8") as f:
        return f.read()


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "rag_engine": "initialized" if rag_engine else "not initialized"
    }


@app.post("/api/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """
    Main chat endpoint
    Processes user query through RAG pipeline and returns response
    """
    if not rag_engine:
        raise HTTPException(status_code=503, detail="RAG Engine not initialized")
    
    if not request.message.strip():
        raise HTTPException(status_code=400, detail="Message cannot be empty")
    
    try:
        # Process query through RAG engine
        result = rag_engine.query(request.message, request.conversation_id)
        
        return ChatResponse(
            response=result["response"],
            sources=result["sources"],
            conversation_id=result["conversation_id"]
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing query: {str(e)}")


@app.post("/api/chat/stream")
async def chat_stream(request: ChatRequest):
    """
    Streaming chat endpoint for real-time responses
    """
    if not rag_engine:
        raise HTTPException(status_code=503, detail="RAG Engine not initialized")
    
    async def generate():
        try:
            async for chunk in rag_engine.query_stream(request.message, request.conversation_id):
                yield f"data: {chunk}\n\n"
        except Exception as e:
            yield f"data: {{\"error\": \"{str(e)}\"}}\n\n"
    
    return StreamingResponse(generate(), media_type="text/event-stream")


@app.get("/api/stats")
async def get_stats():
    """Get system statistics"""
    if not rag_engine:
        return {"error": "RAG Engine not initialized"}
    
    return rag_engine.get_stats()


if __name__ == "__main__":
    port = int(os.getenv("PORT", "8000"))
    reload = os.getenv("RELOAD", "true").lower() == "true"
    print("🚀 Starting AI Technical Support Assistant...")
    print(f"📚 Knowledge Base: {os.getenv('KNOWLEDGE_BASE_PATH', './knowledge_base')}")
    print(f"💾 Vector DB: {os.getenv('VECTOR_DB_PATH', './vector_db')}")
    print(f"🌐 Server will run at: http://0.0.0.0:{port}")
    print("\n" + "="*50)
    
    uvicorn.run(
        "app:app",
        host="0.0.0.0",
        port=port,
        reload=reload,
        log_level="info"
    )
