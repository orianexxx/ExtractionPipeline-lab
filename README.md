# Extraction Pipeline

A robust video processing pipeline for extracting and processing frames from videos using AWS Batch and GPU acceleration.

## Overview

This repository contains a production-grade video processing pipeline that:
- Downloads videos from S3
- Processes videos using GPU-accelerated frame extraction
- Crops videos to remove black bars
- Extracts frames at specified intervals
- Uploads processed frames back to S3
- Tracks processing status in PostgreSQL database

## Architecture

The pipeline is built on AWS infrastructure with the following components:

### AWS Infrastructure (Terraform)
- AWS Batch for job orchestration
- GPU-enabled compute environment (g5.xlarge, g4dn.xlarge instances)
- S3 buckets for video storage and frame output
- IAM roles and policies for secure access
- PostgreSQL database integration for status tracking

### Core Components

#### Video Processing (`src/py/`)
- `entrypoint.py`: Main AWS Batch job entrypoint
- `crop_n_frame.py`: Core video processing logic
- `crop.py`: Video cropping functionality
- `frame.py`: Frame extraction utilities
- `crop_frame_embed.py`: Frame embedding processing

#### CUDA Support (`cuda/`)
Custom CUDA configurations for GPU acceleration

#### FFmpeg Customization (`ffmpeg/`)
Custom FFmpeg builds and configurations

#### Infrastructure (`terraform/`)
- `main.tf`: AWS infrastructure definitions
- Batch compute environment configuration
- Job queue and job definition setup

## Setup and Installation

### Prerequisites
- Python 3.x
- CUDA-compatible GPU
- AWS CLI configured
- Terraform installed
- Docker installed

### Local Development Setup

1. Create and activate virtual environment:
```bash
cd src/py
./create_venv.sh
```

2. Install dependencies:
```bash
./1_install.sh
```

3. Build the project:
```bash
./2_build.sh
```

4. Run tests:
```bash
./3_test.sh
```

### AWS Deployment

1. Configure AWS credentials
2. Initialize Terraform:
```bash
cd terraform
terraform init
```

3. Apply infrastructure:
```bash
terraform apply
```

4. Build and push Docker image:
```bash
cd src/py
./push_image.sh
```

## Environment Variables

Required environment variables:
- `AWS_REGION`: AWS region for S3 and Batch
- `S3_VIDEOS_BUCKET`: S3 bucket for input videos
- `S3_FRAMES_BUCKET`: S3 bucket for output frames
- `DB_HOST`: Database host address
- `DB_PORT`: Database port number
- `DB_USER`: Database username
- `DB_PASSWORD`: Database password
- `DB_NAME`: Database name

## Usage

### Running Jobs

Jobs are submitted to AWS Batch with input in the following format:
```json
[
  {
    "platform": "instagram",
    "code": "abddb8"
  }
]
```

### Processing Flow

1. Video is downloaded from S3
2. Video is processed through the cropping pipeline
3. Frames are extracted at specified intervals
4. Processed frames are uploaded to S3
5. Processing status is updated in the database

## Directory Structure

```
.
├── aws-job-test.sh
├── cuda/
├── ffmpeg/
├── scripts/
├── src/
│   ├── cpp/
│   ├── output/
│   ├── py/
│   ├── tmp/
│   └── videos/
└── terraform/
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## License

[Add your license information here]

## Support

[Add support information here]
