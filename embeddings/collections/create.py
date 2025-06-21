#!/usr/bin/env python3
"""
init_qdrant_collection.py
─────────────────────────
Create (if absent) the 'video_frames' collection on your remote Qdrant cluster.
"""

from __future__ import annotations
import os, sys
from dotenv import load_dotenv
from qdrant_client import QdrantClient, models

# --------------------------------------------------------------------------- #
# constants                                                                   #
# --------------------------------------------------------------------------- #
DIM  = 1024
NAME = "video_frames_10k"

# --------------------------------------------------------------------------- #
# env + connect                                                               #
# --------------------------------------------------------------------------- #
load_dotenv("../../.env")                                    # expects QDRANT_URL, QDRANT_KEY

QDRANT_URL = os.getenv("QDRANT_URL")
QDRANT_KEY = os.getenv("QDRANT_KEY")

if not QDRANT_URL or not QDRANT_KEY:
    sys.exit("❌  QDRANT_URL and QDRANT_KEY must be set in your .env file")

client = QdrantClient(
    url          = QDRANT_URL,
    api_key      = QDRANT_KEY,
    prefer_grpc  = False,       # falls back to HTTPS REST if gRPC not available
    timeout      = 120,
)

# --------------------------------------------------------------------------- #
# create collection (idempotent)                                              #
# --------------------------------------------------------------------------- #
if client.collection_exists(NAME):
    print(f"✅  Collection '{NAME}' already exists on {QDRANT_URL}")
else:
    print(f"➕  Creating collection '{NAME}' …")
    client.create_collection(
        collection_name = NAME,
        vectors_config  = models.VectorParams(
            size     = DIM,
            distance = models.Distance.COSINE,
        ),
    )
    # secondary payload indexes for faster WHERE clauses
    for field in ("id", "platform", "video"):
        client.create_payload_index(
            collection_name = NAME,
            field_name      = field,
            field_schema    = models.PayloadSchemaType.KEYWORD,
        )
    print("🎉  Collection created with payload indexes")

# --------------------------------------------------------------------------- #
# show a quick summary                                                        #
# --------------------------------------------------------------------------- #
info = client.get_collection(collection_name=NAME)

print("\n─ Collection info ─")
print(f"name          : {NAME}")
print(f"vector size   : {info.config.params.vectors.size}")
print(f"distance      : {info.config.params.vectors.distance}")
print(f"points total  : {info.points_count}")
print(f"payload index : {list(info.payload_schema.keys())}")
