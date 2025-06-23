"""
Phase 4 – Frame-level CLIP embeddings
────────────────────────────────────
* Lazy-loads **jina-clip-v2** once per process (CUDA if available, else CPU).
* Exposes two public helpers:
    • `encode_batch(images)`  – encode a list of Paths / PIL.Image objects
    • `encode_directory(path)` – convenience wrapper for a folder of *n_*.png*
* Every public helper is decorated with `@profile`, so wall-time / CPU / RAM /
  GPU usage lands in the global performance report.

This replaces the stand-alone *frames_embeddings.py* while keeping the identical
algorithmic behaviour (same model, same 512-D cosine-normalised vectors). :contentReference[oaicite:0]{index=0}
"""
from __future__ import annotations

import re, time
from pathlib import Path
from typing import Iterable, List, Sequence, Union

import torch
from PIL import Image
from sentence_transformers import SentenceTransformer

from config.env_config         import settings
from config.logging_config import configure_logging
from config.profiler       import profile

log = configure_logging()
__all__ = ["encode_batch", "encode_directory"]

# --------------------------------------------------------------------------- #
# globals                                                                     #
# --------------------------------------------------------------------------- #
_MODEL: SentenceTransformer | None = None
_FRAME_RE = re.compile(r"^(?P<idx>\d+)_(?P<sec>\d+\.\d+)\.png$")  # 1_12.34.png


def _load_model() -> SentenceTransformer:
    """Singleton initialiser for jina-clip-v2."""
    global _MODEL
    if _MODEL is None:
        name   = getattr(settings, "clip_model", "jinaai/jina-clip-v2")
        device = "cuda" if torch.cuda.is_available() else "cpu"
        t0     = time.perf_counter()
        _MODEL = SentenceTransformer(
          name,
          device=device,
          trust_remote_code=True,
        )
        log.info(f"[clip] loaded {name} on {device} in {time.perf_counter()-t0:.1f}s")
    return _MODEL


# --------------------------------------------------------------------------- #
# public helpers                                                              #
# --------------------------------------------------------------------------- #
@profile
def encode_batch(images: Sequence[Union[str, Path, Image.Image]],
                 *,
                 batch_size: int | None = None,
                 normalize: bool = True) -> List[List[float]]:
    """
    Encode a batch of RGB images into 512-d vectors.

    Parameters
    ----------
    images : Sequence[Path | str | PIL.Image]
        Either file paths or already-opened PIL.Image objects.
    batch_size : int, default `settings.batch_size`
        Micro-batch size for GPU/CPU inference.
    normalize : bool, default True
        L2-normalise embeddings (needed for cosine distance).

    Returns
    -------
    list[list[float]]
        One list of floats per image, ready for Qdrant JSON upload.
    """
    batch_size = batch_size or settings.batch_size
    model      = _load_model()

    # -- ensure everything is a PIL.Image in RGB ---------------------------
    pil_imgs: List[Image.Image] = []
    for item in images:
        if isinstance(item, Image.Image):
            pil_imgs.append(item.convert("RGB"))
        else:
            pil_imgs.append(Image.open(Path(item)).convert("RGB"))

    with torch.inference_mode(), torch.cuda.amp.autocast():
        vecs = model.encode(
            pil_imgs,
            batch_size=batch_size,
            convert_to_numpy=True,
            normalize_embeddings=normalize,
        )

    torch.cuda.empty_cache()        # free some GPU VRAM

    return [v.tolist() for v in vecs]


@profile
def encode_directory(frames_dir: Path,
                     *,
                     batch_size: int | None = None,
                     normalize: bool = True) -> List[List[float]]:
    """
    Convenience helper – encode **all** `<n>_<sec>.png` frames in a folder.

    Returns vectors in chronological order (same order as the filenames).
    """
    paths = sorted(
        [p for p in frames_dir.glob("*.png") if _FRAME_RE.match(p.name)],
        key=lambda p: int(_FRAME_RE.match(p.name)["idx"]),
    )
    if not paths:
        log.warning(f"[embed] no frames found in {frames_dir}")
        return []

    log.info(f"[embed] encoding {len(paths)} frames from {frames_dir.name}")
    return encode_batch(paths, batch_size=batch_size, normalize=normalize)


# --------------------------------------------------------------------------- #
# CLI convenience                                                             #
# --------------------------------------------------------------------------- #
if __name__ == "__main__":
    import argparse, json

    parser = argparse.ArgumentParser(
        description="Encode frames in a directory with jina-clip-v2."
    )
    parser.add_argument("framedir", type=Path, help="directory of n_*.png frames")
    parser.add_argument("-o", "--out", type=Path,
                        help="write embeddings to this JSON lines file")
    parser.add_argument("--no-normalize", action="store_true",
                        help="skip L2 normalisation")
    parser.add_argument("--bs", type=int, help="override batch size")
    args = parser.parse_args()

    vecs = encode_directory(
        args.framedir,
        batch_size=args.bs,
        normalize=not args.no_normalize,
    )

    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        with args.out.open("w") as f:
            for v in vecs:
                f.write(json.dumps(v) + "\n")
        print(f"Wrote {len(vecs)} vectors → {args.out}")
    else:
        print(f"Encoded {len(vecs)} frames (first vector length = {len(vecs[0])})")
