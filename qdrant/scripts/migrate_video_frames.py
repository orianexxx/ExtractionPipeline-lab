#!/usr/bin/env python3
"""
A robust script to migrate points from 'video_frames' to 'watched_frames',
transforming the payload data to match the new schema.

This version avoids using the scroll API for iteration to prevent infinite loops.
It first fetches all point IDs and then processes them in batches.
"""

from __future__ import annotations

import os
import sys
from datetime import datetime, timezone

from dotenv import load_dotenv
from qdrant_client import QdrantClient, models

# --- Configuration ---
SOURCE_COLLECTION_NAME = "video_frames"
DEST_COLLECTION_NAME = "watched_frames"
# Process this many points in a single batch
BATCH_SIZE = 256

# --- Environment and Connection ---
load_dotenv("../../core/py/pipeline/.env", override=True)
QDRANT_URL = os.getenv("QDRANT_URL")
QDRANT_KEY = os.getenv("QDRANT_KEY")

if not QDRANT_URL or not QDRANT_KEY:
    sys.exit("❌  QDRANT_URL and QDRANT_KEY must be set in your .env file")

print(f"Connecting to Qdrant at {QDRANT_URL}...")
client = QdrantClient(url=QDRANT_URL, api_key=QDRANT_KEY)
print("✅  Connection successful.")


def run_migration():
    """
    Fetches all point IDs, then retrieves and upserts data in batches.
    """
    print(f"🚀 Starting migration from '{SOURCE_COLLECTION_NAME}' to '{DEST_COLLECTION_NAME}'...")
    migration_timestamp = datetime.now(timezone.utc).isoformat()

    # --- Step 1: Fetch all point IDs from the source collection ---
    try:
        print(f"🔍 Fetching all point IDs from '{SOURCE_COLLECTION_NAME}'...")
        # Scroll with a large limit to get all points, but only fetch their IDs.
        # This is memory-efficient.
        all_source_points, _ = client.scroll(
            collection_name=SOURCE_COLLECTION_NAME,
            limit=40000,  # Set limit higher than your total points
            with_payload=False,
            with_vectors=False,
        )
        source_ids = [point.id for point in all_source_points]

        if not source_ids:
            print(f"⚠️  Source collection '{SOURCE_COLLECTION_NAME}' is empty. Nothing to migrate.")
            return
        print(f"Found {len(source_ids)} total points to migrate.")

    except Exception as e:
        sys.exit(
            f"❌ Could not access or fetch IDs from source collection '{SOURCE_COLLECTION_NAME}'. Error: {e}"
        )

    # --- Step 2: Iterate through IDs in batches and process ---
    total_migrated = 0
    for i in range(0, len(source_ids), BATCH_SIZE):
        id_batch = source_ids[i : i + BATCH_SIZE]

        # Retrieve the full data for the current batch of IDs
        source_points = client.retrieve(
            collection_name=SOURCE_COLLECTION_NAME,
            ids=id_batch,
            with_payload=True,
            with_vectors=True,
        )

        new_points_to_upsert = []
        for point in source_points:
            source_payload = point.payload

            # --- Apply Transformation Logic ---
            video_filename = source_payload.get("video", "")
            video_code = video_filename.removesuffix(".mp4")

            new_payload = {
                "platform": "instagram",
                "video_code": video_code,
                "path": source_payload.get("path"),
                "frame_number": source_payload.get("frame_idx"),
                "frame_second": source_payload.get("timestamp_s"),
                "created_at": migration_timestamp,
            }

            new_points_to_upsert.append(
                models.PointStruct(
                    id=point.id,
                    vector=point.vector,
                    payload={k: v for k, v in new_payload.items() if v is not None},
                )
            )

        # Upsert the transformed batch
        if new_points_to_upsert:
            client.upsert(
                collection_name=DEST_COLLECTION_NAME, points=new_points_to_upsert, wait=True
            )

        total_migrated += len(new_points_to_upsert)
        print(f"  ... Migrated {total_migrated} / {len(source_ids)} points")

    print(f"\n🎉 Migration complete. Total points migrated: {total_migrated}")


if __name__ == "__main__":
    run_migration()
