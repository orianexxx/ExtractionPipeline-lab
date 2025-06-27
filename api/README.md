# Search Embeddings API

A lightweight FastAPI micro-service that converts user queries into CLIP embeddings and performs similarity search against a Qdrant vector store. It is designed to be the gateway in Oriane's video extraction pipeline, allowing clients to quickly discover relevant video frames by text (and soon, image) queries.

## Features

- 🚀 Built with FastAPI for performance and automatic OpenAPI docs (Swagger UI)
- 🔍 `/search-by/text` endpoint for semantic search
- ⚡ Pluggable services layer (embeddings, Qdrant, AWS Batch)
- 📦 Ready-to-run via Docker or bare-metal Python
- 🖥️ GPU-friendly base image (CUDA) for model acceleration

## Quick start (local)

1. **Clone & create virtual-env**
   ```bash
   git clone <repo> && cd ExtractionPipeline/api
   python -m venv .venv
   source .venv/bin/activate
   ```
2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```
3. **Configure environment**
   Copy `.env.example` (or create a new `.env`) in `api/` and adjust values:
   ```bash
   API_PORT=8000
   QDRANT_URL=http://localhost:6333
   QDRANT_COLLECTION=watched_frames
   QDRANT_DIM=512
   # … additional variables (AWS credentials, etc.)
   ```
4. **Run the dev server (hot-reload)**
   ```bash
   ./run-dev.sh
   # or directly
   uvicorn main:app --reload --port $API_PORT
   ```
5. Open `http://localhost:8000/api/docs` in your browser to explore the API.

## Running with Docker

```bash
# Build
cd api
docker build -t search-api .

# Run (ports & env-file)
docker run --env-file .env -p 8000:8000 search-api
```

## API Reference

### `GET /` – Health-check

Returns a simple status payload.

### `POST /search-by/text`

Search for similar frames given a natural language prompt.

Request body

```json
{
  "prompt": "A cat sitting on a sofa",
  "limit": 5
}
```

Successful response (example)

```json
[
  {
    "id": "abc123",
    "score": 0.94,
    "payload": { "title": "Cute cat" }
  }
]
```

> ℹ️ Additional endpoints (image search, content ingestion) are scaffolded in `controllers/` and will be activated in future iterations.

## Environment variables

Key settings are centralized in `config/env_config.py`. The most common variables are:

| Variable                | Purpose                           | Default          |
| ----------------------- | --------------------------------- | ---------------- |
| `API_PORT`              | Port exposed by Uvicorn           | `8000`           |
| `QDRANT_URL`            | URL of Qdrant instance            | –                |
| `QDRANT_KEY`            | Optional API key for Qdrant Cloud | ""               |
| `QDRANT_COLLECTION`     | Vector collection name            | `watched_frames` |
| `AWS_REGION`            | AWS region for Batch/S3           | `us-east-1`      |
| `AWS_ACCESS_KEY_ID`     | IAM credentials                   | –                |
| `AWS_SECRET_ACCESS_KEY` | IAM credentials                   | –                |

See the source file for a complete list.

## Project layout

```
api/
├── app.py                # FastAPI factory & router inclusion
├── main.py               # Uvicorn entrypoint
├── controllers/          # Request handlers (Routers)
├── services/             # Integration with external systems
├── config/               # env & logging configuration
├── tests/                # Pytest test-suite
├── requirements.txt      # Python deps
├── Dockerfile            # Container build
└── run-dev.sh | run.sh   # Helper scripts
```

## Testing

```bash
pytest -q
```

## Contributing

Pull requests are welcome! Please open an issue first to discuss major changes.

---

© 2024 Oriane – All rights reserved.
