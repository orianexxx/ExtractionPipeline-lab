# Dockerfile
FROM nvidia/cuda:12.4.1-runtime-ubuntu22.04

# ---- system deps -----------------------------------------------------------
RUN apt-get update && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
        ffmpeg git curl ca-certificates build-essential python3 python3-pip \
    && rm -rf /var/lib/apt/lists/*

# ---- Python ---------------------------------------------------------------
COPY requirements.txt /tmp/
RUN pip install --no-cache-dir -r /tmp/requirements.txt

# ---- Code -----------------------------------------------------------------
WORKDIR /app
COPY crop_n_frame.py  ./
COPY entrypoint.py    ./
COPY .env.example     ./.env

ENV PYTHONUNBUFFERED=1
ENTRYPOINT ["python3","entrypoint.py"]
