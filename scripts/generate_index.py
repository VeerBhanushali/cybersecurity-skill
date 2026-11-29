#!/usr/bin/env python3
"""Generate machine-readable index.json and llms-full metadata for SEO/LLMO/agent discovery."""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"


def parse_frontmatter(text: str) -> dict[str, str]:
    match = re.match(r"^---\r?\n([\s\S]*?)\r?\n---\r?\n", text)
    if not match:
        return {}
    raw = match.group(1)
    try:
        import yaml  # type: ignore
        data = yaml.safe_load(raw)
        if isinstance(data, dict):
            return {str(k): str(v) for k, v in data.items()}
    except ImportError:
        pass
    meta: dict[str, str] = {}
    for line in raw.splitlines():
        m = re.match(r"^([A-Za-z0-9_-]+):\s*(.*?)\s*$", line)
        if m:
            val = m.group(2)
            if len(val) >= 2 and val[0] == val[-1] and val[0] in ('"', "'"):
                val = val[1:-1]
            meta[m.group(1)] = val
    return meta


def main() -> int:
    skills = []
    for d in sorted(SKILLS_DIR.iterdir()):
        if not d.is_dir():
            continue
        sm = d / "SKILL.md"
        if not sm.is_file():
            continue
        fm = parse_frontmatter(sm.read_text(encoding="utf-8"))
        refs = sorted(str(p.relative_to(ROOT)).replace("\\", "/") for p in (d / "references").glob("*") if p.is_file()) if (d / "references").is_dir() else []
        scripts = sorted(str(p.relative_to(ROOT)).replace("\\", "/") for p in (d / "scripts").glob("*.py") if p.is_file()) if (d / "scripts").is_dir() else []
        skills.append({
            "name": fm.get("name", d.name),
            "path": f"skills/{d.name}/SKILL.md",
            "description": fm.get("description", ""),
            "references": refs,
            "scripts": scripts,
        })

    payload = {
        "name": "cybersecurity-skill",
        "brand": "AegisSec Skills",
        "repository": "https://github.com/VeerBhanushali/cybersecurity-skill",
        "standard": "agentskills.io",
        "platforms": ["Antigravity", "Claude Code", "Cursor", "OpenAI Codex CLI", "GitHub Copilot", "Gemini CLI"],
        "skill_count": len(skills),
        "skills": skills,
    }
    (ROOT / "index.json").write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(f"Generated index.json with {len(skills)} skills.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
