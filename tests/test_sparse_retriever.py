"""Unit tests for sparse retriever."""
import pytest

from adaroute_rag.src.retrievers.sparse_retriever import SparseRetriever


@pytest.fixture
def sample_documents():
    """Sample documents for testing."""
    return [
        "Paris is the capital of France.",
        "Machine learning is a subset of artificial intelligence.",
        "Python is a programming language.",
        "The Eiffel Tower is in Paris.",
    ]


@pytest.fixture
def retriever(sample_documents):
    """Create a SparseRetriever instance for testing."""
    return SparseRetriever(sample_documents)


def test_retrieve_returns_expected_doc(retriever):
    """Test that retrieve returns expected document for a known query."""
    results = retriever.retrieve("Paris", top_k=2)
    
    assert len(results) > 0
    assert results[0]["score"] > 0
    assert "doc_id" in results[0]
    assert "text" in results[0]
    assert "score" in results[0]
    
    # Check that Paris-related documents are in results
    texts = [r["text"] for r in results]
    assert any("Paris" in text for text in texts)


def test_retrieve_top_k_limit(retriever):
    """Test that retrieve respects top_k parameter."""
    results = retriever.retrieve("Paris", top_k=2)
    
    assert len(results) <= 2


def test_retrieve_empty_query(retriever):
    """Test retrieve with empty query."""
    results = retriever.retrieve("", top_k=5)
    
    # Should return empty or low-scoring results
    assert isinstance(results, list)


def test_retrieve_no_matches(retriever):
    """Test retrieve with query that has no matches."""
    results = retriever.retrieve("xyzabc123nonexistent", top_k=5)
    
    # Should return empty list or results with score 0
    assert isinstance(results, list)


def test_retrieve_scores_ordered(retriever):
    """Test that results are ordered by score (descending)."""
    results = retriever.retrieve("Paris France", top_k=3)
    
    if len(results) > 1:
        scores = [r["score"] for r in results]
        assert scores == sorted(scores, reverse=True)



