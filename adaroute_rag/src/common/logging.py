"""Structured logging configuration using loguru."""
import sys
from contextvars import ContextVar
from pathlib import Path
from typing import Any, Optional

from loguru import logger

# Context variable for request/query ID
request_id_var: ContextVar[Optional[str]] = ContextVar("request_id", default=None)


def configure_logging(log_level: str = "INFO") -> None:
    """Configure loguru with structured logging."""
    # Remove default handler
    logger.remove()

    # Add custom handler with structured format
    logger.add(
        sys.stdout,
        format=(
            "<green>{time:YYYY-MM-DD HH:mm:ss.SSS}</green> | "
            "<level>{level: <8}</level> | "
            "<cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> | "
            "<yellow>query_id={extra[query_id]}</yellow> | "
            "<level>{message}</level>"
        ),
        level=log_level,
        colorize=True,
    )

    # Add file handler for production
    # Ensure logs directory exists
    logs_dir = Path("logs")
    logs_dir.mkdir(exist_ok=True)
    
    logger.add(
        str(logs_dir / "app.log"),
        rotation="10 MB",
        retention="7 days",
        level=log_level,
        format=(
            "{time:YYYY-MM-DD HH:mm:ss.SSS} | "
            "{level: <8} | "
            "{name}:{function}:{line} | "
            "query_id={extra[query_id]} | "
            "{message}"
        ),
    )


def get_logger(component: str) -> Any:
    """Get a logger instance for a component with query_id support."""
    return logger.bind(component=component)


def set_request_id(query_id: Optional[str]) -> None:
    """Set the current request/query ID in context."""
    request_id_var.set(query_id)
    if query_id:
        logger.configure(extra={"query_id": query_id})
    else:
        logger.configure(extra={"query_id": "N/A"})


def get_request_id() -> Optional[str]:
    """Get the current request/query ID from context."""
    return request_id_var.get()



