# AWS & CI/CD Deployment Guide

## 1. **Manual ECR Push (PowerShell Script)**

Use the included `push-to-ecr.ps1` script to build and push to AWS ECR:

```powershell
# Basic usage
.\push-to-ecr.ps1 -Region us-east-1 -Repository ai-chatbot

# With custom tag
.\push-to-ecr.ps1 -Region us-east-1 -Repository ai-chatbot -Tag v1.0.0

# With deployment flag (for future automation)
.\push-to-ecr.ps1 -Region us-east-1 -Repository ai-chatbot -Deploy
```

**Prerequisites:**
- AWS CLI installed: https://aws.amazon.com/cli/
- AWS credentials configured: `aws configure`
- Docker installed and running
- Permissions: ECR create/push, IAM GetUser, STS GetCallerIdentity

**What it does:**
1. ✅ Authenticates to AWS
2. ✅ Builds Docker image locally
3. ✅ Creates ECR repository (if needed)
4. ✅ Logs in to ECR
5. ✅ Tags image with ECR URI
6. ✅ Pushes image to ECR

**Output Example:**
```
✅ SUCCESS!
ECR Image URI: 123456789.dkr.ecr.us-east-1.amazonaws.com/ai-chatbot:latest
```

---

## 2. **Automated CI/CD (GitHub Actions)**

The `.github/workflows/build-and-deploy.yml` workflow automatically:
- Builds Docker image on every push to `main`/`develop`
- Pushes to ECR
- (Optional) Deploys to ECS/Beanstalk

**Setup:**

### Step 1: Create IAM Role for GitHub Actions

```bash
# Create trust policy (save as trust-policy.json)
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Principal": {
        "Federated": "arn:aws:iam::ACCOUNT_ID:oidc-provider/token.actions.githubusercontent.com"
      },
      "Action": "sts:AssumeRoleWithWebIdentity",
      "Condition": {
        "StringEquals": {
          "token.actions.githubusercontent.com:aud": "sts.amazonaws.com",
          "token.actions.githubusercontent.com:sub": "repo:YOUR_GITHUB_ORG/YOUR_REPO:ref:refs/heads/main"
        }
      }
    }
  ]
}

# Create IAM role
aws iam create-role \
  --role-name github-actions-ecr-role \
  --assume-role-policy-document file://trust-policy.json
```

### Step 2: Attach ECR Permissions

```bash
aws iam attach-role-policy \
  --role-name github-actions-ecr-role \
  --policy-arn arn:aws:iam::aws:policy/AmazonEC2ContainerRegistryPowerUser
```

### Step 3: Add GitHub Secrets

In your GitHub repo → Settings → Secrets and variables → Actions:

```
AWS_ROLE_ARN=arn:aws:iam::ACCOUNT_ID:role/github-actions-ecr-role
SLACK_WEBHOOK=https://hooks.slack.com/services/YOUR/WEBHOOK/URL  (optional)
```

### Step 4: Push & Deploy

- Push to `main` branch
- Workflow automatically triggers
- Check Actions tab for logs
- Image appears in ECR

---

## 3. **Deploy from ECR**

### Option A: ECS Fargate (Recommended)

```bash
# Create ECS cluster
aws ecs create-cluster --cluster-name ai-chatbot-cluster

# Register task definition (update image URI)
aws ecs register-task-definition \
  --family ai-chatbot \
  --network-mode awsvpc \
  --requires-compatibilities FARGATE \
  --cpu 256 \
  --memory 512 \
  --container-definitions '[
    {
      "name": "ai-chatbot",
      "image": "123456789.dkr.ecr.us-east-1.amazonaws.com/ai-chatbot:latest",
      "portMappings": [{"containerPort": 8000}],
      "environment": [
        {"name": "AWS_REGION", "value": "us-east-1"},
        {"name": "PORT", "value": "8000"}
      ],
      "logConfiguration": {
        "logDriver": "awslogs",
        "options": {
          "awslogs-group": "/ecs/ai-chatbot",
          "awslogs-region": "us-east-1",
          "awslogs-stream-prefix": "ecs"
        }
      }
    }
  ]'

# Create service
aws ecs create-service \
  --cluster ai-chatbot-cluster \
  --service-name ai-chatbot-service \
  --task-definition ai-chatbot \
  --desired-count 1 \
  --launch-type FARGATE \
  --network-configuration "awsvpcConfiguration={subnets=[subnet-xxx],securityGroups=[sg-xxx],assignPublicIp=ENABLED}" \
  --load-balancers targetGroupArn=arn:aws:elasticloadbalancing:...,containerName=ai-chatbot,containerPort=8000
```

