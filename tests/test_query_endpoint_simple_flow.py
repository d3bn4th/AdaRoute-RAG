"""Integration tests for query endpoint."""
import pytest
from httpx import AsyncClient

from adaroute_rag.src.api.main import app


@pytest.mark.asyncio
async def test_query_endpoint_simple_flow():
    """Test POST /query with a simple query end-to-end."""
    async with AsyncClient(app=app, base_url="http://test") as client:
        response = await client.post(
            "/query",
            json={
                "query_text": "What is the capital of France?",
            },
        )
    
    assert response.status_code == 200
    data = response.json()
    
    assert "query_id" in data
    assert data["query_id"] is not None
    assert len(data["query_id"]) > 0
    
    assert "answer" in data
    assert isinstance(data["answer"], str)
    assert len(data["answer"]) > 0
    
    assert "metadata" in data
    assert data["metadata"]["complexity_label"] == "SIMPLE"
    assert "confidence" in data["metadata"]
    assert "routing_decision" in data["metadata"]
    assert "num_results" in data["metadata"]


@pytest.mark.asyncio
async def test_query_endpoint_with_query_id():
    """Test POST /query with provided query_id."""
    async with AsyncClient(app=app, base_url="http://test") as client:
        response = await client.post(
            "/query",
            json={
                "query_id": "test-query-123",
                "query_text": "What is machine learning?",
            },
        )
    
    assert response.status_code == 200
    data = response.json()
    
    assert data["query_id"] == "test-query-123"


@pytest.mark.asyncio
async def test_query_endpoint_empty_query():
    """Test POST /query with empty query returns 400."""
    async with AsyncClient(app=app, base_url="http://test") as client:
        response = await client.post(
            "/query",
            json={
                "query_text": "",
            },
        )
    
    assert response.status_code == 400


@pytest.mark.asyncio
async def test_query_endpoint_comparison_query():
    """Test POST /query with comparison query classified as COMPLEX."""
    async with AsyncClient(app=app, base_url="http://test") as client:
        response = await client.post(
            "/query",
            json={
                "query_text": "Compare Paris vs London",
            },
        )
    
    assert response.status_code == 200
    data = response.json()
    
    assert data["metadata"]["complexity_label"] == "COMPLEX"
    assert "answer" in data
    assert len(data["answer"]) > 0


@pytest.mark.asyncio
async def test_health_endpoint():
    """Test GET /health endpoint."""
    async with AsyncClient(app=app, base_url="http://test") as client:
        response = await client.get("/health")
    
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ok"


@pytest.mark.asyncio
async def test_metrics_endpoint():
    """Test GET /metrics/basic endpoint."""
    # First make a query to generate some metrics
    async with AsyncClient(app=app, base_url="http://test") as client:
        await client.post(
            "/query",
            json={"query_text": "What is Python?"},
        )
        
        response = await client.get("/metrics/basic")
    
    assert response.status_code == 200
    data = response.json()
    
    # Check that metrics exist
    assert isinstance(data, dict)
    # Should have metrics for at least one component
    assert len(data) > 0



