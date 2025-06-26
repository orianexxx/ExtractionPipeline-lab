#!/usr/bin/env python3
"""
Create (if absent) the 'users_contents' collection on your remote Qdrant cluster.

This script is idempotent, meaning it can be run multiple times without causing
errors or changing the existing collection if it's already set up correctly.
"""

from __future__ import annotations
import os
import sys
from dotenv import load_dotenv
from qdrant_client import QdrantClient, models

# --------------------------------------------------------------------------- #
# Collection Configuration                                                    #
# --------------------------------------------------------------------------- #
# The dimension of the vectors your embedding model produces.
# This should match the output of your image embedding model.
# - sentence-transformers/clip-ViT-B-32 -> 512
# - jinaai/jina-clip-v2 -> 1024 (but can be truncated to 512)
DIM = 512
NAME = "users_contents"

# --------------------------------------------------------------------------- #
# Environment Loading and Qdrant Connection                                   #
# --------------------------------------------------------------------------- #
# Load environment variables from a .env file located in the parent directory
load_dotenv("core/py/pipeline/.env")

QDRANT_URL = os.getenv("QDRANT_URL")
QDRANT_KEY = os.getenv("QDRANT_KEY")

if not QDRANT_URL or not QDRANT_KEY:
    sys.exit("❌  QDRANT_URL and QDRANT_KEY must be set in your .env file")

print(f"Connecting to Qdrant at {QDRANT_URL}...")

try:
    client = QdrantClient(
        url=QDRANT_URL,
        api_key=QDRANT_KEY,
        prefer_grpc=False,  # Use REST/HTTPS for broader compatibility
        timeout=120,        # Increase timeout for potentially long operations
    )
    # The client initializes instantly; this checks if the server is reachable.
    client.get_collections()
    print("✅  Connection successful.")
except Exception as e:
    sys.exit(f"❌  Could not connect to Qdrant. Please check your URL and API Key. Error: {e}")


# --------------------------------------------------------------------------- #
# Create Collection and Payload Indexes (Idempotent)                          #
# --------------------------------------------------------------------------- #
try:
    # Check if the collection already exists
    collection_exists = any(c.name == NAME for c in client.get_collections().collections)

    if collection_exists:
        print(f"✅  Collection '{NAME}' already exists.")
    else:
        print(f"➕  Creating collection '{NAME}' with vector size {DIM}...")
        client.create_collection(
            collection_name=NAME,
            vectors_config=models.VectorParams(
                size=DIM,
                distance=models.Distance.COSINE,
            ),
        )
        print("    Collection created successfully. Now creating payload indexes...")

        # Secondary payload indexes for faster filtering on metadata
        # We index fields that are likely to be used in 'must' clauses of a search
        index_fields = ["user_id", "image", "video"]
        for field in index_fields:
            print(f"    - Creating index for '{field}'...")
            client.create_payload_index(
                collection_name=NAME,
                field_name=field,
                field_schema=models.PayloadSchemaType.KEYWORD,
                wait=True, # Wait for the operation to complete
            )
        print("🎉  All payload indexes for the collection have been created.")

except Exception as e:
    sys.exit(f"❌ An error occurred during collection setup: {e}")


# --------------------------------------------------------------------------- #
# Display Collection Summary                                                  #
# --------------------------------------------------------------------------- #
try:
    info = client.get_collection(collection_name=NAME)

    print("\n─ Collection Summary ─")
    print(f"  Name          : {NAME}")
    print(f"  Vector size   : {info.config.params.vectors.size}")
    print(f"  Distance      : {info.config.params.vectors.distance}")
    print(f"  Points count  : {info.points_count}")

    # Check for payload schema keys
    if hasattr(info, 'payload_schema') and info.payload_schema:
        print(f"  Payload indexes : {list(info.payload_schema.keys())}")
    else:
        # This can happen if the script is run and terminated before indexing is complete
        print("  Payload indexes : None configured yet (or Qdrant is still indexing).")

except Exception as e:
    print(f"\n❌ Could not retrieve collection info. Error: {e}")
