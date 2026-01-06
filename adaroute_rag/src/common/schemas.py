"""Common Pydantic schemas for the API."""
from typing import Any, Dict, List, Literal, Optional

from pydantic import BaseModel, Field


ComplexityLabel = Literal["SIMPLE", "MODERATE", "COMPLEX"]


class QueryRequest(BaseModel):
    """Request model for query endpoint."""

    query_id: Optional[str] = Field(default=None, description="Optional query ID")
    user_id: Optional[str] = Field(default=None, description="Optional user ID")
    query_text: str = Field(..., description="The query text to process", min_length=1)


class QueryResponse(BaseModel):
    """Response model for query endpoint."""

    query_id: str = Field(..., description="Query ID")
    answer: str = Field(..., description="Generated answer")
    sources: Optional[List[str]] = Field(default=None, description="Source documents")
    metadata: Dict[str, Any] = Field(default_factory=dict, description="Additional metadata")



