#!/usr/bin/env python3
"""Validate findings.json against the 3-verdict security findings contract."""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

FINGERPRINT_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._:/@+-]{2,199}$")
CWE_RE = re.compile(r"^CWE-\d+$")
RANK = {"low": 1, "medium": 2, "high": 3, "critical": 4}
ALLOWED_BY_VERDICT = {
    "confirmed": {
        "verdict", "fingerprint", "skill", "title", "cwe", "owasp_category",
        "location", "trace", "evidence", "counterevidence", "confidence",
        "reproduced", "severity", "conditions", "remediation", "disposition",
    },
    "needs_validation": {
        "verdict", "fingerprint", "skill", "title", "cwe", "owasp_category",
        "location", "trace", "evidence", "counterevidence", "confidence",
        "blockers", "validation_plan",
    },
    "rejected": {
        "verdict", "fingerprint", "skill", "title", "cwe", "owasp_category",
        "location", "trace", "evidence", "counterevidence", "confidence",
        "ruled_out_by",
    },
}


def validate_findings(records: object) -> list[str]:
    """Return a list of validation errors for parsed findings JSON."""
    errors: list[str] = []
    if not isinstance(records, list):
        return ["Top-level findings.json must be a JSON array."]

    seen_fps: set[str] = set()
    prev_fp = ""

    for idx, rec in enumerate(records):
        prefix = f"[{idx}]"
        if not isinstance(rec, dict):
            errors.append(f"{prefix}: record must be an object.")
            continue

        verdict = rec.get("verdict")
        if verdict not in ALLOWED_BY_VERDICT:
            errors.append(f"{prefix}: invalid verdict {verdict!r}.")
            continue

        extra = set(rec.keys()) - ALLOWED_BY_VERDICT[verdict]
        if extra:
            errors.append(f"{prefix} ({verdict}): disallowed fields {sorted(extra)}.")

        fp = rec.get("fingerprint", "")
        if not isinstance(fp, str) or not FINGERPRINT_RE.match(fp):
            errors.append(f"{prefix}: invalid fingerprint {fp!r}.")
        else:
            if fp in seen_fps:
                errors.append(f"{prefix}: duplicate fingerprint {fp!r}.")
            if prev_fp and fp < prev_fp:
                errors.append(f"{prefix}: records not sorted lexicographically by fingerprint ({fp!r} < {prev_fp!r}).")
            seen_fps.add(fp)
            prev_fp = fp

        for req in ("skill", "title", "location", "counterevidence"):
            val = rec.get(req)
            if not isinstance(val, str) or not val.strip():
                errors.append(f"{prefix}: missing or empty '{req}'.")

        cwe = rec.get("cwe")
        if cwe is not None and (not isinstance(cwe, str) or not CWE_RE.match(cwe)):
            errors.append(f"{prefix}: invalid cwe {cwe!r} (expected CWE-<digits>).")

        conf = rec.get("confidence")
        if conf not in ("low", "medium", "high"):
            errors.append(f"{prefix}: invalid confidence {conf!r}.")

        trace = rec.get("trace")
        evidence = rec.get("evidence")
        if not isinstance(trace, list) or not isinstance(evidence, list):
            errors.append(f"{prefix}: 'trace' and 'evidence' must be lists.")

        if verdict == "confirmed":
            if not isinstance(trace, list) or len(trace) < 1:
                errors.append(f"{prefix} (confirmed): 'trace' must be non-empty.")
            if not isinstance(evidence, list) or len(evidence) < 1:
                errors.append(f"{prefix} (confirmed): 'evidence' must be non-empty.")
            if conf == "high" and rec.get("reproduced") is not True:
                errors.append(f"{prefix} (confirmed): confidence 'high' requires reproduced: true.")
            sev = rec.get("severity")
            if not isinstance(sev, dict):
                errors.append(f"{prefix} (confirmed): 'severity' object is required.")
            else:
                ov, imp, lik = sev.get("overall"), sev.get("impact"), sev.get("likelihood")
                if ov not in RANK or imp not in RANK or lik not in ("low", "medium", "high"):
                    errors.append(f"{prefix} (confirmed): invalid severity values {sev!r}.")
                elif RANK[ov] > RANK[imp]:
                    errors.append(f"{prefix} (confirmed): overall severity {ov!r} exceeds impact {imp!r}.")

        elif verdict == "needs_validation":
            blockers = rec.get("blockers")
            vplan = rec.get("validation_plan")
            if not isinstance(blockers, list) or not blockers or not all(isinstance(b, str) and b.strip() for b in blockers):
                errors.append(f"{prefix} (needs_validation): 'blockers' must be a non-empty list of strings.")
            if not isinstance(vplan, str) or not vplan.strip():
                errors.append(f"{prefix} (needs_validation): 'validation_plan' must be non-empty.")

        elif verdict == "rejected":
            rob = rec.get("ruled_out_by")
            if not isinstance(rob, dict) or not str(rob.get("control", "")).strip() or not str(rob.get("location", "")).strip():
                errors.append(f"{prefix} (rejected): 'ruled_out_by' requires 'control' and 'location'.")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("findings_file", type=Path, help="Path to findings.json")
    args = parser.parse_args()

    try:
        data = json.loads(args.findings_file.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: failed to read {args.findings_file}: {exc}", file=sys.stderr)
        return 1

    errs = validate_findings(data)
    if errs:
        for e in errs:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1

    print(f"OK: {len(data)} record(s) validated in {args.findings_file}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
