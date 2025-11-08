"""Time-related tools for Pydantic AI agents."""

from datetime import datetime, timezone
from typing import Any

from loguru import logger


def get_current_time() -> str:
    """
    Get the current date and time in ISO 8601 format.

    Returns:
        str: Current date and time in ISO format with timezone information.

    Example:
        >>> get_current_time()
        '2025-11-07T14:30:45.123456+00:00'
    """
    try:
        current_time = datetime.now(timezone.utc)
        iso_time = current_time.isoformat()

        logger.debug(f"Current time requested: {iso_time}")

        return iso_time
    except Exception as e:
        logger.error(f"Error getting current time: {e}")
        raise


def get_current_time_formatted(format_str: str = "%Y-%m-%d %H:%M:%S") -> str:
    """
    Get the current date and time in a custom format.

    Args:
        format_str: Format string for datetime.strftime (default: "%Y-%m-%d %H:%M:%S")

    Returns:
        str: Formatted current date and time.

    Example:
        >>> get_current_time_formatted("%B %d, %Y at %I:%M %p")
        'November 07, 2025 at 02:30 PM'
    """
    try:
        current_time = datetime.now(timezone.utc)
        formatted_time = current_time.strftime(format_str)

        logger.debug(f"Current time requested with format '{format_str}': {formatted_time}")

        return formatted_time
    except Exception as e:
        logger.error(f"Error formatting current time: {e}")
        raise
