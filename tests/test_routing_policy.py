"""Unit tests for routing policy."""
import pytest

from adaroute_rag.src.routing.routing_policy import RoutingDecision, get_routing_decision


def test_simple_complexity_uses_only_sparse():
    """Test that SIMPLE complexity routes to sparse only."""
    decision = get_routing_decision("SIMPLE")
    
    assert decision.use_sparse is True
    assert decision.use_dense is False
    assert decision.use_graph is False
    assert decision.strategy == "simple_only"


def test_moderate_complexity_uses_sparse():
    """Test that MODERATE complexity routes to sparse (dense disabled for Sprint 1)."""
    decision = get_routing_decision("MODERATE")
    
    assert decision.use_sparse is True
    assert decision.use_dense is False  # Will be enabled later
    assert decision.use_graph is False
    assert decision.strategy == "simple_only"  # Will change later


def test_complex_complexity_uses_sparse():
    """Test that COMPLEX complexity routes to sparse (others disabled for Sprint 1)."""
    decision = get_routing_decision("COMPLEX")
    
    assert decision.use_sparse is True
    assert decision.use_dense is False  # Will be enabled later
    assert decision.use_graph is False  # Will be enabled later
    assert decision.strategy == "simple_only"  # Will change to "hybrid" later


def test_routing_decision_model():
    """Test RoutingDecision Pydantic model."""
    decision = RoutingDecision(
        use_sparse=True,
        use_dense=False,
        use_graph=False,
        strategy="simple_only",
    )
    
    assert decision.use_sparse is True
    assert decision.model_dump()["use_sparse"] is True



