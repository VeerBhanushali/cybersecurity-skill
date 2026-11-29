#!/usr/bin/env python3
"""Convert an OWASP ZAP JSON report (site[].alerts[]) into findings.json + hardening notes."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from urllib.parse import urlparse

HARDENING_PLUGIN_IDS = {
    "10009", "10010", "10011", "10015", "10017", "10020", "10021",
    "10027", "10035", "10036", "10037", "10038", "10054", "10055",
    "10063", "10096", "10098", "90033",
}


def _norm_path(uri: str) -> str:
    parsed = urlparse(uri)
    path = parsed.path or "/"
    return path[:120]


def convert_zap_report(zap_data: dict, report_name: str = "zap-report.json") -> tuple[list[dict], list[str]]:
    """Transform ZAP JSON alerts into sorted findings.json records and hardening-note lines."""
    by_fp: dict[str, dict] = {}
    hardening: list[str] = []
    seen_hardening: set[str] = set()

    for site in zap_data.get("site", []) or []:
        site_name = site.get("@name", "target")
        for alert in site.get("alerts", []) or []:
            pid = str(alert.get("pluginid", "0"))
            name = str(alert.get("name") or alert.get("alert") or f"ZAP-{pid}").strip()
            cweid = str(alert.get("cweid", "") or "").strip()
            cwe = f"CWE-{cweid}" if cweid.isdigit() and int(cweid) > 0 else None
            riskdesc = str(alert.get("riskdesc", "Informational")).strip()
            instances = alert.get("instances", []) or []

            if pid in HARDENING_PLUGIN_IDS or str(alert.get("riskcode", "0")) == "0":
                key = f"{pid}:{site_name}"
                if key not in seen_hardening:
                    seen_hardening.add(key)
                    sample_uri = instances[0].get("uri", site_name) if instances else site_name
                    hardening.append(
                        f"- **ZAP-{pid} ({name})** [{riskdesc}] on `{sample_uri}` — "
                        "defense-in-depth / informational alert; elevate to a finding only if chained with a traced exploit."
                    )
                continue

            first_inst = instances[0] if instances else {}
            method = str(first_inst.get("method", "GET")).upper()
            uri = str(first_inst.get("uri", site_name))
            param = str(first_inst.get("param", "")).strip()
            path = _norm_path(uri)
            fp = f"dast:zap:{pid}:{method}:{path}"
            if fp in by_fp:
                continue

            evidence_desc = (
                f"ZAP plugin {pid} ({riskdesc}) flagged {len(instances) or 1} instance(s); "
                f"param={param or 'n/a'}, sample attack={str(first_inst.get('attack', ''))[:80] or 'passive'}."
            )
            record: dict = {
                "verdict": "needs_validation",
                "fingerprint": fp,
                "skill": "owasp-zap",
                "title": f"{name} on {method} {path}",
                "location": uri,
                "trace": [
                    {
                        "kind": "entrypoint",
                        "file": report_name,
                        "line": 1,
                        "description": f"{method} {uri} (param: {param or 'none'})",
                    }
                ],
                "evidence": [
                    {
                        "file": report_name,
                        "line": 1,
                        "description": evidence_desc,
                    }
                ],
                "counterevidence": "Automated DAST alert not yet verified with paired baseline-vs-attack exchange or source trace.",
                "confidence": "medium" if str(alert.get("confidence", "1")) in ("2", "3") else "low",
                "blockers": [
                    "DAST alert requires paired baseline-vs-attack verification (or source handler trace) to rule out SPA 404 or WAF/input-filtering false positive."
                ],
                "validation_plan": (
                    f"Replay redacted benign baseline and test payload against {method} {uri} (authorized target only) "
                    "and inspect the corresponding server handler in source via cybersecurity-suite."
                ),
            }
            if cwe:
                record["cwe"] = cwe
            by_fp[fp] = record

    findings = [by_fp[k] for k in sorted(by_fp.keys())]
    return findings, sorted(hardening)


def _demo_report() -> dict:
    return {
        "site": [
            {
                "@name": "https://staging.example.com",
                "alerts": [
                    {
                        "pluginid": "10038",
                        "name": "Content Security Policy (CSP) Header Not Set",
                        "riskcode": "2",
                        "confidence": "3",
                        "riskdesc": "Medium (High)",
                        "cweid": "693",
                        "instances": [{"uri": "https://staging.example.com/", "method": "GET"}],
                    },
                    {
                        "pluginid": "40012",
                        "name": "Cross Site Scripting (Reflected)",
                        "riskcode": "3",
                        "confidence": "2",
                        "riskdesc": "High (Medium)",
                        "cweid": "79",
                        "instances": [
                            {
                                "uri": "https://staging.example.com/search?q=test",
                                "method": "GET",
                                "param": "q",
                                "attack": "<script>alert(1)</script>",
                            }
                        ],
                    },
                ],
            }
        ]
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("zap_json", nargs="?", type=Path, help="Input ZAP traditional-json report")
    parser.add_argument("-o", "--output", type=Path, help="Output findings.json (default: stdout)")
    parser.add_argument("--hardening-out", type=Path, help="Optional Markdown file for hardening notes")
    parser.add_argument("--demo", action="store_true", help="Run on a built-in sample ZAP JSON payload")
    args = parser.parse_args()

    if args.demo:
        data = _demo_report()
        source_name = "demo-zap-report.json"
    elif args.zap_json:
        try:
            data = json.loads(args.zap_json.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            print(f"ERROR: failed to read {args.zap_json}: {exc}", file=sys.stderr)
            return 1
        source_name = args.zap_json.name
    else:
        parser.error("Provide zap_json path or --demo")
        return 2

    findings, hardening = convert_zap_report(data, report_name=source_name)
    out_text = json.dumps(findings, indent=2) + "\n"
    if args.output:
        args.output.write_text(out_text, encoding="utf-8")
    else:
        sys.stdout.write(out_text)

    if args.hardening_out:
        md = "# Hardening Notes (Not Findings)\n\n" + ("\n".join(hardening) if hardening else "- None.\n") + "\n"
        args.hardening_out.write_text(md, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
