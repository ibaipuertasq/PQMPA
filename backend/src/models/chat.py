"""Chat models for API requests and responses."""

from datetime import datetime
from typing import Any

from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    """Request model for chat endpoint."""

    message: str = Field(
        ...,
        description="User message to send to the agent",
        min_length=1,
        max_length=10000,
        examples=["What time is it?", "Hello! Can you help me?"],
    )

    class Config:
        """Pydantic configuration."""

        json_schema_extra = {
            "example": {
                "message": "What is the current date and time?",
            }
        }


class ChatResponse(BaseModel):
    """Response model for chat endpoint."""

    response: str = Field(
        ...,
        description="Agent's response to the user message",
    )
    metadata: dict[str, Any] = Field(
        default_factory=dict,
        description="Additional metadata about the response",
    )

    class Config:
        """Pydantic configuration."""

        json_schema_extra = {
            "example": {
                "response": "The current date and time is 2025-11-07T14:30:45.123456+00:00",
                "metadata": {
                    "model": "claude-sonnet-4.5",
                    "timestamp": "2025-11-07T14:30:45.123456",
                    "tokens_used": 150,
                },
            }
        }


class ErrorResponse(BaseModel):
    """Error response model."""

    error: str = Field(
        ...,
        description="Error message",
    )
    detail: str | None = Field(
        default=None,
        description="Detailed error information",
    )
    timestamp: datetime = Field(
        default_factory=lambda: datetime.now(),
        description="Error timestamp",
    )

    class Config:
        """Pydantic configuration."""

        json_schema_extra = {
            "example": {
                "error": "Agent error",
                "detail": "Failed to process message",
                "timestamp": "2025-11-07T14:30:45.123456",
            }
        }
