# syntax=docker/dockerfile:1

# Use Python 3.12 slim to ensure wheels availability and smaller image
FROM python:3.12-slim

# Set workdir
WORKDIR /app

# Install system deps (build tools for any extras if needed)
RUN apt-get update -y && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copy dependency files first (leverage Docker layer cache)
COPY requirements.txt ./

# Install Python dependencies
RUN pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir -r requirements.txt

# Copy app source
COPY . .

# Environment defaults for containers
ENV PORT=8000 \
    RELOAD=false \
    PYTHONUNBUFFERED=1

# Expose the port
EXPOSE 8000

# Run the app with uvicorn
CMD ["python", "app.py"]
