#!/usr/bin/env python3
"""
AWS Batch job wrapper
Expects one env var, JOB_INPUT:
  '[{"platform":"instagram", "code":"abddb8"}, …]'

Improvements in this revision
-----------------------------
* Falls back to *anonymous* S3 access if AWS creds are not provided.
* Gracefully handles failures to write to `extraction_errors` when the
  related `insta_content` row does not yet exist.
* Uses consistent table name `insta_content`.
* Sends the real frame count (int) instead of a generator.
* Tightens type hints and log formatting.
"""

from __future__ import annotations

import json, os, sys, tempfile, traceback
from pathlib import Path
from typing import Dict, Any

from dotenv import load_dotenv
import boto3
from botocore import UNSIGNED
from botocore.client import Config
from postgrest.exceptions import APIError
from supabase import create_client, Client
import importlib

# ---------------------------------------------------------------------------
# initialisation
# ---------------------------------------------------------------------------
load_dotenv(".env")

AWS_REGION        = os.getenv("AWS_REGION", "us-east-1")
S3_VIDEOS_BUCKET  = os.getenv("S3_VIDEOS_BUCKET", "oriane-contents")
S3_FRAMES_BUCKET  = os.getenv("S3_FRAMES_BUCKET", "oriane-frames")

# choose signed or unsigned S3 access depending on whether credentials exist
if os.getenv("AWS_ACCESS_KEY_ID") and os.getenv("AWS_SECRET_ACCESS_KEY"):
    s3 = boto3.client("s3", region_name=AWS_REGION)
else:
    s3 = boto3.client("s3", region_name=AWS_REGION,
                       config=Config(signature_version=UNSIGNED))

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
if not (SUPABASE_URL and SUPABASE_KEY):
    raise RuntimeError("SUPABASE_URL and SUPABASE_KEY must be set")

sb: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

# heavy CV pipeline – import lazily to avoid CUDA init if job fails early
crop_mod = importlib.import_module("crop_n_frame")


def log(msg: str) -> None:
    print(msg, flush=True)


# ---------------------------------------------------------------------------
# S3 helpers
# ---------------------------------------------------------------------------

def download_video(platform: str, code: str, workdir: Path) -> Path:
    key = f"{platform}/{code}/video.mp4"
    dst = workdir / f"{code}.mp4"
    log(f"  ↓ {S3_VIDEOS_BUCKET}/{key}")
    s3.download_file(S3_VIDEOS_BUCKET, key, str(dst))
    return dst


def upload_frames(platform: str, code: str, framedir: Path) -> None:
    for p in framedir.glob("*.png"):
        key = f"{platform}/{code}/{p.name}"
        log(f"  ↑ {S3_FRAMES_BUCKET}/{key}")
        s3.upload_file(str(p), S3_FRAMES_BUCKET, key,
                       ExtraArgs={"ContentType": "image/png"})


# ---------------------------------------------------------------------------
# Supabase helpers
# ---------------------------------------------------------------------------

def mark_done(code: str, cropped: bool, number_of_frames: int) -> None:
    sb.table("insta_content").update({
        "is_extracted": True,
        "is_cropped":   cropped,
        "frames":       number_of_frames,
    }).eq("code", code).execute()


def record_err(code: str, err: Exception) -> None:
    """Write to extraction_errors; skip if FK constraint blocks us."""
    try:
        sb.table("extraction_errors").insert({
            "code":  code,
            "error": str(err),
        }).execute()
    except APIError as api_err:
        print(f"[warn] could not record error for {code}: {api_err}", file=sys.stderr)


# ---------------------------------------------------------------------------
# main pipeline
# ---------------------------------------------------------------------------

def process_item(item: Dict[str, Any], workdir: Path) -> None:
    platform: str = item["platform"]
    code: str      = item["code"]
    try:
        video_path = download_video(platform, code, workdir)

        # configure crop module directories
        crop_mod.INPUT_DIR   = workdir
        crop_mod.CROPPED_DIR = workdir / "tmp"
        crop_mod.FRAMES_DIR  = workdir / "frames"

        crop_mod.phase1_crop()
        crop_mod.phase2_extract()

        cropped_file = crop_mod.CROPPED_DIR / f"{code}.mp4"
        cropped      = cropped_file.exists()

        frame_dir   = crop_mod.FRAMES_DIR / code
        upload_frames(platform, code, frame_dir)

        frame_count = len(list(frame_dir.glob("*.png")))
        mark_done(code, cropped, frame_count)

    except Exception as e:  # noqa: BLE001  (broad but we then log)
        traceback.print_exc()
        record_err(code, e)


def main() -> None:
    items = json.loads(os.environ["JOB_INPUT"])
    with tempfile.TemporaryDirectory() as td:
        workdir = Path(td)
        for item in items:
            process_item(item, workdir)


if __name__ == "__main__":
    main()
