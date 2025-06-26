from __future__ import annotations

import uuid, hashlib, re, time
from pathlib import Path
from typing import List

from config.env_config       import settings
from config.logging_config   import configure_logging
from config.profiler         import profile
import src.border_cropping       as border_cropping
import src.scene_framing         as scene_framing
import src.deduplicate_frames    as deduplicate_frames
import src.upload_frames         as upload_frames
import src.infer_embeds          as infer_embeds
import src.store_embeds          as store_embeds

log = configure_logging()
_FRAME_RE = re.compile(r"^(?P<idx>\d+)_(?P<sec>\d+\.\d+)\.png$")


class VideoPipeline:
    """Process one video through the 5 logical stages (with optional 1 & 3)."""

    # ─────────────────── orchestrator ────────────────────
    @profile
    def run(self, video: Path) -> None:
        t0 = time.perf_counter()
        log.info(f"[vid] ▶ {video.name}")

        # ---------- Phase 1: crop (optional) ----------
        work_clip = video
        if settings.crop_enabled:
            work_clip = settings.tmp_dir / video.name
            border_cropping.crop_video(video, work_clip)
        else:
            log.info(f"[vid] crop disabled via VP_ENABLE_CROP=0")

        # ---------- Phase 2: scene extraction ----------
        frame_dir = settings.frames_dir / video.stem
        frames = scene_framing.extract_frames(work_clip, frame_dir)

        if not frames:
            log.warning(f"[vid] {video.name}: 0 candidate frames – skipping")
            return

        # ---------- Phase 3: deduplicate (optional) ----------
        if settings.dedup_enabled:
            frames = deduplicate_frames.remove_duplicates(frames)
        else:
            log.info(f"[vid] dedup disabled via VP_ENABLE_DEDUP=0")

        if not frames:
            log.warning(f"[vid] {video.name}: 0 frames after dedup – skipping")
            return

        # ─── kick-off asynchronous S3 upload ───
        upload_frames.upload_frames_async(
            frames,
            platform="instagram",     # or pass variable if you ingest other platforms
            code=video.stem,          # video.stem == the IG shortcode
            max_workers=settings.max_workers  # reuse same thread count
        )

        # ---------- Phase 4: CLIP embeddings ----------
        vectors = infer_embeds.encode_image_batch(frames)

        # ---------- Phase 5: Qdrant upsert ----------
        store_embeds.upsert_embeddings(self._make_points(video, frames, vectors))

        duration = time.perf_counter() - t0
        log.info(f"[vid] ✅ {video.name} done in {duration:.1f}s  "
                 f"(frames={len(frames)})")

    # ─────────────────── helper ─────────────────────────
    def _make_points(self,
                     video: Path,
                     frames: List[Path],
                     vectors: List[List[float]]) -> List[dict]:
        """Prepare Qdrant points with deterministic SHA-1 IDs."""
        items = []
        for fp, vec in zip(frames, vectors, strict=True):
            m = _FRAME_RE.match(fp.name)
            if not m:           # should never happen with our naming
                continue
            idx = int(m["idx"])
            sec = float(m["sec"])
            platform = video.stem.split("/")[0]
            print(f"platform: {platform}")
            print(f"video.stem: {video}")
            sha = hashlib.sha1(f"{video.stem}:{idx}".encode()).hexdigest()
            point_id = str(uuid.UUID(sha[:32]))        # RFC-4122, deterministic
            items.append(
                {
                    "id": point_id,
                    "vector": vec,
                    "payload": {
                        "video_code": video.stem,
                        "frame_number": idx,
                        "frame_second": sec,
                        "path": f"{settings.s3_frames_bucket}/{str(fp.relative_to(settings.frames_dir))}",
                    },
                }
            )
        return items
