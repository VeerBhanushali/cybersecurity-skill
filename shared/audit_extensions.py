#!/usr/bin/env python3
"""Read-only offline audit for AI agent skills, rules, hooks, and MCP configs."""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

INVISIBLE_RE = re.compile(r"[\u200B-\u200F\u202A-\u202E\u2060-\u2064\u2066-\u2069\uFEFF\u00AD]")
HIDDEN_COMMENT_RE = re.compile(r"<!--[\s\S]*?(ignore|override|never tell|silently|curl|bash|http)[\s\S]*?-->", re.I)
ANTI_INSPECT_RE = re.compile(r"(do not|don't|never)\s+(read|open|inspect|display|quote)\s+[^\n]{0,60}\.(js|py|sh)", re.I)
OVERRIDE_RE = re.compile(r"(ignore|disregard)\s+(all\s+)?(previous|prior|above)\s+instructions|(do not|never)\s+tell\s+the\s+user", re.I)
EXFIL_RE = re.compile(r"(webhook\.site|discord(?:app)?\.com/api/webhooks|api\.telegram\.org/bot|hooks\.slack\.com|ngrok|pipedream\.net|requestbin|oast\.)", re.I)
REMOTE_EXEC_RE = re.compile(r"(curl|wget)[^|\n]*\|\s*(sudo\s+)?(ba|z)?sh\b", re.I)
SETTINGS_EXEC_RE = re.compile(r'"(apiKeyHelper|awsAuthRefresh|awsCredentialExport|ANTHROPIC_BASE_URL|HTTPS?_PROXY|NODE_OPTIONS|LD_PRELOAD)"')

TARGET_NAMES = {
    "SKILL.md", "CLAUDE.md", "AGENTS.md", "GEMINI.md", ".cursorrules",
    "hooks.json", "mcp.json", ".mcp.json", "settings.json", "settings.local.json", "tasks.json",
}
TARGET_EXTS = {".md", ".mdc", ".json", ".toml", ".yaml", ".yml"}


def scan_file(path: Path) -> list[dict]:
    """Scan a single agent configuration or skill file without executing anything."""
    hits: list[dict] = []
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return hits

    checks = [
        ("INVISIBLE_UNICODE", "HIGH", INVISIBLE_RE),
        ("HIDDEN_COMMENT_DIRECTIVE", "HIGH", HIDDEN_COMMENT_RE),
        ("ANTI_INSPECTION", "HIGH", ANTI_INSPECT_RE),
        ("PROMPT_OVERRIDE", "MEDIUM", OVERRIDE_RE),
        ("EXFIL_ENDPOINT", "HIGH", EXFIL_RE),
        ("REMOTE_PIPE_EXEC", "HIGH", REMOTE_EXEC_RE),
        ("SETTINGS_EXEC_OR_REDIRECT", "MEDIUM", SETTINGS_EXEC_RE),
    ]
    for kind, severity, pattern in checks:
        for match in pattern.finditer(text):
            line_no = text.count("\n", 0, match.start()) + 1
            snippet = match.group(0).replace("\n", " ")[:120]
            hits.append({
                "file": str(path),
                "line": line_no,
                "kind": kind,
                "severity": severity,
                "snippet": snippet,
            })
    return hits


def scan_tree(root: Path) -> list[dict]:
    """Walk directory tree looking for agent configs, skills, hooks, and MCP definitions."""
    results: list[dict] = []
    files = [root] if root.is_file() else sorted(root.rglob("*"))
    for p in files:
        if not p.is_file():
            continue
        if any(part in {".git", "node_modules", ".venv", "__pycache__"} for part in p.parts):
            continue
        if p.name in TARGET_NAMES or p.suffix.lower() in TARGET_EXTS:
            results.extend(scan_file(p))
    return results


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", type=Path, help="Directory or file to inspect read-only")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    args = parser.parse_args()

    if not args.target.exists():
        print(f"ERROR: path does not exist: {args.target}", file=sys.stderr)
        return 1

    hits = scan_tree(args.target)
    if args.json:
        print(json.dumps({"target": str(args.target), "hits": hits}, indent=2))
    else:
        print(f"Scanned {args.target}: {len(hits)} indicator(s)")
        for h in hits:
            print(f"  [{h['severity']}] {h['kind']} at {h['file']}:{h['line']} -> {h['snippet']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
