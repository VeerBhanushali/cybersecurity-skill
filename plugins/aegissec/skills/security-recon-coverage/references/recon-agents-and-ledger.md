# Phase 1 Reconnaissance Prompts & Coverage Ledger Rules

## 1. Four Parallel Read-Only Recon Agents

- **Agent 1a (Stack & Offline Ops):** Product type, principals, languages/frameworks, subsystem boundaries, offline build/test commands, and comparable-software security trade-offs (`file:line` citations only).
- **Agent 1b (Principals & Authority):** Every lower-trust principal, authentication entry check, per-resource ownership/tenant scope, privilege transitions, and repo-visible vs. external controls.
- **Agent 1c (Surfaces, Copies & Sinks):** Every external/lower-trust input surface (HTTP, GraphQL, tRPC, `'use server'`, webhooks, files/archives, queues, CLI/env, MCP/tool args, deep-links/IPC), derived copies, and sinks.
- **Agent 1d (Sandbox & Deployment Boundaries):** Offline fixtures, commands that touch external networks/paid APIs (mark prohibited), and external WAF/proxy/IdP dependencies that create `needs_validation` blockers.

## 2. Deterministic `coverage_id` Construction

Never use lossy lowercase slugs or line numbers in `coverage_id`:
1. Ensure `canonical_refs` (`surface`, `boundary`, `subsystem`, `attack_class`, optional `lifecycle`) are trimmed Unicode NFC strings with no control/invisible code points.
2. RFC 3986 percent-encode each component (`A-Z a-z 0-9 - . _ ~` unescaped; `%HH` uppercase otherwise).
3. Join with `::` -> `surface::boundary::subsystem::attack_class` (use `profile/quick/all-in-scope-subsystems` for `quick` profile).
4. Sort the array lexicographically by `coverage_id` and reject duplicate IDs.

## 3. Strict Unit State Table

| `status` | `agent_id` | `reviewed_paths` & `local_checks` | `result_fingerprints` | `unresolved` |
|---|---|---|---|---|
| `planned` | `null` | empty | empty | empty |
| `not_applicable` / `out_of_scope` / `deferred` | `null` | empty | empty | non-empty reason |
| `in_progress` | lowercase owner | empty | empty | empty |
| `blocked` | lowercase owner | both non-empty | empty | non-empty blocker |
| `covered` | lowercase owner | both non-empty | empty | empty |
| `candidate` | lowercase owner | both non-empty | non-empty | optional |
