"""Build-time check: load the knowledge graph and the retrieval index, and download the embedding model
into the image (so the container starts without internet access to Hugging Face)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src" / d) for d in ("engine", "ingest", "kg")]

import evaluator as E  # noqa: E402
from build_index import Retriever  # noqa: E402

g = E.Graph()
hits = Retriever().search("SGLT2 inhibitor in CKD", 3)
print(f"knowledge graph loaded; retrieval OK ({len(hits)} hits, top: {hits[0]['id'] if hits else '-'})")
