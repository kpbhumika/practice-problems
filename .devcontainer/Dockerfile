# Simple Python development environment for LeetCode practice
FROM python:3.12-slim

# Set environment variables
ENV PYTHONPATH=/workspace \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

# Set work directory
WORKDIR /workspace

# Install system dependencies
RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        git \
        less \
        build-essential \
    && rm -rf /var/lib/apt/lists/*

# Install Python testing and development tools
RUN pip install --upgrade pip && \
    pip install pytest pytest-cov black flake8 isort

# Create a non-root user
RUN useradd --create-home --shell /bin/bash --uid 1000 developer

# Switch to non-root user
USER developer

# Set working directory
WORKDIR /workspace



