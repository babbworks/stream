"""The v0.1b terminal: python3 -I terminal.py init|add|show|trace …"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from stream01b.cli import main  # noqa: E402

main()
