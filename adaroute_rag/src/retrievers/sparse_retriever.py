"""Sparse retriever using BM25."""
import json
import time
from pathlib import Path
from typing import List, Union

from rank_bm25 import BM25Okapi

from adaroute_rag.src.common.logging import get_logger
from adaroute_rag.src.common.metrics import record_metric

logger = get_logger("sparse_retriever")


class SparseRetriever:
    """BM25-based sparse retriever."""

    def __init__(self, documents: List[str]):
        """
        Initialize the sparse retriever with a corpus.

        Args:
            documents: List of document texts to index
        """
        self.documents = documents
        # Tokenize documents for BM25
        tokenized_docs = [doc.lower().split() for doc in documents]
        self.bm25 = BM25Okapi(tokenized_docs)
        logger.info(f"Initialized SparseRetriever with {len(documents)} documents")

    def retrieve(self, query: str, top_k: int = 5) -> List[dict]:
        """
        Retrieve top-k documents for a query using BM25.

        Args:
            query: The query text
            top_k: Number of documents to retrieve

        Returns:
            List of dicts with keys: 'doc_id', 'text', 'score'
        """
        start_time = time.time()

        try:
            # Tokenize query
            tokenized_query = query.lower().split()

            # Get BM25 scores
            scores = self.bm25.get_scores(tokenized_query)

            # Get top-k indices
            top_indices = sorted(
                range(len(scores)),
                key=lambda i: scores[i],
                reverse=True,
            )[:top_k]

            # Build results
            results = [
                {
                    "doc_id": idx,
                    "text": self.documents[idx],
                    "score": float(scores[idx]),
                }
                for idx in top_indices
                if scores[idx] > 0  # Only return documents with positive scores
            ]

            latency_ms = (time.time() - start_time) * 1000
            record_metric("sparse_retriever", latency_ms, error=False)

            logger.info(
                f"Retrieved {len(results)} documents for query, "
                f"top_k={top_k}, latency_ms={latency_ms:.2f}"
            )

            return results

        except Exception as e:
            latency_ms = (time.time() - start_time) * 1000
            record_metric("sparse_retriever", latency_ms, error=True)
            logger.error(f"Error retrieving documents: {e}")
            return []

    @classmethod
    def from_json_file(cls, file_path: Union[str, Path]) -> "SparseRetriever":
        """
        Create a SparseRetriever from a JSON file containing documents.

        Args:
            file_path: Path to JSON file with list of document strings

        Returns:
            SparseRetriever instance
        """
        path = Path(file_path)
        if not path.exists():
            raise FileNotFoundError(f"Corpus file not found: {file_path}")

        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)

        if isinstance(data, list):
            documents = data
        elif isinstance(data, dict) and "documents" in data:
            documents = data["documents"]
        else:
            raise ValueError(f"Invalid JSON format in {file_path}. Expected list or dict with 'documents' key.")

        return cls(documents)



