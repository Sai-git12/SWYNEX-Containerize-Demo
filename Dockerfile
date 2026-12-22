FROM python:3.12-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV INPUT_FILE=/app/data/practice-data.csv
ENV OUTPUT_FILE=/app/output/processed-data.csv

RUN groupadd -r appuser && useradd -r -g appuser appuser

COPY app/ ./app/
COPY data/ ./data/

RUN mkdir -p /app/output && \
    chown -R appuser:appuser /app

USER appuser

CMD ["python", "app/main.py"]
