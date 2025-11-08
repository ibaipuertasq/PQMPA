"""Logging configuration using Loguru."""

import sys
from pathlib import Path

from loguru import logger

from .config import settings


def setup_logging() -> None:
    """
    Configure Loguru logging with appropriate format based on environment.

    In production: JSON format for structured logging
    In development: Human-readable format with colors
    """
    # Remove default handler
    logger.remove()

    # Configure log format based on environment
    if settings.is_production:
        # JSON format for production (structured logging)
        log_format = (
            "{"
            '"time": "{time:YYYY-MM-DD HH:mm:ss.SSS}", '
            '"level": "{level}", '
            '"message": "{message}", '
            '"module": "{module}", '
            '"function": "{function}", '
            '"line": {line}'
            "}"
        )
        serialize = True
    else:
        # Human-readable format for development
        log_format = (
            "<green>{time:YYYY-MM-DD HH:mm:ss.SSS}</green> | "
            "<level>{level: <8}</level> | "
            "<cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> | "
            "<level>{message}</level>"
        )
        serialize = False

    # Add console handler
    logger.add(
        sys.stdout,
        format=log_format,
        level=settings.log_level,
        colorize=not settings.is_production,
        serialize=serialize,
        backtrace=True,
        diagnose=not settings.is_production,
    )

    # Add file handler with rotation (both in production and development for debugging)
    log_path = Path("logs")
    log_path.mkdir(exist_ok=True)

    # Rotate by size (10 MB) or daily, whichever comes first
    logger.add(
        log_path / "app_{time:YYYY-MM-DD}.log",
        format=log_format,
        level=settings.log_level,
        rotation="10 MB",  # Rotate when file reaches 10 MB
        retention="30 days",  # Keep logs for 30 days
        compression="zip",  # Compress rotated logs
        serialize=serialize,
        backtrace=True,
        diagnose=not settings.is_production,
    )

    logger.info(
        f"Logging configured for {settings.environment} environment with level {settings.log_level}"
    )


# Expose logger for import
__all__ = ["logger", "setup_logging"]
