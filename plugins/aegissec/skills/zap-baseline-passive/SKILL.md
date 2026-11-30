---
name: zap-baseline-passive
description: "OWASP ZAP Sub-Skill 1: Run safe passive web baseline scans (zap-baseline.py) using the official OWASP ZAP image (https://www.zaproxy.org/docs/docker/about/), configure traditional, Client, and Ajax spiders for SPAs, tune rules.tsv (IGNORE/INFO/WARN/FAIL), and set up non-destructive CI/CD DAST quality gates. Use when asked to 'run a ZAP baseline scan,' 'passive DAST scan,' 'spider an SPA with ZAP,' 'tune ZAP rules.tsv,' or 'add ZAP baseline to GitHub Actions.' Do not use for OpenAPI/GraphQL API scans (use zap-api-dast) or active attack scans (use zap-active-daemon-triage)."
allowed-tools: Read, Grep, Glob
---

# OWASP ZAP Baseline & Passive Scanning (ZAP Sub-Skill 1)

Runs safe, zero-attack-payload OWASP ZAP passive baseline scans (`zap-baseline.py`) against authorized web applications and SPAs, tunes `.zap/rules.tsv` thresholds, and integrates non-destructive DAST gates into CI/CD.

Cross-references: `zap-api-dast` (OpenAPI/GraphQL/SOAP APIs), `zap-automation-auth` (YAML plans & login contexts), `zap-active-daemon-triage` (active scanning & JSON-to-`findings.json` triage), `owasp-web-audit`.

## When to use

- Safe first-pass live DAST check on an authorized web app or staging URL (no active injection payloads sent)
- Crawling React/Vue/Angular SPAs with ZAP's modern `--client-spider` or `--ajax-spider`
- Tuning ZAP passive rules (`rules.tsv`) and exit codes (`0`/`1`/`2`/`3`) in GitHub Actions / GitLab CI

**Not for:** OpenAPI/GraphQL contract scanning (`zap-api-dast`), authenticated YAML workflows (`zap-automation-auth`), or active attack payloads (`zap-active-daemon-triage`).

## Authorization

1. **Confirm exact target ownership:** Only scan hostnames/URLs the user owns and names explicitly (e.g., `http://localhost:3000`, `https://staging.example.com`). Never scan third-party SaaS, shared CDNs, or unowned domains.
2. **Passive-only guarantee:** `zap-baseline.py` spiders links and passively inspects HTTP traffic without sending attack payloads. Still confirm spider scope (`excludePaths` for `/logout` or state-mutating GET links).

## Workflow

### Substep 1 — Confirm Target, Scope & Spider Strategy
Pick traditional spider (`-m <mins>`) for server-rendered apps, or add `-j` (`--client-spider` default, or `--ajax-spider`) for JS-heavy SPAs ([references/baseline-spiders-and-rules.md](references/baseline-spiders-and-rules.md)).

### Substep 2 — Prepare `.zap/rules.tsv` Overrides
Start from [assets/rules-template.txt](assets/rules-template.txt) (or generate defaults with `-g rules.tsv`) to set `IGNORE` on duplicate SCA checks (`10003` Retire.js) and `WARN`/`FAIL` per team policy.

### Substep 3 — Preview Plan (`--plan-only`) or Run Passive Container
Use the official OWASP ZAP image (see https://www.zaproxy.org/docs/docker/about/) image (mounting `/zap/wrk`):
```bash
# Dry-run: generate the underlying Automation Framework YAML without scanning
See official OWASP ZAP documentation to run: the official OWASP ZAP image (https://www.zaproxy.org/docs/docker/about/) \
  zap-baseline.py -t https://staging.example.com -j -J zap-baseline.json --plan-only

# Execute passive baseline scan (-I keeps WARN alerts from failing CI exit code 2)
See official OWASP ZAP documentation to run: the official OWASP ZAP image (https://www.zaproxy.org/docs/docker/about/) \
  zap-baseline.py -t https://staging.example.com -m 2 -j -c .zap/rules.tsv -J zap-baseline.json -r zap-baseline.html -I
```

### Substep 4 — Hand Off `zap-baseline.json` for Structured Triage
Pass `zap-baseline.json` to `zap-active-daemon-triage` (`zap_to_findings.py`) so missing headers/cookie flags become **Hardening Notes** rather than noisy false-positive findings.

## Output Format

1. Target URL + spider configuration (`traditional` / `client-spider` / `ajax-spider`)
2. Customized `.zap/rules.tsv` + Docker / CI workflow snippet (SHA/digest-pinned)
3. Summary of passive alerts separated into actionable leads vs. Hardening Notes

## Boundaries

- Never escalate from `zap-baseline.py` to `zap-full-scan.py` without explicit user permission.
- Never mount host root or credential directories into `/zap/wrk`.

## References

- [references/baseline-spiders-and-rules.md](references/baseline-spiders-and-rules.md) — Complete `zap-baseline.py` CLI flags, exit codes, spider modes, and SHA-pinned CI workflow
- [assets/rules-template.txt](assets/rules-template.txt) — Ready-to-use ZAP passive/active rule override template
