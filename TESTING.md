# Testing Guide

This guide covers all ways to test the AdaRoute-RAG application.

## Table of Contents

1. [Quick Test](#quick-test)
2. [Automated Tests](#automated-tests)
3. [Manual API Testing](#manual-api-testing)
4. [Test Coverage](#test-coverage)
5. [Troubleshooting](#troubleshooting)

## Quick Test

### Step 1: Verify Setup

First, make sure everything is installed correctly:

```bash
python3 scripts/verify_setup.py
```

Expected output:
```
==================================================
AdaRoute-RAG Setup Verification
==================================================

Verifying imports...
✓ All imports successful
Verifying corpus file...
✓ Corpus file found: /path/to/data/sample_corpus.json
Verifying classifier...
✓ Classifier works: SIMPLE (confidence: 0.80)
Verifying retriever...
✓ Retriever works: Retrieved 2 documents

==================================================
✓ All checks passed!
```

### Step 2: Run Automated Tests

```bash
make test
```

Or manually:
```bash
PYTHONPATH=. python3 -m pytest tests/ -v
```

## Automated Tests

### Run All Tests

```bash
# Using Makefile (recommended)
make test

# Or directly
PYTHONPATH=. python3 -m pytest tests/ -v

# With coverage report
PYTHONPATH=. python3 -m pytest tests/ -v --cov=adaroute_rag --cov-report=term-missing
```

### Run Specific Test Files

```bash
# Test classifier only
PYTHONPATH=. python3 -m pytest tests/test_classifier_rules.py -v

# Test retriever only
PYTHONPATH=. python3 -m pytest tests/test_sparse_retriever.py -v

# Test routing only
PYTHONPATH=. python3 -m pytest tests/test_routing_policy.py -v

# Test API endpoints only
PYTHONPATH=. python3 -m pytest tests/test_query_endpoint_simple_flow.py -v
```

### Run Specific Test Functions

```bash
# Run a single test
PYTHONPATH=. python3 -m pytest tests/test_classifier_rules.py::test_simple_query_classified_as_simple -v
```

### Test Output Example

```
tests/test_classifier_rules.py::test_simple_query_classified_as_simple PASSED
tests/test_classifier_rules.py::test_comparison_query_classified_as_complex PASSED
tests/test_sparse_retriever.py::test_retrieve_returns_expected_doc PASSED
tests/test_query_endpoint_simple_flow.py::test_query_endpoint_simple_flow PASSED
...
```

## Manual API Testing

### Step 1: Start the Server

In one terminal:

```bash
make run
```

You should see:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete.
```

### Step 2: Test Endpoints

In another terminal, test the API:

#### Health Check

```bash
curl http://localhost:8000/health
```

Expected response:
```json
{"status":"ok"}
```

#### Simple Query (SIMPLE complexity)

```bash
curl -X POST http://localhost:8000/query \
  -H "Content-Type: application/json" \
  -d '{"query_text": "What is the capital of France?"}'
```

Expected response:
```json
{
  "query_id": "some-uuid",
  "answer": "Paris is the capital and most populous city of France...",
  "sources": ["source1", "source2", "source3"],
  "metadata": {
    "complexity_label": "SIMPLE",
    "confidence": 0.80,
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

#### Moderate Query (MODERATE complexity)

```bash
curl -X POST http://localhost:8000/query \
  -H "Content-Type: application/json" \
  -d '{"query_text": "What are the main features of machine learning algorithms?"}'
```

Expected: `complexity_label: "MODERATE"`

#### Complex Query (COMPLEX complexity)

```bash
curl -X POST http://localhost:8000/query \
  -H "Content-Type: application/json" \
  -d '{"query_text": "Compare Paris vs London"}'
```

Expected: `complexity_label: "COMPLEX"`

#### Query with Custom Query ID

```bash
curl -X POST http://localhost:8000/query \
  -H "Content-Type: application/json" \
  -d '{"query_id": "my-custom-id", "query_text": "What is Python?"}'
```

Expected: `query_id: "my-custom-id"`

#### Check Metrics

```bash
curl http://localhost:8000/metrics/basic
```

Expected response:
```json
{
  "classifier": {
    "count": 5,
    "avg_latency_ms": 2.5,
    "errors": 0
  },
  "sparse_retriever": {
    "count": 5,
    "avg_latency_ms": 15.3,
    "errors": 0
  },
  "router": {
    "count": 5,
    "avg_latency_ms": 18.2,
    "errors": 0
  },
  "api": {
    "count": 5,
    "avg_latency_ms": 25.1,
    "errors": 0
  }
}
```

### Using Python requests (Alternative)

If you prefer Python over curl:

```python
import requests

# Health check
response = requests.get("http://localhost:8000/health")
print(response.json())

# Query
response = requests.post(
    "http://localhost:8000/query",
    json={"query_text": "What is the capital of France?"}
)
print(response.json())
```

### Using httpie (Alternative)

If you have `httpie` installed:

```bash
# Install httpie: pip install httpie

# Health check
http GET http://localhost:8000/health

# Query
http POST http://localhost:8000/query query_text="What is Paris?"
```

## Test Coverage

### View Coverage Report

```bash
PYTHONPATH=. python3 -m pytest tests/ --cov=adaroute_rag --cov-report=html
```

Then open `htmlcov/index.html` in your browser to see a detailed coverage report.

### Coverage Target

Sprint 1 aims for **at least 70% coverage** on the implemented code paths.

## What Each Test Validates

### Unit Tests

1. **test_classifier_rules.py**
   - ✅ Simple queries classified as SIMPLE
   - ✅ Comparison queries classified as COMPLEX
   - ✅ Moderate queries classified as MODERATE
   - ✅ Feature extraction works correctly

2. **test_sparse_retriever.py**
   - ✅ BM25 retrieval returns expected documents
   - ✅ Top-k limit is respected
   - ✅ Results are ordered by score
   - ✅ Empty queries handled gracefully

3. **test_routing_policy.py**
   - ✅ SIMPLE → sparse only
   - ✅ MODERATE → sparse only (for Sprint 1)
   - ✅ COMPLEX → sparse only (for Sprint 1)

### Integration Tests

4. **test_query_endpoint_simple_flow.py**
   - ✅ POST /query returns 200
   - ✅ Response includes query_id
   - ✅ Complexity label is correct
   - ✅ Retrieval results are non-empty
   - ✅ Health endpoint works
   - ✅ Metrics endpoint works
   - ✅ Error handling (empty query returns 400)

## Troubleshooting

### Tests Fail with Import Errors

**Problem:** `ModuleNotFoundError: No module named 'adaroute_rag'`

**Solution:** Make sure PYTHONPATH is set:
```bash
PYTHONPATH=. python3 -m pytest tests/ -v
```

### Tests Fail with FileNotFoundError

**Problem:** `FileNotFoundError: data/sample_corpus.json`

**Solution:** Make sure you're running tests from the project root:
```bash
cd /Users/sanju/Code/Ada-RAG
PYTHONPATH=. python3 -m pytest tests/ -v
```

### API Tests Fail (Connection Refused)

**Problem:** Tests can't connect to the API

**Solution:** Integration tests use `AsyncClient` which doesn't require a running server. If you're testing manually, make sure the server is running:
```bash
make run
```

### Coverage Report Not Generated

**Problem:** Coverage report is empty or missing

**Solution:** Install pytest-cov:
```bash
python3 -m pip install pytest-cov
```

## Quick Test Checklist

- [ ] `python3 scripts/verify_setup.py` passes
- [ ] `make test` runs all tests successfully
- [ ] Server starts with `make run`
- [ ] Health endpoint returns `{"status":"ok"}`
- [ ] Query endpoint returns valid response
- [ ] Simple query classified as SIMPLE
- [ ] Comparison query classified as COMPLEX
- [ ] Metrics endpoint shows data after queries

## Next Steps

Once all tests pass, you can:
1. Explore the API with different queries
2. Check the logs in `logs/app.log`
3. Monitor metrics via `/metrics/basic`
4. Extend tests for new features

