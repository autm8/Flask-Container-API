# syntax=docker/dockerfile:1.7
FROM python:3.12-slim

# Avoid writing .pyc, keep stdout unbuffered
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    # Default Podman API endpoint (override at runtime)
    PODMAN_API_URL="http://127.0.0.1:9883/v4.0.0/libpod/containers/json?all=true"

# Install minimal OS deps and create a non-root user
RUN adduser --disabled-password --gecos "" appuser && \
    apt-get update && apt-get install -y --no-install-recommends ca-certificates curl && \
    rm -rf /var/lib/apt/lists/*
    
WORKDIR /app

# Copy deps first for better caching
# COPY requirements.txt .
# COPY littlePull .
RUN chmod 777 -R /app

# RUN chmod 666 /app/app_data/database.db

COPY . .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the application code

# Drop privileges
USER appuser

EXPOSE 5000

CMD ["python", "app.py"]

