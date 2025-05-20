#!/usr/bin/env python3
"""
entrypoint.py – AWS Batch job wrapper
The Batch job passes a single env var called JOB_INPUT containing
the JSON array `[{"platform":"instagram","code":"abddb8"}, …]`
"""

import json, os, sys, tempfile, traceback
from pathlib import Path
from dotenv import load_dotenv

import boto3
from supabase import create_client, Client

# --- init ------------------------------------------------------------------
load_dotenv(".env")                       # image-baked defaults
s3        = boto3.client("s3", region_name=os.environ["AWS_REGION"] or "us-east-1")
s3_videos_bucket = os.environ["S3_VIDEOS_BUCKET"] or "oriane-contents"
s3_frames_bucket = os.environ["S3_FRAMES_BUCKET"] or "oriane-frames"
sb:Client = create_client(os.environ["SUPABASE_URL"],
                          os.environ["SUPABASE_ANON_KEY"])

# import the heavy pipeline on-demand to avoid cuda init until needed
import importlib
crop_mod = importlib.import_module("crop_n_frame")

def log(msg): print(msg, flush=True)

def download_video(platform, code, workdir:Path)->Path:
    key = f"{s3_videos_bucket}/{platform}/{code}/video.mp4"
    dst = workdir/f"{code}.mp4"
    log(f"  ↓ {key}")
    s3.download_file(bucket, key, str(dst))
    return dst

def upload_frames(platform, code, framedir:Path):
    for p in framedir.glob("*.png"):
        key = f"{s3_frames_bucket}/{platform}/{code}/{p.name}"
        log(f"  ↑ {key}")
        s3.upload_file(str(p), bucket, key, ExtraArgs={"ContentType":"image/png"})

def mark_done(code, cropped, number_of_frames):
    sb.table("insta_contents").update({
        "is_extracted": True,
        "is_cropped": cropped,
        "frames": number_of_frames
    }).eq("code", code).execute()

def record_err(code, err):
    sb.table("extraction_errors").insert({
        "code": code,
        "error": str(err)
    }).execute()

def process_item(item, workdir:Path):
    platform, code = item["platform"], item["code"]
    try:
        video = download_video(platform, code, workdir)
        crop_mod.INPUT_DIR  = workdir
        crop_mod.CROPPED_DIR= workdir/"tmp"
        crop_mod.FRAMES_DIR = workdir/"frames"
        crop_mod.phase1_crop()
        crop_mod.phase2_extract()
        cropped = (crop_mod.CROPPED_DIR/code).with_suffix(".mp4").exists()
        upload_frames(platform, code, crop_mod.FRAMES_DIR/code)
        mark_done(code, cropped, crop_mod.FRAMES_DIR.glob("*.png"))
    except Exception as e:
        traceback.print_exc()
        record_err(code, e)

def main():
    items = json.loads(os.environ["JOB_INPUT"])
    with tempfile.TemporaryDirectory() as td:
        workdir = Path(td)
        for item in items:
            process_item(item, workdir)

if __name__ == "__main__":
    main()
