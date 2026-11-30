---
name: secrets-deps-scanner-pipeline
description: "Orchestrate deterministic security scanners across repos or fleets (gitleaks/betterleaks, semgrep, osv-scanner, trivy, checkov, govulncheck, Supabase advisors), audit leaked secrets (publishable vs restricted vs secret keys, redact values, rotate before history rewrite), check dependency supply-chain risks and CISA KEV/EPSS, and manage 90-day expiring suppressions with SARIF/findings.json output. Use when asked to 'scan for secrets,' 'audit dependencies/CVEs,' 'set up security scanners in CI,' 'configure gitleaks/semgrep/osv-scanner/trivy,' or 'run a patch sweep.' Do not use for live DAST web scanning — use zap-baseline-passive."
allowed-tools: Read, Grep, Glob
---

# Secrets, Dependencies, Supply Chain & Deterministic Scanner Pipeline

Stops asking an AI agent to guess what deterministic tools already find reliably: configures and runs per-layer scanners (`gitleaks`/`betterleaks`, `semgrep`, `osv-scanner`, `trivy`/`checkov`), classifies leaked keys, triages CVEs with KEV/EPSS reachability, manages expiring `.security/suppressions.yml` entries, and normalizes all outputs to `findings.json` and SARIF 2.1.0.

Cross-references: `zap-baseline-passive` (live DAST layer), `cloud-containers-cicd-audit` (SHA-pinned CI workflows & RLS), `finding-verification-triage` (disposition of imported scanner hits).

## When to use

- Running or setting up deterministic SAST, SCA, secret, IaC, and container scanners in a repo or CI
- Auditing exposed API keys, `.env` files, git history secrets, or `package.json`/lockfile CVEs
- Executing a fleet-wide CVE response (`patch-sweep`) and tracking 90-day suppressions

**Not for:** Live HTTP/API DAST scanning → use `zap-baseline-passive` or `zap-api-dast`.

## Authorization

- Confirm repo/org ownership before enumerating repos or running scanners.
- **Never** run live credential-verification flags (`trufflehog --only-verified`, `betterleaks -v/-a`) in CI on untrusted PRs or without explicit user approval (checking a key against a provider *uses* the key).
- **Never** print or store raw secret values in prompts, issues, or `findings.json` — redact and fingerprint as `secret:<detector>:<sha256[:12]>`.

## Workflow

### Substep 1 — Detect Stack & Run Deterministic Scanners per Layer
Follow [references/scanner-pipeline-and-suppressions.md](references/scanner-pipeline-and-suppressions.md) to pick multi-ecosystem tools (`gitleaks git`, `semgrep scan`, `osv-scanner scan source -r .`, `trivy fs`, `checkov`), writing redacted outputs into gitignored `.security/out/`.

### Substep 2 — Triage Secrets Carefully (Classify Before Rating)
Apply [references/secrets-and-dependency-triage.md](references/secrets-and-dependency-triage.md):
- Scan **full git history** (`gitleaks git`), not just `HEAD`.
- Distinguish **Publishable** (publishable live client key, Firebase config, Supabase `anon`) vs. **Restricted** (scoped restricted token) vs. **Secret** (server secret key, `service_role`, DB URLs).
- **Rotate verified live secrets BEFORE rewriting git history** (rewriting first leaves active keys in clones/forks).

### Substep 3 — Assess Dependency Reachability, KEV/EPSS & Safe Upgrades
Check whether vulnerable packages sit in `devDependencies`/build-only code vs. runtime-reachable paths, enrich with **CISA KEV** + **EPSS**, and watch `pnpm` override traps and coupled runtime pins.

### Substep 4 — Normalize, Dedupe, Suppress (≤ 90 Days) & Hand Off
Import hits as `needs_validation` (verified live secrets enter `confirmed`) using stable root-cause fingerprints (`dep:`, `secret:`, `sast:`, `iac:`), validate via `finding-verification-triage`, and record approved suppressions with owner + `expires` ≤ 90 days in `.security/suppressions.yml`.

## Output Format

1. `scanner-pipeline.md` or fleet board (`repo | layer | tool | sev | finding | status`)
2. Normalized `findings.json` (redacted!) + `findings.sarif` + `.security/suppressions.yml`

## Boundaries

- Never weaken or delete scanner rules inside a fix branch to make a finding disappear; re-run the exact same scanner command to verify the patch.

## References

- [references/scanner-pipeline-and-suppressions.md](references/scanner-pipeline-and-suppressions.md) — Exact per-layer commands, deduplication fingerprints, CI SARIF workflow, and 90-day suppressions
- [references/secrets-and-dependency-triage.md](references/secrets-and-dependency-triage.md) — Key-type table, rotation-before-rewrite rule, CISA KEV/EPSS, and fleet patch-sweep
