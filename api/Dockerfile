FROM nvidia/cuda:12.3.0-runtime-ubuntu20.04
FROM python:3.10-slim

# System deps
RUN apt-get update && \
    DEBIAN_FRONTEND=noninteractive \
    apt-get install -y ffmpeg git && \
    rm -rf /var/lib/apt/lists/*

# Python env
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Code
COPY . /app
WORKDIR /app
ENV PYTHONPATH=/app

# ⇢ Choose the role at run-time
CMD ["python", "-m", "src.entrypoint"]
