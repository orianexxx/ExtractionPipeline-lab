#!/usr/bin/env python3
"""
Encodes an image using Jina CLIP (or your own infer_embeddings) 
and queries the Qdrant 'video_frames' collection.
Usage: python3 search_image.py --image ./image-test.png
"""
import os
import sys
import argparse
from dotenv import load_dotenv
from qdrant_client import QdrantClient
from PIL import Image

# pick your encoder: either from src/infer_embeddings or models/jina_clip_v2
sys.path.append(os.path.join(os.path.dirname(__file__), "src"))
# from infer_embeddings import embed_images as encode_images_pil
sys.path.append(os.path.join(os.path.dirname(__file__), "models"))
from jina_clip_v2 import encode_images_pil

def main():
    parser = argparse.ArgumentParser(description="Search video_frames by image.")
    parser.add_argument("--image", required=True, help="Path to the image file.")
    parser.add_argument("--limit", type=int, default=5, help="Number of results to return.")
    args = parser.parse_args()

    load_dotenv()
    url = os.getenv("QDRANT_URL")
    key = os.getenv("QDRANT_KEY")
    if not url or not key:
        print("❌ QDRANT_URL and QDRANT_KEY must be set in your environment or .env file.")
        sys.exit(1)

    client = QdrantClient(url=url, api_key=key)

    # Load and encode the image
    img = Image.open(args.image).convert("RGB")
    vector = encode_images_pil([img])[0].tolist()

    # Perform search
    hits = client.search(
        collection_name="video_frames",
        query_vector=vector,
        limit=args.limit,
        with_payload=True,
        with_vector=False,
    )

    # Display results
    for hit in hits:
        print(f"id: {hit.id}, score: {hit.score:.4f}, payload: {hit.payload}")

if __name__ == "__main__":
    main()
