# AdaRoute-RAG: Adaptive Hybrid Retrieval-Augmented Generation

A research project implementing an adaptive RAG system that routes queries to different retrieval strategies based on query complexity.

## Project Overview

AdaRoute-RAG is designed to intelligently route queries to appropriate retrieval mechanisms:
- **SIMPLE** queries → Sparse retrieval (BM25)
- **MODERATE** queries → Sparse + Dense retrieval (future)
- **COMPLEX** queries → Hybrid retrieval with sparse, dense, and graph (future)

## Sprint 1 Status

This sprint implements a **vertical slice** with:
- ✅ Basic project scaffolding
- ✅ FastAPI input service
- ✅ Query complexity classifier (rule-based)
- ✅ Sparse retriever (BM25) with in-memory corpus
- ✅ Routing service wiring classifier + sparse retriever
- ✅ Logging and simple metrics
- ✅ Unit and integration tests

## Project Structure

```
adaroute_rag/
  src/
    api/           # FastAPI application
    classifier/     # Query complexity classifier
    routing/        # Routing service and policies
    retrievers/     # Retrieval implementations (sparse, dense, graph)
    common/         # Shared utilities (config, logging, schemas, metrics)
  tests/           # Unit and integration tests
  scripts/         # Utility scripts
  data/            # Sample corpus and data files
```

## Setup

### Prerequisites

- Python 3.10 or higher
- pip or Poetry

### Installation

1. **Create a virtual environment (recommended):**
   ```bash
   make venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

   Or manually:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

2. **Install dependencies:**
   ```bash
   make install
   ```
   
   Or manually:
   ```bash
   python3 -m pip install -r requirements.txt
   ```
   
   Or with Poetry:
   ```bash
   poetry install
   ```

## Running the Application

### Development Mode

The Makefile automatically sets PYTHONPATH. To run manually:

```bash
make run
```

Or directly (if virtual environment is activated):
```bash
PYTHONPATH=. uvicorn adaroute_rag.src.api.main:app --reload --host 0.0.0.0 --port 8000
```

Or with system Python:
```bash
PYTHONPATH=. python3 -m uvicorn adaroute_rag.src.api.main:app --reload --host 0.0.0.0 --port 8000
```

**Note:** The `PYTHONPATH=.` is required so Python can find the `adaroute_rag` package.

The API will be available at `http://localhost:8000`

### Docker

Build and run with Docker Compose:
```bash
make docker-build
make docker-up
```

Or manually:
```bash
docker-compose up --build
```

## API Endpoints

### POST /query

Process a query through the AdaRoute-RAG pipeline.

**Request:**
```json
{
  "query_id": "optional-id",
  "user_id": "optional-user-id",
  "query_text": "What is the capital of France?"
}
```

**Response:**
```json
{
  "query_id": "generated-or-provided-id",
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

### GET /health

Health check endpoint.

**Response:**
```json
{
  "status": "ok"
}
```

### GET /metrics/basic

Get basic in-memory metrics.

**Response:**
```json
{
  "classifier": {
    "count": 10,
    "avg_latency_ms": 2.5,
    "errors": 0
  },
  "sparse_retriever": {
    "count": 10,
    "avg_latency_ms": 15.3,
    "errors": 0
  },
  ...
}
```

## Testing

### Quick Test

Run all tests with coverage:
```bash
make test
```

Quick test without coverage:
```bash
make test-quick
```

Or use the automated test script:
```bash
./scripts/quick_test.sh
```

### Verify Setup

Before testing, verify your setup:
```bash
python3 scripts/verify_setup.py
```

### Manual API Testing

1. Start the server:
   ```bash
   make run
   ```

2. In another terminal, test the API:
   ```bash
   # Health check
   curl http://localhost:8000/health
   
   # Simple query
   curl -X POST http://localhost:8000/query \
     -H "Content-Type: application/json" \
     -d '{"query_text": "What is the capital of France?"}'
   ```

### Detailed Testing Guide

See [TESTING.md](TESTING.md) for comprehensive testing instructions including:
- Unit tests for each component
- Integration tests for API endpoints
- Manual testing with curl/httpie
- Coverage reports
- Troubleshooting

## Example Queries

Try these queries to see different complexity classifications:

- **SIMPLE**: "What is Paris?"
- **MODERATE**: "What are the main features of machine learning algorithms?"
- **COMPLEX**: "Compare Paris vs London"

## Development

### Code Structure

- **Common utilities** (`src/common/`): Configuration, logging, schemas, metrics
- **Classifier** (`src/classifier/`): Feature extraction and complexity prediction
- **Retrievers** (`src/retrievers/`): Sparse (BM25), Dense (future), Graph (future)
- **Routing** (`src/routing/`): Routing policies and service coordination
- **API** (`src/api/`): FastAPI application and endpoints

### Adding New Components

The system is designed to be extensible:
- Add new retrievers by implementing the same interface as `SparseRetriever`
- Replace the classifier by keeping the same `ComplexityPrediction` interface
- Extend routing policies in `routing_policy.py`

## Environment Variables

- `APP_ENV`: Application environment (`development` or `production`)
- `LOG_LEVEL`: Logging level (`DEBUG`, `INFO`, `WARNING`, `ERROR`)

Create a `.env` file to override defaults:
```
APP_ENV=development
LOG_LEVEL=DEBUG
```

## Future Sprints

- **Sprint 2**: Dense retriever integration
- **Sprint 3**: Graph retriever integration
- **Sprint 4**: Hybrid fusion strategies
- **Sprint 5**: LLM generation integration
- **Sprint 6**: Advanced classifier (DistilBERT)

## License

[Add your license here]

## Contributing

[Add contribution guidelines here]