### Option B: Elastic Beanstalk (Simplest)

1. Create `Dockerrun.aws.json`:
```json
{
  "AWSEBDockerrunVersion": 1,
  "Image": {
    "Name": "123456789.dkr.ecr.us-east-1.amazonaws.com/ai-chatbot:latest",
    "Update": true
  },
  "Ports": [
    {
      "ContainerPort": 8000,
      "HostPort": 80
    }
  ],
  "Logging": "/var/log/eb-docker.log",
  "Volumes": [
    {
      "SourceVolume": "vector_db",
      "Destinations": "/app/vector_db"
    },
    {
      "SourceVolume": "knowledge_base",
      "Destinations": "/app/knowledge_base"
    }
  ]
}
```

2. Create environment:
```bash
eb init -p docker ai-chatbot --region us-east-1
eb create ai-chatbot-env
eb deploy
```

### Option C: EC2 Manual

```bash
# SSH to EC2 instance
ssh -i your-key.pem ec2-user@your-instance-ip

# Install Docker
sudo yum update -y
sudo yum install docker -y
sudo systemctl start docker

# Login to ECR
aws ecr get-login-password --region us-east-1 | \
  docker login --username AWS --password-stdin \
  123456789.dkr.ecr.us-east-1.amazonaws.com

# Pull and run
docker pull 123456789.dkr.ecr.us-east-1.amazonaws.com/ai-chatbot:latest
docker run -d \
  -p 8000:8000 \
  --env-file /path/to/.env \
  -v /data/vector_db:/app/vector_db \
  -v /data/knowledge_base:/app/knowledge_base \
  123456789.dkr.ecr.us-east-1.amazonaws.com/ai-chatbot:latest
```

---

## 4. **Environment Variables in AWS**

When deploying, ensure these are set in your container/service:

```
AWS_REGION=us-east-1
AWS_ACCESS_KEY_ID=your-key
AWS_SECRET_ACCESS_KEY=your-secret
AWS_BEDROCK_MODEL_ID=meta.llama3-8b-instruct-v1:0
AWS_BEDROCK_EMBEDDING_MODEL_ID=amazon.titan-embed-text-v1
PORT=8000
KNOWLEDGE_BASE_PATH=/app/knowledge_base
VECTOR_DB_PATH=/app/vector_db
```

**For ECS/Fargate:** Use AWS Secrets Manager or Parameter Store:
```bash
aws secretsmanager create-secret \
  --name ai-chatbot/aws-credentials \
  --secret-string '{"key":"value"}'
```

---

## 5. **Monitor & Scale**

### CloudWatch Logs
```bash
# View logs
aws logs tail /ecs/ai-chatbot --follow

# Create alarms
aws cloudwatch put-metric-alarm \
  --alarm-name ai-chatbot-cpu \
  --metric-name CPUUtilization \
  --statistic Average \
  --period 300 \
  --threshold 80 \
  --comparison-operator GreaterThanThreshold
```

### Auto Scaling
```bash
# For ECS
aws application-autoscaling register-scalable-target \
  --service-namespace ecs \
  --resource-id service/ai-chatbot-cluster/ai-chatbot-service \
  --scalable-dimension ecs:service:DesiredCount \
  --min-capacity 1 \
  --max-capacity 10
```

---

## 6. **Cost Optimization**

- **ECR:** ~$0.10/GB/month storage
- **Fargate:** ~$30/month (256 CPU, 512 MB RAM)
- **Bedrock:** Pay-per-token (8B model ~$0.03/$0.12 per 1M tokens)
- **ELB:** ~$16/month

**Estimate for small deployment:**
- ECR + Fargate + Bedrock: ~$50-100/month

---

## Troubleshooting

| Issue | Solution |
|-------|----------|
| "no credentials found" | Run `aws configure` or set `AWS_ACCESS_KEY_ID` env vars |
| "Image not found in ECR" | Verify push completed and image URI is correct |
| "CORS errors in browser" | Check CORS configuration in app.py (already set to `*`) |
| "Knowledge base empty" | Mount volumes or add files before container starts |

---

**Ready to deploy? Run:**
```powershell
.\push-to-ecr.ps1 -Region us-east-1 -Repository ai-chatbot
```
