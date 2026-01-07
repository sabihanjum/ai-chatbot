"""
RAG Engine - Core implementation of Retrieval-Augmented Generation
"""
import os
import uuid
from typing import List, Dict, Optional
from datetime import datetime

from src.vector_store import VectorStore
from src.llm_client import BedrockLLMClient
from src.embeddings import EmbeddingService


class RAGEngine:
    """
    Main RAG Engine that orchestrates:
    1. Query embedding
    2. Vector similarity search
    3. Context retrieval
    4. LLM response generation
    """
    
    def __init__(self):
        """Initialize RAG components"""
        self.vector_store = VectorStore()
        self.llm_client = BedrockLLMClient()
        self.embedding_service = EmbeddingService()
        
        # Configuration
        self.top_k = int(os.getenv("TOP_K_RESULTS", "3"))
        self.conversation_history = {}
        
        print(f"✅ RAG Engine initialized with top_k={self.top_k}")
    
    def query(self, user_query: str, conversation_id: Optional[str] = None) -> Dict:
        """
        Process a user query through the RAG pipeline
        
        Args:
            user_query: User's question
            conversation_id: Optional conversation ID for context
            
        Returns:
            Dictionary with response, sources, and conversation_id
        """
        # Generate conversation ID if not provided
        if not conversation_id:
            conversation_id = str(uuid.uuid4())
        
        # Step 1: Generate query embedding
        query_embedding = self.embedding_service.embed_query(user_query)
        
        # Step 2: Retrieve relevant documents
        retrieved_docs = self.vector_store.search(query_embedding, k=self.top_k)
        
        # Step 3: Format context from retrieved documents
        context = self._format_context(retrieved_docs)
        
        # Step 4: Build prompt with context
        prompt = self._build_prompt(user_query, context, conversation_id)
        
        # Step 5: Generate response using LLM
        response = self.llm_client.generate_response(prompt)
        
        # Step 6: Store conversation history
        self._update_conversation_history(conversation_id, user_query, response)
        
        # Step 7: Format sources
        sources = self._format_sources(retrieved_docs)
        
        return {
            "response": response,
            "sources": sources,
            "conversation_id": conversation_id,
            "timestamp": datetime.now().isoformat()
        }
    
    async def query_stream(self, user_query: str, conversation_id: Optional[str] = None):
        """
        Stream response for real-time chat experience
        """
        if not conversation_id:
            conversation_id = str(uuid.uuid4())
        
        # Retrieve context
        query_embedding = self.embedding_service.embed_query(user_query)
        retrieved_docs = self.vector_store.search(query_embedding, k=self.top_k)
        context = self._format_context(retrieved_docs)
        
        # Build prompt
        prompt = self._build_prompt(user_query, context, conversation_id)
        
        # Stream response
        async for chunk in self.llm_client.generate_response_stream(prompt):
            yield chunk
    
    def _format_context(self, retrieved_docs: List[Dict]) -> str:
        """
        Format retrieved documents into context string
        """
        if not retrieved_docs:
            return "No relevant documentation found."
        
        context_parts = []
        for idx, doc in enumerate(retrieved_docs, 1):
            context_parts.append(f"[Document {idx}]\n{doc['content']}\n")
        
        return "\n".join(context_parts)
    
    def _build_prompt(self, query: str, context: str, conversation_id: str) -> str:
        """
        Build the prompt for LLM with system instructions and context
        """
        # Get conversation history
        history = self.conversation_history.get(conversation_id, [])
        history_text = self._format_history(history)
        
        system_prompt = """You are an AI Technical Support Assistant. Your role is to help users by answering their questions using the provided documentation context.

Guidelines:
- Answer based PRIMARILY on the provided context
- If the context doesn't contain relevant information, politely say so
- Be concise but complete in your answers
- Use a friendly, professional tone
- If asked about something outside the documentation, clarify that you specialize in the provided knowledge base
- Format your response with proper markdown for readability

Context from Documentation:
{context}

{history}

User Question: {query}

Assistant Response:"""
        
        return system_prompt.format(
            context=context,
            history=history_text,
            query=query
        )
    
    def _format_history(self, history: List[Dict]) -> str:
        """Format conversation history"""
        if not history:
            return ""
        
        history_parts = ["Previous Conversation:"]
        for entry in history[-3:]:  # Last 3 exchanges
            history_parts.append(f"User: {entry['query']}")
            history_parts.append(f"Assistant: {entry['response']}\n")
        
        return "\n".join(history_parts)
    
    def _update_conversation_history(self, conversation_id: str, query: str, response: str):
        """Update conversation history"""
        if conversation_id not in self.conversation_history:
            self.conversation_history[conversation_id] = []
        
        self.conversation_history[conversation_id].append({
            "query": query,
            "response": response,
            "timestamp": datetime.now().isoformat()
        })
        
        # Keep only last 10 exchanges
        self.conversation_history[conversation_id] = \
            self.conversation_history[conversation_id][-10:]
    
    def _format_sources(self, retrieved_docs: List[Dict]) -> List[Dict]:
        """Format source references for response"""
        sources = []
        for doc in retrieved_docs:
            sources.append({
                "filename": doc.get("metadata", {}).get("filename", "Unknown"),
                "chunk_id": doc.get("metadata", {}).get("chunk_id", 0),
                "similarity": round(doc.get("score", 0.0), 3)
            })
        return sources
    
    def get_stats(self) -> Dict:
        """Get engine statistics"""
        return {
            "total_documents": self.vector_store.get_document_count(),
            "active_conversations": len(self.conversation_history),
            "top_k": self.top_k,
            "status": "operational"
        }
