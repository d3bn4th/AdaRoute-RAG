# Quick Start Guide

## 1. Install Dependencies

```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## 2. Verify Setup

```bash
python3 scripts/verify_setup.py
```

## 3. Run the Server

```bash
make run
```

Or:
```bash
PYTHONPATH=. uvicorn adaroute_rag.src.api.main:app --reload
```

## 4. Test the API

In another terminal:

```bash
# Health check
curl http://localhost:8000/health

# Simple query
curl -X POST http://localhost:8000/query \
  -H "Content-Type: application/json" \
  -d '{"query_text": "What is the capital of France?"}'

# Comparison query (should be classified as COMPLEX)
curl -X POST http://localhost:8000/query \
  -H "Content-Type: application/json" \
  -d '{"query_text": "Compare Paris vs London"}'

# Check metrics
curl http://localhost:8000/metrics/basic
```

## 5. Run Tests

```bash
make test
```

## Expected Output

For a simple query, you should see:
- `complexity_label: "SIMPLE"`
- `routing_decision.use_sparse: true`
- An answer with relevant text from the corpus
- Sources array with top documents

For a comparison query:
- `complexity_label: "COMPLEX"`
- Similar routing structure (sparse only for Sprint 1)



