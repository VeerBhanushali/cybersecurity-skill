---
name: owasp-api-graphql-audit
description: "Endpoint-by-endpoint API security audit against OWASP API Security Top 10 (2023) for REST, GraphQL, tRPC, gRPC, and inbound webhooks — covering BOLA, BFLA, BOPLA/mass assignment, GraphQL resolver/alias/federation attacks, webhook HMAC verification, and paired owner-vs-non-owner evidence. Use when asked for an 'API security audit,' 'BOLA/IDOR check,' 'BFLA,' 'mass assignment,' 'GraphQL security review,' 'webhook signature audit,' or 'OWASP API Top 10.' Do not use for live automated OpenAPI DAST scanning — use zap-api-dast."
allowed-tools: Read, Grep, Glob
---

# OWASP API & GraphQL Audit — API Security Top 10 (2023)

Surface-driven audit across every REST route, GraphQL query/mutation/subscription/resolver, RPC procedure, and inbound webhook handler against `API1:2023`–`API10:2023`.

Cross-references: `owasp-web-audit` (codebase-wide Top 10:2025), `zap-api-dast` (live OpenAPI/GraphQL ZAP scanning), `business-logic-race-testing` (multi-step/race API flows), `finding-verification-triage`.

## When to use

- Auditing REST, GraphQL, tRPC, gRPC, JSON-RPC, or WebSocket APIs
- Reviewing inbound webhook receivers (Stripe, GitHub, Twilio, Slack, custom HMAC)
- Preparing paired **owner-vs-non-owner** BOLA/BFLA verification plans

**Not for:** Automated live OpenAPI/SOAP/GraphQL DAST execution in Docker/CI → use `zap-api-dast`.

## Authorization

- Source review is read-only. Any live API replay requires explicit owner permission for a staging/test environment, uses structured identity markers (`<identity-A-token>`, `<identity-B-token>`), and never puts real JWTs/API keys into prompts or reports.

## Workflow

### Substep 1 — Inventory Every API Entry Surface
Enumerate REST routes, GraphQL `Query`/`Mutation`/`Subscription` + type resolvers + `_entities`/`node`, RPC methods, webhooks, WebSockets, and async queue consumers; reconcile against OpenAPI/schema contracts (`API9` orphan/legacy `/v1/` routes).

### Substep 2 — Audit `API1:2023`–`API10:2023` per Endpoint
Walk [references/api-top10-2023.md](references/api-top10-2023.md) across every endpoint:
- **API1 BOLA & API5 BFLA:** Ownership query (`where: { id, userId }`) before data access; sister-route & HTTP verb parity.
- **API2 Auth & API3 BOPLA:** Token verification, DTO projection (no raw DB row return), strict input allowlists preventing mass assignment (`role`, `tenant_id`).
- **API4/6/7/8/9/10:** Pagination/cost caps, anti-automation on sensitive flows, SSRF on callback URLs, CORS/headers, zombie `/v1/` endpoints, unsafe third-party API consumption.

### Substep 3 — Deep GraphQL & Webhook Substeps
Apply [references/graphql-and-webhooks.md](references/graphql-and-webhooks.md) whenever GraphQL or signed webhooks are present.

### Substep 4 — Paired Owner-vs-Non-Owner Proof & Validation
For live/combined confirmation, require **two identical requests differing only in principal token** (Owner 200 vs. Non-Owner 200 = confirmed BOLA; redacted transcripts only). Validate `findings.json` via `finding-verification-triage`.

## Output Format

Validated `findings.json` + Markdown report mapped to `API1:2023`–`API10:2023`, listing audited endpoints, confirmed findings, `needs_validation` leads, and Hardening Notes.

## Boundaries

- Never paste live bearer tokens or customer payloads into prompts; redact transcripts to `<identity-A-token>` / `<identity-B-token>` before model analysis.

## References

- [references/api-top10-2023.md](references/api-top10-2023.md) — `API1:2023`–`API10:2023` code & runtime checklist
- [references/graphql-and-webhooks.md](references/graphql-and-webhooks.md) — Deep GraphQL attack playbook and webhook HMAC verification rules
