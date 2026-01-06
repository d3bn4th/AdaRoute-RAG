"""Query complexity classifier service."""
import time

from adaroute_rag.src.classifier.feature_extractor import extract_features
from adaroute_rag.src.classifier.models import ComplexityPrediction
from adaroute_rag.src.common.logging import get_logger
from adaroute_rag.src.common.metrics import record_metric
from adaroute_rag.src.common.schemas import ComplexityLabel

logger = get_logger("classifier")


class ComplexityClassifierService:
    """Service for classifying query complexity using rule-based logic."""

    def predict(self, query_text: str) -> ComplexityPrediction:
        """
        Predict query complexity using rule-based heuristics.

        Args:
            query_text: The query text to classify

        Returns:
            ComplexityPrediction with label, confidence, and features
        """
        start_time = time.time()

        try:
            # Extract features
            features = extract_features(query_text)

            query_length = int(features["query_length_tokens"])
            has_comparison = bool(features["has_comparison_word"])
            entity_count = int(features["entity_hint_count"])

            # Rule-based classification
            if has_comparison:
                # Comparison queries are typically complex
                label: ComplexityLabel = "COMPLEX"
                confidence = 0.85
            elif query_length <= 5 and entity_count == 0:
                # Short, simple queries
                label = "SIMPLE"
                confidence = 0.80
            elif query_length <= 10 and entity_count <= 1:
                # Medium length, few entities
                label = "MODERATE"
                confidence = 0.75
            elif entity_count >= 3:
                # Multiple entities suggest complexity
                label = "COMPLEX"
                confidence = 0.80
            else:
                # Default to moderate
                label = "MODERATE"
                confidence = 0.70

            # Adjust confidence based on how strong the rules match
            if has_comparison and query_length > 5:
                confidence = min(0.95, confidence + 0.1)

            latency_ms = (time.time() - start_time) * 1000
            record_metric("classifier", latency_ms, error=False)

            logger.info(
                f"Classified query: label={label}, confidence={confidence:.2f}, "
                f"features={features}, latency_ms={latency_ms:.2f}"
            )

            return ComplexityPrediction(
                label=label,
                confidence=confidence,
                features=features,
            )

        except Exception as e:
            latency_ms = (time.time() - start_time) * 1000
            record_metric("classifier", latency_ms, error=True)
            logger.error(f"Error classifying query: {e}")
            # Return default prediction on error
            return ComplexityPrediction(
                label="MODERATE",
                confidence=0.5,
                features={},
            )


async def classify_query(query_text: str) -> ComplexityPrediction:
    """
    Async adapter for FastAPI to classify a query.

    Args:
        query_text: The query text to classify

    Returns:
        ComplexityPrediction
    """
    service = ComplexityClassifierService()
    return service.predict(query_text)

