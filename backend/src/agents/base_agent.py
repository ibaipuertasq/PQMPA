"""Base agent implementation using Pydantic AI with Claude Haiku."""

import os
from datetime import datetime
from typing import Any, Optional

from loguru import logger

# CRITICAL: Set API key BEFORE importing pydantic_ai
# This must happen at module import time to ensure Pydantic AI can find the key
from core.config import settings
os.environ["ANTHROPIC_API_KEY"] = settings.anthropic_api_key

from pydantic_ai import Agent
from tools.time_tools import get_current_time


# Global agent instance (lazy-initialized)
_chat_agent: Optional[Agent] = None


def get_agent() -> Agent:
    """
    Get or create the chat agent instance (lazy initialization).

    Returns:
        Agent: The chat agent instance
    """
    global _chat_agent

    if _chat_agent is None:
        logger.info("Initializing chat agent with Claude Haiku...")
        logger.info(f"API key configured: {os.environ.get('ANTHROPIC_API_KEY', 'NOT SET')[:20]}...")

        # Create the agent with Claude Haiku (more economical)
        _chat_agent = Agent(
            "anthropic:claude-3-5-haiku-20241022",
            system_prompt=(
                "You are a helpful AI assistant powered by Claude Haiku. "
                "You can help users with various tasks and answer their questions. "
                "When asked about the current time or date, use the get_current_time tool. "
                "Be concise, accurate, and friendly in your responses."
            ),
        )

        # Register the time tool
        @_chat_agent.tool_plain
        def get_current_time_tool() -> str:
            """
            Tool to get the current date and time.

            Returns:
                str: Current date and time in ISO 8601 format.
            """
            logger.info("Agent requesting current time")
            return get_current_time()

        logger.info("Chat agent initialized successfully with Claude Haiku")

    return _chat_agent


async def run_agent(message: str) -> dict[str, Any]:
    """
    Run the agent with a user message and return the response with metadata.

    Args:
        message: User message to process

    Returns:
        dict containing:
            - response (str): Agent's response
            - metadata (dict): Additional information about the interaction

    Raises:
        Exception: If agent execution fails
    """
    start_time = datetime.now()

    try:
        logger.info(f"Running agent with message: {message[:100]}...")

        # Get the agent instance
        agent = get_agent()

        # Run the agent
        result = await agent.run(message)

        end_time = datetime.now()
        duration = (end_time - start_time).total_seconds()

        # Extract response - get the output from the AgentRunResult object
        response_text = result.output

        # Build metadata
        metadata = {
            "model": "claude-3-5-haiku-20241022",
            "timestamp": end_time.isoformat(),
            "duration_seconds": duration,
            "message_length": len(message),
            "response_length": len(response_text),
        }

        # Add usage information if available
        if hasattr(result, "usage") and result.usage:
            metadata["usage"] = {
                "input_tokens": getattr(result.usage, "input_tokens", None),
                "output_tokens": getattr(result.usage, "output_tokens", None),
                "total_tokens": getattr(result.usage, "total_tokens", None),
            }

        logger.info(
            f"Agent response completed in {duration:.2f}s | "
            f"Input: {len(message)} chars | Output: {len(response_text)} chars"
        )

        return {
            "response": response_text,
            "metadata": metadata,
        }

    except Exception as e:
        logger.error(f"Agent execution failed: {e}", exc_info=True)
        raise Exception(f"Failed to process message: {str(e)}") from e
