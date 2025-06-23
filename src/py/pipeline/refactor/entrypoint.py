#!/usr/bin/env python3
"""
Video-pipeline job driver
─────────────────────────
Reads JOB_INPUT (JSON list of {"platform","code"})
┌── Phase 0 ── download video from S3  (or use existing local .mp4)
├── Phase 1-4 ─ process video through     video_pipeline.*
└── Phase 5 ──  upload frames to S3  +  mark row in Aurora PG

Everything heavy lives in *video_pipeline/*.  This script is just glue.
"""
from __future__ import annotations

import json, os, sys, tempfile, traceback
from pathlib import Path
from typing  import Any, Dict, List, Optional

# ── third-party deps ────────────────────────────────────────────────
from dotenv import load_dotenv
import boto3
from botocore.client import Config
from botocore import UNSIGNED
import psycopg2
from psycopg2 import sql
from psycopg2.errors import ForeignKeyViolation

# ── internal packages ───────────────────────────────────────────
from config.env_config      import settings
from config.logging_config  import configure_logging
from src.download_video     import download_video
from src.pipeline           import VideoPipeline

# ── initialisation ─────────────────────────────────────────────────
load_dotenv(".env", override=False)
log = configure_logging()

# ---------- ENV / secrets ----------
AWS_REGION        = os.getenv("AWS_REGION", "us-east-1")
S3_VIDEOS_BUCKET  = os.getenv("S3_VIDEOS_BUCKET", "oriane-contents")
S3_FRAMES_BUCKET  = os.getenv("S3_FRAMES_BUCKET", "oriane-frames")

DB_HOST     = os.getenv("DB_HOST", "")
DB_PORT     = int(os.getenv("DB_PORT", "5432"))
DB_NAME     = os.getenv("DB_NAME", "")
DB_USER     = os.getenv("DB_USER", "")
DB_PASSWORD = os.getenv("DB_PASSWORD", "")

LOCAL_MODE  = bool(int(os.getenv("LOCAL_MODE", "0")))  # 1 → skip Aurora writes
SKIP_UPLOAD = bool(int(os.getenv("SKIP_UPLOAD", "0"))) # 1 → skip S3 frame upload

# ---------- AWS clients ----------
if os.getenv("AWS_ACCESS_KEY_ID") and os.getenv("AWS_SECRET_ACCESS_KEY"):
    s3 = boto3.client("s3", region_name=AWS_REGION)
else:  # anonymous
    s3 = boto3.client("s3",
                      region_name=AWS_REGION,
                      config=Config(signature_version=UNSIGNED))

# ---------- Aurora PG ----------
_pg = None
if not LOCAL_MODE:
    if not all([DB_HOST, DB_NAME, DB_USER, DB_PASSWORD]):
        sys.exit("DB_* env-vars must be set (or LOCAL_MODE=1)")

    _pg = psycopg2.connect(host=DB_HOST, port=DB_PORT,
                           dbname=DB_NAME, user=DB_USER, password=DB_PASSWORD)
    _pg.autocommit = True


# ───────────── Postgres helpers (no-ops when LOCAL_MODE) ────────────
def _exec(query: str, params: List[Any]) -> None:
    if LOCAL_MODE:
        return
    with _pg.cursor() as cur:
        cur.execute(query, params)


def mark_done(code: str, cropped: bool, frame_count: int) -> None:
    _exec(
        """
        UPDATE insta_content
           SET is_extracted = TRUE,
               is_cropped   = %s,
               frames       = %s
         WHERE code = %s
        """,
        [cropped, frame_count, code],
    )


def record_err(code: str, err: Exception) -> None:
    try:
        _exec(
            "INSERT INTO extraction_errors(code, error) VALUES (%s, %s)",
            [code, str(err)],
        )
    except ForeignKeyViolation:
        log.warning(f"[db] FK violation while recording error for {code}")


# ───────────── S3 upload helper (no-op when SKIP_UPLOAD) ────────────
def upload_frames(platform: str, code: str) -> int:
    if SKIP_UPLOAD:
        return 0

    frame_dir = settings.output_dir / code
    if not frame_dir.exists():
        return 0

    uploaded = 0
    for p in frame_dir.glob("*.png"):
        key = f"{platform}/{code}/{p.name}"
        s3.upload_file(str(p), S3_FRAMES_BUCKET, key,
                       ExtraArgs={"ContentType": "image/png"})
        uploaded += 1

    log.info(f"[upload] {uploaded} frames → s3://{S3_FRAMES_BUCKET}/{platform}/{code}/")
    return uploaded


# ───────────── single item orchestrator ────────────────────────────
def process_item(item: Dict[str, Any], workdir: Path) -> None:
    platform = item["platform"]
    code     = item["code"]

    try:
        # ----- 0) fetch or locate source video -----------------------
        local_mp4 = workdir / f"{code}.mp4"
        if not local_mp4.exists():
            # download (handles anonymous or signed clients automatically)
            found = download_video(platform, code, workdir, overwrite=False)
            if found is None:
                raise FileNotFoundError(f"S3 key {platform}/{code}/video.mp4 not found")
            local_mp4 = found

        # ----- 1-4) computer-vision pipeline -------------------------
        VideoPipeline().run(local_mp4)

        # ----- 5) upload frames & DB status -------------------------
        frames   = upload_frames(platform, code)
        cropped  = (settings.tmp_dir / local_mp4.name).exists()
        mark_done(code, cropped, frames)

        log.info(f"[ok] {code}: frames={frames}")

    except Exception as exc:
        log.error(f"[fail] {code}: {exc}")
        traceback.print_exc()
        record_err(code, exc)


# ───────────── entrypoint ───────────────────────────────────────────
def main() -> None:
    raw = os.getenv("JOB_INPUT")
    if not raw:
        sys.exit("JOB_INPUT env var missing (should be JSON list of {platform,code})")

    try:
        items: List[Dict[str, Any]] = json.loads(raw)
    except json.JSONDecodeError as e:
        sys.exit(f"JOB_INPUT is not valid JSON: {e}")

    log.info(f"[batch] {len(items)} item(s) received  |  "
             f"LOCAL_MODE={LOCAL_MODE}  SKIP_UPLOAD={SKIP_UPLOAD}")

    # use a temp dir for videos; frames/tmp dirs are already configured in settings
    with tempfile.TemporaryDirectory() as td:
        workdir = Path(td)
        for itm in items:
            if not {"platform", "code"} <= itm.keys():
                log.warning(f"[skip] bad item structure: {itm}")
                continue
            process_item(itm, workdir)


if __name__ == "__main__":
    main()
