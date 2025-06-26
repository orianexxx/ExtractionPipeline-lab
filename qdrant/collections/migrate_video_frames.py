#!/usr/bin/env python3
"""
Performs a data migration on the 'video_frames' collection.

This script does two things idempotently:
1. Creates a 'datetime' payload index for a `created_at` field.
2. Backfills all existing points that LACK a `created_at` field, setting
   it to the current UTC time.

This is safe to run multiple times.
"""
from __future__ import annotations
import os
import sys
from datetime import datetime, timezone
from dotenv import load_dotenv
from qdrant_client import QdrantClient, models

# --- Configuration ---
# Ensure this matches the name of your existing collection
COLLECTION_NAME = "video_frames_10k"
# How many points to update per API call
BATCH_SIZE = 256

# --- Environment and Connection ---
load_dotenv("core/py/pipeline/.env")
QDRANT_URL = os.getenv("QDRANT_URL")
QDRANT_KEY = os.getenv("QDRANT_KEY")

if not QDRANT_URL or not QDRANT_KEY:
    sys.exit("❌  QDRANT_URL and QDRANT_KEY must be set in your .env file")

print(f"Connecting to Qdrant at {QDRANT_URL}...")
client = QdrantClient(url=QDRANT_URL, api_key=QDRANT_KEY)
print("✅  Connection successful.")

# --- Step 1: Create Payload Index (Idempotent) ---
try:
    collection_info = client.get_collection(collection_name=COLLECTION_NAME)
    # Check if the index already exists
    if "created_at" not in collection_info.payload_schema:
        print(f"➕  Creating 'datetime' payload index for 'created_at' on '{COLLECTION_NAME}'...")
        client.create_payload_index(
            collection_name=COLLECTION_NAME,
            field_name="created_at",
            field_schema=models.PayloadSchemaType.DATETIME,
            wait=True,
        )
        print("🎉  Payload index for 'created_at' created successfully.")
    else:
        print(f"✅  Payload index for 'created_at' already exists.")
except Exception as e:
    sys.exit(f"❌  Failed to create payload index. Error: {e}")


# --- Step 2: Backfill Existing Points ---
print("\n🔍  Searching for points missing the 'created_at' field...")

try:
    # Use a filter to only scroll through points where `created_at` is null/missing
    # This makes the backfill operation idempotent.
    points_to_update, next_offset = client.scroll(
        collection_name=COLLECTION_NAME,
        scroll_filter=models.Filter(
            must=[
                models.IsEmptyCondition(is_empty=models.PayloadField(key="created_at"))
            ]
        ),
        limit=1, # We only need to know if there are any, not fetch them all now
        with_payload=False,
        with_vectors=False,
    )

    if not points_to_update:
        print("✅  No points to update. All documents have a 'created_at' field.")
        sys.exit(0)

    print("🚀  Starting backfill operation...")
    # Get the current time ONCE. All points in this batch will get the same timestamp.
    timestamp = datetime.now(timezone.utc).isoformat()
    processed_count = 0

    # We re-initialize the scroll to process all found points
    next_offset = None
    while True:
        points, next_offset = client.scroll(
            collection_name=COLLECTION_NAME,
            scroll_filter=models.Filter(
                must=[models.IsEmptyCondition(is_empty=models.PayloadField(key="created_at"))]
            ),
            limit=BATCH_SIZE,
            offset=next_offset,
            with_payload=False, # We only need the IDs
            with_vectors=False
        )

        if not points:
            break # No more points to process

        point_ids = [point.id for point in points]

        client.set_payload(
            collection_name=COLLECTION_NAME,
            payload={"created_at": timestamp},
            points=point_ids,
            wait=True,
        )
        processed_count += len(point_ids)
        print(f"    Updated {processed_count} points...")

    print(f"\n🎉  Backfill complete. Updated a total of {processed_count} points.")

except Exception as e:
    sys.exit(f"❌  An error occurred during backfill. Error: {e}")
