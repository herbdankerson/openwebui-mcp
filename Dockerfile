FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY pyproject.toml /app/pyproject.toml
COPY src /app/src
ENV PIP_DEFAULT_TIMEOUT=120
RUN pip install .

EXPOSE 8000

CMD ["uvicorn", "openwebui_mcp.server:app", "--host", "0.0.0.0", "--port", "8000"]
