#!/usr/bin/env pwsh
# Deploy Docker image from ECR to EC2 and get a public URL
# Usage: .\deploy-to-ec2.ps1 -Region us-east-1

param(
    [string]$Region = "us-east-1",
    [string]$InstanceType = "t3.micro",
    [string]$EnvFile = ".env"
)

Write-Host "AWS EC2 Deployment Script"
Write-Host ""

# Load AWS credentials from .env
if (Test-Path $EnvFile) {
    Write-Host "Loading environment from $EnvFile..."
    Get-Content $EnvFile | ForEach-Object {
        if ($_ -match '^\s*([^#][^=]+)=(.*)$') {
            $name = $Matches[1].Trim()
            $value = $Matches[2].Trim()
            if ($name -like 'AWS_*') {
                Set-Item -Path Env:$name -Value $value
            }
        }
    }
}

# Get AWS account ID
Write-Host "Getting AWS account ID..."
$AccountId = aws sts get-caller-identity --query Account --output text
if ($LASTEXITCODE -ne 0 -or -not $AccountId) {
    Write-Host "ERROR: Failed to get AWS account ID. Check credentials."
    exit 1
}
Write-Host "Account ID: $AccountId"
Write-Host ""

# Image URI
$ImageUri = "${AccountId}.dkr.ecr.${Region}.amazonaws.com/ai-chatbot:latest"
Write-Host "Image URI: $ImageUri"
Write-Host ""

# Create/check security group
Write-Host "Checking security group..."
$SgName = "ai-chatbot-sg"
$SgId = aws ec2 describe-security-groups --group-names $SgName --region $Region --query 'SecurityGroups[0].GroupId' --output text 2>$null
if ($LASTEXITCODE -ne 0 -or $SgId -eq "None") {
    Write-Host "Creating security group: $SgName"
    $SgId = aws ec2 create-security-group --group-name $SgName --description "AI Chatbot Security Group" --region $Region --query 'GroupId' --output text
    
    # Allow HTTP and HTTPS
    aws ec2 authorize-security-group-ingress --group-id $SgId --protocol tcp --port 80 --cidr 0.0.0.0/0 --region $Region
    aws ec2 authorize-security-group-ingress --group-id $SgId --protocol tcp --port 443 --cidr 0.0.0.0/0 --region $Region
    aws ec2 authorize-security-group-ingress --group-id $SgId --protocol tcp --port 8000 --cidr 0.0.0.0/0 --region $Region
    
    Write-Host "Security group created: $SgId"
} else {
    Write-Host "Security group exists: $SgId"
}
Write-Host ""

# Get latest Amazon Linux 2 AMI
Write-Host "Finding latest Amazon Linux 2 AMI..."
$AmiId = aws ec2 describe-images --owners amazon --filters "Name=name,Values=amzn2-ami-hvm-*-x86_64-gp2" --query 'Images | sort_by(@, &CreationDate) | [-1].ImageId' --output text --region $Region
Write-Host "AMI ID: $AmiId"
Write-Host ""

# User data script to run Docker container
$UserData = @"
#!/bin/bash
set -e

# Update system
yum update -y
yum install -y docker git

# Start Docker
systemctl start docker
systemctl enable docker

# Add ec2-user to docker group
usermod -a -G docker ec2-user

# Log in to ECR
aws ecr get-login-password --region $Region | docker login --username AWS --password-stdin ${AccountId}.dkr.ecr.${Region}.amazonaws.com

# Run the chatbot container
docker run -d \
  -p 80:8000 \
  -p 8000:8000 \
  --restart always \
  --name ai-chatbot \
  -e AWS_REGION=${env:AWS_REGION} \
  -e AWS_BEDROCK_MODEL_ID=${env:AWS_BEDROCK_MODEL_ID} \
  -e AWS_BEDROCK_EMBEDDING_MODEL_ID=${env:AWS_BEDROCK_EMBEDDING_MODEL_ID} \
  -e VECTOR_DB_PATH=./vector_db \
  -e KNOWLEDGE_BASE_PATH=./knowledge_base \
  $ImageUri

echo "Container started. Visit http://\$(curl -s http://169.254.169.254/latest/meta-data/public-ipv4):8000"
"@

$UserDataB64 = [Convert]::ToBase64String([System.Text.Encoding]::UTF8.GetBytes($UserData))

# Launch EC2 instance
Write-Host "Launching EC2 instance..."
$InstanceId = aws ec2 run-instances `
  --image-id $AmiId `
  --instance-type $InstanceType `
  --security-group-ids $SgId `
  --iam-instance-profile Name=ec2-bedrock-role `
  --user-data $UserDataB64 `
  --tag-specifications "ResourceType=instance,Tags=[{Key=Name,Value=ai-chatbot}]" `
  --region $Region `
  --query 'Instances[0].InstanceId' `
  --output text

Write-Host "Instance launched: $InstanceId"
Write-Host ""
Write-Host "Waiting for instance to start (30-60 seconds)..."
aws ec2 wait instance-running --instance-ids $InstanceId --region $Region

# Get public IP
$PublicIp = aws ec2 describe-instances --instance-ids $InstanceId --region $Region --query 'Reservations[0].Instances[0].PublicIpAddress' --output text
Write-Host ""
Write-Host "SUCCESS"
Write-Host ""
Write-Host "Public URL: http://$PublicIp"
Write-Host "Direct port 8000: http://${PublicIp}:8000"
Write-Host ""
Write-Host "Container is starting (2-3 minutes for Docker pull and start)..."
Write-Host "Monitor: https://console.aws.amazon.com/ec2/v2/home?region=$Region#Instances:"
Write-Host ""
Write-Host "NOTE: The instance will auto-index on first load if docs are in knowledge_base/"
