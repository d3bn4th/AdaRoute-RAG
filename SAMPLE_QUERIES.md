# Sample Queries Guide

This guide provides sample queries and instructions for testing the AdaRoute-RAG API.

## Prerequisites

1. **Install dependencies** (if not already done):
   ```bash
   make install
   ```

2. **Start the server**:
   ```bash
   make run
   ```
   
   The server will start at `http://localhost:8000`

3. **Keep the server running** in one terminal, and use another terminal for testing.

## Quick Start

### Health Check

First, verify the server is running:

```bash
curl http://localhost:8000/health
```

**Expected output:**
```json
{"status":"ok"}
```

### View API Documentation

Open in your browser:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Sample Queries by Complexity

### SIMPLE Queries

Simple queries are typically short (≤5 tokens) with no entities or comparison words.

#### Example 1: Basic Question
```bash
curl -X POST http://localhost:8000/query \
  -H "Content-Type: application/json" \
  -d '{"query_text": "What is Paris?"}'
```

**Expected classification:** `SIMPLE` (confidence ~0.80)

#### Example 2: Short Query
```bash
curl -X POST http://localhost:8000/query \
  -H "Content-Type: application/json" \
  -d '{"query_text": "What is Python?"}'
```

**Expected classification:** `SIMPLE` (confidence ~0.80)

#### Example 3: Capital City Query
```bash
curl -X POST http://localhost:8000/query \
  -H "Content-Type: application/json" \
  -d '{"query_text": "What is the capital of France?"}'
```

**Expected classification:** `SIMPLE` or `MODERATE` (depending on token count)

### MODERATE Queries

Moderate queries are medium-length (6-10 tokens) with few entities.

#### Example 1: Technical Question
```bash
curl -X POST http://localhost:8000/query \
  -H "Content-Type: application/json" \
  -d '{"query_text": "What are the main features of machine learning algorithms?"}'
```

**Expected classification:** `MODERATE` (confidence ~0.75)

#### Example 2: Descriptive Query
```bash
curl -X POST http://localhost:8000/query \
  -H "Content-Type: application/json" \
  -d '{"query_text": "How does BERT work in natural language processing?"}'
```

**Expected classification:** `MODERATE` (confidence ~0.75)

#### Example 3: Feature Question
```bash
curl -X POST http://localhost:8000/query \
  -H "Content-Type: application/json" \
  -d '{"query_text": "What are the benefits of using Python for data science?"}'
```

**Expected classification:** `MODERATE` (confidence ~0.70-0.75)

### COMPLEX Queries

Complex queries contain comparison words or multiple entities.

#### Example 1: Comparison Query
```bash
curl -X POST http://localhost:8000/query \
  -H "Content-Type: application/json" \
  -d '{"query_text": "Compare Paris vs London"}'
```

**Expected classification:** `COMPLEX` (confidence ~0.85-0.95)

#### Example 2: Difference Query
```bash
curl -X POST http://localhost:8000/query \
  -H "Content-Type: application/json" \
  -d '{"query_text": "What is the difference between Python and Java?"}'
```

**Expected classification:** `COMPLEX` (confidence ~0.85)

#### Example 3: Similarity Query
```bash
curl -X POST http://localhost:8000/query \
  -H "Content-Type: application/json" \
  -d '{"query_text": "What are the similarities between BERT and GPT models?"}'
```

**Expected classification:** `COMPLEX` (confidence ~0.85)

#### Example 4: Multi-Entity Query
```bash
curl -X POST http://localhost:8000/query \
  -H "Content-Type: application/json" \
  -d '{"query_text": "How do Paris, London, and New York compare in terms of population?"}'
```

**Expected classification:** `COMPLEX` (confidence ~0.80)

## Advanced Usage

### Query with Custom Query ID

You can provide your own query ID for tracking:

```bash
curl -X POST http://localhost:8000/query \
  -H "Content-Type: application/json" \
  -d '{"query_id": "my-custom-id-123", "query_text": "What is Paris?"}'
```

**Expected response:** The `query_id` in the response will be `"my-custom-id-123"`

### Query with User ID

You can also include a user ID:

```bash
curl -X POST http://localhost:8000/query \
  -H "Content-Type: application/json" \
  -d '{"user_id": "user-456", "query_text": "What is Python?"}'
```

## Pretty-Printing JSON Output

For better readability, pipe the output through `python3 -m json.tool` or `jq`:

### Using Python
```bash
curl -X POST http://localhost:8000/query \
  -H "Content-Type: application/json" \
  -d '{"query_text": "What is Paris?"}' | python3 -m json.tool
```

