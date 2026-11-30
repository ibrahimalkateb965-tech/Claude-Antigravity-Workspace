"""Regenerate the built-in datasets in the two local library pages."""

import argparse
import json
from pathlib import Path
import re

from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parent
HOOK_SUMMARY = "الملخص العام"
START = "let libraryData = "


def read_hooks(guide):
    content = guide.read_text(encoding="utf-8-sig")
    details = {
        int(number): body.strip()
        for number, body in re.findall(
            r"^###\s+(\d+)\.[^\n]*\n(.*?)(?=^###\s+\d+\.|\Z)",
            content,
            re.MULTILINE | re.DOTALL,
        )
    }
    rows = []
    for line in content.splitlines():
        match = re.match(r"\|\s*\*\*(\d+)\.\s+(.+?)\*\*\s*\|", line)
        if not match:
            continue
        number = int(match[1])
        agents, models, triggers, goal = [
            cell.strip() for cell in line[match.end():].rstrip().rstrip("|").split("|", 3)
        ]
        rows.append({
            "No": number,
            "Name": f"{number}. {match[2]}",
            "Prompt": triggers.replace('"', "").replace(chr(96), ""),
            "Notes": models.replace("<br>", "\n"),
            "Agents": agents.replace(chr(96), ""),
            "Goal": goal,
            "Details": details.get(number, ""),
        })
    if [row["No"] for row in rows] != list(range(1, 34)) or any(
        not row["Details"] for row in rows
    ):
        raise ValueError("Expected hooks 1–33 with unique, ordered rows and details")
    tabs = {HOOK_SUMMARY: rows}
    for row in rows:
        number = row["No"]
        title = row["Name"].split(". ", 1)[1]
        tabs[f"{number}. {title[:25]}"] = [row]
    return tabs


def read_prompts(path):
    book = load_workbook(path, read_only=True, data_only=True)
    tabs = {}
    try:
        for sheet in book:
            rows = []
            values = sheet.iter_rows(values_only=True)
            headers = list(next(values, ()))
            if len(headers) < 3 or str(headers[0]).strip().casefold() not in {"no", "م"}:
                continue
            for number, name, prompt, *rest in values:
                name = str(name or "").strip()
                prompt = str(prompt or "").strip()
                if not name or not prompt:
                    continue
                notes = str(rest[0] or "").strip() if rest else ""
                rows.append({
                    "No": number if isinstance(number, (int, str)) else len(rows) + 1,
                    "Name": name,
                    "Prompt": prompt,
                    "Notes": notes,
                    "Agents": "",
                    "Goal": "",
                    "Details": "",
                })
            if rows:
                tabs[sheet.title] = rows
    finally:
        book.close()
    if not tabs or not any(tabs.values()):
        raise ValueError("The prompt workbook contains no prompt entries")
    return tabs


def update_page(path, data):
    html = path.read_text(encoding="utf-8-sig")
    marker_index = html.find(START)
    if marker_index < 0:
        raise ValueError(f"Missing dataset marker in {path.name}")
    start = marker_index + len(START)
    _, length = json.JSONDecoder().raw_decode(html[start:])
    dataset = json.dumps(data, ensure_ascii=False, indent=4)
    dataset = dataset.replace("<", r"\u003c").replace("\u2028", r"\u2028").replace("\u2029", r"\u2029")
    return html[:start] + dataset + html[start + length:]


def update_prompt_library(root=ROOT):
    """Regenerate the hook and prompt pages from their respective sources."""
    hooks = read_hooks(root / "HOOKS_GUIDE.md")
    prompts = read_prompts(root / "مكتبة الأوامر.xlsx")
    pages = {
        root / "03_Dynamic_Hooks_Library" / "index.html": hooks,
        root / "03_Dynamic_Prompt_Library" / "index.html": prompts,
    }
    updates = [(path, update_page(path, data)) for path, data in pages.items()]
    for path, html in updates:
        path.write_text(html, encoding="utf-8", newline="\n")
    print(f"Updated {len(hooks[HOOK_SUMMARY])} hooks and {sum(map(len, prompts.values()))} prompts.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    update_prompt_library(parser.parse_args().root)
