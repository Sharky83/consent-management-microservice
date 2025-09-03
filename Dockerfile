# Use official Python image
FROM python:3.11-slim

WORKDIR /app

# Install uv and dependencies
RUN pip install uv
COPY pyproject.toml ./
RUN uv pip install --system fastapi uvicorn pydantic pytest httpx slowapi

COPY app ./app

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
