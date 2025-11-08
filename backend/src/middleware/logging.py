"""Logging middleware for HTTP requests."""

import time
from typing import Callable

from fastapi import Request, Response
from loguru import logger
from starlette.middleware.base import BaseHTTPMiddleware


class LoggingMiddleware(BaseHTTPMiddleware):
    """
    Middleware to log all HTTP requests and responses.

    Logs:
    - Request method, path, client IP
    - Response status code
    - Request processing time
    - Response size
    """

    async def dispatch(self, request: Request, call_next: Callable) -> Response:
        """
        Process the request and log details.

        Args:
            request: Incoming request
            call_next: Next middleware/handler in the chain

        Returns:
            Response: The response from the handler
        """
        # Start timer
        start_time = time.time()

        # Get client info
        client_host = request.client.host if request.client else "unknown"

        # Log request
        logger.info(
            f">> {request.method} {request.url.path} | "
            f"Client: {client_host} | "
            f"User-Agent: {request.headers.get('user-agent', 'unknown')[:50]}"
        )

        # Process request
        try:
            response = await call_next(request)

            # Calculate processing time
            process_time = time.time() - start_time

            # Get response size if available
            response_size = response.headers.get("content-length", "unknown")

            # Log response
            logger.info(
                f"<< {request.method} {request.url.path} | "
                f"Status: {response.status_code} | "
                f"Time: {process_time:.3f}s | "
                f"Size: {response_size} bytes"
            )

            # Add custom header with processing time
            response.headers["X-Process-Time"] = str(process_time)

            return response

        except Exception as e:
            # Calculate processing time even on error
            process_time = time.time() - start_time

            logger.error(
                f"X {request.method} {request.url.path} | "
                f"Error after {process_time:.3f}s: {e}",
                exc_info=True
            )
            raise
