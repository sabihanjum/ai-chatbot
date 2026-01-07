# AWS Quick Reference

## 🔑 AWS Credentials Setup

### Get Your Credentials (One-time setup)

1. **AWS Console Login:** https://console.aws.amazon.com
2. **IAM Dashboard:**
   - Click your name → Security credentials
   - OR Go to IAM → Users → your-user → Security credentials
3. **Create Access Key:**
   - Click "Create access key"
   - Choose "Command Line Interface (CLI)"
   - Save: Access Key ID and Secret Access Key

### Update .env File
```env
AWS_REGION=us-east-1
AWS_ACCESS_KEY_ID=AKIA...your-key...
AWS_SECRET_ACCESS_KEY=wJal...your-secret...
```

---

## ✅ Enable Bedrock Models

1. Go to AWS Console → **Bedrock**
2. Click **Model access** (left menu)
3. Click **Manage model access**
4. Enable these models:
   - ✅ **Anthropic Claude 3 Haiku** (for chat)
   - ✅ **Amazon Titan Text Embeddings** (for embeddings)
5. Click **Save changes**
6. Wait for approval (usually instant)

---

## 🚀 Commands Cheat Sheet

```bash
# Setup
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

# Configure
copy .env.example .env
# Edit .env with AWS credentials

# Test
python scripts/test_azure_connection.py

# Index documents
python scripts/index_documents.py

# Run app
python app.py

# Visit
http://localhost:8000
```

---

## 🔗 Useful Links

| Link | Purpose |
|------|---------|
| https://console.aws.amazon.com | AWS Console |
| https://aws.amazon.com/bedrock/ | Bedrock Service |
| https://console.aws.amazon.com/iam | IAM Management |
| https://console.aws.amazon.com/billing | Billing & Costs |
| https://docs.aws.amazon.com/bedrock/ | Bedrock Docs |

---

## 📊 Model Comparison

### Chat Models

| Model | Speed | Cost | Capability | Use Case |
|-------|-------|------|------------|----------|
| Claude 3 **Haiku** | ⚡⚡⚡ | 💵 | Good | Testing, low budget |
| Claude 3 **Sonnet** | ⚡⚡ | 💵💵 | Great | Production |
| Claude 3 **Opus** | ⚡ | 💵💵💵 | Best | Complex tasks |

### Embedding Models

| Model | Dimension | Speed | Cost |
|-------|-----------|-------|------|
| **Titan Text** | 1536 | Fast | Low |
| **Cohere English** | 1024 | Medium | Medium |

---

## 💰 Estimated Monthly Costs

### Light Usage (testing, <100K tokens/day)
```
Chat: ~$0.50-$1/month
Embeddings: ~$0.10/month
Total: ~$1/month
```

### Medium Usage (production, 1M tokens/day)
```
Chat: ~$50/month
Embeddings: ~$1/month
Total: ~$51/month
```

### Monitor Costs
1. AWS Console → Billing Dashboard
2. Set up budget alerts
3. Use CloudWatch for detailed metrics

---

## 🔒 Security Checklist

- [ ] Never commit `.env` to git
- [ ] Use IAM roles in production (not access keys)
- [ ] Rotate access keys every 90 days
- [ ] Enable CloudTrail for audit logs
- [ ] Use VPC endpoints for private access
- [ ] Enable MFA on AWS account
- [ ] Limit IAM permissions to least privilege

---

## ❓ Common Questions

**Q: How do I change the LLM model?**
```env
# In .env, change:
AWS_BEDROCK_MODEL_ID=anthropic.claude-3-sonnet-20240229-v1:0
```

**Q: Can I use free tier?**
AWS free tier includes $200 free Bedrock credits for 3 months. This covers significant testing.

**Q: How do I monitor usage?**
CloudWatch Dashboard → Bedrock metrics → View tokens used

**Q: What if I exceed my budget?**
Set billing alert: AWS Console → Billing → Budgets → Create Budget

---

## 🐛 Quick Troubleshooting

| Error | Solution |
|-------|----------|
| "AccessDenied" | Check IAM user has Bedrock permissions |
| "Invalid model ID" | Verify model name in .env is exact |
| "Throttling" | You've hit rate limit, add delay |
| "InvalidParameterException" | Check .env format and values |

---

## 📚 Learning Resources

- [Bedrock User Guide](https://docs.aws.amazon.com/bedrock/latest/userguide/)
- [Claude API Docs](https://docs.anthropic.com/claude/)
- [AWS Bedrock Pricing](https://aws.amazon.com/bedrock/pricing/)
- [Boto3 Documentation](https://boto3.amazonaws.com/)

---

**Everything you need to know in one page! 📄**
