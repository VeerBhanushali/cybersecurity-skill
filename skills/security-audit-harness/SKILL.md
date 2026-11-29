---
name: security-audit-harness
description: "Cloudflare-style multi-agent security audit harness orchestrating Phase 2 coverage-led hunting waves, sandbox and write-isolation guardrails, wildcard/obvious-things passes, and post-wave coverage critics across domain companion skills. Use when asked to 'run a full security audit,' 'orchestrate security hunters,' 'run coverage-led vulnerability hunting,' or 'execute a deep multi-agent codebase security review.' Do not use for single-finding triage alone — use finding-verification-triage."
allowed-tools: Read, Grep, Glob
---

# Security Audit Harness — Coverage-Led Hunting & Critics (Phase 2)

Orchestrates isolated vulnerability hunters across deterministic `coverage-ledger.json` units, enforces strict OS-sandbox and parent-only write isolation, runs `coverage-critic` waves until no gaps remain, and hands candidates to independent verification.

Cross-references: `security-recon-coverage` (Phase 1 setup), `finding-verification-triage` (Phases 3–6 validation & reporting), plus domain hunters (`owasp-web-audit`, `owasp-api-graphql-audit`, `web-protocol-auth-audit`, `ai-llm-mcp-security`, `cloud-containers-cicd-audit`, `native-memory-protocols-dos`, `business-logic-race-testing`).

## When to use

- Running a full `quick`, `standard`, or `deep` multi-agent security audit over a codebase
- Coordinating specialized domain hunters with deterministic ledger tracking and coverage critics

**Not for:** Quick single-question guidance or standalone single-finding disposition → use the specific domain skill or `finding-verification-triage`.

## Authorization

1. Confirm explicit owner authorization for the target repository before launching full audit waves.
2. **Universal execution safety:** Source review is read-only. Target-controlled builds, tests, or fixtures run **only** inside an OS-enforced sandbox (no external network, empty allowlisted env, read-only repo/toolchain, writes restricted to `agents/<agent-id>/scratch/`, strict CPU/memory/disk/time caps). If sandbox controls are unavailable, do not execute target code — record `needs_validation` with the exact sandbox blocker.
3. **Parent-only write isolation:** Only the parent coordinator writes `architecture.md`, `coverage-ledger.json`, `findings.json`, and `REPORT.md`.

## Workflow

### Substep 1 — Prioritize & Assign Planned Ledger Units
Rank `planned` units from `security-recon-coverage` in deterministic priority order:
1. Unauthenticated / lowest-trust entry surfaces
2. Highest-value boundaries (credentials, cross-tenant data, RCE, release signing)
3. Prior-run gaps and changed-source revalidations
4. High-yield domain companions selected via [references/attack-class-selector.md](references/attack-class-selector.md) (plus **Wildcard** and **Obvious Things** units).

### Substep 2 — Dispatch Isolated Hunters with Invariant Method
Give each hunter `architecture.md`, its assigned `coverage_id`s, verbatim attack-class blocks, and the **6-step Invariant Method** in [references/hunting-waves-and-sandbox.md](references/hunting-waves-and-sandbox.md). Require structured JSON output (`units[]`, `candidates[]`, `hardening[]`, `uncovered[]`).

### Substep 3 — Consolidate Results & Re-Validate Ledger
Parent updates only assigned `coverage_id`s, promotes allowlisted scratch evidence safely (no symlinks/hardlinks/oversized files), deduplicates candidates by root-cause `fingerprint`, and runs:
```bash
python scripts/validate_coverage.py coverage-ledger.json
```

### Substep 4 — Run `coverage-critic` Waves
Dispatch the read-only `coverage-critic` subagent after each wave to identify `missing_units` (unmapped routes, sibling/batch paths) and `reassign_ids` (thin checks). Archive reopened attempts in `attempts[]`, increment `wave`, and repeat (`standard`/`deep`) or mark `deferred` (`quick`).

### Substep 5 — Hand Off Candidates to Phase 3–6 Verification
Pass all surviving `confirmed` and `needs_validation` candidates to `finding-verification-triage`.

## Output Format

- Updated, validated `coverage-ledger.json` (`covered`, `candidate`, `blocked`, `deferred` counts)
- Deduplicated candidate list + `hardening-notes.md` ready for `finding-verification-triage`

## Boundaries

- Hunters never verify their own candidates, never edit target source or shared ledger files, and never probe live external endpoints or spend paid API quota.

## References

- [references/hunting-waves-and-sandbox.md](references/hunting-waves-and-sandbox.md) — Hunter prompt contract, 6-step invariant method, no-follow artifact promotion, and critic loop
- [references/attack-class-selector.md](references/attack-class-selector.md) — Mapping Phase 1 boundaries to companion skills, Wildcard, and Obvious Things
