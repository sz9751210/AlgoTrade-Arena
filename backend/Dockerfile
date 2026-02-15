# Backend Dockerfile
FROM python:3.12-slim

WORKDIR /app

# Install system dependencies (needed for psycopg2 compilation, git for pip install)
RUN apt-get update && apt-get install -y gcc g++ libpq-dev git ca-certificates && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

COPY . .

# Expose port
EXPOSE 8000

# Command to run
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
