"""
Embedding Service for converting text to vector representations
"""
import os
from typing import List
import json
import boto3
from dotenv import load_dotenv

load_dotenv()


class EmbeddingService:
    """
    Service for generating embeddings using AWS Bedrock (Titan)
    """
    
    def __init__(self):
        """Initialize embedding client"""
        self.client = boto3.client(
            "bedrock-runtime",
            region_name=os.getenv("AWS_REGION", "us-east-1")
        )
        
        self.embedding_model_id = os.getenv(
            "AWS_BEDROCK_EMBEDDING_MODEL_ID",
            "amazon.titan-embed-text-v1"
        )
        
        print(f"✅ Embedding Service initialized (model: {self.embedding_model_id})")
    
    def embed_text(self, text: str) -> List[float]:
        """
        Generate embedding for a single text
        
        Args:
            text: Text to embed
            
        Returns:
            List of floats representing the embedding vector
        """
        try:
            payload = {
                "inputText": text
            }
            
            response = self.client.invoke_model(
                modelId=self.embedding_model_id,
                body=json.dumps(payload),
                contentType="application/json",
                accept="application/json"
            )
            
            result = json.loads(response["body"].read().decode())
            return result["embedding"]
        
        except Exception as e:
            print(f"❌ Error generating embedding: {e}")
            raise
    
    def embed_documents(self, texts: List[str]) -> List[List[float]]:
        """
        Generate embeddings for multiple texts (batch processing)
        
        Args:
            texts: List of texts to embed
            
        Returns:
            List of embedding vectors
        """
        embeddings = []
        
        # Process in batches of 25 (safe batch size for Bedrock)
        batch_size = 25
        for i in range(0, len(texts), batch_size):
            batch = texts[i:i + batch_size]
            
            try:
                for text in batch:
                    embedding = self.embed_text(text)
                    embeddings.append(embedding)
                
            except Exception as e:
                print(f"❌ Error in batch {i//batch_size}: {e}")
                raise
        
        return embeddings
    
    def embed_query(self, query: str) -> List[float]:
        """
        Generate embedding for a search query
        (Alias for embed_text, kept for semantic clarity)
        
        Args:
            query: Search query text
            
        Returns:
            Embedding vector
        """
        return self.embed_text(query)
    
    def get_embedding_dimension(self) -> int:
        """Get the dimension of embeddings"""
        # Amazon Titan produces 1536-dimensional embeddings
        return 1536
