# syntax=docker/dockerfile:1
FROM python:3.14-slim AS builder

# Copy the uv CLI from its image so we can manage Python dependencies
COPY --from=ghcr.io/astral-sh/uv:0.11.7 /uv /bin/uv

# Configure uv: compile bytecode, use copy link mode, and never download Python runtimes
ENV UV_COMPILE_BYTECODE=1 UV_LINK_MODE=copy UV_PYTHON_DOWNLOADS=never

# Set the working directory for the application
WORKDIR /app


### Dependency manifests only: this layer is cached until dependencies change
# Copy workspace-level lock files to leverage Docker layer caching
COPY pyproject.toml uv.lock ./

# Copy package metadata for the shared "common" module
COPY platform/common/pyproject.toml platform/common/
# Copy package metadata for the shop-core service
COPY services/shop-core/pyproject.toml services/shop-core/

# Resolve and sync production dependencies for shop-core only, without installing workspace packages
RUN uv sync --frozen --no-dev --package shop-core --no-install-workspace


### Source code
# Copy actual source code for the shared "common" module
COPY platform/common platform/common
# Copy actual source code for the shop-core service
COPY services/shop-core services/shop-core

# Final sync to install local packages from source in non-editable mode
RUN uv sync --frozen --no-dev --package shop-core --no-editable



# Final runtime image (no build tools) kept minimal for smaller attack surface
FROM python:3.14-slim

# Create an unprivileged system user to run the app (no shell, no home directory)
RUN useradd --system --no-create-home --uid 10001 app

# Bring the virtual environment built in the previous stage into the runtime image
COPY --from=builder /app/.venv /app/.venv

# Ensure venv binaries take precedence and make Python output unbuffered
ENV PATH="/app/.venv/bin:$PATH" PYTHONUNBUFFERED=1

# Drop root privileges and run processes as the non-root 'app' user
USER app

# Document the TCP port the service listens on
EXPOSE 8000

# Launch the ASGI server (Uvicorn) binding to all interfaces on port 8000
CMD ["uvicorn", "shop_core.main:app", "--host", "0.0.0.0", "--port", "8000"]