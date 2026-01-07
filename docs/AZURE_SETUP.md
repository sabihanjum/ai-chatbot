# Azure AI Setup Guide

This guide will walk you through setting up Azure AI Foundry for your chatbot.

## Step 1: Create Azure Account

1. Go to [azure.microsoft.com](https://azure.microsoft.com/free/)
2. Click "Start free" - you'll get $200 credit for 30 days
3. Sign in with Microsoft account or create new one
4. Complete verification (credit card required but won't be charged)

## Step 2: Set Up Azure AI Foundry

1. Go to [Azure AI Foundry Portal](https://ai.azure.com)
2. Sign in with your Azure account
3. Click "Create new project"
4. Fill in:
   - Project name: `technical-support-chatbot`
   - Resource group: Create new or select existing
   - Region: Select closest to you (e.g., East US)

## Step 3: Deploy Models

### Deploy GPT-4o-mini (Chat Model)

1. In your project, go to "Deployments"
2. Click "+ Create deployment"
3. Select "gpt-4o-mini" (recommended for cost efficiency)
4. Deployment name: `gpt-4o-mini`
5. Click "Deploy"

### Deploy Embedding Model

1. Create another deployment
2. Select "text-embedding-ada-002"
3. Deployment name: `text-embedding-ada-002`
4. Click "Deploy"

## Step 4: Get API Credentials

1. Go to your resource in Azure portal
2. Navigate to "Keys and Endpoint"
3. Copy:
   - **Endpoint**: `https://your-resource.openai.azure.com/`
   - **Key**: Your API key (KEY 1)

## Step 5: Configure Your Project

1. Copy `.env.example` to `.env`:
   ```bash
   copy .env.example .env
   ```

2. Edit `.env` and fill in your values:
   ```env
   AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
   AZURE_OPENAI_API_KEY=your-actual-api-key
   AZURE_OPENAI_DEPLOYMENT_NAME=gpt-4o-mini
   AZURE_OPENAI_EMBEDDING_DEPLOYMENT=text-embedding-ada-002
   AZURE_OPENAI_API_VERSION=2024-02-01
   ```

## Step 6: Test Connection

Run the test script:
```bash
python scripts/test_azure_connection.py
```

If successful, you'll see: ✅ Azure OpenAI connection successful!

## Cost Estimates (Approximate)

- **GPT-4o-mini**: ~$0.15 per 1M input tokens, ~$0.60 per 1M output tokens
- **text-embedding-ada-002**: ~$0.10 per 1M tokens
- **Expected for this project**: < $5 for development and testing

## Troubleshooting

### Error: "Resource not found"
- Verify endpoint URL is correct
- Check deployment names match exactly
- Ensure models are fully deployed (status: Running)

### Error: "Invalid API key"
- Regenerate key in Azure portal
- Copy the entire key without spaces
- Update .env file

### Error: "Rate limit exceeded"
- Free tier has limits: wait a moment
- Consider upgrading if needed for production

## Alternative: AWS Bedrock Setup

If you prefer AWS Bedrock:
1. Go to [AWS Console](https://console.aws.amazon.com/)
2. Enable Bedrock service
3. Request access to Claude or other models
4. Use boto3 SDK instead of Azure OpenAI SDK
5. Update code in `src/llm_client.py` accordingly

## Next Steps

Once configured, run:
```bash
# Install dependencies
pip install -r requirements.txt

# Index your documents
python scripts/index_documents.py

# Start the chatbot
python app.py
```

Visit http://localhost:8000 to test your chatbot!
