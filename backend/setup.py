"""Setup configuration for PQMPA Backend."""

from setuptools import setup, find_packages

setup(
    name="pqmpa-backend",
    version="0.1.0",
    description="Backend API with FastAPI and Pydantic AI",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    python_requires=">=3.11",
    install_requires=[
        "fastapi>=0.115.0",
        "uvicorn[standard]>=0.32.0",
        "pydantic-ai>=0.0.14",
        "pydantic-settings>=2.6.0",
        "python-dotenv>=1.0.1",
        "loguru>=0.7.2",
        "anthropic>=0.39.0",
    ],
    extras_require={
        "dev": [
            "pytest>=8.3.0",
            "pytest-asyncio>=0.24.0",
            "httpx>=0.27.0",
            "black>=24.10.0",
            "ruff>=0.8.0",
        ]
    },
)
