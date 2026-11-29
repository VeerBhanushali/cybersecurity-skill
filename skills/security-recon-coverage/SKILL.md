---
name: security-recon-coverage
description: "Phase 1 Cloudflare-style security reconnaissance, architecture mapping, white-box-to-black-box Target Map construction, and deterministic RFC 3986 coverage-ledger.json seeding and validation before vulnerability hunting. Use when asked to 'map attack surface,' 'build architecture.md,' 'seed coverage-ledger.json,' 'map trust boundaries and entrypoints,' or 'prepare recon for a codebase audit.' Do not use for active network port scanning or live web fuzzing — use zap-baseline-passive."
allowed-tools: Read, Grep, Glob
---

# Security Recon & Deterministic Coverage Ledger (Phase 1)

Maps principals, entry surfaces, trust boundaries, dangerous sinks, and prior-run deltas into `architecture.md` and `coverage-ledger.json` before any vulnerability hunting begins — ensuring `"clean"` means code was demonstrably read.

Cross-references: `security-audit-harness` (Phase 2 hunting waves), `owasp-web-audit`, `owasp-api-graphql-audit`, `zap-baseline-passive` (live endpoint pairing via Target Map).

## When to use

- Starting a `quick`, `standard`, or `deep` source-code security audit
- Building a `Target Map` linking repository handlers (`file:line`) to live endpoints for combined white-box + `zap-*` testing
- Re-auditing a repo with prior `coverage-ledger.json` and `findings.json` artifacts

**Not for:** Live internet/DNS OSINT or active DAST crawling → use `zap-baseline-passive` or `zap-api-dast`.

## Authorization

- Strictly read-only source and manifest inspection; make zero network calls to deployed endpoints, cloud APIs, registries, or IdPs during reconnaissance.
- Write audit state (`run-metadata.json`, `architecture.md`, `coverage-ledger.json`) outside the target repo unless the user explicitly selects a gitignored path.

## Workflow

### Substep 1 — Run Parallel Recon Probes (4 Angles)
Follow the four parallel research prompts in [references/recon-agents-and-ledger.md](references/recon-agents-and-ledger.md):
- **1a Product & Stack:** Languages, frameworks, offline test commands, comparable-software baseline.
- **1b Principals & Controls:** Anonymous/user/tenant/admin/CI/MCP principals and `file:line` authz gates.
- **1c Entry Surfaces & Sinks:** HTTP, GraphQL, tRPC, `'use server'` actions, webhooks, queues, CLI/IPC → SQL/exec/FS/SSRF/DOM sinks.
- **1d Deployment Visibility & Sandbox Limits:** Repo-visible controls vs. external proxy/WAF/IdP unknowns (`needs_validation` candidates).

### Substep 2 — Reconcile Prior Runs (Additive Coverage)
Compare prior `coverage-ledger.json` and `findings.json` against current source:
- Unchanged `confirmed` records carry forward for re-verification (`prior_confirmed_same_source`).
- Changed source, `needs_validation`, `deferred`, or `blocked` units become active `planned` work.

### Substep 3 — Synthesize `architecture.md` & Optional Target Map
Write `architecture.md` (≤ 1,000 words) summarizing principals, boundaries, entry-to-sink paths, and selected attack-class companions. If paired with live testing, include a `Code Handler ↔ Live Endpoint ↔ Auth Context` Target Map.

### Substep 4 — Seed & Validate `coverage-ledger.json`
Create one `planned` unit per `surface × boundary × subsystem × attack_class` using lossless RFC 3986 percent-encoded `coverage_id`s ([references/coverage-ledger.schema.json](references/coverage-ledger.schema.json)), sorted lexicographically, and validate:
```bash
python scripts/validate_coverage.py coverage-ledger.json
```

## Output Format

1. `run-metadata.json` (`run_id`, `repo`, `source_ref`, `profile`, `scope_paths`, `execution_policy`)
2. `architecture.md` (≤ 1,000 words + Target Map when applicable)
3. Validated `coverage-ledger.json` summary (total `planned`, `out_of_scope`, `deferred` counts)

## Boundaries

- Reconnaissance records architecture and plans deterministic coverage only — never report confirmed vulnerabilities in Phase 1 without running hunting and independent verification.

## References

- [references/recon-agents-and-ledger.md](references/recon-agents-and-ledger.md) — 4 parallel recon agent prompts, canonical ID encoding, and ledger state table
- [references/coverage-ledger.schema.json](references/coverage-ledger.schema.json) — JSON Schema for `coverage-ledger.json`
