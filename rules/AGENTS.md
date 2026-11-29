# Cybersecurity & OWASP ZAP Plugin Rules

When `cybersecurity-suite` or `owasp-zap` is active:

1. **Authorization First:** Never run live scans (`zap-baseline.py`, `zap-api-scan.py`, `zap-full-scan.py`, `nuclei`, or live HTTP probes) against any target without explicit owner confirmation of the exact hostname/URL and scope.
2. **Passive Before Active:** Always prefer source review and passive baseline scans before active attack scans. Never run active exploitation or active ZAP scans without explicit user approval.
3. **Credential Hygiene:** Never echo, log, or embed real passwords, cookies, JWTs, or secret keys in prompts, reports, or findings. Use structured identity markers (`<identity-A-cookie>`) and redact transcripts before analysis.
4. **Evidence & Verdict Discipline:** Distinguish `confirmed`, `needs_validation`, and `rejected`. Never assign severity to `needs_validation` leads or defense-in-depth hardening notes. Require paired baseline-vs-attack or owner-vs-non-owner evidence for live web/API findings.
