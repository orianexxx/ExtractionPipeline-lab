#!/usr/bin/env python3
"""fix_wrong_points.py – Repair malformed points in the `watched_frames` Qdrant collection.

This script scans every point in a Qdrant collection, detects records that have
any of the following issues and repairs them:

* **Non‑deterministic ID** – ID does not match the UUID5 generated from
  ``video_code_frame_number_frame_second``
* **Wrong or missing `path`** – Should follow
  ``<platform>/<video_code>/<frame_number>_<frame_second>.png``
* **Missing mandatory fields** – ``platform``, ``video_code``,
  ``frame_number``, ``frame_second``, ``created_at``

The script fixes payload fields in‑place when the point ID is already correct;
otherwise it inserts a new point with the correct ID and deletes the malformed
one. All other vector data are preserved.

It relies on the same environment variables already used by the Oriane
pipeline (see your ``.env``):

* ``QDRANT_URL`` – Qdrant HTTP endpoint (default ``http://localhost:6333``)
* ``QDRANT_KEY`` – Optional API key
* ``QDRANT_COLLECTION`` – Collection name (default ``watched_frames``)
* ``BATCH_SIZE`` – Scroll page size (default ``1000``)

Usage
-----
```bash
pip install qdrant-client python-dotenv
python fix_wrong_points.py
```
"""

from __future__ import annotations

import datetime as _dt
import os
import sys
import uuid
from typing import List, Tuple

from dotenv import load_dotenv
from qdrant_client import QdrantClient
from qdrant_client.http.models import PointStruct

# ---------------------------------------------------------------------------
# Configuration helpers
# ---------------------------------------------------------------------------

def _env(name: str, default: str | None = None) -> str:
    """Fetch an environment variable or return *default* (if given)."""
    value = os.getenv(name, default)
    if value is None:
        print(f"[ERROR] Missing required env var: {name}", file=sys.stderr)
        sys.exit(1)
    return value


load_dotenv()  # Load values from .env (if present)

QDRANT_URL: str = _env("QDRANT_URL", "http://localhost:6333")
QDRANT_KEY: str | None = os.getenv("QDRANT_KEY")
COLLECTION: str = _env("QDRANT_COLLECTION", "watched_frames")
BATCH_SIZE: int = int(os.getenv("BATCH_SIZE", "1000"))

# ---------------------------------------------------------------------------
# Utility functions
# ---------------------------------------------------------------------------

def deterministic_uuid(video_code: str, frame_number: int, frame_second: float) -> str:
    """Generate the canonical UUID5 used by the extraction pipeline."""
    identifier = f"{video_code}_{frame_number}_{frame_second}"
    return str(uuid.uuid5(uuid.NAMESPACE_URL, identifier))


def correct_path(platform_: str, video_code: str, frame_number: int, frame_second: float) -> str:
    return f"{platform_}/{video_code}/{frame_number}_{frame_second}.png"


MANDATORY_FIELDS = {
    "platform",
    "video_code",
    "frame_number",
    "frame_second",
    "created_at",
    "path",
}

# ---------------------------------------------------------------------------
# Core repair logic
# ---------------------------------------------------------------------------

def repair_batch(client: QdrantClient, points: List) -> Tuple[int, int]:
    """Inspect *points* and return the number of (fixed, deleted) records."""

    upserts: List[PointStruct] = []
    delete_ids: List[str | int] = []

    for p in points:
        payload = p.payload or {}

        # Ensure minimum data present to compute deterministic UUID
        platform = payload.get("platform", "instagram")
        video_code = payload.get("video_code")
        frame_number = payload.get("frame_number")
        frame_second = payload.get("frame_second")

        if None in (video_code, frame_number, frame_second):
            print(f"[WARN] Skipping point {p.id} – insufficient data to fix.")
            continue

        try:
            frame_number_int = int(frame_number)
            frame_second_float = float(frame_second)
        except (TypeError, ValueError):
            print(f"[WARN] Skipping point {p.id} – invalid numeric types.")
            continue

        expected_id = deterministic_uuid(video_code, frame_number_int, frame_second_float)
        expected_path = correct_path(platform, video_code, frame_number_int, frame_second_float)

        # Payload repair
        new_payload = payload.copy()
        repaired = False

        # Fix path
        if new_payload.get("path") != expected_path:
            new_payload["path"] = expected_path
            repaired = True

        # Ensure created_at exists
        if "created_at" not in new_payload:
            new_payload["created_at"] = _dt.datetime.utcnow().isoformat(timespec="microseconds") + "Z"
            repaired = True

        # Fill any other missing mandatory field
        for field in MANDATORY_FIELDS - new_payload.keys():
            new_payload[field] = (
                platform if field == "platform" else
                video_code if field == "video_code" else
                frame_number_int if field == "frame_number" else
                frame_second_float if field == "frame_second" else
                new_payload.get(field)
            )
            repaired = True

        # ID repair requires insert‑then‑delete
        id_needs_fix = str(p.id) != expected_id

        if id_needs_fix or repaired:
            upserts.append(
                PointStruct(
                    id=expected_id if id_needs_fix else p.id,
                    vector=p.vector,  # Preserve original embedding
                    payload=new_payload,
                )
            )
            if id_needs_fix:
                delete_ids.append(p.id)

    # Commit changes
    if upserts:
        client.upsert(collection_name=COLLECTION, points=upserts)
    if delete_ids:
        client.delete(collection_name=COLLECTION, points_selector=delete_ids)

    return len(upserts), len(delete_ids)


# ---------------------------------------------------------------------------
# Main program
# ---------------------------------------------------------------------------

def main() -> None:
    client = QdrantClient(url=QDRANT_URL, api_key=QDRANT_KEY)

    offset = None
    total_fixed = total_deleted = 0

    print(
        f"Scanning collection '{COLLECTION}' at {QDRANT_URL} (batch={BATCH_SIZE})…"
    )

    while True:
        points, offset = client.scroll(
            collection_name=COLLECTION,
            limit=BATCH_SIZE,
            offset=offset,
            with_payload=True,
            with_vectors=True,
        )
        if not points:
            break

        fixed, deleted = repair_batch(client, points)
        total_fixed += fixed
        total_deleted += deleted

        print(f"Processed {len(points):>5} points | Fixed: {fixed:>4} | Deleted: {deleted:>4}")

    print("\nFinished. Summary:")
    print(f"  Total points fixed  : {total_fixed}")
    print(f"  Total points deleted: {total_deleted}")


if __name__ == "__main__":
    main()
