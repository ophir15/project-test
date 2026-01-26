# syntax=docker/dockerfile:1

ARG PYTHON_VERSION=3.11

FROM python:${PYTHON_VERSION}-slim AS base
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
WORKDIR /app

# ---- deps ----
FROM base AS deps
COPY requirements.txt requirements-dev.txt ./
RUN pip install --no-cache-dir -r requirements.txt -r requirements-dev.txt

# ---- test (build will fail if tests fail) ----
    FROM deps AS test
    WORKDIR /app
    ENV PYTHONPATH=/app
    COPY app ./app
    COPY tests ./tests
    RUN pytest -q
    

# ---- runtime ----
FROM base AS runtime
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt
COPY app ./app
EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
