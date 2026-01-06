"""FastAPI main application."""
import time
import uuid
from pathlib import Path

from fastapi import FastAPI, HTTPException, Request, status
from fastapi.middleware.cors import CORSMiddleware

from adaroute_rag.src.classifier.classifier_service import ComplexityClassifierService
from adaroute_rag.src.common.config import get_settings
from adaroute_rag.src.common.logging import configure_logging, get_logger, set_request_id
from adaroute_rag.src.common.metrics import metrics_collector, record_metric
from adaroute_rag.src.common.schemas import QueryRequest, QueryResponse
from adaroute_rag.src.retrievers.sparse_retriever import SparseRetriever
from adaroute_rag.src.routing.router_service import RouterService

# Configure logging
settings = get_settings()
configure_logging(settings.log_level)

logger = get_logger("api")

# Initialize FastAPI app
app = FastAPI(
    title="AdaRoute-RAG API",
    description="Adaptive Hybrid Retrieval-Augmented Generation",
    version="0.1.0",
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify allowed origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize services
# Get the project root (3 levels up from this file: api/main.py -> src/api -> src -> adaroute_rag)
# Then go up one more to get to project root
project_root = Path(__file__).parent.parent.parent.parent.parent
corpus_path = project_root / "data" / "sample_corpus.json"
if not corpus_path.exists():
    # Try alternative path (if running from project root directly)
    corpus_path = Path("data") / "sample_corpus.json"
sparse_retriever = SparseRetriever.from_json_file(corpus_path)
classifier_service = ComplexityClassifierService()
router_service = RouterService(
    classifier=classifier_service,
    sparse_retriever=sparse_retriever,
)

logger.info("API services initialized")


@app.middleware("http")
async def logging_middleware(request: Request, call_next):
    """Middleware to log requests and set query_id context."""
    start_time = time.time()

    # Generate a default query_id (will be overridden in endpoint if provided)
    query_id = str(uuid.uuid4())
    set_request_id(query_id)

    # Process request
    response = await call_next(request)

    # Calculate latency
    latency_ms = (time.time() - start_time) * 1000
    record_metric("api", latency_ms, error=(response.status_code >= 500))

    # Try to get query_id from response if available
    try:
        if hasattr(response, "body") and response.status_code == 200:
            # Query ID will be logged in the endpoint itself
            pass
    except Exception:
        pass

    logger.info(
        f"{request.method} {request.url.path} - "
        f"status={response.status_code} - "
        f"latency_ms={latency_ms:.2f}"
    )

    return response


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "ok"}


@app.get("/metrics/basic")
async def get_basic_metrics():
    """Get basic in-memory metrics."""
    return metrics_collector.get_metrics()


@app.post("/query", response_model=QueryResponse, status_code=status.HTTP_200_OK)
async def query(request: QueryRequest):
    """
    Process a query through the AdaRoute-RAG pipeline.

    Flow:
    1. Generate query_id if not provided
    2. Classify query complexity
    3. Route to appropriate retrievers
    4. Return answer with sources
    """
    start_time = time.time()

    try:
        # Validate query
        if not request.query_text or not request.query_text.strip():
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="query_text cannot be empty",
            )

        # Generate query_id if not provided
        query_id = request.query_id or str(uuid.uuid4())
        set_request_id(query_id)

        logger.info(f"Processing query: query_id={query_id}, query_text={request.query_text[:100]}...")

        # Step 1: Classify query complexity
        prediction = classifier_service.predict(request.query_text)

        # Step 2: Route and retrieve
        routing_result = await router_service.route_and_retrieve(
            query_id=query_id,
            query_text=request.query_text,
            prediction=prediction,
        )

        # Step 3: Generate answer (Sprint 1: simple echo of top result)
        retrieval_results = routing_result["retrieval_results"]
        if retrieval_results:
            # Use the top result as the answer for Sprint 1
            top_result = retrieval_results[0]
            answer = top_result["text"]
            sources = [result["text"] for result in retrieval_results[:3]]  # Top 3 as sources
        else:
            answer = "No relevant documents found for this query."
            sources = None

        # Build metadata
        metadata = {
            "complexity_label": prediction.label,
            "confidence": prediction.confidence,
            "routing_decision": routing_result["routing_decision"],
            "num_results": len(retrieval_results),
        }

        latency_ms = (time.time() - start_time) * 1000
        logger.info(f"Query completed: query_id={query_id}, latency_ms={latency_ms:.2f}")

        return QueryResponse(
            query_id=query_id,
            answer=answer,
            sources=sources,
            metadata=metadata,
        )

    except HTTPException:
        raise
    except Exception as e:
        latency_ms = (time.time() - start_time) * 1000
        record_metric("api", latency_ms, error=True)
        logger.exception(f"Unexpected error processing query: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An internal error occurred while processing the query",
        )


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)

