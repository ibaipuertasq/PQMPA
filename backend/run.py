"""Script to run the FastAPI application."""

import os
import sys
from pathlib import Path

# Add src to Python path
src_path = Path(__file__).parent / "src"
sys.path.insert(0, str(src_path))

if __name__ == "__main__":
    import uvicorn
    from core.config import settings

    # Set ANTHROPIC_API_KEY environment variable BEFORE starting uvicorn
    # This ensures it's available in worker processes
    os.environ["ANTHROPIC_API_KEY"] = settings.anthropic_api_key

    uvicorn.run(
        "main:app",
        host=settings.api_host,
        port=settings.api_port,
        reload=False,  # Disabled to ensure env vars propagate correctly
        log_level=settings.log_level.lower(),
    )
