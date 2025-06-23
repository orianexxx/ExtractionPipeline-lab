from __future__ import annotations
import os
from dataclasses import dataclass, field
from pathlib import Path


def _env_path(var: str, default: Path) -> Path:
    """Return Path from env-var or default."""
    return Path(os.getenv(var, str(default))).expanduser().resolve()


@dataclass(slots=True, frozen=True)
class Settings:
    # ───────────── base root (all artefacts live here) ─────────────
    output_root: Path = _env_path("VP_OUTPUT_DIR", Path("output"))

    # ───────────── derived sub-folders (can be overridden) ─────────
    tmp_dir:    Path = _env_path("VP_TMP_DIR",    output_root / "tmp" / "videos")
    frames_dir: Path = _env_path("VP_FRAMES_DIR", output_root / "tmp" / "frames")
    logs_dir:   Path = _env_path("VP_LOGS_DIR",   output_root / "logs")
    reports_dir:Path = _env_path("VP_REPORTS_DIR",output_root / "reports")

    # optional local raw-video folder (not used by AWS Batch)
    input_dir: Path = _env_path("VP_INPUT_DIR", output_root / "incoming_videos")

    # ───────────── AWS / S3 ─────────────────────────────────────────
    aws_region:       str = os.getenv("AWS_REGION", "us-east-1")
    s3_videos_bucket: str = os.getenv("S3_VIDEOS_BUCKET", "oriane-contents")
    s3_frames_bucket: str = os.getenv("S3_FRAMES_BUCKET", "oriane-frames")

    # ───────────── performance knobs ───────────────────────────────
    sample_fps:  float = float(os.getenv("VP_SAMPLE_FPS", 0.1))
    max_workers: int   = int(os.getenv("VP_MAX_WORKERS", 4))
    batch_size:  int   = int(os.getenv("VP_BATCH_SIZE", 8))

    # ───────────── feature switches ────────────────────────────────
    crop_enabled:  bool = os.getenv("VP_ENABLE_CROP",  "1") != "0"
    dedup_enabled: bool = os.getenv("VP_ENABLE_DEDUP", "1") != "0"

    # ───────────── Qdrant / vectors ────────────────────────────────
    qdrant_url: str = os.getenv("QDRANT_URL", "")
    qdrant_key: str = os.getenv("QDRANT_KEY", "")
    collection: str = "video_frames"
    dim:        int = 512

    # ───────────── ffmpeg knobs (env-override) ─────────────────────
    crop_probes:      int  = int(os.getenv("VP_CROP_PROBES",       3))
    crop_clip_secs:   int  = int(os.getenv("VP_CROP_CLIP_SECS",    2))
    crop_safe_margin: int  = int(os.getenv("VP_CROP_SAFE_MARGIN",  4))
    crop_hwaccel:     str  = os.getenv("VP_CROP_HWACCEL",      "cuda")
    crop_detect_args: str  = os.getenv("VP_CROP_CROPDETECT",  "24:16:0")
    crop_encoder:     str  = os.getenv("VP_CROP_ENCODER",     "h264_nvenc")
    crop_preset:      str  = os.getenv("VP_CROP_PRESET",      "p5")
    crop_tune:        str  = os.getenv("VP_CROP_TUNE",        "hq")
    crop_cq:          str  = os.getenv("VP_CROP_CQ",          "23")

    # ───────────── CV thresholds ───────────────────────────────────
    scene_thresh: float = float(os.getenv("VP_SCENE_THRESH", 0.30))
    min_frames:   int   = int(os.getenv("VP_MIN_FRAMES",   12))
    tolerance:    int   = int(os.getenv("VP_TOLERANCE",     5))
    edge_thresh:  int   = int(os.getenv("VP_EDGE_THRESH",  10))
    dhash_size:   int   = int(os.getenv("VP_DHASH_SIZE",    8))

    # ───────────── model selection ─────────────────────────────────
    clip_model: str = os.getenv("CLIP_MODEL", "jinaai/jina-clip-v2")

    # ───────────── create folders eagerly ──────────────────────────
    _dirs: tuple[Path, ...] = field(init=False, repr=False)

    def __post_init__(self) -> None:
        object.__setattr__(
            self,
            "_dirs",
            (
                self.output_root,
                self.tmp_dir.parent,   # ensure tmp/ exists
                self.tmp_dir,
                self.frames_dir,
                self.logs_dir,
                self.reports_dir,
                self.input_dir,
            ),
        )
        for d in self._dirs:
            d.mkdir(parents=True, exist_ok=True)


settings = Settings()  # immutable singleton
