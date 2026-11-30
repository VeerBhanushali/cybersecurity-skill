---
name: business-logic-race-testing
description: "Invariant-first business logic and concurrency race vulnerability testing — modeling conservation of value, uniqueness, monotonicity, and exclusivity; Actor x Action x Resource matrices; state-machine step skipping/reordering/replay; float/currency rounding arbitrage; and HTTP/2 single-packet / TOCTOU race proofs. Use when asked for 'business logic testing,' 'race condition,' 'double spend,' 'TOCTOU,' 'coupon reuse,' 'idempotency bypass,' 'workflow step skipping,' or 'negative/rounding arbitrage.' Do not use for syntax-only SQLi/XSS checks — use owasp-web-audit."
allowed-tools: Read, Grep, Glob
---

# Business Logic & Concurrency Race Testing

Finds the high-impact design and concurrency bugs automated SAST/DAST scanners cannot detect by modeling explicit business invariants and testing non-atomic check-then-act windows.

Cross-references: `owasp-web-audit` (A06 source patterns), `owasp-api-graphql-audit`, `finding-verification-triage`.

## When to use

- Auditing payments, wallets, credits, coupons, inventory, subscriptions, quotas, or multi-step approval workflows
- Investigating TOCTOU, double-spend, lost-update, or idempotency-key concurrency bugs

**Not for:** Standard injection/misconfiguration sweeps → use `owasp-web-audit` or `zap-baseline-passive`.

## Authorization

1. **Explicit scope for state/money flows:** Dynamic concurrency bursts mutate state. Confirm written authorization, use **staging / payment test-mode** (`sk_test_`) and disposable test tenants, and agree on a **strict request-count cap** (tens of parallel requests, never volumetric load/DoS) before any live run.
2. Live requests are never pre-approved; source-side invariant/TOCTOU tracing runs read-only by default.

## Workflow

### Substep 1 — Model Domain Invariants
Write down the system's core guarantees across the 4 invariant families in [references/invariants-and-state-machines.md](references/invariants-and-state-machines.md): **Conservation of Value**, **Uniqueness**, **Monotonicity**, and **Exclusivity** — and locate exact DB/code enforcement.

### Substep 2 — Build Actor × Action × Resource Matrix & Attack State Edges
Test step-skipping, step-reordering, terminal transition replay, per-request limit-slicing, self-approval (`approver_id == requester_id`), negative/float-rounding arbitrage, cross-currency refund spreads, and stale post-downgrade entitlements.

### Substep 3 — Hunt Check-Then-Act Concurrency Windows
Follow [references/concurrency-and-races.md](references/concurrency-and-races.md) to locate `SELECT`-then-`INSERT` under `READ COMMITTED`, non-atomic read-modify-write balances, `(endpoint, key)` un-scoped idempotency keys, cache-before-commit checks, and Redis locks missing `NX`/`EX`/fencing tokens.

### Substep 4 — Prove Durable State Violation (Avoid False Positives)
Confirm only when **persisted state** violates the invariant (e.g., coupon with `max_uses=1` redeemed twice in DB). All-200 HTTP responses collapsed to one commit by `ON CONFLICT` or UI-only double-toasts are **not** findings. Record verdicts via `finding-verification-triage`.

## Output Format

Validated `findings.json` + Markdown report naming the violated invariant, Actor × Action × Resource cell, code/DB race window, durable state proof (or staging `validation_plan`), and atomic fix (`UNIQUE` constraint, `UPDATE ... WHERE balance >= requested_amount`, `SELECT ... FOR UPDATE`).

## Boundaries

- Never run parallel bursts against production payment gateways or exceed the agreed request ceiling.

## References

- [references/invariants-and-state-machines.md](references/invariants-and-state-machines.md) — 4 invariant families, Actor × Action × Resource matrix, state-machine & numeric attacks
- [references/concurrency-and-races.md](references/concurrency-and-races.md) — Check-then-act race patterns, HTTP/2 single-packet sync, and durable-state false-positive filters
