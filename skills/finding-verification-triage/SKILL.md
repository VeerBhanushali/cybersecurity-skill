---
name: finding-verification-triage
description: "Phases 3-6 adversarial candidate verification, false-positive refutation, contextual severity calibration (overall <= impact), 3-verdict findings.json validation, SARIF 2.1.0 export, and ticket-ready triage dispositions. Use when asked to 'verify these findings,' 'triage this vulnerability,' 'is this a false positive,' 'calibrate CVSS/severity,' 'validate findings.json,' 'export SARIF,' or 'produce the final security audit report.' Do not use to run initial vulnerability scans — use secrets-deps-scanner-pipeline or zap-baseline-passive."
allowed-tools: Read, Grep, Glob
---

# Finding Verification, Triage & Reporting (Phases 3–6)

Closes the loop on candidates from any audit skill, SAST/SCA scanner, or OWASP ZAP report: applies Stage-1 exclusions, runs an independent adversarial refutation pass, assigns `confirmed` / `needs_validation` / `rejected`, calibrates severity, validates `findings.json`, exports SARIF 2.1.0, and renders target-neutral reports.

Cross-references: `security-audit-harness` (Phase 2 candidates), `zap-active-daemon-triage` (imported ZAP JSON findings), `secrets-deps-scanner-pipeline` (imported SARIF/scanner hits).

## When to use

- Running Phases 3–6 of a full codebase audit (`findings.json` → independent record check → `REPORT.md`)
- Triaging a single finding from a scanner, pentest, bug bounty, or `findings.json` fingerprint into a defensible disposition

**Not for:** Running initial static/dynamic discovery scans → use `secrets-deps-scanner-pipeline`, `owasp-web-audit`, or `zap-*`.

## Authorization

- Confirm authorization for the repository or target system before running any reproduction check.
- Keep verification strictly within source review, redacted transcripts, or approved local/staging fixtures — never probe production or use real customer credentials.

## Workflow

### Substep 1 — Stage-1 Mechanical Exclusions
Drop candidates located in pure test files, local mock fixtures, `@generated`/`dist/` outputs, unmodified `vendor/`/`node_modules/`, or docs — *unless* imported/mounted in production or containing a live credential ([references/refutation-and-rationalizations.md](references/refutation-and-rationalizations.md)).

### Substep 2 — Phase 3 Independent Refutation Pass (`finding-verifier`)
Dispatch a fresh `finding-verifier` subagent (never the hunter that found it, passing zero hunter prose) to verify every `file:line`, test the **6-Element Boundary Gate**, check anti-rationalization tables, and return one verdict:
- **`confirmed`:** Complete entrypoint → bypassed/missing control → sink → concrete impact trace, OR dynamic PoC (`reproduced: true`). Static-only traces cap `confidence` at `medium`.
- **`needs_validation`:** Code supports the claim, but one external deployment/WAF/IdP fact is decisive. Carries `blockers[]` + `validation_plan`, **no severity**.
- **`rejected`:** Specific control at `ruled_out_by: {control, location}` runs on all reachable paths and fails closed.
- **Hardening note:** Defense-in-depth gap with zero traced impact — keep out of `findings.json`.

### Substep 3 — Contextual Severity & Disposition Calibration
Rate `confirmed` findings with [references/severity-and-dispositions.md](references/severity-and-dispositions.md): `likelihood × impact` with **`overall <= demonstrated impact`**, enriched by CISA KEV / EPSS for CVEs and key-type checks for secrets. Assign post-triage disposition (`Fixed`, `Deferred`, `Accepted Risk`, `Mitigated (platform/config)`, `Requires major migration`).

### Substep 4 — Phase 4 & 5 Schema Validation + Fresh Record Check
Sort records by root-cause `fingerprint` (no line numbers!), validate against [references/findings.schema.json](references/findings.schema.json), and in `standard`/`deep` runs verify final records with a fresh reviewer (any upward verdict/severity promotion requires a brand-new verifier):
```bash
python scripts/validate_findings.py findings.json
python scripts/findings_to_sarif.py findings.json --include-needs-validation -o findings.sarif
```

### Substep 5 — Phase 6 Render Target-Neutral Reports
Derive `REPORT.md`, `FINDINGS-DETAIL.md` (Medium+ traces & reproductions), and `NEEDS-VALIDATION.md` strictly from validated `findings.json` + `hardening-notes.md`.

## Output Format

1. Validated `findings.json` (and optional `findings.sarif`)
2. `REPORT.md` (or single-finding ticket writeup with Verdict, Severity/Blocker, Evidence, Counterevidence, Disposition, and Fix Verification)

## Boundaries

- Prose reports never alter a verdict, severity, or blocker recorded in `findings.json`.
- Never label an unreachable-in-current-deploy bug a "False Positive" to hide it — calibrate likelihood/impact honestly or record `Mitigated (platform/config)`.

## References

- [references/refutation-and-rationalizations.md](references/refutation-and-rationalizations.md) — Stage-1 exclusions, 6-element gate, what does NOT rule out a bug, and rationalizations table
- [references/severity-and-dispositions.md](references/severity-and-dispositions.md) — Severity anchors, KEV/EPSS, publishable-vs-secret keys, hardening notes, and 5 dispositions
- [references/findings.schema.json](references/findings.schema.json) — Canonical 3-verdict JSON Schema
