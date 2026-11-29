#!/usr/bin/env python3
"""Validate all manifests, 18 SKILL.md files, subagents, links, adapters, and Python helpers."""
from __future__ import annotations

import json
import py_compile
import re
import subprocess
import sys
import tempfile
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
AGENTS_DIR = ROOT / "agents"
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
USE_WHEN_RE = re.compile(r"\buse\s+(?:this\s+)?(?:skill\s+)?(?:when|whenever|for)\b", re.I)
NEG_TRIGGER_RE = re.compile(r"\b(?:do\s+not\s+use|don'?t\s+use|not\s+for)\b", re.I)
FORBIDDEN_AGENT_TOOLS = {"Write", "Edit", "MultiEdit", "NotebookEdit", "Bash"}


def parse_frontmatter(text: str) -> dict[str, str]:
    match = re.match(r"^---\r?\n([\s\S]*?)\r?\n---\r?\n", text)
    if not match:
        raise ValueError("Missing YAML frontmatter block")
    raw = match.group(1)
    try:
        import yaml  # type: ignore
        data = yaml.safe_load(raw)
        if not isinstance(data, dict):
            raise ValueError("Frontmatter must be a mapping")
        return {str(k): str(v) for k, v in data.items()}
    except ImportError:
        meta: dict[str, str] = {}
        for line in raw.splitlines():
            m = re.match(r"^([A-Za-z0-9_-]+):\s*(.*?)\s*$", line)
            if m:
                val = m.group(2)
                if len(val) >= 2 and val[0] == val[-1] and val[0] in ('"', "'"):
                    val = val[1:-1]
                meta[m.group(1)] = val
        return meta


