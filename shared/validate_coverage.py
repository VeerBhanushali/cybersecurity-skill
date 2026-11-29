#!/usr/bin/env python3
"""Validate coverage-ledger.json deterministic IDs, sorting, and state invariants."""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import quote

AGENT_ID_RE = re.compile(r"^[a-z0-9][a-z0-9_-]{0,63}$")
WIN_RESERVED = {
    "con", "prn", "aux", "nul",
    *(f"com{i}" for i in range(1, 10)),
    *(f"lpt{i}" for i in range(1, 10)),
}
VALID_STATUSES = {
    "planned", "not_applicable", "out_of_scope", "deferred",
    "in_progress", "blocked", "covered", "candidate",
}


def compute_coverage_id(refs: dict[str, str]) -> str:
    """Derive lossless RFC 3986 percent-encoded coverage_id from canonical_refs."""
    parts = [
        quote(refs["surface"], safe="-._~"),
        quote(refs["boundary"], safe="-._~"),
        quote(refs["subsystem"], safe="-._~"),
        quote(refs["attack_class"], safe="-._~"),
    ]
    if refs.get("lifecycle"):
        parts.append(quote(refs["lifecycle"], safe="-._~"))
    return "::".join(parts)


def validate_ledger(units: object) -> list[str]:
    """Validate coverage-ledger.json state table and canonical IDs."""
    errors: list[str] = []
    if not isinstance(units, list):
        return ["coverage-ledger.json must be a top-level JSON array."]

    seen_ids: set[str] = set()
    prev_id = ""

    for idx, unit in enumerate(units):
        p = f"[{idx}]"
        if not isinstance(unit, dict):
            errors.append(f"{p}: unit must be an object.")
            continue

        cid = unit.get("coverage_id", "")
        refs = unit.get("canonical_refs")
        if not isinstance(refs, dict) or not all(isinstance(refs.get(k), str) and refs.get(k).strip() for k in ("surface", "boundary", "subsystem", "attack_class")):
            errors.append(f"{p}: canonical_refs must contain non-empty surface, boundary, subsystem, attack_class.")
        else:
            expected_cid = compute_coverage_id(refs)
            if cid != expected_cid:
                errors.append(f"{p}: coverage_id {cid!r} != expected {expected_cid!r}.")

        if cid in seen_ids:
            errors.append(f"{p}: duplicate coverage_id {cid!r}.")
        if prev_id and cid < prev_id:
            errors.append(f"{p}: units not sorted lexicographically by coverage_id ({cid!r} < {prev_id!r}).")
        seen_ids.add(cid)
        prev_id = cid

        status = unit.get("status")
        if status not in VALID_STATUSES:
            errors.append(f"{p}: invalid status {status!r}.")
            continue

        agent_id = unit.get("agent_id")
        rpaths = unit.get("reviewed_paths", [])
        checks = unit.get("local_checks", [])
        fps = unit.get("result_fingerprints", [])
        unresolved = unit.get("unresolved", [])

        if status in ("planned", "not_applicable", "out_of_scope", "deferred"):
            if agent_id is not None:
                errors.append(f"{p} ({status}): agent_id must be null.")
            if rpaths or checks or fps:
                errors.append(f"{p} ({status}): reviewed_paths, local_checks, and result_fingerprints must be empty.")
            if status != "planned" and not unresolved:
                errors.append(f"{p} ({status}): unresolved must contain a non-empty reason.")
        else:
            if not isinstance(agent_id, str) or not AGENT_ID_RE.match(agent_id) or agent_id in WIN_RESERVED:
                errors.append(f"{p} ({status}): invalid canonical agent_id {agent_id!r}.")
            if status in ("blocked", "covered", "candidate") and (not rpaths or not checks):
                errors.append(f"{p} ({status}): reviewed_paths and local_checks must both be non-empty.")
            if status == "covered" and (fps or unresolved):
                errors.append(f"{p} (covered): result_fingerprints and unresolved must be empty.")
            if status == "candidate" and not fps:
                errors.append(f"{p} (candidate): result_fingerprints must be non-empty.")
            if status == "blocked" and (fps or not unresolved):
                errors.append(f"{p} (blocked): unresolved must be non-empty and result_fingerprints empty.")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ledger_file", type=Path, help="Path to coverage-ledger.json")
    args = parser.parse_args()

    try:
        data = json.loads(args.ledger_file.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: failed to read {args.ledger_file}: {exc}", file=sys.stderr)
        return 1

    errs = validate_ledger(data)
    if errs:
        for e in errs:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1

    print(f"OK: {len(data)} coverage unit(s) validated in {args.ledger_file}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
