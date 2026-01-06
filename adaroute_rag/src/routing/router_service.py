"""Router service that coordinates classifier and retrievers."""
import time
from typing import Any, Dict

from adaroute_rag.src.classifier.classifier_service import ComplexityClassifierService
from adaroute_rag.src.classifier.models import ComplexityPrediction
from adaroute_rag.src.common.logging import get_logger
from adaroute_rag.src.common.metrics import record_metric
from adaroute_rag.src.retrievers.sparse_retriever import SparseRetriever
from adaroute_rag.src.routing.routing_policy import RoutingDecision, get_routing_decision

logger = get_logger("router")


class RouterService:
    """Service that routes queries to appropriate retrievers based on complexity."""

    def __init__(
        self,
        classifier: ComplexityClassifierService,
        sparse_retriever: SparseRetriever,
    ):
        """
        Initialize the router service.

        Args:
            classifier: The complexity classifier service
            sparse_retriever: The sparse retriever instance
        """
        self.classifier = classifier
        self.sparse_retriever = sparse_retriever
        logger.info("Initialized RouterService")

    async def route_and_retrieve(
        self,
        query_id: str,
        query_text: str,
        prediction: ComplexityPrediction,
    ) -> Dict[str, Any]:
        """
        Route query based on complexity and retrieve documents.

        Args:
            query_id: Unique query identifier
            query_text: The query text
            prediction: Complexity prediction from classifier

        Returns:
            Dictionary with routing results including:
            - query_id
            - complexity_label
            - routing_decision
            - retrieval_results
        """
        start_time = time.time()

        try:
            # Get routing decision
            routing_decision = get_routing_decision(prediction.label)

            logger.info(
                f"Routing decision for query_id={query_id}: "
                f"complexity={prediction.label}, strategy={routing_decision.strategy}"
            )

            # Retrieve documents based on routing decision
            retrieval_results = []

            if routing_decision.use_sparse:
                sparse_results = self.sparse_retriever.retrieve(query_text, top_k=5)
                retrieval_results.extend(sparse_results)
                logger.info(f"Retrieved {len(sparse_results)} documents from sparse retriever")

            # TODO: Add dense and graph retrievers in later sprints
            if routing_decision.use_dense:
                logger.warning("Dense retriever not yet implemented")
            if routing_decision.use_graph:
                logger.warning("Graph retriever not yet implemented")

            latency_ms = (time.time() - start_time) * 1000
            record_metric("router", latency_ms, error=False)

            result = {
                "query_id": query_id,
                "complexity_label": prediction.label,
                "routing_decision": routing_decision.model_dump(),
                "retrieval_results": retrieval_results,
            }

            logger.info(f"Routing completed for query_id={query_id}, latency_ms={latency_ms:.2f}")

            return result

        except Exception as e:
            latency_ms = (time.time() - start_time) * 1000
            record_metric("router", latency_ms, error=True)
            logger.error(f"Error in routing for query_id={query_id}: {e}")
            raise



