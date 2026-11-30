"""Import release-safe skill and subagent files from authorized workspaces."""

import argparse
import os
from pathlib import Path
import re
import stat
import tempfile


ROOT = Path(__file__).resolve().parent
COLLECTIONS = ("skills", "Sub_Agent", "agents")
TEXT_SUFFIXES = {".md", ".txt", ".yaml", ".yml"}
LOCAL_NAMES = {"memory_store.md", "current_state.md", "active_context_injection.md",
               "config.json", "mcp_config.json", "auth.json", "credentials.json"}
PRIVATE_MARKERS = (
    re.compile(r"(?i)\b(?:[a-z]:[\\/]+(?:Users[\\/]+[^\\/\s]+|FleetProfiles|My Drive|AI PROJECTS)|/home/[^/\s]+)\b"),
    re.compile(r"(?i)\b(?:root@|[a-z0-9._%+-]+@(?:gmail|hotmail|outlook)\.com)\b"),
    re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9_]{25,}|github_pat_[A-Za-z0-9_]{30,}|AIza[A-Za-z0-9_-]{35}|AKIA[A-Z0-9]{16}|sk-[A-Za-z0-9_-]{25,})\b"),
    re.compile(r"(?i)-----BEGIN (?:[A-Z]+ )*PRIVATE KEY-----|\b(?:token|password|api_key)\s*=\s*['\"]?[A-Za-z0-9_.-]{18,}"),
    re.compile(r"(?i)\b(?:\d{1,3}\.){3}\d{1,3}\b|\b[A-Za-z0-9-]+\.hstgr\.cloud\b"),
    re.compile(r"(?i)\bSA(?:[ -]*\d){22}\b|(?<!\d)(?:\+?966[ -]?5[ -]?\d{8}|05\d{8})(?!\d)"),
)


def is_link(path):
    attributes = getattr(path.lstat(), "st_file_attributes", 0)
    return path.is_symlink() or bool(attributes & stat.FILE_ATTRIBUTE_REPARSE_POINT)


def source_collection(source, name):
    for base in (source / ".agents", source):
        if base.is_dir() and not is_link(base):
            folder = base / name
            if folder.is_dir() and not is_link(folder):
                return folder
    return None


def collect(source):
    for name in COLLECTIONS:
        folder = source_collection(source, name)
        if folder is None:
            continue
        for parent, directories, files in os.walk(folder):
            parent = Path(parent)
            directories[:] = sorted(
                child for child in directories
                if not child.startswith(".") and not is_link(parent / child)
                and child.casefold() not in {"archive", "logs", "scratch", "clients", "__pycache__"}
            )
            for filename in sorted(files):
                path = parent / filename
                if (
                    filename.startswith(".")
                    or filename.casefold() in LOCAL_NAMES
                    or path.suffix.lower() not in TEXT_SUFFIXES
                    or is_link(path)
                    or path.stat().st_size > 512 * 1024
                ):
                    continue
                try:
                    text = path.read_text(encoding="utf-8-sig")
                except UnicodeError:
                    continue
                if any(pattern.search(text) for pattern in PRIVATE_MARKERS):
                    print(f"Skipped sensitive or machine-specific file: {path.relative_to(folder)}")
                    continue
                yield Path(".agents") / name / path.relative_to(folder), text


def write_changes(files):
    resolved_root = ROOT.resolve()
    changes = []
    for relative, contents in files.items():
        destination = ROOT / relative
        parent = destination.parent
        if destination.resolve().parent != parent.absolute() or not parent.resolve().is_relative_to(resolved_root):
            raise ValueError(f"Destination traverses a link: {relative}")
        if not destination.exists() or destination.read_text(encoding="utf-8-sig") != contents:
            changes.append((destination, contents))
    for destination, contents in changes:
        destination.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", newline="\n", dir=destination.parent, delete=False,
        ) as stage:
            stage.write(contents)
        Path(stage.name).replace(destination)
    return len(changes)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--from", dest="source", type=Path, help="Workspace or agent configuration directory")
    mode.add_argument("--all", action="store_true", help="Read immediate workspaces under --workspace-root")
    parser.add_argument("--workspace-root", type=Path, default=os.environ.get("AGENTFLEET_SYNC_ROOT"))
    args = parser.parse_args()
    if args.all and (args.workspace_root is None or not args.workspace_root.is_dir()):
        parser.error("--all requires a directory in --workspace-root or AGENTFLEET_SYNC_ROOT")
    if args.source and (not args.source.is_dir() or is_link(args.source)):
        parser.error("--from must be a real local directory")
    sources = [args.source] if args.source else [
        child for child in sorted(args.workspace_root.iterdir())
        if not child.name.startswith(".") and not is_link(child) and child.is_dir()
    ]
    files = {}
    for source in sources:
        if source.resolve() != ROOT.resolve():
            for path, contents in collect(source):
                if path in files and files[path] != contents:
                    parser.error(f"Multiple sources disagree on {path}; use --from to choose one")
                files[path] = contents
    print(f"Synchronized {write_changes(files)} file(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
