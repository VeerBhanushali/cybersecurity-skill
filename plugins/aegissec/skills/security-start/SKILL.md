---
name: security-start
description: "Entry-point security router for vague or open-ended requests that inspects the workspace stack, asks at most three clarifying questions, and routes in order to the exact sub-skills across OWASP, ZAP, Cloudflare audit harness, AI/MCP, cloud, secrets, or incident response. Use when the user asks 'where do I start with security,' 'is my app secure,' 'make this secure,' 'security checkup,' or 'which security skill should I run.' Do not use when the user already names a specific target like OWASP ZAP, GraphQL BOLA, or CI/CD — invoke that skill directly."
allowed-tools: Read, Grep, Glob
---

# Security Start — Stack Inspection & Sub-Skill Router

Turns an open-ended security ask into an ordered 1–3 skill execution plan based on repository evidence. Performs read-only stack discovery only; does no vulnerability auditing of its own.

Cross-references: `security-recon-coverage`, `security-audit-harness`, `owasp-web-audit`, `owasp-api-graphql-audit`, `zap-baseline-passive`, `secrets-deps-scanner-pipeline`, `blue-team-dfir-cti-purple`.

## When to use

- Vague security requests (*"is this secure?"*, *"help secure my startup"*, *"what should we check before launch?"*)
- Picking the right combination of static audit, deterministic scanners, and live OWASP ZAP sub-skills

**Not for:** Specific named tasks (e.g., OpenAPI DAST → `zap-api-dast`; single finding → `finding-verification-triage`; GitHub Actions → `cloud-containers-cicd-audit`).

## Authorization

- Strictly read-only inspection of local project manifests (`package.json`, `pyproject.toml`, `go.mod`, `Dockerfile`, `*.tf`, `.github/workflows/`, `openapi.*`).
- Always remind the user that live DAST/active skills (`zap-*`, `business-logic-race-testing`) require explicit written authorization for the target hostname before execution.

## Workflow

### Substep 1 — Read-Only Stack Discovery (Before Asking)
Check manifests, lockfiles, IaC, CI workflows, API specs, and AI/MCP configs to identify languages, frameworks, auth libraries, cloud/PaaS targets, and agent configs.

### Substep 2 — Ask at Most Three Questions
Ask only what Substep 1 did not answer (skip immediately to `blue-team-dfir-cti-purple` if an active breach/incident is underway):
1. **What do you have?** (Source repo, authorized staging URL, OpenAPI spec, cloud account, logs, or a pasted scanner alert)
2. **What is the trigger?** (Pre-launch review, PR diff, CVE wave, compliance audit, or active incident)
3. **Who consumes the output?** (Engineers fixing code, CI/CD SARIF gate, or auditor/exec summary)

### Substep 3 — Select Ordered Skill Chain
Map findings using [references/routing-matrix.md](references/routing-matrix.md), preferring deterministic evidence first (code & scanners before policy; passive ZAP before active ZAP).

### Substep 4 — Hand Off Cleanly
Present the 1–3 ordered skills with a one-line rationale each and start Skill #1 upon confirmation.

## Output Format

```markdown
## Security Start Plan
- **Detected Stack:** [languages, frameworks, APIs, CI, IaC]
- **Situation:** [trigger & audience]

1. `<skill-1>` — [why first]
2. `<skill-2>` — [what it adds next]
3. `<skill-3>` — [optional verification/DAST step]
```

## Boundaries

- Routing only: never emit vulnerability findings, assign severities, or execute scanners from this skill.

## References

- [references/routing-matrix.md](references/routing-matrix.md) — Complete 18-skill routing table across AppSec, Cloudflare Harness, OWASP ZAP, AI/Cloud, and DFIR
