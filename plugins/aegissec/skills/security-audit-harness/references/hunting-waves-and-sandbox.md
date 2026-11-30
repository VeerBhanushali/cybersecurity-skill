# Phase 2 Hunting Waves, Sandbox Guardrails & Coverage Critics

## 1. Core 6-Step Defensive Hunting Method (Include in Every Hunter Prompt)

1. **Name the lower-trust principal** and starting capability.
2. **Name the accepted input**, action, state transition, or resource selector.
3. **Locate the control** intended to reject, bind, isolate, limit, or revoke it (`file:line`).
4. **Trace the exact code path** after that decision (including sibling, batch, retry, migration, rollback, and error paths).
5. **Stop at the smallest bounded local proof** on dummy data (never expand harm or stress availability).
6. **State the smallest source-level fix** and regression test enforcing the invariant.

## 2. Safe Scratch-to-Artifacts Promotion Rules (Parent Only)

Canonical `agent_id` matches `^[a-z0-9][a-z0-9_-]{0,63}$` and never equals Windows device names (`con`, `prn`, `aux`, `nul`, `com1..9`, `lpt1..9`). After sandbox exit, parent-side promotion must:
- Reject absolute, empty, `.`, `..`, or symlinked path components.
- Verify regular file (`link_count == 1`) within predeclared per-file and cumulative byte limits.
- Never recursively glob/copy `scratch/` or extract untrusted archives into retained `artifacts/`.

## 3. Structured Hunter Return Contract

```json
{
  "units": [
    {
      "coverage_id": "...",
      "disposition": "covered|candidate|blocked",
      "reviewed_paths": ["src/routes/orders.ts"],
      "checks": [
        {
          "agent_id": "hunter-api-01",
          "reviewed_paths": ["src/routes/orders.ts"],
          "invariant": "Order cancellation requires caller ownership",
          "method": "source",
          "result": "Confirmed missing userId predicate",
          "artifact": null
        }
      ],
      "candidate_fingerprints": ["owasp-api/CWE-639/src/routes/orders.ts/cancelOrder"],
      "unresolved": []
    }
  ],
  "candidates": [],
  "hardening": [],
  "uncovered": []
}
```
