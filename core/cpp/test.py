#!/usr/bin/env python3
"""
Build & run the container locally with a tiny sample payload.
Requires:
  • Docker Desktop + NVIDIA Container Toolkit
  • An .env file in the same directory (or hard-coded env vars)
"""
import json
import os
import pathlib
import subprocess
import tempfile
import textwrap

IMAGE = "oriane-pipeline:test"


def build():
    subprocess.run(["docker", "build", "-t", IMAGE, "."], check=True)


def run(sample_items):
    payload = json.dumps(sample_items)
    cmd = [
        "docker",
        "run",
        "--rm",
        "--gpus",
        "all",
        "--env-file",
        ".env",  # local creds for S3 / PostgreSQL
        "-e",
        f"JOB_INPUT={payload}",
        IMAGE,
    ]
    subprocess.run(cmd, check=True)


if __name__ == "__main__":
    build()
    # miniature demo – substitute with real codes present in your dev S3 bucket
    sample = [
        {"platform": "instagram", "code": "DITcpNppK6x"},
        {"platform": "instagram", "code": "DIVFhzexk4b"},
        {"platform": "instagram", "code": "DIVIeGLRmFf"},
        {"platform": "instagram", "code": "DIVMxtJxqTi"},
        {"platform": "instagram", "code": "DIVOHV4Re6A"},
        {"platform": "instagram", "code": "DIVTpuWTvlb"},
        {"platform": "instagram", "code": "DIVnwaYTpHJ"},
        {"platform": "instagram", "code": "DIVUGH3Oa9U"},
        {"platform": "instagram", "code": "DIVrthuR4m2"},
        {"platform": "instagram", "code": "DIVs1lJREtE"},
    ]
    run(sample)
