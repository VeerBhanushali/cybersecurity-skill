---
name: native-memory-protocols-dos
description: "Audit C/C++/Rust memory safety and FFI boundaries (OOB writes, integer overflow into allocation sizes, UAF, format strings, Rust unsafe soundness), write libFuzzer/cargo-fuzz/Go/Hypothesis fuzz harnesses, and review custom RPC/Protobuf/queue protocols, resource exhaustion/DoS, and multi-tenant data isolation/deletion lifecycles. Use when asked to review 'C/C++/Rust memory safety,' 'Rust unsafe/FFI,' 'fuzzing harness,' 'gRPC/Protobuf/webhook queue security,' 'ReDoS/OOM availability,' or 'multi-tenant cache/export/deletion isolation.' Do not use for web XSS/SQLi — use owasp-web-audit."
allowed-tools: Read, Grep, Glob
---

# Native Memory Safety, Fuzzing, Protocols, DoS & Data Lifecycle

Covers deep systems and backend boundaries outside ordinary HTTP CRUD: C/C++/Rust memory safety & FFI, parser fuzzing harnesses, binary/RPC/queue protocols, algorithmic resource exhaustion, and multi-tenant cache/search/export/deletion isolation.

Cross-references: `security-audit-harness` (sandbox limits for local fuzzing), `owasp-api-graphql-audit`, `finding-verification-triage`.

## When to use

- Auditing C, C++, Rust `unsafe`, JNI/N-API/cgo FFI boundaries, or untrusted file/network/archive parsers
- Designing `libFuzzer`, `cargo-fuzz`, Go fuzz, or `Hypothesis`/`fast-check`/`proptest` harnesses
- Auditing gRPC/Protobuf/queues/webhooks, ReDoS/unbounded memory/worker exhaustion, or multi-tenant caches/backups/GDPR deletion

**Not for:** Standard web app XSS/SQLi/BOLA or live HTTP scanning → use `owasp-web-audit` or `zap-baseline-passive`.

## Authorization

- Source inspection is read-only. Fuzzers, ASan/UBSan builds, and malformed parser fixtures may run **only** inside an isolated local sandbox with strict CPU, memory, file-size, and timeout limits — never test availability against live or shared services.

## Workflow

### Substep 1 — Audit C/C++/Rust Memory Safety & Fuzz Harnesses
Walk [references/memory-safety-and-fuzzing.md](references/memory-safety-and-fuzzing.md): trace untrusted byte parsers first, check integer overflow in allocation sizes (`count * elem_size`), UAF/double-free, Rust `unsafe` invariants & `Send`/`Sync`, zeroing secrets in memory, compiler hardening flags, and fuzz harness design.

### Substep 2 — Audit RPC, Serialization & Messaging Protocols
Walk [references/protocols-dos-and-data-lifecycle.md](references/protocols-dos-and-data-lifecycle.md) for Protobuf/gRPC/queue consumer auth, idempotency, dead-letter poisoning, and framing/length bounds.

### Substep 3 — Audit Resource Exhaustion & Multi-Tenant Data Lifecycle
Check algorithmic complexity (ReDoS, zip bombs, hash-flooding, unbounded decompression/pagination), shared worker/spend quotas, cache/search tenant keying, and export/backup/soft-delete/undelete isolation.

### Substep 4 — Verify & Calibrate Availability / Safety Severity
Never upgrade a local crash into RCE without proving controlled rip/write primitive; calibrate crash availability honestly (`High` for unauth single-request service crash, `Medium` for authed/single-worker, `Low` for caller-only slowdown) via `finding-verification-triage`.

## Output Format

Validated `findings.json` + Markdown report with minimal local reproducer/sanitizer fixture (or fuzz seed) and source fix.

## Boundaries

- Never run volumetric load or DoS tests against live servers, and never promote an unproven crash to code execution.

## References

- [references/memory-safety-and-fuzzing.md](references/memory-safety-and-fuzzing.md) — C/C++/Rust memory-safety checks, hardening flags, and fuzz/property-testing patterns
- [references/protocols-dos-and-data-lifecycle.md](references/protocols-dos-and-data-lifecycle.md) — RPC/queue protocols, ReDoS/exhaustion bounds, and multi-tenant data lifecycle isolation
