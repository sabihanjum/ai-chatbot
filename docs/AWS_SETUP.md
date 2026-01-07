# 🚀 AWS Setup Guide for AI Technical Support Assistant

## Overview
This guide will walk you through setting up AWS Bedrock and necessary services for your AI chatbot.

---

## 📋 Prerequisites
- ✅ AWS account (free tier eligible)
- ✅ AWS CLI installed (optional but recommended)
- ✅ IAM user with Bedrock access permissions
- ✅ Python 3.10 or higher

---

## 🎯 Step-by-Step Setup

### 1️⃣ Create AWS Account (5 mins)

1. Visit [https://aws.amazon.com/free/](https://aws.amazon.com/free/)
2. Click "Create a free account"
3. Fill in your email and password
4. Complete account setup with credit card (no charges for free tier)
5. Verify your account

### 2️⃣ Set Up IAM User (10 mins)

**Create an IAM User:**
1. Go to AWS Console → **IAM Dashboard**
2. Click **Users** in left menu
3. Click **Create user**
4. Username: `bedrock-user`
5. Click **Next**

**Add Permissions:**
1. Click **Attach policies directly**
2. Search for and select:
   - `AmazonBedrockFullAccess`
3. Click **Next** → **Create user**

**Create Access Keys:**
1. Click the newly created user
2. Go to **Security credentials** tab
3. Click **Create access key**
4. Choose **Command Line Interface (CLI)**
5. Accept terms and click **Create access key**
6. **Copy the Access Key ID and Secret Access Key** (you'll need these)

### 3️⃣ Enable Bedrock Models (5 mins)

**Access Bedrock Console:**
1. Go to AWS Console → **Bedrock** (search for it)
2. Go to **Model access** in left menu
3. Click **Manage model access**

**Enable Models:**
1. Find and enable:
   - ✅ **Anthropic Claude 3 Haiku** (for chat)
   - ✅ **Amazon Titan Text Embeddings** (for embeddings)
2. Click **Save changes**
3. Wait for access approval (usually instant, max 5 minutes)

### 4️⃣ Configure Local Environment (2 mins)

**Create `.env` file:**
```bash
cd "c:\Users\Sabiha Anjum\Documents\AI chatbot"
copy .env.example .env
```

**Edit `.env` with your credentials:**
```env
# AWS Configuration
AWS_REGION=us-east-1
AWS_ACCESS_KEY_ID=your-access-key-from-step-2
AWS_SECRET_ACCESS_KEY=your-secret-key-from-step-2

# Optional (uses defaults if not set)
AWS_BEDROCK_MODEL_ID=anthropic.claude-3-haiku-20240307-v1:0
AWS_BEDROCK_EMBEDDING_MODEL_ID=amazon.titan-embed-text-v1

# Application Configuration
TOP_K_RESULTS=3
VECTOR_DB_PATH=./vector_db
```

### 5️⃣ Install Dependencies (2 mins)

```bash
# Create virtual environment
python -m venv venv

# Activate it
venv\Scripts\activate

# Install packages
pip install -r requirements.txt
```

### 6️⃣ Test Connection (1 min)

```bash
python scripts/test_azure_connection.py
```

Expected output:
```
🔍 Testing AWS Bedrock Connection...

📋 Checking environment variables...
   ✅ AWS_REGION: us-east-1
   ✅ AWS_ACCESS_KEY_ID: AKIA...
   ✅ AWS_SECRET_ACCESS_KEY: ***

🤖 Testing LLM (Bedrock Claude) connection...
   Response: Hello! Connection successful!
   ✅ LLM connection successful!

🔢 Testing embedding service (Bedrock Titan)...
   Generated embedding of dimension: 1536
   ✅ Embedding service successful!

==================================================
✅ All tests passed! Your AWS setup is ready.
==================================================
```

### 7️⃣ Index Documents (3 mins)

```bash
python scripts/index_documents.py
```

You should see:
```
✅ Indexed X files with Y chunks
🚀 You can now run the chatbot
```

---

## 🎯 AWS Services Being Used

| Service | Purpose | Cost |
|---------|---------|------|
| **AWS Bedrock** | LLM (Claude 3) & Embeddings (Titan) | Pay-per-use |
| **Local FAISS** | Vector storage (on your machine) | Free |
| **IAM** | User access management | Free |

### Pricing Estimate
- **Claude 3 Haiku**: ~$0.25 per 1M input tokens, $1.25 per 1M output tokens
- **Titan Embeddings**: ~$0.02 per 1M tokens
- **Estimate for testing**: <$1 for moderate use

> Free tier: New AWS accounts get $200 credit for 3 months

---

## 🔐 Security Best Practices

1. **Never commit `.env` file** to version control
2. **Use IAM roles** instead of access keys in production
3. **Rotate access keys** regularly
4. **Use AWS KMS** for sensitive data encryption
5. **Monitor API usage** via CloudWatch

---

## 🐛 Troubleshooting

### Issue: "An error occurred (AccessDenied)"
```bash
# Check if Bedrock models are enabled
# Go to AWS Console → Bedrock → Model access
# Make sure Claude 3 and Titan are enabled
```

### Issue: "ModuleNotFoundError: No module named 'boto3'"
```bash
# Reinstall dependencies
pip install --upgrade boto3
```

### Issue: "InvalidParameterException: Invalid model identifier"
```bash
# Check model name in .env matches exactly:
AWS_BEDROCK_MODEL_ID=anthropic.claude-3-haiku-20240307-v1:0
```

### Issue: "The access key ID you provided does not exist"
```bash
# 1. Verify access key in .env is correct
# 2. Check it wasn't deleted in IAM console
# 3. Create new access key if needed
```

### Issue: "User: arn:aws:iam::... is not authorized"
```bash
# Go to IAM → Users → bedrock-user
# Make sure AmazonBedrockFullAccess policy is attached
```

---

## 📚 Alternative Models

### For Chat/LLM:
- `anthropic.claude-3-sonnet-20240229-v1:0` (More capable, higher cost)
- `anthropic.claude-3-opus-20240229-v1:0` (Most capable, highest cost)
- `meta.llama2-70b-chat-v1` (Open source alternative)

### For Embeddings:
- `cohere.embed-english-v3` (Alternative embedding model)

Change in `.env`:
```env
AWS_BEDROCK_MODEL_ID=anthropic.claude-3-sonnet-20240229-v1:0
```

---

## ✅ Verification Checklist

- [ ] AWS account created
- [ ] IAM user with Bedrock access created
- [ ] Access keys generated and saved
- [ ] Bedrock models enabled (Claude 3 + Titan)
- [ ] Python virtual environment created
- [ ] Dependencies installed
- [ ] `.env` file configured with AWS credentials
- [ ] Connection test passed
- [ ] Documents indexed
- [ ] App running at http://localhost:8000

---

## 🚀 Next Steps

1. **Add custom documentation** to `knowledge_base/` folder
2. **Run indexing** again to include your docs
3. **Test the chatbot** with your specific questions
4. **Monitor costs** via AWS Billing dashboard
5. **Deploy** to AWS (EC2, Lambda, etc.) for production

---

## 💡 Tips

- **Batch embeddings** to save costs
- **Use Haiku** for testing (cheapest option)
- **Monitor token usage** in CloudWatch
- **Set up budget alerts** in AWS Billing

---

## 📞 Need Help?

- AWS Bedrock Docs: [https://docs.aws.amazon.com/bedrock/](https://docs.aws.amazon.com/bedrock/)
- Claude API Docs: [https://docs.anthropic.com/claude/reference/](https://docs.anthropic.com/claude/reference/)
- AWS Support: [https://console.aws.amazon.com/support/](https://console.aws.amazon.com/support/)

---

**You're all set! Happy building! 🎉**
