# Video Script Outline

Use this outline to prepare your 5-10 minute project explanation video.

---

## 📹 Video Structure (10 minutes max)

### 1. Introduction (1 min)
- **Introduce yourself**
  - "Hi, I'm [Your Name]"
  - "This is my submission for the AI/ML Internship Assessment"
  
- **Project overview**
  - "I built an AI-powered technical support chatbot"
  - "It uses RAG architecture with Azure AI Foundry"

---

### 2. Problem Statement (1.5 mins)

**Explain the problem:**
- "The problem I'm solving is..."
- Show example: user searching through long documentation
- Pain points: time wasted, frustration, delayed support

**Target users:**
- SaaS companies
- Software teams
- E-commerce businesses

**Why this matters:**
- Cost reduction (less support tickets)
- Better user experience
- 24/7 availability

---

### 3. Architecture Walkthrough (2.5 mins)

**Show diagram/whiteboard:**

```
User Query 
    ↓
Frontend (HTML/JS)
    ↓
FastAPI Backend
    ↓
RAG Pipeline:
  1. Query Embedding (Azure OpenAI)
  2. Vector Search (FAISS)
  3. Context Retrieval
  4. LLM Generation (GPT-4o-mini)
    ↓
Response to User
```

**Key components:**
- "When a user asks a question..."
- "First, we convert it to an embedding vector"
- "Then search our FAISS vector database"
- "Retrieve top 3 relevant chunks"
- "Send context + query to GPT-4o-mini"
- "Return contextual answer"

**Show code briefly:**
- `rag_engine.py` - main logic
- `vector_store.py` - FAISS implementation
- `llm_client.py` - Azure integration

---

### 4. Live Demo (2 mins)

**Open the chatbot:**
- Navigate to http://localhost:8000
- Show the clean interface

**Ask 3 questions:**
1. "How do I install the product?"
   - Show it retrieves correct info
   - Point out source references
   
2. "What features are available?"
   - Show comprehensive answer
   - Highlight context awareness
   
3. "I can't start the application"
   - Show troubleshooting response
   - Demonstrate RAG quality

---

### 5. Azure AI Services Used (1.5 mins)

**Show Azure portal:**
- Azure AI Foundry project
- Deployed models:
  - GPT-4o-mini (chat completions)
  - text-embedding-ada-002 (embeddings)

**Why Azure?**
- Enterprise-grade reliability
- Good documentation
- Cost-effective with free tier
- Easy API integration

**Cloud services:**
- Azure OpenAI Service
- FAISS for vector storage (could be Azure Search)

---

### 6. Key Learnings & Challenges (1.5 mins)

**What I learned:**
- ✅ RAG architecture design
- ✅ Working with embeddings and vector databases
- ✅ Prompt engineering for context-aware responses
- ✅ Azure AI Foundry platform
- ✅ FastAPI backend development

**Challenges faced:**
- 🔧 Choosing optimal chunk size (tested 500, 1000, 1500)
- 🔧 Balancing retrieval quality vs. speed
- 🔧 Prompt engineering to use context effectively
- 🔧 Cost optimization (why GPT-4o-mini over GPT-4)

**How I solved them:**
- Experimented with different configurations
- Used Azure documentation
- Tested with various query types
- AI-assisted coding (GitHub Copilot)

---

### 7. Closing (30 seconds)

**Summary:**
- "Built a production-ready RAG chatbot"
- "Solves real documentation search problems"
- "Uses modern AI stack with Azure"

**Next steps (if asked):**
- Could add external data sources
- Implement chat history
- Add multi-language support
- Deploy to Azure App Service

**Thank you:**
- "Thank you for reviewing my submission"
- "Looking forward to feedback"
- "GitHub repo link in description"

---

## 🎬 Recording Tips

### Tools:
- **OBS Studio** (free, professional)
- **Loom** (easy, browser-based)
- **Windows Game Bar** (built-in, Win+G)
- **Zoom** (record yourself)

### Setup:
- Clean desktop
- Close unnecessary apps
- Good lighting (face visible optional)
- Clear audio (test microphone)

### During Recording:
- ✅ Speak clearly, moderate pace
- ✅ Show enthusiasm
- ✅ Pause if needed (edit later)
- ✅ Point at screen elements
- ✅ Be authentic (stumbles are human!)

### Don't Worry About:
- ❌ Perfect delivery
- ❌ Script memorization
- ❌ Professional editing
- ❌ Fancy graphics

**They want to see your thinking, not a polished commercial!**

---

## 📝 Checklist Before Recording

- [ ] Application runs without errors
- [ ] Have 3-4 good test questions ready
- [ ] Code is clean and commented
- [ ] Can navigate codebase confidently
- [ ] Know which files to show
- [ ] Practiced explaining RAG flow
- [ ] Tested screen recording tool

---

## 🎥 After Recording

1. **Review video:**
   - Check audio quality
   - Verify screen is visible
   - Ensure demo worked

2. **Upload:**
   - YouTube (unlisted link) OR
   - Google Drive (public link) OR
   - OneDrive (shareable link)

3. **Add to README:**
   - Put link in "Project Video" section
   - Test link works in incognito mode

---

**Good luck! You've got this! 🚀**
