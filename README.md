# Extraction Pipeline

GPU-accelerated, production-ready pipeline for cropping videos and extracting scene frames at scale.

![CI](https://img.shields.io/badge/build-passing-brightgreen)
![License](https://img.shields.io/badge/license-MIT-blue)

---

## ✨ Features

- **End-to-end automation** – downloads raw videos from S3, crops any black borders, extracts scene-representative frames, and uploads results back to S3.
- **GPU acceleration** – leverages CUDA-enabled FFmpeg & OpenCV for real-time processing.
- **Serverless-ish scaling** – AWS Batch automatically provisions GPU EC2 instances (g5.xlarge/g4dn.xlarge) on-demand.
- **Infrastructure as Code** – fully reproducible Terraform configuration.
- **Observability & resiliency** – PostgreSQL keeps track of successes/errors so jobs can be retried safely.
- **Extensible** – easily plug-in additional phases such as embeddings or caption generation.

---

## 📑 Table of Contents

1. [Architecture](#-architecture)
2. [Quick Start](#-quick-start)
3. [AWS Deployment](#-aws-deployment)
4. [Environment Variables](#-environment-variables)
5. [Usage](#-usage)
6. [Directory Structure](#-directory-structure)
7. [Developer Guide](#-developer-guide)
8. [C++ Native Build](#-c-native-build)
9. [TypeScript Utility Scripts](#-typescript-utility-scripts)
10. [Maintenance Scripts](#-maintenance-scripts)
11. [Roadmap](#-roadmap)
12. [License](#-license)
13. [Support](#-support)

---

## 🏗️ Architecture

```mermaid
graph TD;
    A[S3 ‑ Raw Videos] -->|trigger job| B[AWS Batch];
    subgraph Batch Worker
        B --> C[Docker Container]
        C --> D[CUDA FFmpeg + OpenCV]
    end
    D --> E[/WorkDir/]
    E -->|upload frames| F[S3 ‑ Frames]
    C -->|status↑| G[(PostgreSQL)]
```

1. A presigned AWS Batch job is submitted with a JSON payload (`JOB_INPUT`).
2. The GPU worker downloads the source video, executes the **Phase 1 – Smart Crop** and **Phase 2 – Scene Frame Extraction** (see `src/py/crop_n_frame.py`).
3. Extracted frames are uploaded back to S3 and the database row is marked **done**.

---

## 🚀 Quick Start

> Requires an NVIDIA GPU with CUDA and a modern C++ tool-chain.

### 1. Native (recommended)

```bash
# Compile and run
cd src/cpp
./build.sh            # or ./crop/build.sh for full CMake project
./crop_n_frame <input.mp4> <output_dir>
```

### 2. Python Reference Implementation (fallback)

```bash
cd src/py
./create_venv.sh && ./1_install.sh && ./2_build.sh
python entrypoint_local.py '{"platform":"instagram","code":"abddb8"}'
```

---

## ☁️ AWS Deployment

```bash
# (build from repo root)

# 1. Provision infrastructure
cd terraform
terraform init && terraform apply   # creates VPC, IAM, Batch, ECR, RDS …

# 2. Build & push the GPU image to ECR
cd ../src/py
./push_image.sh

# 3. Submit a job (example)
aws batch submit-job \
  --job-name extract-test \
  --job-queue gpu-queue \
  --job-definition extract-frames \
  --container-overrides '{"environment":[{"name":"JOB_INPUT","value":"[{\"platform\":\"instagram\",\"code\":\"abddb8\"}]"}]}'
```

The job can be monitored in the AWS Batch console. Logs are streamed to CloudWatch.

---

## 🔧 Environment Variables

The container (and local `.env`) must expose:

| Name                      | Description                                                |
| ------------------------- | ---------------------------------------------------------- |
| `AWS_REGION`              | AWS region (e.g. `us-east-1`)                              |
| `S3_VIDEOS_BUCKET`        | Bucket containing raw videos                               |
| `S3_FRAMES_BUCKET`        | Bucket to upload extracted frames                          |
| `DB_HOST` / `DB_PORT`     | Aurora/PostgreSQL endpoint                                 |
| `DB_USER` / `DB_PASSWORD` | Database credentials                                       |
| `DB_NAME`                 | Database name                                              |
| `JOB_INPUT`               | **Batch-only**: JSON array with `{platform, code}` objects |

When running via AWS Batch most of these are injected automatically by the job definition (see `terraform/main.tf`).

---

## 🛠️ Usage

### Input JSON

```json
[
  { "platform": "instagram", "code": "abddb8" },
  { "platform": "instagram", "code": "cd3f21" }
]
```

Provide this payload through the `JOB_INPUT` environment variable.

### Processing Flow

1. **Download** – `<platform>/<code>/video.mp4` from `S3_VIDEOS_BUCKET`.
2. **Phase 1 – Cropping** – detect & remove static black borders using FFmpeg cropdetect → gradient fallback.
3. **Phase 2 – Frame Extraction** – detect scene cuts; select N frames with best entropy; auto-crop each frame.
4. **Upload** – save frames as `<platform>/<code>/<idx>_<timestamp>.png` in `S3_FRAMES_BUCKET`.
5. **Persist** – mark `insta_content` row as `is_extracted = TRUE` and store `frames` count.

---

## 📂 Directory Structure

```
.
├── src
│   ├── py                # Python processing pipeline
│   │   └── crop_n_frame.py
│   ├── cpp               # (future C++/CUDA kernels)
│   └── output            # local output during dev
├── cuda/                 # custom CUDA builds
├── ffmpeg/               # custom FFmpeg w/ NVENC config
├── terraform/            # IaC definitions
├── scripts/              # utility scripts (SQL, TS, PY)
└── tests/                # sample fixtures
```

---

## 👩‍💻 Developer Guide

- **Coding Style** – Python code is formatted with **black** + **ruff** (see `pyproject.toml`). Run `ruff check .` before committing.
- **Tests** – add tests under `tests/` and execute `pytest -q` or `./3_test.sh`.
- **Pre-commit** – `pre-commit install` to enforce both of the above.
- **Container rebuild** – `docker build -t extraction-pipeline:dev -f src/py/Dockerfile src/py`.
- **Debugging** – `entrypoint_local.py` mirrors the AWS Batch entrypoint but runs entirely on your workstation.

---

## 🏎️ C++ Native Build

> The **C++ implementation is the production default** and delivers the highest throughput; the Python version remains for prototyping and unit-testing.

### Prerequisites

- GCC 10+ or Clang 14+
- CMake ≥ 3.20
- CUDA Toolkit ≥ 11.4 (for NVENC/NPP kernels)
- OpenCV ≥ 4.5 dev headers (`libopencv-dev`)
- FFmpeg built with CUDA / NVENC (see `src/cpp/Dockerfile` for a reference)
- pkg-config (`pkg-config --cflags --libs opencv4` should work)

### Build (host)

```bash
cd src/cpp
./build.sh                         # simple one-file build
# or full CMake project
cd crop
./build.sh                         # generates ./build/app
```

The resulting `app` binary replicates Phase 1 & 2 and writes output to `src/cpp/crop/output/`.

### Build (Docker)

```bash
docker build -t extraction-pipeline-cpp:dev src/cpp
```

This image contains CUDA 12, custom FFmpeg, and the compiled binary ready to run on an NVIDIA GPU.

---

## 📝 TypeScript Utility Scripts

Utility scripts that audit S3 buckets and database integrity live in `scripts/ts/`.

### Prerequisites

- Either **Node ≥ 18** (with `npm`/`pnpm`) or **[Bun](https://bun.sh) ≥ 1.0** for ultra-fast execution.

### Install

```bash
cd scripts/ts
# pick your poison
bun install        # fastest ⚡
#   or
npm ci
```

### Examples

```bash
# count number of frames per content in S3
bun run count-s3

# verify DB ↔ S3 consistency
bun run verify-integrity

# delete orphaned objects (dry-run by default)
bun run delete-orphans -- --dry
```

All scripts expect a `.env` file with the same DB & AWS credentials as the Python pipeline.

---

## 🧰 Maintenance Scripts

- `scripts/sql/*.sql` – handy snippets to reset flags / clear error tables in the DB.
- `scripts/py/update_s3_downloaded.py` – backfills DB once S3 objects land.
- `scripts/ts/*` – integrity checks and S3 clean-ups (written in TypeScript, executed with `bun`).
- `aws/*.sh` – assorted one-off helpers when exploring AWS services.

---

## 🗺️ Roadmap

- [ ] **Phase 3 – Embeddings**: generate CLIP image embeddings & upload to vector DB
- [ ] **Multi-platform support**: YouTube / TikTok
- [ ] **Automated CI/CD**: GitHub Actions to build & push Docker image + terraform plan/apply
- [ ] **Prometheus/Tempo tracing**: deeper observability into GPU utilisation

---

## 💬 Support

Found a bug or have a feature request? Please [open an issue](https://github.com/your-org/extraction-pipeline/issues) or reach out on Slack #extraction-pipeline.

To request authentication keys for the .env file, please contact alex@oriane.xyz

## 📜 Acknowledgements

- [FFmpeg](https://ffmpeg.org) for the video processing library.
- [OpenCV](https://opencv.org) for the image processing library.
- [CUDA](https://developer.nvidia.com/cuda-toolkit) for the GPU acceleration.
- [NVIDIA](https://developer.nvidia.com) for the GPU hardware.
- [AWS](https://aws.amazon.com) for the cloud infrastructure.
- [Terraform](https://www.terraform.io) for the infrastructure as code.
- [Jina AI](https://jina.ai) for the open-source CLIP v2 model.
- [Qdrant](https://qdrant.tech) for the blazing-fast vector DB and superb SDK.

_© 2025 Oriane Labs – All rights reserved._
