"""Audit the local hook guide and generated hook dataset."""

import json
from pathlib import Path

from update_html import HOOK_SUMMARY, START, read_hooks

ROOT = Path(__file__).resolve().parent


def audit_hooks():
    expected = read_hooks(ROOT / "HOOKS_GUIDE.md")
    html = (ROOT / "03_Dynamic_Hooks_Library" / "index.html").read_text(encoding="utf-8")
    if START not in html:
        raise ValueError("The hook library dataset marker is missing.")
    actual, _ = json.JSONDecoder().raw_decode(html.split(START, 1)[1])
    if actual != expected:
        raise ValueError("The hook library is stale. Regenerate it with python update_html.py.")
    hook_20 = expected[HOOK_SUMMARY][19]["Details"]
    required = {"modern-web-guidance", "chrome-extensions", "gpu-tensor-accelerator"}
    missing = sorted(skill for skill in required if skill not in hook_20)
    if missing:
        raise ValueError(f"Hook 20 is missing required skills: {', '.join(missing)}")
    print(f"Hook guide and HTML agree on {len(expected[HOOK_SUMMARY])} hooks.")


if __name__ == "__main__":
    audit_hooks()
