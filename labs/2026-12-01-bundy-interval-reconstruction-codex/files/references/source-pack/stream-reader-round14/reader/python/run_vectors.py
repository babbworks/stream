"""Run the v0.1b conformance vectors: python3 -I run_vectors.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from stream01b.vectors import main  # noqa: E402

raise SystemExit(main())
