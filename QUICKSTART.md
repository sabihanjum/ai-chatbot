# 🚀 Quick Start Guide

## Overview
This guide will help you set up and run your AI Technical Support Assistant in **30 minutes using AWS**.

---

## 📋 Prerequisites
- ✅ Python 3.10 or higher
- ✅ Git installed
- ✅ AWS account (free tier)
- ✅ Text editor or IDE

---

## 🎯 Step-by-Step Setup

### 1️⃣ Set Up AWS Bedrock (15 mins)

**Create AWS Account:**
1. Visit https://aws.amazon.com/free/
2. Sign up (free $200 credit, no charges)
3. Complete verification

**Create IAM User & Get Credentials:**
1. Go to AWS Console → IAM → Users
2. Create new user: `bedrock-user`
3. Attach policy: `AmazonBedrockFullAccess`
4. Create access key (CLI type)
5. Save your **Access Key ID** and **Secret Access Key**

**Enable Bedrock Models:**
1. Go to AWS Console → Bedrock
2. Click "Model access" in left menu
3. Enable:
   - ✅ **Anthropic Claude 3 Haiku** (chat)
   - ✅ **Amazon Titan Text Embeddings** (embeddings)
4. Wait for approval (instant, max 5 minutes)

📖 **Detailed guide:** See [docs/AWS_SETUP.md](docs/AWS_SETUP.md)

---

### 2️⃣ Install Python Environment (5 mins)

```bash
# Navigate to project folder
cd "c:\Users\Sabiha Anjum\Documents\AI chatbot"

# Create virtual environment
python -m venv venv

# Activate it
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

---

### 3️⃣ Configure Environment (2 mins)

```bash
# Copy environment template
copy .env.example .env

# Edit .env file with your AWS credentials
notepad .env
```

Fill in your AWS credentials:
```env
AWS_REGION=us-east-1
AWS_ACCESS_KEY_ID=your-access-key-here
AWS_SECRET_ACCESS_KEY=your-secret-key-here

# Optional (uses defaults if not set)
AWS_BEDROCK_MODEL_ID=anthropic.claude-3-haiku-20240307-v1:0
AWS_BEDROCK_EMBEDDING_MODEL_ID=amazon.titan-embed-text-v1

# Application Configuration
TOP_K_RESULTS=3
VECTOR_DB_PATH=./vector_db
```

---

### 4️⃣ Test Connection (1 min)

```bash
python scripts/test_azure_connection.py
```

Expected output:
```
🔍 Testing AWS Bedrock Connection...
✅ All required environment variables are set!
✅ LLM connection successful!
✅ Embedding service successful!
✅ All tests passed! Your AWS setup is ready.
```

---

### 5️⃣ Index Documents (3 mins)

```bash
# This will create sample docs and index them
python scripts/index_documents.py
```

You should see:
```
✅ Indexed X files with Y chunks
🚀 You can now run the chatbot
```

**Optional:** Add your own documentation files to `knowledge_base/` folder (TXT or MD files)

---

### 6️⃣ Run the Chatbot (1 min)

```bash
python app.py
```

Expected output:
```
🚀 Starting AI Technical Support Assistant...
✅ RAG Engine initialized successfully
🌐 Server will run at: http://localhost:8000
```

---

### 7️⃣ Test in Browser (3 mins)

1. Open browser: http://localhost:8000
2. Try these questions:
   - "How do I install the product?"
   - "What features are available?"
   - "I'm having trouble starting the application"

---

## ✅ Verification Checklist

- [ ] AWS account created and verified
- [ ] Bedrock models enabled (Claude 3 + Titan)
- [ ] IAM user with access keys created
- [ ] Python environment activated
- [ ] Dependencies installed without errors
- [ ] `.env` file configured with real AWS credentials
- [ ] Connection test passed
- [ ] Documents indexed (sample or custom)
- [ ] App running at http://localhost:8000
- [ ] Chat interface responding correctly

---

## 🎥 Record Video (After Testing)

Once everything works:

1. **Plan your script** (5-10 minutes):
   - Problem statement (why this chatbot?)
   - RAG architecture walkthrough
   - AWS services used (Bedrock, Titan, IAM)
   - Demo of the working chatbot
   - Key learnings and challenges

2. **Recording tips:**
   - Use OBS Studio, Loom, or built-in screen recorder
   - Show your face (optional but adds personality)
   - Code walkthrough: Show key files
   - Live demo: Ask 3-4 questions
   - Be authentic - stumbles are okay!

3. **Upload video:**
   - YouTube (unlisted) or Google Drive
   - Add link to README.md

---

## 🐛 Troubleshooting

### Issue: "Module not found"
```bash
# Make sure venv is activated
venv\Scripts\activate
pip install -r requirements.txt
```

### Issue: "AWS API error - AccessDenied"
- Check IAM user has `AmazonBedrockFullAccess` policy
- Verify Bedrock models are enabled in console
- Ensure access keys are correct in .env

### Issue: "No documents indexed"
```bash
# Check if knowledge_base folder exists
dir knowledge_base

# Re-run indexing
python scripts/index_documents.py
```

### Issue: "Port 8000 already in use"
```bash
# Kill existing process or change port in app.py
# Find process: netstat -ano | findstr :8000
# Kill it: taskkill /PID <process_id> /F
```

---

## 🚀 Next Steps

### Push to GitHub:
```bash
# Create GitHub repo (on github.com)
# Then push:
git remote add origin https://github.com/yourusername/ai-chatbot.git
git branch -M main
git push -u origin main
```

### Bonus Enhancement Ideas:
- ✨ Connect to Google Sheets API for dynamic FAQs
- ✨ Add MindsDB for database integration
- ✨ Implement chat history persistence
- ✨ Add file upload for custom docs

### Monitor AWS Costs:
- Set up billing alerts in AWS Console
- Track usage in CloudWatch
- Use cheapest models during testing

---

## 📞 Need Help?

Common issues are covered in troubleshooting. For AWS-specific setup, see [docs/AWS_SETUP.md](docs/AWS_SETUP.md).

---

**Good luck! 🎉 You're building something amazing!**
