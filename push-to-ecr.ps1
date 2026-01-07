#!/usr/bin/env pwsh
# Push Docker image to AWS ECR and optionally deploy to ECS/Beanstalk
# Usage: .\push-to-ecr.ps1 -Region us-east-1 -Repository my-chatbot

param(
    [string]$Region = "us-east-1",
    [string]$Repository = "ai-chatbot",
    [string]$Tag = "latest",
    [switch]$Deploy,
    [string]$EnvFile = ".env"
)

Write-Host "AWS ECR Push Script"; Write-Host ""

# Optionally load AWS_* values from .env into process environment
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
    if ($env:AWS_REGION -and -not [string]::IsNullOrWhiteSpace($env:AWS_REGION)) { $Region = $env:AWS_REGION }
    if ($env:AWS_DEFAULT_REGION -and -not [string]::IsNullOrWhiteSpace($env:AWS_DEFAULT_REGION)) { $Region = $env:AWS_DEFAULT_REGION }
}

# Check if AWS CLI is installed
if (-not (Get-Command aws -ErrorAction SilentlyContinue)) {
    Write-Host "ERROR: AWS CLI not found. Install it: https://aws.amazon.com/cli/"
    exit 1
}

# Get AWS account ID
Write-Host "Getting AWS account ID..."
$AccountId = aws sts get-caller-identity --query Account --output text
if ($LASTEXITCODE -ne 0 -or -not $AccountId) {
    Write-Host "ERROR: Failed to get AWS account ID. Check credentials."
    exit 1
}
Write-Host "Account ID: $AccountId"; Write-Host ""

# Build Docker image
Write-Host "Building Docker image..."
docker build -t "${Repository}:${Tag}" .
if ($LASTEXITCODE -ne 0) { Write-Host "ERROR: Docker build failed."; exit 1 }
Write-Host "Image built"; Write-Host ""

# Create ECR repository if it doesn't exist
Write-Host "Checking ECR repository..."
aws ecr describe-repositories --repository-names $Repository --region $Region 2>$null
if ($LASTEXITCODE -ne 0) {
    Write-Host "Creating repository: $Repository"
    aws ecr create-repository --repository-name $Repository --region $Region --image-scanning-configuration scanOnPush=true --image-tag-mutability MUTABLE | Out-Null
    if ($LASTEXITCODE -ne 0) {
        Write-Host "ERROR: Failed to create repository. Check IAM permissions (ecr:CreateRepository)."
        exit 1
    }
    Write-Host "Repository created"
} else { Write-Host "Repository exists" }
Write-Host ""

# Login to ECR
Write-Host "Logging in to ECR..."
aws ecr get-login-password --region $Region | docker login --username AWS --password-stdin "${AccountId}.dkr.ecr.${Region}.amazonaws.com"
if ($LASTEXITCODE -ne 0) { Write-Host "ERROR: ECR login failed."; exit 1 }
Write-Host "Logged in"; Write-Host ""

# Tag image for ECR
$EcrUri = "${AccountId}.dkr.ecr.${Region}.amazonaws.com/${Repository}:${Tag}"
Write-Host "Tagging image: $EcrUri"
docker tag "${Repository}:${Tag}" $EcrUri
Write-Host "Image tagged"; Write-Host ""

# Push to ECR
Write-Host "Pushing image to ECR..."
docker push $EcrUri
if ($LASTEXITCODE -ne 0) { Write-Host "ERROR: Push to ECR failed."; exit 1 }
Write-Host "Image pushed"; Write-Host ""

Write-Host "SUCCESS"
Write-Host "ECR Image URI: $EcrUri"
Write-Host ""
Write-Host "Next steps:"
Write-Host "1) ECS Fargate: create cluster, task def, service; set image to the URI above."
Write-Host "2) Elastic Beanstalk: zip project with Dockerfile and upload."
Write-Host "3) EC2: docker pull URI; docker run -p 8000:8000 --env-file .env URI"
Write-Host ""

if ($Deploy) {
    Write-Host "Deployment mode enabled (-Deploy). Add ECS/Beanstalk API calls here."
}

