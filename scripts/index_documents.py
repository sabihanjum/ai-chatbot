"""
Document indexing script
Processes files from knowledge_base folder and stores them in vector database
"""
import os
import sys
from pathlib import Path
from typing import List, Dict
from dotenv import load_dotenv

# Add parent directory to path
sys.path.append(str(Path(__file__).parent.parent))

from src.embeddings import EmbeddingService
from src.vector_store import VectorStore

load_dotenv()


def read_text_file(file_path: str) -> str:
    """Read text content from file"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception as e:
        print(f"❌ Error reading {file_path}: {e}")
        return ""


def chunk_text(text: str, chunk_size: int = 1000, overlap: int = 200) -> List[str]:
    """
    Split text into overlapping chunks
    
    Args:
        text: Text to split
        chunk_size: Size of each chunk
        overlap: Overlap between chunks
        
    Returns:
        List of text chunks
    """
    if len(text) <= chunk_size:
        return [text]
    
    chunks = []
    start = 0
    
    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]
        
        # Try to break at sentence boundary
        if end < len(text):
            last_period = chunk.rfind('.')
            last_newline = chunk.rfind('\n')
            break_point = max(last_period, last_newline)
            
            if break_point > chunk_size * 0.5:  # Only break if reasonable
                chunk = chunk[:break_point + 1]
                end = start + break_point + 1
        
        chunks.append(chunk.strip())
        start = end - overlap
    
    return chunks


def process_knowledge_base():
    """Main function to process and index documents"""
    print("🚀 Starting document indexing process...\n")
    
    # Configuration
    knowledge_base_path = os.getenv("KNOWLEDGE_BASE_PATH", "./knowledge_base")
    chunk_size = int(os.getenv("CHUNK_SIZE", "1000"))
    chunk_overlap = int(os.getenv("CHUNK_OVERLAP", "200"))
    
    # Check if knowledge base exists
    if not os.path.exists(knowledge_base_path):
        print(f"❌ Knowledge base folder not found: {knowledge_base_path}")
        print("📝 Creating folder and sample document...")
        os.makedirs(knowledge_base_path, exist_ok=True)
        
        # Create sample document
        sample_content = """# Product Documentation

## Getting Started
Welcome to our product! This guide will help you get started quickly.

### Installation
1. Download the installer from our website
2. Run the installer with administrator privileges
3. Follow the on-screen instructions
4. Launch the application

### Quick Setup
After installation, you'll need to:
- Create an account or sign in
- Configure your preferences
- Connect your data sources
- Start using the product

## Features

### Feature 1: Data Analysis
Our advanced data analysis tools help you understand your data better. You can:
- Import data from multiple sources
- Visualize trends and patterns
- Generate automated reports
- Export results in various formats

### Feature 2: Collaboration
Work together with your team seamlessly:
- Share projects and dashboards
- Real-time collaboration
- Comment and discuss within the platform
- Role-based access control

## Troubleshooting

### Common Issues

**Problem: Application won't start**
Solution: Check if all system requirements are met and reinstall if necessary.

**Problem: Data import fails**
Solution: Verify file format and ensure data source is accessible.

**Problem: Slow performance**
Solution: Close unnecessary applications and check system resources.

## Support
For additional help, contact our support team at support@example.com or visit our help center.
"""
        
        sample_path = os.path.join(knowledge_base_path, "sample_documentation.txt")
        with open(sample_path, 'w', encoding='utf-8') as f:
            f.write(sample_content)
        
        print(f"✅ Created sample document: {sample_path}\n")
    
    # Initialize services
    print("⚙️ Initializing services...")
    embedding_service = EmbeddingService()
    vector_store = VectorStore()
    
    # Clear existing index
    print("🗑️ Clearing existing index...")
    vector_store.clear()
    
    # Process all text files
    print(f"📂 Scanning knowledge base: {knowledge_base_path}\n")
    
    all_chunks = []
    all_metadata = []
    
    supported_extensions = ['.txt', '.md']
    files_processed = 0
    
    for filename in os.listdir(knowledge_base_path):
        file_path = os.path.join(knowledge_base_path, filename)
        
        if not os.path.isfile(file_path):
            continue
        
        file_ext = Path(filename).suffix.lower()
        if file_ext not in supported_extensions:
            print(f"⏭️ Skipping unsupported file: {filename}")
            continue
        
        print(f"📄 Processing: {filename}")
        
        # Read file content
        content = read_text_file(file_path)
        if not content:
            continue
        
        # Chunk the content
        chunks = chunk_text(content, chunk_size, chunk_overlap)
        print(f"   ✂️ Created {len(chunks)} chunks")
        
        # Store chunks and metadata
        for idx, chunk in enumerate(chunks):
            all_chunks.append(chunk)
            all_metadata.append({
                "content": chunk,
                "metadata": {
                    "filename": filename,
                    "chunk_id": idx,
                    "total_chunks": len(chunks)
                }
            })
        
        files_processed += 1
    
    if not all_chunks:
        print("\n❌ No documents found to index!")
        return
    
    print(f"\n📊 Total documents: {files_processed}")
    print(f"📊 Total chunks: {len(all_chunks)}")
    
    # Generate embeddings
    print(f"\n🔄 Generating embeddings (this may take a moment)...")
    try:
        embeddings = embedding_service.embed_documents(all_chunks)
        print(f"✅ Generated {len(embeddings)} embeddings")
    except Exception as e:
        print(f"❌ Error generating embeddings: {e}")
        return
    
    # Add to vector store
    print(f"💾 Storing in vector database...")
    vector_store.add_documents(embeddings, all_metadata)
    
    print("\n" + "="*50)
    print("✅ Indexing complete!")
    print(f"📚 Indexed {files_processed} files with {len(all_chunks)} chunks")
    print("🚀 You can now run the chatbot with: python app.py")
    print("="*50)


if __name__ == "__main__":
    process_knowledge_base()
