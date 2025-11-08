"""Chat API endpoints."""

import time
import uuid

from fastapi import APIRouter, HTTPException, status
from loguru import logger

from agents.base_agent import run_agent
from models.chat import ChatRequest, ChatResponse, ErrorResponse

# Create router
router = APIRouter(prefix="/chat", tags=["chat"])


@router.post(
    "",
    response_model=ChatResponse,
    status_code=status.HTTP_200_OK,
    responses={
        500: {"model": ErrorResponse, "description": "Internal server error"},
        400: {"model": ErrorResponse, "description": "Bad request"},
    },
    summary="Send a message to the AI agent",
    description=(
        "Process a user message with the AI agent and return the response. "
        "The agent uses Claude Sonnet 4.5 and can access tools like current time."
    ),
)
async def chat(request: ChatRequest) -> ChatResponse:
    """
    Chat endpoint that processes user messages with the AI agent.

    Args:
        request: ChatRequest containing the user message

    Returns:
        ChatResponse with agent's reply and metadata

    Raises:
        HTTPException: If processing fails
    """
    # Generate unique request ID for tracking
    request_id = str(uuid.uuid4())[:8]
    start_time = time.time()

    try:
        logger.info(
            f"[{request_id}] Chat request received | "
            f"Message length: {len(request.message)} chars | "
            f"Preview: {request.message[:50]}..."
        )

        # Validate message
        if not request.message.strip():
            logger.warning(f"[{request_id}] Empty message received")
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Message cannot be empty",
            )

        # Run the agent
        result = await run_agent(request.message)

        # Calculate response time
        response_time = time.time() - start_time

        logger.info(
            f"[{request_id}] Chat request completed | "
            f"Response time: {response_time:.2f}s | "
            f"Response length: {len(result['response'])} chars"
        )

        return ChatResponse(
            response=result["response"],
            metadata=result["metadata"],
        )

    except HTTPException:
        # Re-raise HTTP exceptions with request ID
        response_time = time.time() - start_time
        logger.warning(f"[{request_id}] HTTP error after {response_time:.2f}s")
        raise

    except Exception as e:
        response_time = time.time() - start_time
        logger.error(
            f"[{request_id}] Chat endpoint error after {response_time:.2f}s: {e}",
            exc_info=True
        )
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to process message: {str(e)}",
        ) from e


@router.get(
    "/health",
    status_code=status.HTTP_200_OK,
    summary="Chat service health check",
    description="Check if the chat service is operational",
)
async def chat_health() -> dict[str, str]:
    """
    Health check endpoint for the chat service.

    Returns:
        dict: Service status
    """
    logger.debug("Chat health check requested")
    return {"status": "healthy", "service": "chat"}