### Using jq (if installed)
```bash
curl -X POST http://localhost:8000/query \
  -H "Content-Type: application/json" \
  -d '{"query_text": "What is Paris?"}' | jq
```

## Viewing Metrics

Check performance metrics after running queries:

```bash
curl http://localhost:8000/metrics/basic | python3 -m json.tool
```

**Expected output:**
```json
{
    "api": {
        "count": 5,
        "avg_latency_ms": 2.16,
        "errors": 0
    },
    "classifier": {
        "count": 5,
        "avg_latency_ms": 0.08,
        "errors": 0
    },
    "sparse_retriever": {
        "count": 5,
        "avg_latency_ms": 0.16,
        "errors": 0
    },
    "router": {
        "count": 5,
        "avg_latency_ms": 0.32,
        "errors": 0
    }
}
```

## Example Response Structure

A typical query response looks like this:

```json
{
    "query_id": "77b77617-e1c9-49c4-a379-c8231a97a7e9",
    "answer": "Paris is the capital and most populous city of France. It is located on the Seine River in northern France.",
    "sources": [
        "Paris is the capital and most populous city of France. It is located on the Seine River in northern France.",
        "Python is a high-level programming language known for its simplicity and readability.",
        "BERT is a transformer-based model that has achieved state-of-the-art results on many NLP benchmarks."
    ],
    "metadata": {
        "complexity_label": "MODERATE",
        "confidence": 0.75,
        "routing_decision": {
            "use_sparse": true,
            "use_dense": false,
            "use_graph": false,
            "strategy": "simple_only"
        },
        "num_results": 5
    }
}
```

### Response Fields Explained

- **`query_id`**: Unique identifier for the query (auto-generated if not provided)
- **`answer`**: The generated answer (Sprint 1: top retrieved document)
- **`sources`**: Array of source documents used (top 3)
- **`metadata.complexity_label`**: Classification result (`SIMPLE`, `MODERATE`, or `COMPLEX`)
- **`metadata.confidence`**: Confidence score (0.0 to 1.0)
- **`metadata.routing_decision`**: Which retrieval strategies were used
- **`metadata.num_results`**: Number of documents retrieved

## Alternative: Using httpie

If you have `httpie` installed, you can use a more readable syntax:

```bash
# Install httpie: pip install httpie

# Simple query
http POST http://localhost:8000/query query_text="What is Paris?"

# With custom query ID
http POST http://localhost:8000/query query_id=my-id query_text="What is Python?"
```

## Testing Script

You can create a simple bash script to test multiple queries:

```bash
#!/bin/bash
# test_queries.sh

BASE_URL="http://localhost:8000"

echo "Testing SIMPLE query..."
curl -s -X POST $BASE_URL/query \
  -H "Content-Type: application/json" \
  -d '{"query_text": "What is Paris?"}' | python3 -m json.tool

echo -e "\n\nTesting MODERATE query..."
curl -s -X POST $BASE_URL/query \
  -H "Content-Type: application/json" \
  -d '{"query_text": "What are the main features of machine learning algorithms?"}' | python3 -m json.tool

echo -e "\n\nTesting COMPLEX query..."
curl -s -X POST $BASE_URL/query \
  -H "Content-Type: application/json" \
  -d '{"query_text": "Compare Paris vs London"}' | python3 -m json.tool
```

Make it executable and run:
```bash
chmod +x test_queries.sh
./test_queries.sh
```

## Troubleshooting

### Server Not Running
If you get connection errors, make sure the server is running:
```bash
make run
```

### Port Already in Use
If port 8000 is already in use, you can change it:
```bash
PYTHONPATH=. uvicorn adaroute_rag.src.api.main:app --reload --host 0.0.0.0 --port 8001
```

### Invalid JSON
Make sure your JSON is properly formatted. Use single quotes around the JSON and escape internal quotes:
```bash
# Correct
-d '{"query_text": "What is Paris?"}'

# Incorrect
-d {"query_text": "What is Paris?"}
```

## Understanding Complexity Classification

The classifier uses these rules:

1. **SIMPLE**: Short queries (≤5 tokens) with no entities or comparison words
2. **MODERATE**: Medium-length queries (6-10 tokens) or queries with 1-2 entities
3. **COMPLEX**: Queries with comparison words ("compare", "vs", "difference", etc.) or 3+ entities

**Comparison words trigger COMPLEX:**
- compare, vs, versus, difference, different, similar, similarity

## Next Steps

- Explore the interactive API docs at http://localhost:8000/docs
- Check the logs in the terminal where `make run` is executing
- Review metrics to see performance characteristics
- Try your own queries to see how they're classified

