"""
Vector Store using FAISS for similarity search
"""
import os
import pickle
from typing import List, Dict, Optional
import numpy as np
import faiss
from pathlib import Path


class VectorStore:
    """
    FAISS-based vector store for document embeddings
    Handles storage, indexing, and similarity search
    """
    
    def __init__(self):
        """Initialize vector store"""
        self.vector_db_path = os.getenv("VECTOR_DB_PATH", "./vector_db")
        Path(self.vector_db_path).mkdir(parents=True, exist_ok=True)
        
        self.index_path = os.path.join(self.vector_db_path, "faiss_index.bin")
        self.metadata_path = os.path.join(self.vector_db_path, "metadata.pkl")
        
        self.index = None
        self.documents = []
        self.dimension = 1536  # text-embedding-ada-002 dimension
        
        # Load existing index if available
        self._load_index()
        
        print(f"✅ Vector Store initialized ({len(self.documents)} documents)")
    
    def _load_index(self):
        """Load existing FAISS index and metadata"""
        if os.path.exists(self.index_path) and os.path.exists(self.metadata_path):
            try:
                self.index = faiss.read_index(self.index_path)
                with open(self.metadata_path, "rb") as f:
                    self.documents = pickle.load(f)
                print(f"📂 Loaded existing index with {len(self.documents)} documents")
            except Exception as e:
                print(f"⚠️ Could not load index: {e}")
                self._initialize_empty_index()
        else:
            self._initialize_empty_index()
    
    def _initialize_empty_index(self):
        """Create a new empty FAISS index"""
        self.index = faiss.IndexFlatL2(self.dimension)
        self.documents = []
        print("📝 Initialized empty vector index")
    
    def add_documents(self, embeddings: List[List[float]], metadata: List[Dict]):
        """
        Add documents to the vector store
        
        Args:
            embeddings: List of embedding vectors
            metadata: List of metadata dicts (content, filename, chunk_id, etc.)
        """
        if not embeddings or not metadata:
            print("⚠️ No documents to add")
            return
        
        if len(embeddings) != len(metadata):
            raise ValueError("Number of embeddings must match number of metadata entries")
        
        # Convert to numpy array
        embeddings_array = np.array(embeddings, dtype=np.float32)
        
        # Add to FAISS index
        self.index.add(embeddings_array)
        
        # Store metadata
        self.documents.extend(metadata)
        
        print(f"✅ Added {len(embeddings)} documents to vector store")
        
        # Save index
        self._save_index()
    
    def search(self, query_embedding: List[float], k: int = 3) -> List[Dict]:
        """
        Search for similar documents
        
        Args:
            query_embedding: Query vector
            k: Number of results to return
            
        Returns:
            List of documents with similarity scores
        """
        if self.index is None or self.index.ntotal == 0:
            print("⚠️ Vector store is empty")
            return []
        
        # Convert to numpy array
        query_array = np.array([query_embedding], dtype=np.float32)
        
        # Search
        k = min(k, self.index.ntotal)
        distances, indices = self.index.search(query_array, k)
        
        # Format results
        results = []
        for dist, idx in zip(distances[0], indices[0]):
            if idx < len(self.documents):
                doc = self.documents[idx].copy()
                # Convert L2 distance to similarity score (0-1)
                doc["score"] = 1 / (1 + float(dist))
                results.append(doc)
        
        return results
    
    def _save_index(self):
        """Save FAISS index and metadata to disk"""
        try:
            faiss.write_index(self.index, self.index_path)
            with open(self.metadata_path, "wb") as f:
                pickle.dump(self.documents, f)
            print(f"💾 Saved index to {self.index_path}")
        except Exception as e:
            print(f"❌ Error saving index: {e}")
    
    def get_document_count(self) -> int:
        """Get total number of documents"""
        return len(self.documents)
    
    def clear(self):
        """Clear all documents from the store"""
        self._initialize_empty_index()
        self._save_index()
        print("🗑️ Vector store cleared")
    
    def get_all_documents(self) -> List[Dict]:
        """Get all documents metadata"""
        return self.documents
