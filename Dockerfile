FROM python:3.10-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Copy dependency files
COPY pyproject.toml requirements.txt ./

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY adaroute_rag/ ./adaroute_rag/
COPY data/ ./data/

# Create logs directory
RUN mkdir -p logs

# Expose port
EXPOSE 8000

# Set environment variables
ENV PYTHONPATH=/app
ENV APP_ENV=production
ENV LOG_LEVEL=INFO

# Run the application
CMD ["uvicorn", "adaroute_rag.src.api.main:app", "--host", "0.0.0.0", "--port", "8000"]



