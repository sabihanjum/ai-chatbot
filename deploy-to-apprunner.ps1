#!/usr/bin/env pwsh
# Deploy Docker image from ECR to AWS App Runner
# Usage: .\deploy-to-apprunner.ps1 -Region us-east-1 -ServiceName ai-chatbot

param(
    [string]$Region = "us-east-1",
    [string]$ServiceName = "ai-chatbot",
    [string]$EnvFile = ".env"
)

Write-Host "AWS App Runner Deployment Script"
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

# Create IAM role for App Runner (if it doesn't exist)
Write-Host "Checking App Runner IAM roles..."

$AccessRoleName = "AppRunnerECRAccessRole"
$InstanceRoleName = "AppRunnerInstanceRole"

# Check/create ECR access role
aws iam get-role --role-name $AccessRoleName --region $Region 2>$null
if ($LASTEXITCODE -ne 0) {
    Write-Host "Creating ECR access role..."
    
    $trustPolicy = @"
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Principal": {
        "Service": "build.apprunner.amazonaws.com"
      },
      "Action": "sts:AssumeRole"
    }
  ]
}
"@
    
    $trustPolicy | Out-File -FilePath "apprunner-trust-policy.json" -Encoding utf8
    aws iam create-role --role-name $AccessRoleName --assume-role-policy-document file://apprunner-trust-policy.json --region $Region
    aws iam attach-role-policy --role-name $AccessRoleName --policy-arn arn:aws:iam::aws:policy/service-role/AWSAppRunnerServicePolicyForECRAccess --region $Region
    Remove-Item "apprunner-trust-policy.json"
    
    Write-Host "Waiting for role to propagate..."
    Start-Sleep -Seconds 10
} else {
    Write-Host "ECR access role exists"
}

# Check/create instance role
aws iam get-role --role-name $InstanceRoleName --region $Region 2>$null
if ($LASTEXITCODE -ne 0) {
    Write-Host "Creating instance role..."
    
    $instanceTrust = @"
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Principal": {
        "Service": "tasks.apprunner.amazonaws.com"
      },
      "Action": "sts:AssumeRole"
    }
  ]
}
"@
    
    $instanceTrust | Out-File -FilePath "apprunner-instance-trust.json" -Encoding utf8
    aws iam create-role --role-name $InstanceRoleName --assume-role-policy-document file://apprunner-instance-trust.json --region $Region
    aws iam attach-role-policy --role-name $InstanceRoleName --policy-arn arn:aws:iam::aws:policy/AmazonBedrockFullAccess --region $Region
    Remove-Item "apprunner-instance-trust.json"
    
    Write-Host "Waiting for role to propagate..."
    Start-Sleep -Seconds 10
} else {
    Write-Host "Instance role exists"
}

Write-Host ""

# Get role ARNs
$AccessRoleArn = "arn:aws:iam::${AccountId}:role/${AccessRoleName}"
$InstanceRoleArn = "arn:aws:iam::${AccountId}:role/${InstanceRoleName}"

# Read environment variables from .env and format for App Runner
Write-Host "Preparing environment variables..."
$envVars = @()
if (Test-Path $EnvFile) {
    Get-Content $EnvFile | ForEach-Object {
        if ($_ -match '^\s*([^#][^=]+)=(.*)$') {
            $name = $Matches[1].Trim()
            $value = $Matches[2].Trim()
            # Skip AWS credentials (use IAM role instead)
            if ($name -notlike 'AWS_ACCESS_KEY_ID' -and $name -notlike 'AWS_SECRET_ACCESS_KEY') {
                $envVars += "{Name=$name,Value=$value}"
            }
        }
    }
}
$envVarsJson = $envVars -join ','

# Create App Runner service
Write-Host "Creating App Runner service: $ServiceName..."
Write-Host ""

$createCmd = @"
aws apprunner create-service \
  --service-name $ServiceName \
  --region $Region \
  --source-configuration "AuthenticationConfiguration={AccessRoleArn=$AccessRoleArn},ImageRepository={ImageIdentifier=$ImageUri,ImageRepositoryType=ECR,ImageConfiguration={Port=8000,RuntimeEnvironmentVariables=[$envVarsJson]}}" \
  --instance-configuration "Cpu=1 vCPU,Memory=2 GB,InstanceRoleArn=$InstanceRoleArn" \
  --health-check-configuration "Protocol=HTTP,Path=/health,Interval=10,Timeout=5,HealthyThreshold=1,UnhealthyThreshold=5" \
  --query 'Service.ServiceUrl' \
  --output text
"@

# Check if service already exists
aws apprunner list-services --region $Region --query "ServiceSummaryList[?ServiceName=='$ServiceName'].ServiceArn" --output text 2>$null | Out-Null
if ($LASTEXITCODE -eq 0) {
    $existingArn = aws apprunner list-services --region $Region --query "ServiceSummaryList[?ServiceName=='$ServiceName'].ServiceArn" --output text
    if ($existingArn) {
        Write-Host "Service already exists. Updating..."
        
        aws apprunner update-service `
          --service-arn $existingArn `
          --region $Region `
          --source-configuration "AuthenticationConfiguration={AccessRoleArn=$AccessRoleArn},ImageRepository={ImageIdentifier=$ImageUri,ImageRepositoryType=ECR,ImageConfiguration={Port=8000}}" `
          --instance-configuration "InstanceRoleArn=$InstanceRoleArn" `
          --query 'Service.ServiceUrl' `
          --output text
        
        $ServiceUrl = aws apprunner describe-service --service-arn $existingArn --region $Region --query 'Service.ServiceUrl' --output text
    }
} else {
    # Create new service
    $ServiceUrl = aws apprunner create-service `
      --service-name $ServiceName `
      --region $Region `
      --source-configuration "AuthenticationConfiguration={AccessRoleArn=$AccessRoleArn},ImageRepository={ImageIdentifier=$ImageUri,ImageRepositoryType=ECR,ImageConfiguration={Port=8000}}" `
      --instance-configuration "Cpu=1 vCPU,Memory=2 GB,InstanceRoleArn=$InstanceRoleArn" `
      --health-check-configuration "Protocol=HTTP,Path=/health,Interval=10,Timeout=5,HealthyThreshold=1,UnhealthyThreshold=5" `
      --query 'Service.ServiceUrl' `
      --output text
}

if ($LASTEXITCODE -ne 0) {
    Write-Host "ERROR: Failed to create/update App Runner service."
    Write-Host ""
    Write-Host "Manual deployment via console:"
    Write-Host "1. Go to: https://console.aws.amazon.com/apprunner/home?region=$Region#/services"
    Write-Host "2. Click 'Create service'"
    Write-Host "3. Source: Container registry > Amazon ECR"
    Write-Host "4. Image URI: $ImageUri"
    Write-Host "5. Port: 8000"
    Write-Host "6. Add env vars from .env (except AWS credentials)"
    Write-Host "7. Instance role: $InstanceRoleName"
    exit 1
}

Write-Host ""
Write-Host "SUCCESS"
Write-Host ""
Write-Host "Deployment URL: https://$ServiceUrl"
Write-Host ""
Write-Host "Service is deploying (takes 3-5 minutes)..."
Write-Host "Monitor: https://console.aws.amazon.com/apprunner/home?region=$Region#/services"
Write-Host ""
Write-Host "NOTE: You'll need to index documents after first deploy:"
Write-Host "  - Use EFS mount or"
Write-Host "  - Add auto-index on startup"
