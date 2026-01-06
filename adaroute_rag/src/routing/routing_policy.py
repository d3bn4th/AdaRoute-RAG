"""Routing policy for determining retrieval strategy."""
from pydantic import BaseModel

from adaroute_rag.src.common.schemas import ComplexityLabel


class RoutingDecision(BaseModel):
    """Decision about which retrievers to use."""

    use_sparse: bool = True
    use_dense: bool = False
    use_graph: bool = False
    strategy: str = "simple_only"  # "simple_only", "sparse_dense", "sparse_graph", "hybrid"


def get_routing_decision(complexity_label: ComplexityLabel) -> RoutingDecision:
    """
    Determine routing decision based on complexity label.

    Args:
        complexity_label: The complexity classification

    Returns:
        RoutingDecision with flags for which retrievers to use
    """
    if complexity_label == "SIMPLE":
        return RoutingDecision(
            use_sparse=True,
            use_dense=False,
            use_graph=False,
            strategy="simple_only",
        )
    elif complexity_label == "MODERATE":
        return RoutingDecision(
            use_sparse=True,
            use_dense=False,  # Will be enabled in later sprints
            use_graph=False,
            strategy="simple_only",  # Will become "sparse_dense" later
        )
    else:  # COMPLEX
        return RoutingDecision(
            use_sparse=True,
            use_dense=False,  # Will be enabled in later sprints
            use_graph=False,  # Will be enabled in later sprints
            strategy="simple_only",  # Will become "hybrid" later
        )



