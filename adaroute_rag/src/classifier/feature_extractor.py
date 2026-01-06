"""Feature extraction for query complexity classification."""
import re
from typing import Dict


def extract_features(query_text: str) -> Dict[str, float]:
    """
    Extract simple heuristic features from query text.

    Args:
        query_text: The query text to analyze

    Returns:
        Dictionary of feature names to values
    """
    # Tokenize by splitting on whitespace
    tokens = query_text.strip().split()
    query_length_tokens = len(tokens)

    # Check for comparison words
    comparison_words = ["compare", "vs", "versus", "difference", "different", "similar", "similarity"]
    query_lower = query_text.lower()
    has_comparison_word = any(word in query_lower for word in comparison_words)

    # Approximate entity count via capitalized words (simple heuristic)
    # Count words that start with capital letters (excluding first word if it's a question word)
    capitalized_words = re.findall(r'\b[A-Z][a-z]+\b', query_text)
    # Filter out common question words at start
    question_words = {"What", "Who", "Where", "When", "Why", "How", "Which", "Is", "Are", "Can", "Does", "Do"}
    entity_hint_count = len([w for w in capitalized_words if w not in question_words])

    return {
        "query_length_tokens": float(query_length_tokens),
        "has_comparison_word": float(has_comparison_word),
        "entity_hint_count": float(entity_hint_count),
    }



