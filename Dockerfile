FROM ghcr.io/astral-sh/uv:python3.14-trixie-slim
WORKDIR /app
COPY pyproject.toml uv.lock ./
RUN uv sync --locked --no-dev --no-cache
COPY models.py ./
USER 10001:10001
CMD [".venv/bin/python", "models.py"]
