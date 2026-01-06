#!/usr/bin/env python3
"""Simple script to verify the setup is correct."""
import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

def verify_imports():
    """Verify that all imports work."""
    print("Verifying imports...")
    try:
        from adaroute_rag.src.common.config import get_settings
        from adaroute_rag.src.common.schemas import QueryRequest, QueryResponse
        from adaroute_rag.src.classifier.classifier_service import ComplexityClassifierService
        from adaroute_rag.src.retrievers.sparse_retriever import SparseRetriever
        from adaroute_rag.src.routing.router_service import RouterService
        print("✓ All imports successful")
        return True
    except ImportError as e:
        print(f"✗ Import error: {e}")
        return False

def verify_corpus():
    """Verify that corpus file exists."""
    print("Verifying corpus file...")
    corpus_path = project_root / "data" / "sample_corpus.json"
    if corpus_path.exists():
        print(f"✓ Corpus file found: {corpus_path}")
        return True
    else:
        print(f"✗ Corpus file not found: {corpus_path}")
        return False

def verify_classifier():
    """Verify classifier works."""
    print("Verifying classifier...")
    try:
        from adaroute_rag.src.classifier.classifier_service import ComplexityClassifierService
        service = ComplexityClassifierService()
        prediction = service.predict("What is Paris?")
        print(f"✓ Classifier works: {prediction.label} (confidence: {prediction.confidence:.2f})")
        return True
    except Exception as e:
        print(f"✗ Classifier error: {e}")
        return False

def verify_retriever():
    """Verify retriever works."""
    print("Verifying retriever...")
    try:
        from adaroute_rag.src.retrievers.sparse_retriever import SparseRetriever
        corpus_path = project_root / "data" / "sample_corpus.json"
        retriever = SparseRetriever.from_json_file(corpus_path)
        results = retriever.retrieve("Paris", top_k=2)
        print(f"✓ Retriever works: Retrieved {len(results)} documents")
        return True
    except Exception as e:
        print(f"✗ Retriever error: {e}")
        return False

if __name__ == "__main__":
    print("=" * 50)
    print("AdaRoute-RAG Setup Verification")
    print("=" * 50)
    print()
    
    results = []
    results.append(verify_imports())
    results.append(verify_corpus())
    results.append(verify_classifier())
    results.append(verify_retriever())
    
    print()
    print("=" * 50)
    if all(results):
        print("✓ All checks passed!")
        sys.exit(0)
    else:
        print("✗ Some checks failed. Please review the errors above.")
        sys.exit(1)



