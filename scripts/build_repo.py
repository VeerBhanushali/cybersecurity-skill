#!/usr/bin/env python3
"""Sync shared/ files into skills/ and generate Cursor (.mdc) and Codex (.md) adapters."""
from __future__ import annotations

import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SHARED_DIR = ROOT / "shared"
SKILLS_DIR = ROOT / "skills"
CURSOR_DIR = ROOT / "adapters" / "cursor"
CODEX_DIR = ROOT / "adapters" / "codex"


def parse_frontmatter_and_body(text: str) -> tuple[dict[str, str], str]:
    match = re.match(r"^---\r?\n([\s\S]*?)\r?\n---\r?\n([\s\S]*)$", text)
    if not match:
        raise ValueError("Missing YAML frontmatter")
    raw, body = match.group(1), match.group(2)
    meta: dict[str, str] = {}
    for line in raw.splitlines():
        kv = re.match(r"^([A-Za-z0-9_-]+):\s*(.*?)\s*$", line)
        if kv:
            val = kv.group(2)
            if len(val) >= 2 and val[0] == val[-1] and val[0] in ('"', "'"):
                val = val[1:-1]
            meta[kv.group(1)] = val
    return meta, body


def sync_shared() -> int:
    manifest = json.loads((SHARED_DIR / "manifest.json").read_text(encoding="utf-8"))
    copied = 0
    for filename, spec in manifest.items():
        src = SHARED_DIR / filename
        subdir = spec["target_subdir"]
        for skill in spec["skills"]:
            dest_dir = SKILLS_DIR / skill / subdir
            dest_dir.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dest_dir / filename)
            copied += 1
    return copied


def build_adapters() -> int:
    CURSOR_DIR.mkdir(parents=True, exist_ok=True)
    CODEX_DIR.mkdir(parents=True, exist_ok=True)
    count = 0
    for skill_dir in sorted(SKILLS_DIR.iterdir()):
        if not skill_dir.is_dir():
            continue
        skill_md = skill_dir / "SKILL.md"
        if not skill_md.is_file():
            continue
        meta, body = parse_frontmatter_and_body(skill_md.read_text(encoding="utf-8"))
        name = meta["name"]
        desc = meta["description"].replace('"', '\\"')

        cursor_text = (
            f'---\ndescription: "{desc}"\nglobs:\nalwaysApply: false\n---\n\n'
            f"> Canonical skill: `skills/{name}/SKILL.md`\n\n"
            + body.lstrip()
        )
        (CURSOR_DIR / f"{name}.mdc").write_text(cursor_text, encoding="utf-8")

        codex_text = (
            f"<!-- Generated from skills/{name}/SKILL.md -->\n\n"
            + body.lstrip()
        )
        (CODEX_DIR / f"{name}.md").write_text(codex_text, encoding="utf-8")
        count += 1
    return count


def main() -> int:
    copied = sync_shared()
    adapted = build_adapters()
    print(f"Synced {copied} shared file copies and generated {adapted} Cursor + Codex adapter pairs.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
