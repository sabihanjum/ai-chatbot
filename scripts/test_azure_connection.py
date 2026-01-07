"""
Test AWS Bedrock connection
Run this script to verify your AWS credentials are configured correctly
"""
import sys
from pathlib import Path

# Add parent directory to path
sys.path.append(str(Path(__file__).parent.parent))

from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

def test_aws_bedrock_connection():
    """Test AWS Bedrock configuration"""
    print("🔍 Testing AWS Bedrock Connection...\n")
    
    # Check environment variables
    print("📋 Checking environment variables...")
    required_vars = [
        "AWS_REGION",
        "AWS_ACCESS_KEY_ID",
        "AWS_SECRET_ACCESS_KEY"
    ]
    
    optional_vars = [
        "AWS_BEDROCK_MODEL_ID",
        "AWS_BEDROCK_EMBEDDING_MODEL_ID"
    ]
    
    missing_vars = []
    for var in required_vars:
        value = os.getenv(var)
        if not value:
            missing_vars.append(var)
            print(f"   ❌ {var}: Not set")
        else:
            # Mask sensitive data
            if "KEY" in var or "SECRET" in var:
                display_value = value[:8] + "..." if len(value) > 8 else "***"
            else:
                display_value = value
            print(f"   ✅ {var}: {display_value}")
    
    print("\n📋 Checking optional variables...")
    for var in optional_vars:
        value = os.getenv(var)
        if not value:
            print(f"   ℹ️  {var}: Not set (using defaults)")
        else:
            print(f"   ✅ {var}: {value}")
    
    if missing_vars:
        print(f"\n❌ Missing required environment variables:")
        for var in missing_vars:
            print(f"   - {var}")
        print("\n💡 Make sure you've set up your .env file with AWS credentials")
        return False
    
    print("\n✅ All required environment variables are set!\n")
    
    # Test LLM connection
    print("🤖 Testing LLM (Bedrock Claude) connection...")
    try:
        from src.llm_client import BedrockLLMClient
        llm_client = BedrockLLMClient()
        
        response = llm_client.generate_response("Say 'Hello! Connection successful!' if you can read this.")
        print(f"   Response: {response}")
        
        if "successful" in response.lower() or "hello" in response.lower():
            print("   ✅ LLM connection successful!")
        else:
            print("   ⚠️ LLM responded but with unexpected output")
    except Exception as e:
        print(f"   ❌ LLM connection failed: {e}")
        return False
    
    # Test embedding service
    print("\n🔢 Testing embedding service (Bedrock Titan)...")
    try:
        from src.embeddings import EmbeddingService
        embedding_service = EmbeddingService()
        
        embedding = embedding_service.embed_text("Test embedding")
        print(f"   Generated embedding of dimension: {len(embedding)}")
        
        if len(embedding) == 1536:  # Titan embedding dimension
            print("   ✅ Embedding service successful!")
        else:
            print(f"   ⚠️ Unexpected embedding dimension: {len(embedding)}")
    except Exception as e:
        print(f"   ❌ Embedding service failed: {e}")
        return False
    
    print("\n" + "="*50)
    print("✅ All tests passed! Your AWS setup is ready.")
    print("="*50)
    print("\n📚 Next steps:")
    print("   1. Add documents to knowledge_base/ folder")
    print("   2. Run: python scripts/index_documents.py")
    print("   3. Run: python app.py")
    print("   4. Visit: http://localhost:8000")
    
    return True

if __name__ == "__main__":
    test_aws_bedrock_connection()

