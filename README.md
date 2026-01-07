# AI-Powered Technical Support Assistant

## 🎯 Problem Statement

### Problem Being Addressed
Modern software companies and SaaS platforms often struggle with:
- Customers spending hours searching through lengthy documentation
- Support teams overwhelmed with repetitive questions
- Delayed responses leading to poor user experience
- High operational costs for 24/7 support coverage

### Target Users
- **SaaS Companies**: Need to reduce support ticket volume
- **Software Development Teams**: Want to empower users with self-service support
- **Educational Platforms**: Require instant answers to course-related queries
- **E-commerce Businesses**: Need product information assistance

### Why This Problem?
Technical documentation is often extensive but poorly searchable. Traditional keyword search fails to understand context and intent. An AI-powered RAG chatbot bridges this gap by understanding natural language queries and retrieving precise, contextual answers from documentation, significantly improving user experience while reducing support costs.

---

## 🏗️ Architecture & RAG Flow

### High-Level Architecture
```
User Query → Frontend → Backend API → RAG Pipeline → LLM → Response
                                          ↓
                                    Vector Database
                                          ↓
                                    Knowledge Base
```

### RAG Implementation Flow
1. **Document Ingestion**: Load documentation (PDF/TXT/Markdown)
2. **Chunking**: Split documents into semantic chunks (512-1024 tokens)
3. **Embedding Generation**: Use Azure OpenAI embedding model to convert chunks to vectors
4. **Vector Storage**: Store embeddings in FAISS vector database
5. **Query Processing**: Convert user query to embedding
6. **Retrieval**: Find top-k similar chunks using cosine similarity
7. **Context Injection**: Format retrieved chunks as context
8. **LLM Generation**: Send context + query to Azure OpenAI GPT-4
9. **Response**: Return contextual answer to user

---

## 🔧 AI Services & Models Used

### Azure AI Foundry Services
- **Azure OpenAI Service**: Core LLM and embedding provider
- **Model**: GPT-4o-mini (chat completions)
- **Embedding Model**: text-embedding-ada-002
- **Vector Database**: FAISS (Facebook AI Similarity Search)

### Technology Stack
- **Backend**: Python 3.10+, FastAPI
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Vector DB**: FAISS
- **Cloud Provider**: Microsoft Azure (AI Foundry)

---

## 🚀 Setup Instructions

### Prerequisites
- Python 3.10 or higher
- Azure account with AI Foundry access
- Git

### Step 1: Clone Repository
```bash
git clone <your-repo-url>
cd AI-chatbot
```

### Step 2: Create Virtual Environment
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Configure Azure Credentials
1. Create Azure AI Foundry resource
2. Deploy GPT-4o-mini and text-embedding-ada-002 models
3. Copy the `.env.example` to `.env`
4. Fill in your credentials:
```env
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_OPENAI_API_KEY=your-api-key
AZURE_OPENAI_DEPLOYMENT_NAME=gpt-4o-mini
AZURE_OPENAI_EMBEDDING_DEPLOYMENT=text-embedding-ada-002
AZURE_OPENAI_API_VERSION=2024-02-01
```

### Step 5: Prepare Knowledge Base
Place your documentation files in the `knowledge_base/` folder (PDF, TXT, or Markdown files).

### Step 6: Index Documents
```bash
python scripts/index_documents.py
```

### Step 7: Run the Application
```bash
python app.py
```

The chatbot will be available at `http://localhost:8000`

---

## 📁 Project Structure
```
AI-chatbot/
├── app.py                      # Main FastAPI application
├── requirements.txt            # Python dependencies
├── .env.example               # Environment variables template
├── README.md                  # This file
├── knowledge_base/            # Documentation files
│   ├── sample_docs.txt
│   └── product_guide.pdf
├── scripts/
│   └── index_documents.py     # Document indexing script
├── src/
│   ├── rag_engine.py         # RAG implementation
│   ├── embeddings.py         # Embedding utilities
│   ├── vector_store.py       # FAISS vector database
│   └── llm_client.py         # Azure OpenAI client
├── frontend/
│   ├── index.html            # Chat UI
│   ├── style.css             # Styling
│   └── script.js             # Frontend logic
└── vector_db/                # FAISS index storage
```

---

## 🎥 Project Video

[Link to Video Explanation] - 5-10 minute walkthrough covering:
- Problem statement and motivation
- RAG architecture demonstration
- Azure AI services integration
- Key learnings and challenges

---

## 🌟 Key Features

✅ **Intelligent Document Retrieval**: Semantic search using embeddings  
✅ **Context-Aware Responses**: RAG pattern for accurate answers  
✅ **Real-time Chat Interface**: Clean, responsive web UI  
✅ **Scalable Architecture**: Modular design for easy extension  
✅ **Cost-Efficient**: Uses GPT-4o-mini for optimal performance/cost ratio  

---

## 📊 Bonus: External Data Integration (Optional)

Future enhancements can include:
- **MindsDB**: Connect to live databases
- **REST APIs**: Integrate real-time product data
- **Google Sheets**: Dynamic FAQ updates
- **PostgreSQL**: Structured knowledge storage

---

## 🧠 Key Learnings

1. **RAG Pipeline Design**: Understanding chunking strategies and retrieval optimization
2. **Azure AI Foundry**: Hands-on experience with enterprise AI services
3. **Embedding Quality**: Impact of chunk size on retrieval accuracy
4. **Prompt Engineering**: Crafting effective system prompts for context utilization
5. **Cost Optimization**: Balancing model performance with API costs

---

## 🤝 Contributing

This is an assessment project. For questions or feedback, please contact through the submission form.

---

## 📝 License

MIT License - Educational/Assessment Purpose

---

**Developed by**: [Your Name]  
**Date**: January 2026  
**Contact**: [Your Email]
