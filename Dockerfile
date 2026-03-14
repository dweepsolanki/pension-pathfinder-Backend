# Production Dockerfile for pension_backend
# Target: Google Cloud Run
# Python: 3.11-slim (stable production version)

FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Copy and install dependencies first (layer caching benefit)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy full project
COPY . .

# Cloud Run expects port 8080
EXPOSE 8080

# Run with uvicorn — single worker for Cloud Run (can scale horizontally via instances)
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8080"]
