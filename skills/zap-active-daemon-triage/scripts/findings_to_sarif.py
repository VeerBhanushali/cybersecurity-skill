#!/usr/bin/env python3
"""Convert validated findings.json into SARIF 2.1.0 for GitHub Code Scanning / CI."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

SARIF_LEVEL = {"critical": "error", "high": "error", "medium": "warning", "low": "note"}


def parse_location(loc: str) -> tuple[str, int]:
    """Extract (uri, startLine) from 'path:line' or default line 1."""
    if ":" in loc and not loc.startswith("http"):
        path_part, _, line_part = loc.rpartition(":")
        if line_part.isdigit() and int(line_part) >= 1:
            return path_part, int(line_part)
    return loc, 1


def to_sarif(records: list[dict], include_needs_validation: bool = False) -> dict:
    """Convert findings.json records to a SARIF 2.1.0 document."""
    rules: dict[str, dict] = {}
    results: list[dict] = []

    for rec in records:
        verdict = rec.get("verdict")
        if verdict == "rejected":
            continue
        if verdict == "needs_validation" and not include_needs_validation:
            continue

        fp = rec["fingerprint"]
        rule_id = rec.get("cwe") or fp.split(":")[0]
        if rule_id not in rules:
            rules[rule_id] = {
                "id": rule_id,
                "name": rec.get("title", rule_id),
                "shortDescription": {"text": rec.get("title", rule_id)},
            }

        if verdict == "confirmed":
            sev = rec.get("severity", {}).get("overall", "medium")
            level = SARIF_LEVEL.get(sev, "warning")
            msg = f"[{sev.upper()}] {rec['title']}"
        else:
            level = "note"
            blockers = "; ".join(rec.get("blockers", []))
            msg = f"[NEEDS_VALIDATION] {rec['title']} — Blockers: {blockers}"

        uri, line = parse_location(rec.get("location", "unknown"))
        results.append({
            "ruleId": rule_id,
            "level": level,
            "message": {"text": msg},
            "partialFingerprints": {"primaryLocationLineHash": fp},
            "locations": [
                {
                    "physicalLocation": {
                        "artifactLocation": {"uri": uri},
                        "region": {"startLine": line},
                    }
                }
            ],
        })

    return {
        "$schema": "https://json.schemastore.org/sarif-2.1.0.json",
        "version": "2.1.0",
        "runs": [
            {
                "tool": {
                    "driver": {
                        "name": "cybersecurity-zap-skills",
                        "version": "1.0.0",
                        "rules": list(rules.values()),
                    }
                },
                "results": results,
            }
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("findings_file", type=Path, help="Input findings.json")
    parser.add_argument("-o", "--output", type=Path, help="Output SARIF file (default: stdout)")
    parser.add_argument("--include-needs-validation", action="store_true", help="Emit needs_validation as SARIF note")
    args = parser.parse_args()

    try:
        records = json.loads(args.findings_file.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: failed to read {args.findings_file}: {exc}", file=sys.stderr)
        return 1

    sarif = to_sarif(records, include_needs_validation=args.include_needs_validation)
    text = json.dumps(sarif, indent=2) + "\n"
    if args.output:
        args.output.write_text(text, encoding="utf-8")
    else:
        sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
