# PQMPA Backend API

Backend API built with FastAPI and Pydantic AI, powered by Claude Sonnet 4.5.

## Features

- **FastAPI** - Modern, fast web framework for building APIs
- **Pydantic AI** - AI agent framework with Claude Sonnet 4.5 integration
- **Structured Logging** - Loguru with JSON formatting for production
- **Type Safety** - Full type hints throughout the codebase
- **Environment Configuration** - Pydantic Settings for robust config management
- **CORS Support** - Configured for cross-origin requests
- **Health Checks** - Built-in health monitoring endpoints
- **Testing** - Pytest-based test suite

## Project Structure

```
backend/
├── src/
│   ├── agents/           # AI agent implementations
│   │   ├── __init__.py
│   │   └── base_agent.py # Claude Sonnet 4.5 agent
│   ├── tools/            # Agent tools
│   │   ├── __init__.py
│   │   └── time_tools.py # Time/date utilities
│   ├── api/              # API routes
│   │   ├── __init__.py
│   │   └── chat.py       # Chat endpoint
│   ├── core/             # Core configuration
│   │   ├── __init__.py
│   │   ├── config.py     # Pydantic Settings
│   │   └── logging_config.py # Loguru setup
│   ├── models/           # Pydantic models
│   │   ├── __init__.py
│   │   └── chat.py       # Request/Response models
│   └── main.py           # FastAPI application
├── tests/                # Test suite
│   └── test_agent.py
├── .env.example          # Environment variables template
├── pyproject.toml        # Poetry dependencies
└── README.md
```

## Prerequisites

- Python 3.11 or higher
- Poetry for dependency management
- Anthropic API key

## Installation

1. **Clone the repository**
   ```bash
   cd backend
   ```

2. **Install Poetry** (if not already installed)
   ```bash
   curl -sSL https://install.python-poetry.org | python3 -
   ```

3. **Install dependencies**
   ```bash
   poetry install
   ```

4. **Set up environment variables**
   ```bash
   cp .env.example .env
   ```

   Edit `.env` and add your Anthropic API key:
   ```env
   ANTHROPIC_API_KEY=your-api-key-here
   ENVIRONMENT=development
   LOG_LEVEL=INFO
   ```

## Running the Application

### Development Mode

```bash
# Activate the virtual environment
poetry shell

# Run the server with auto-reload
python src/main.py
```

Or using uvicorn directly:
```bash
poetry run uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at:
- **API**: http://localhost:8000
- **Interactive Docs**: http://localhost:8000/docs
- **Alternative Docs**: http://localhost:8000/redoc

### Production Mode

```bash
# Set environment to production in .env
ENVIRONMENT=production

# Run with production settings
poetry run uvicorn src.main:app --host 0.0.0.0 --port 8000 --workers 4
```

## API Endpoints

### Health Check
```http
GET /health
```
Returns application health status.

### Chat Endpoint
```http
POST /chat
Content-Type: application/json

{
  "message": "What time is it?"
}
```

Response:
```json
{
  "response": "The current time is 2025-11-07T14:30:45.123456+00:00",
  "metadata": {
    "model": "claude-sonnet-4-20250514",
    "timestamp": "2025-11-07T14:30:45.123456",
    "duration_seconds": 1.23,
    "message_length": 16,
    "response_length": 58,
    "usage": {
      "input_tokens": 50,
      "output_tokens": 20,
      "total_tokens": 70
    }
  }
}
```

### Chat Health Check
```http
GET /chat/health
```
Returns chat service health status.

## Testing

Run the test suite:

```bash
# Run all tests
poetry run pytest

# Run with coverage
poetry run pytest --cov=src --cov-report=html

# Run specific test file
poetry run pytest tests/test_agent.py -v

# Run with verbose output
poetry run pytest -v
```

## Configuration

Configuration is managed through environment variables using Pydantic Settings:

| Variable | Description | Default |
|----------|-------------|---------|
| `ANTHROPIC_API_KEY` | Anthropic API key (required) | - |
| `ENVIRONMENT` | Environment (development/staging/production) | development |
| `LOG_LEVEL` | Logging level (DEBUG/INFO/WARNING/ERROR) | INFO |
| `API_HOST` | API host address | 0.0.0.0 |
| `API_PORT` | API port number | 8000 |
| `ALLOWED_ORIGINS` | CORS allowed origins | http://localhost:3000 |

## Logging

The application uses Loguru for structured logging:

- **Development**: Colorized, human-readable logs to console
- **Production**: JSON-formatted logs to console and rotating files
- All agent interactions are logged with metadata
- Automatic log rotation and compression in production

## Development

### Code Formatting

```bash
# Format code with Black
poetry run black src tests

# Lint with Ruff
poetry run ruff check src tests
```

### Adding New Dependencies

```bash
# Add a new package
poetry add package-name

# Add a dev dependency
poetry add --group dev package-name
```

### Creating New Agents

1. Create a new file in `src/agents/`
2. Define your agent using Pydantic AI
3. Register tools using the `@agent.tool` decorator
4. Export in `src/agents/__init__.py`

Example:
```python
from pydantic_ai import Agent

my_agent = Agent(
    "anthropic:claude-sonnet-4-20250514",
    system_prompt="Your agent's system prompt"
)

@my_agent.tool
async def my_tool() -> str:
    """Tool description."""
    return "Result"
```

### Adding New Tools

1. Create functions in `src/tools/`
2. Add type hints and docstrings
3. Include error handling and logging
4. Export in `src/tools/__init__.py`

## Architecture

The application follows a clean architecture pattern:

- **API Layer** (`api/`): FastAPI routers and endpoints
- **Agent Layer** (`agents/`): Pydantic AI agents with Claude integration
- **Tools Layer** (`tools/`): Reusable tools for agents
- **Models Layer** (`models/`): Pydantic models for validation
- **Core Layer** (`core/`): Configuration and cross-cutting concerns

## Error Handling

- All endpoints include proper error handling
- Errors are logged with full context
- Production mode hides sensitive error details
- Development mode shows detailed error information

## Security Considerations

- API keys are loaded from environment variables
- CORS is configured with specific allowed origins
- Request validation using Pydantic models
- No sensitive data in logs (production mode)

## Performance

- Async/await throughout for concurrent operations
- Efficient logging with minimal overhead
- Connection pooling for API clients
- Configurable worker processes for production

## Troubleshooting

### Common Issues

**Import errors**:
```bash
# Ensure you're in the virtual environment
poetry shell

# Reinstall dependencies
poetry install
```

**API key errors**:
- Check `.env` file exists and contains `ANTHROPIC_API_KEY`
- Verify the API key is valid
- Ensure no extra spaces in the `.env` file

**Port already in use**:
```bash
# Use a different port
python src/main.py --port 8001
```

## License

MIT

## Support

For issues and questions, please open an issue in the repository.
