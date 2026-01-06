"""Classifier models and types."""
from typing import Dict

from pydantic import BaseModel, Field

from adaroute_rag.src.common.schemas import ComplexityLabel


class ComplexityPrediction(BaseModel):
    """Prediction result from the complexity classifier."""

    label: ComplexityLabel
    confidence: float = Field(ge=0.0, le=1.0, description="Confidence score between 0 and 1")
    features: Dict[str, float] = Field(default_factory=dict, description="Extracted features")

