"""Compatibility entry point for the canonical workspace script."""

from pathlib import Path
import runpy
import sys


if __name__ == "__main__":
    root = Path(__file__).resolve().parent.parent
    sys.path.insert(0, str(root))
    runpy.run_path(str(root / "convert_hooks_to_sheets.py"), run_name="__main__")
