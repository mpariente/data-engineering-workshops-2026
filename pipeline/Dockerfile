FROM python:3.13.11-slim

COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/


# Add virtual environment to PATH so we can use installed packages
ENV PATH="/code/.venv/bin:$PATH"


WORKDIR /code
COPY "pyproject.toml" "uv.lock" ".python-version" ./
# Install dependencies from lock file (ensures reproducible builds)
RUN uv sync --locked

COPY ingest_data_from_parquet.py .

ENTRYPOINT ["python", "ingest_data_from_parquet.py"]