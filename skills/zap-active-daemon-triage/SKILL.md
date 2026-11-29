---
name: zap-active-daemon-triage
description: "OWASP ZAP Sub-Skill 4: Run guarded active scans (zap-full-scan.py and activeScan policies), drive headless ZAP daemon via Python zapv2 API and custom --hook scripts, and convert ZAP JSON reports (site[].alerts[]) into validated findings.json, hardening-notes.md, and SARIF 2.1.0. Use when asked to 'run zap-full-scan.py,' 'configure ZAP active scan policy,' 'automate ZAP with Python zapv2 or hooks,' or 'triage/convert ZAP JSON report to findings.json and SARIF.' Do not use for passive-only baseline checks — use zap-baseline-passive."
allowed-tools: Read, Grep, Glob
---

# OWASP ZAP Active Scans, Daemon API, Hooks & Alert Triage (ZAP Sub-Skill 4)

Covers guarded Tier-3 active ZAP scanning (`zap-full-scan.py` & scan policies), headless `zap.sh -daemon` automation with `zapv2` and Python `--hook` callbacks, and converting raw ZAP JSON reports into clean, verified `findings.json` + SARIF 2.1.0 artifacts.

Cross-references: `zap-baseline-passive`, `zap-api-dast`, `zap-automation-auth`, `finding-verification-triage` (paired PoC refutation & severity calibration), `owasp-web-audit`.

## When to use

- Converting any `zap-report.json` (`baseline`, `api`, or `full`) into `findings.json`, `hardening-notes.md`, and `zap.sarif`
- Writing custom Python `--hook` scripts (`zap_started`, `zap_active_scan`) or driving ZAP daemon via `zapv2`
- Configuring guarded Tier-3 active scans (`zap-full-scan.py` or AF `activeScan`) against authorized staging/local environments

**Not for:** First-pass passive web checks → start with `zap-baseline-passive`.

## Authorization

1. **Strict Tier-3 active scan gate:** `zap-full-scan.py` and AF `activeScan` send active injection/fuzz payloads that create database rows, trigger emails/webhooks, and stress endpoints. **Never** run or pre-approve them without explicit user confirmation of the staging/local target URL, `excludePaths` on side-effect routes, and bounded duration (`-m`, `-T`).
2. **Stop on harm signals:** Immediately abort if 5xx error spikes, account lockouts, or rate-limit blocks occur.

## Workflow

### Substep 1 — Pick Active Policy or Daemon/Hook Control (When Scanning)
Follow [references/active-policies-and-daemon.md](references/active-policies-and-daemon.md) to select conservative strength/threshold policies (`St-Low-Th-High.policy`, `St-Med-Th-Med.policy`, `API-Minimal.policy`), cap spider/scan duration, or attach runtime header/policy hooks via `--hook hooks.py` / `zapv2`.

### Substep 2 — Normalize Raw ZAP JSON Report Offline
Convert `zap-report.json` into structured `findings.json` + separate `hardening-notes.md`:
```bash
python scripts/zap_to_findings.py zap-report.json -o findings.json --hardening-out hardening-notes.md
python scripts/validate_findings.py findings.json
python scripts/findings_to_sarif.py findings.json --include-needs-validation -o zap.sarif
```

### Substep 3 — Verify Substantive Alerts with Paired Evidence
Apply [references/zap-alert-triage-rules.md](references/zap-alert-triage-rules.md):
- Missing headers/cookie flags (`10010`, `10011`, `10020`, `10021`, `10035`, `10038`) stay in `hardening-notes.md`.
- SPA soft-404 phantoms get marked `rejected` (`ruled_out_by` SPA fallback router).
- SQLi/XSS/SSRF/Path-Traversal alerts enter as `needs_validation` and promote to `confirmed` **only** after capturing redacted **paired baseline-vs-attack** exchanges (or tracing the vulnerable server handler via `owasp-web-audit`).

## Output Format

1. Validated `findings.json` + `hardening-notes.md` + `zap.sarif`
2. Paired verification commands (or source handler trace) for every `needs_validation` DAST lead

## Boundaries

- Never treat unverified ZAP scanner output as `confirmed` without checking the HTTP response pair or server source code.
- Never hardcode `ZAP_API_KEY` or target credentials in `zapv2` or `--hook` scripts.

## References

- [references/active-policies-and-daemon.md](references/active-policies-and-daemon.md) — `zap-full-scan.py`, strength/threshold `.policy` files, `zapv2` daemon API, and `--hook` callbacks
- [references/zap-alert-triage-rules.md](references/zap-alert-triage-rules.md) — Mapping ZAP plugin IDs to Hardening Notes, SPA false-positive checks, and paired PoC verification
