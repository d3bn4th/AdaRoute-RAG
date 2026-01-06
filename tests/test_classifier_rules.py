"""Unit tests for query complexity classifier."""
import pytest

from adaroute_rag.src.classifier.classifier_service import ComplexityClassifierService
from adaroute_rag.src.classifier.feature_extractor import extract_features


def test_simple_query_classified_as_simple():
    """Test that a simple query is classified as SIMPLE."""
    service = ComplexityClassifierService()
    prediction = service.predict("What is Paris?")
    
    assert prediction.label == "SIMPLE"
    assert prediction.confidence > 0.0
    assert "query_length_tokens" in prediction.features


def test_comparison_query_classified_as_complex():
    """Test that a comparison query is classified as COMPLEX."""
    service = ComplexityClassifierService()
    prediction = service.predict("Compare Paris vs London")
    
    assert prediction.label == "COMPLEX"
    assert prediction.confidence > 0.0
    assert prediction.features["has_comparison_word"] == 1.0


def test_moderate_query_classified_as_moderate():
    """Test that a moderate query is classified as MODERATE."""
    service = ComplexityClassifierService()
    prediction = service.predict("What are the main features of machine learning algorithms?")
    
    assert prediction.label == "MODERATE"
    assert prediction.confidence > 0.0


def test_feature_extraction():
    """Test feature extraction functionality."""
    features = extract_features("Compare Paris and London")
    
    assert "query_length_tokens" in features
    assert "has_comparison_word" in features
    assert "entity_hint_count" in features
    assert features["has_comparison_word"] == 1.0
    assert features["query_length_tokens"] == 3.0


def test_feature_extraction_no_comparison():
    """Test feature extraction for non-comparison query."""
    features = extract_features("What is the capital of France?")
    
    assert features["has_comparison_word"] == 0.0
    assert features["query_length_tokens"] > 0



