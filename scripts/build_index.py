"""Build index/embeddings.npy and index/chunks.json from data/. Safe to re-run.

Usage:  python scripts/build_index.py            # embed and save
        python scripts/build_index.py --dry-run  # chunk only, no API calls
"""

from __future__ import annotations

import argparse
import collections
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from odoomind import config, ingest  # noqa: E402


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true", help="chunk and report, without embedding")
    args = parser.parse_args()

    docs = ingest.load_documents()
    chunks = [c for d in docs for c in ingest.chunk_document(d)]
    per_module = collections.Counter(c.module for c in chunks)
    print(f"Documents: {len(docs)}   Chunks: {len(chunks)}")
    for module, n in sorted(per_module.items()):
        print(f"  {module:15s} {n:5d} chunks")
    if args.dry_run:
        return

    n_chunks, dim = ingest.build_index()
    print(f"\nIndex written: {n_chunks} chunks, dimension {dim}")
    for f in (config.EMBEDDINGS_FILE, config.CHUNKS_FILE):
        print(f"  {f.relative_to(config.ROOT)}  {f.stat().st_size / 1_048_576:.2f} MB")


if __name__ == "__main__":
    main()
