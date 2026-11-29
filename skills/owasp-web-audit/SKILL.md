---
name: owasp-web-audit
description: "Source-code security review against all ten OWASP Top 10:2025 categories (A01 Broken Access Control & SSRF through A10 Mishandling of Exceptional Conditions), including hidden framework RPCs, auth-check ordering, foreign-key IDOR, and PR/diff-scoped audits. Use when asked for an 'OWASP audit,' 'OWASP Top 10 review,' 'secure code review,' 'PR security review,' 'diff security check,' 'SQLi/XSS/SSRF code audit,' or 'check web app source for vulnerabilities.' Do not use for live black-box scanning — use zap-baseline-passive."
allowed-tools: Read, Grep, Glob
---

# OWASP Web Audit — Top 10:2025 Source-Code Review

Systematic source-code audit against **OWASP Top 10:2025** (`A01:2025`–`A10:2025`) with deterministic surface mapping, framework RPC discovery, and adversarial refutation.

Cross-references: `security-recon-coverage` (ledger setup), `owasp-api-graphql-audit` (surface-by-surface API/GraphQL pass), `web-protocol-auth-audit` (JWT/OAuth/HTTP framing depth), `zap-baseline-passive` (live verification), `finding-verification-triage`.

## When to use

- Auditing web application source code (Full Audit, Guidance Q&A, or Diff/PR-scoped review)
- Checking Next.js `'use server'` actions, Remix loaders/actions, Rails/Django/Express/FastAPI/Spring handlers against `A01:2025`–`A10:2025`

**Not for:** Live black-box DAST scanning without source → use `zap-baseline-passive` or `zap-active-daemon-triage`.

## Authorization

- Audit only repositories the user owns or is authorized to review.
- Default to Guidance Mode for single-file/question asks; run the full ledger + `findings.json` workflow when asked for a codebase or PR audit. Any live verification request requires explicit owner approval for that host.

## Workflow

### Substep 1 — Scope & Mode (`guidance` | `full` | `diff`)
For PR/branch reviews, follow [references/diff-and-framework-rpcs.md](references/diff-and-framework-rpcs.md) to scope changed handlers and touched trust boundaries while marking unreviewed routes `out_of_scope`.

### Substep 2 — Map Surfaces & Hidden Framework RPCs
Enumerate standard HTTP routes **plus** RPC surfaces route scanners miss (`'use server'` exports, Remix `action`/`loader`, tRPC procedures, GraphQL resolvers, background jobs) via `security-recon-coverage`.

### Substep 3 — Work `A01:2025`–`A10:2025` Substeps per Surface
Walk [references/owasp-2025-a01-a10.md](references/owasp-2025-a01-a10.md) per ledger unit:
- **A01:** Auth-check ordering (before 404/400 leaks), IDOR, foreign-key IDOR on mutations, ORM relation joins, SSRF bypass matrix.
- **A02–A05:** Misconfig/CORS/debug routes, supply-chain pins, crypto primitives/secrets, SQL/command/template/DOM injection.
- **A06–A10:** Insecure design invariants, auth/session flaws, integrity/webhooks/mass assignment, logging/alerting gaps, fail-open `catch {}` exceptional conditions.

### Substep 4 — Refute, Validate & Render Report
Pass every candidate through `finding-verification-triage`, validate `findings.json`, and export SARIF:
```bash
python scripts/validate_findings.py findings.json
python scripts/findings_to_sarif.py findings.json -o owasp-findings.sarif
```

## Output Format

Render from validated `findings.json` tagged with `A01:2025`…`A10:2025` and `CWE-*`, separating `confirmed`, `needs_validation` (no severity), and **Hardening Notes (Not Findings)**.

## Boundaries

- Never treat a raw `rg` grep hit as a finding without tracing entrypoint → strongest control → sink.
- Never execute untrusted repo code outside an isolated sandbox.

## References

- [references/owasp-2025-a01-a10.md](references/owasp-2025-a01-a10.md) — Category-by-category `A01:2025`–`A10:2025` checks, SSRF bypasses, and grep leads
- [references/diff-and-framework-rpcs.md](references/diff-and-framework-rpcs.md) — PR/diff review rules and Next.js/Remix/tRPC/ORM framework pitfalls
