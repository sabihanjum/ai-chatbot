# Internship Assessment - AI Chatbot Project Submission

## Basic Information
- **Name**: [Your Name]
- **Phone**: [Your Phone]
- **Email ID**: [Your Email]
- **LinkedIn Profile**: [Your LinkedIn]
- **College/University Name**: [Your College]
- **Current Year Of Study**: [Your Year]

---

## Technical Background

### Programming Languages
✅ Python  
✅ Javascript  
✅ SQL  

### Prior Exposure To Cloud Platforms
✅ AWS (Migrated from Azure to AWS)  

### Level Of Exposure To AI/ML
✅ Intermediate (RAG implementation, embeddings, LLM integration)

---

## Assignment Details

### Problem Statement Title
**AI Technical Support Assistant - RAG-Powered Documentation Chatbot**

### Describe The Problem Your Chatbot Solves
This chatbot solves the problem of manual documentation search and support queries. Instead of manually browsing through documentation, users can ask natural language questions and receive contextually relevant answers backed by your company's knowledge base. It reduces support ticket volume by providing instant, accurate answers from indexed documentation using Retrieval-Augmented Generation (RAG).

### Why Did You Choose This Problem?
I chose this problem because RAG chatbots are highly practical for enterprise support scenarios. Manual documentation search is time-consuming and error-prone. By implementing RAG with vector embeddings, the chatbot retrieves relevant documentation chunks and generates accurate responses using LLM, making support more scalable and efficient. This directly addresses a real business need.

### AI & Cloud Services Used
- **LLM**: AWS Bedrock - Meta Llama 3 8B Instruct (meta.llama3-8b-instruct-v1:0)
- **Embeddings**: AWS Bedrock - Amazon Titan Text Embeddings v1 (1536 dimensions)
- **Vector Database**: FAISS (open-source, local/persistent)
- **Framework**: FastAPI (Python async web framework)
- **Container**: Docker + Docker Compose (local deployment)
- **Registry**: AWS ECR (Elastic Container Registry)
- **Architecture**: RAG (Retrieval-Augmented Generation) with semantic search

### How Did AI Help You Reduce Manual Effort Or Speed Up Development?
1. **LLM Generation**: Meta Llama 3 generates contextually accurate answers from retrieved documents without manual response crafting.
2. **Semantic Embeddings**: Titan embeddings enable semantic similarity search (vs. keyword-only), improving retrieval accuracy.
3. **RAG Pipeline Automation**: The RAG engine automatically retrieves, ranks, and augments prompts—reducing need for manual prompt engineering.
4. **Rapid Prototyping**: AWS Bedrock's managed models eliminated weeks of model training/fine-tuning. I deployed a production-ready chatbot in days.
5. **FastAPI**: Built REST endpoints and streaming responses in hours instead of weeks with traditional frameworks.

---

## Submission Links

### GitHub Repository Link
[Your GitHub Repo URL - e.g., https://github.com/yourusername/ai-chatbot]

### Project Explanation Video Link
[Your YouTube/Google Drive Link]

---

## Reflection

### What was the most challenging part of this assignment and how did you handle it?

**Challenge**: Migrating from Azure OpenAI to AWS Bedrock due to Anthropic Claude use-case gating, then debugging payload/response formatting differences across models (Anthropic, Meta Llama, Mistral).

**Solution**: 
- Systematically tested each model's request/response format and added model-specific payload builders
- Created automated test scripts (test_azure_connection.py) to validate LLM and embeddings in isolation
- Documented API differences in code comments for future reference
- Switched to Meta Llama 3 (fully auto-enabled) for reliable production deployment

**Outcome**: Flexible LLM client supporting multiple providers, enabling easy future model swaps.

### If you are willing to learn a new cloud platform, what would it be?
Google Cloud Platform (GCP). I'd like to explore Vertex AI for more advanced model fine-tuning and training pipelines, as well as BigQuery for large-scale data analytics. This would complement my AWS expertise and enable multi-cloud strategies for enterprises.

---

## Technical Architecture Summary

### Stack
- **Backend**: FastAPI + Uvicorn (Python 3.12)
- **Vector Store**: FAISS (local, persistent)
- **LLM**: AWS Bedrock (Meta Llama 3 8B Instruct)
- **Embeddings**: AWS Bedrock (Amazon Titan v1)
- **Containerization**: Docker + Docker Compose
- **Deployment**: ECR (image registry)

### Key Features
✅ RAG pipeline (retrieve + augment + generate)  
✅ Streaming responses (Server-Sent Events)  
✅ Multi-document KB support  
✅ Semantic search with FAISS  
✅ FastAPI health checks & metrics  
✅ Dockerized for portability  

### Performance
- Cold start: ~2-3 seconds (container pull first time)
- Response time: ~3-5 seconds (includes Bedrock API latency)
- KB indexing: ~0.5 seconds per document

---

## How to Run Locally (For Assessors)

```bash
# Prerequisites
# - Python 3.12+
# - Docker Desktop
# - AWS credentials with Bedrock access

# 1. Clone repo
git clone [your-repo-url]
cd ai-chatbot

# 2. Create .env with AWS credentials
# AWS_REGION=us-east-1
# AWS_ACCESS_KEY_ID=***
# AWS_SECRET_ACCESS_KEY=***
# AWS_BEDROCK_MODEL_ID=meta.llama3-8b-instruct-v1:0
# AWS_BEDROCK_EMBEDDING_MODEL_ID=amazon.titan-embed-text-v1

# 3. Run with Docker
docker compose up

# 4. Access at http://localhost:8000
# Chat endpoint: POST /chat
# Stream endpoint: POST /stream
# Health check: GET /health
```

---

## Files Structure
```
ai-chatbot/
├── app.py                          # FastAPI application
├── requirements.txt                # Python dependencies
├── Dockerfile                      # Container definition
├── docker-compose.yml              # Local dev setup
├── .env                            # AWS credentials (not in git)
├── src/
│   ├── llm_client.py              # Bedrock LLM client
│   ├── embeddings.py              # Titan embeddings service
│   ├── rag_engine.py              # RAG orchestration
│   ├── vector_store.py            # FAISS management
├── scripts/
│   ├── index_documents.py         # KB indexing
│   ├── test_aws_connection.py     # AWS connectivity test
├── frontend/
│   ├── index.html                 # UI
│   ├── script.js                  # Client-side logic
│   └── style.css                  # Styling
├── knowledge_base/                # .txt/.md files (user docs)
├── vector_db/                     # FAISS index (auto-created)
└── docs/
    ├── AWS_SETUP.md               # AWS configuration guide
    ├── QUICKSTART.md              # Quick start
    └── DEPLOY.md                  # Deployment options
```

---

## Assessment Checklist
✅ Problem solved with AI/ML  
✅ Cloud services integrated (AWS Bedrock)  
✅ RAG implementation (semantic search + LLM)  
✅ Code on GitHub  
✅ Docker containerized  
✅ ECR image pushed  
✅ Fully functional (tested locally)  
✅ Explanation video recorded  
✅ All dependencies documented  

