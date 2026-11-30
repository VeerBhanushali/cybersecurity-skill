# Per-Finding Refutation Rules & Rationalizations to Reject

## 1. Stage-1 Mechanical Exclusions (By Location Only)

| Location Pattern | Drop Unless |
|---|---|
| `test/`, `tests/`, `__tests__/`, `*.test.*`, `*.spec.*`, `*_test.go`, `test_*.py` | Imported/mounted in production build or contains live credentials |
| `fixtures/`, `testdata/`, `__mocks__/` | Loaded by production boot/seed |
| `@generated`, `Code generated ... DO NOT EDIT`, `dist/`, `build/`, `.next/` | Never (report against generator template/input instead) |
| `vendor/`, `node_modules/`, `third_party/` | Modified locally (unmodified = SCA check in `secrets-deps-scanner-pipeline`) |
| `docs/`, `examples/`, `*.md` | Copied into or deployed as live app code |

## 2. The 6-Element Boundary + Result Gate

Every `confirmed` finding must state concretely:
1. **Lower-trust principal** (who initiates)
2. **Accepted input** & entrypoint (`file:line` or HTTP param)
3. **Intended control** that should stop it
4. **Boundary crossed** (e.g., User A → User B, Anon → Authenticated)
5. **Affected principal or resource**
6. **Concrete result** at the sink

## 3. Rationalizations to Reject

### Inflating / False-Confirmation Traps
- *"This sink (dynamic code evaluation, raw SQL) is dangerous"* → Prove attacker-controlled input actually reaches it unvalidated.
- *"Could be critical if chained"* → Prove every link in code, or record unproven links as blockers/hardening notes.
- *"Scanner / ZAP / TODO comment says vulnerable"* → Read the executing code; tool labels are leads, not proof.

### Dismissing / False-Rejection Traps
- *"Framework probably escapes/parameterizes it"* → Cite the exact `file:line` call site confirming safe API usage.
- *"Probably behind a WAF/proxy"* → Unless repo IaC proves it for this route, mark `needs_validation`, never `rejected`.
- *"It's internal"* → Internal services are reachable via SSRF/lateral movement; record `network_routing` condition instead.
- *"UUIDs are unguessable"* → Lowers likelihood, never rules out missing authorization (`BOLA`).
- *"Sibling route checks auth"* → Every route/action must be checked on its own code path.