def check_repo() -> list[str]:
    errors: list[str] = []

    for json_rel in ("plugin.json", ".claude-plugin/plugin.json", ".claude-plugin/marketplace.json", "shared/manifest.json"):
        jp = ROOT / json_rel
        if not jp.is_file():
            errors.append(f"Missing manifest: {json_rel}")
        else:
            try:
                json.loads(jp.read_text(encoding="utf-8"))
            except json.JSONDecodeError as exc:
                errors.append(f"Invalid JSON in {json_rel}: {exc}")

    skill_dirs = sorted([d for d in SKILLS_DIR.iterdir() if d.is_dir()])
    if len(skill_dirs) != 19:
        errors.append(f"Expected 19 skills, found {len(skill_dirs)}: {[d.name for d in skill_dirs]}")

    for skill_dir in skill_dirs:
        skill_md = skill_dir / "SKILL.md"
        if not skill_md.is_file():
            errors.append(f"Missing SKILL.md in {skill_dir}")
            continue

        text = skill_md.read_text(encoding="utf-8")
        lines = text.splitlines()
        if len(lines) >= 500:
            errors.append(f"{skill_md.relative_to(ROOT)}: {len(lines)} lines (must be < 500)")

        try:
            fm = parse_frontmatter(text)
        except ValueError as exc:
            errors.append(f"{skill_md.relative_to(ROOT)}: {exc}")
            continue

        name = fm.get("name", "")
        if name != skill_dir.name or not NAME_RE.match(name) or len(name) > 64:
            errors.append(f"{skill_md.relative_to(ROOT)}: invalid name {name!r} for folder {skill_dir.name!r}")

        desc = fm.get("description", "")
        if not (200 <= len(desc) <= 1024):
            errors.append(f"{skill_md.relative_to(ROOT)}: description length {len(desc)} outside 200-1024")
        if not desc or desc[-1] not in ".!?)\"'":
            errors.append(f"{skill_md.relative_to(ROOT)}: description must end with punctuation")
        if not USE_WHEN_RE.search(desc):
            errors.append(f"{skill_md.relative_to(ROOT)}: description missing 'Use when...' trigger")
        if not NEG_TRIGGER_RE.search(desc):
            errors.append(f"{skill_md.relative_to(ROOT)}: description missing negative trigger")

        tools = fm.get("allowed-tools", "")
        if "Bash" in tools or "WebFetch" in tools:
            errors.append(f"{skill_md.relative_to(ROOT)}: unexpected pre-approved tool in {tools!r}")

        for heading in ("## When to use", "## Authorization", "## Workflow", "## Output Format", "## Boundaries", "## References"):
            if heading not in text:
                errors.append(f"{skill_md.relative_to(ROOT)}: missing required heading {heading!r}")

        for link in LINK_RE.findall(text):
            if link.startswith(("http://", "https://", "#")):
                continue
            target_path = (skill_dir / link.split("#", 1)[0]).resolve()
            if not target_path.exists():
                errors.append(f"{skill_md.relative_to(ROOT)}: broken relative link {link!r}")

        if not (ROOT / "adapters" / "cursor" / f"{name}.mdc").is_file():
            errors.append(f"Missing Cursor adapter for {name}")
        if not (ROOT / "adapters" / "codex" / f"{name}.md").is_file():
            errors.append(f"Missing Codex adapter for {name}")

    for agent_md in sorted(AGENTS_DIR.glob("*.md")):
        fm = parse_frontmatter(agent_md.read_text(encoding="utf-8"))
        if fm.get("name") != agent_md.stem:
            errors.append(f"{agent_md.relative_to(ROOT)}: name mismatch")
        agent_tools = {t.strip() for t in fm.get("tools", "").split(",") if t.strip()}
        bad = agent_tools & FORBIDDEN_AGENT_TOOLS
        if bad:
            errors.append(f"{agent_md.relative_to(ROOT)}: read-only subagent grants forbidden tools {sorted(bad)}")

    for script in sorted(ROOT.rglob("*.py")):
        try:
            py_compile.compile(str(script), doraise=True)
        except py_compile.PyCompileError as exc:
            errors.append(f"py_compile failed for {script.relative_to(ROOT)}: {exc}")
            continue
        if script.name not in ("build_repo.py", "validate_repo.py"):
            res = subprocess.run([sys.executable, str(script), "--help"], capture_output=True, text=True)
            if res.returncode != 0:
                errors.append(f"--help failed for {script.relative_to(ROOT)}: {res.stderr}")

    # End-to-end smoke tests: ZAP -> findings.json -> SARIF, coverage-ledger validator, extension audit
    zap_to_findings = ROOT / "shared" / "zap_to_findings.py"
    validate_findings = ROOT / "shared" / "validate_findings.py"
    to_sarif = ROOT / "shared" / "findings_to_sarif.py"
    validate_coverage = ROOT / "shared" / "validate_coverage.py"
    plan_gen = ROOT / "shared" / "zap_plan_generator.py"
    audit_ext = ROOT / "shared" / "audit_extensions.py"

    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)
        fjson = tmp_path / "findings.json"
        hmd = tmp_path / "hardening.md"
        sarif = tmp_path / "zap.sarif"
        plan = tmp_path / "plan.yaml"
        ledger = tmp_path / "coverage-ledger.json"

        refs = {
            "surface": "src/routes.ts#GET /orders/:id",
            "boundary": "src/auth.ts#requireOwner",
            "subsystem": "api",
            "attack_class": "owasp-api-graphql-audit#API1",
        }
        cid = "::".join(quote(refs[k], safe="-._~") for k in ("surface", "boundary", "subsystem", "attack_class"))
        ledger.write_text(json.dumps([{
            "coverage_id": cid,
            "canonical_refs": refs,
            "surface": "GET /orders/:id",
            "boundary": "requireOwner",
            "subsystem": "api",
            "attack_class": "API1 BOLA",
            "starting_paths": ["src/routes.ts"],
            "wave": 1,
            "status": "planned",
            "agent_id": None,
            "reviewed_paths": [],
            "local_checks": [],
            "result_fingerprints": [],
            "unresolved": [],
        }], indent=2), encoding="utf-8")

        steps = [
            [sys.executable, str(zap_to_findings), "--demo", "-o", str(fjson), "--hardening-out", str(hmd)],
            [sys.executable, str(validate_findings), str(fjson)],
            [sys.executable, str(to_sarif), str(fjson), "--include-needs-validation", "-o", str(sarif)],
            [sys.executable, str(validate_coverage), str(ledger)],
            [sys.executable, str(plan_gen), "--mode", "api", "--auth", "oauth2", "--target", "https://staging.example.com/openapi.json", "-o", str(plan)],
            [sys.executable, str(audit_ext), str(SKILLS_DIR / "zap-baseline-passive"), "--json"],
        ]
        for cmd in steps:
            res = subprocess.run(cmd, capture_output=True, text=True)
            if res.returncode != 0:
                errors.append(f"Smoke test failed ({' '.join(cmd)}): {res.stderr or res.stdout}")

    return errors


def main() -> int:
    errs = check_repo()
    if errs:
        for err in errs:
            print(f"FAIL: {err}", file=sys.stderr)
        return 1
    print("ALL CHECKS PASSED: 19 modular skills, 2 read-only subagents, adapters, manifests, links, schemas, and ZAP->SARIF smoke tests.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
