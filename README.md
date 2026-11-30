# AegisSec Skills (`cybersecurity-skill`)

**19 modular cybersecurity audit skills and 2 read-only verification agents for Claude Code, Antigravity, Cursor, and Codex.**

- **Website:** https://aegissec.veerbhanushali.com
- **Companion Tools Branch (Python validators, ZAP SARIF helpers, Cursor `.mdc`):** https://github.com/VeerBhanushali/cybersecurity-skill/tree/cross-platform-tools
- **License:** [MIT](LICENSE)
- **Contact / Security:** hello@veerbhanushali.com

> **Authorized & Defensive Use Only:** Built strictly for defensive code auditing, authorized staging/local testing, CVE reachability analysis, and coordinated remediation. See [SECURITY.md](SECURITY.md).

## What Is AegisSec (`cybersecurity-skill`)?

Instead of one-shot prompts that hallucinate warnings, `cybersecurity-skill` provides **19 specialized skills** with structured workflows, deterministic coverage tracking (`coverage-ledger.json`), adversarial verification (`finding-verifier`), **OWASP ZAP** guidance and Automation Framework plans, and **emerging CVE + novel vulnerability research**.

### Key Capabilities
- **Zero-Hallucination 3-Verdict Gate:** Candidates pass an independent read-only `finding-verifier` check and close as `confirmed`, `needs_validation` (concrete blocker, no fake severity), or `rejected`. Missing headers move to **Hardening Notes**.
- **Deterministic Coverage Ledger:** Recon maps principals, boundaries, hidden RPCs, and sinks into `coverage-ledger.json` before hunting, audited by `coverage-critic`.
- **OWASP ZAP Automation Framework:** Covers passive baseline scans, safe API scans (`-S`), secret-free Automation Framework YAML templates, and ZAP JSON triage into validated `findings.json` and SARIF 2.1.0.
- **New CVEs & Unknown Bugs:** Combines OSV/NVD/GHSA/CISA KEV/EPSS reachability tracing with parser-differential hunting, Semgrep variant rules, and sandboxed fuzzing guidance.

## Architecture

1. `security-start` (at most 3 scope questions) -> `security-recon-coverage` (`architecture.md` + `coverage-ledger.json`)
2. `security-audit-harness` (isolated hunting waves + `coverage-critic`)
3. Specialist domains: OWASP Web 2025, API 2023, Auth/Protocols, Client/Mobile, Business Logic, 4 OWASP ZAP skills, Novel CVE/0-Day, AI/MCP, Cloud/CI-CD, Secrets/Deps, Native/DoS, Blue Team/DFIR
4. `finding-verification-triage` (`finding-verifier` refutation) -> `findings.json` + SARIF 2.1.0 + `REPORT.md`

## 19-Skill Catalog

### Audit Harness, Routing & Verification (4 Skills)
- [`security-start`](skills/security-start/SKILL.md) — Stack discovery and routing
- [`security-recon-coverage`](skills/security-recon-coverage/SKILL.md) — Recon, Target Map, and `coverage-ledger.json`
- [`security-audit-harness`](skills/security-audit-harness/SKILL.md) — Hunting waves and `coverage-critic`
- [`finding-verification-triage`](skills/finding-verification-triage/SKILL.md) — Independent refutation and SARIF 2.1.0 gating

### OWASP & Application Security (5 Skills)
- [`owasp-web-audit`](skills/owasp-web-audit/SKILL.md) — OWASP Top 10:2025 and framework RPCs
- [`owasp-api-graphql-audit`](skills/owasp-api-graphql-audit/SKILL.md) — OWASP API Top 10:2023, GraphQL, and request signatures
- [`web-protocol-auth-audit`](skills/web-protocol-auth-audit/SKILL.md) — Desync, cache poisoning, CSRF, JWT, OAuth/OIDC, SAML, MFA
- [`client-side-mobile-ipc-audit`](skills/client-side-mobile-ipc-audit/SKILL.md) — DOM XSS, messaging, extensions, MASVS, Electron/IPC
- [`business-logic-race-testing`](skills/business-logic-race-testing/SKILL.md) — Invariants, state machines, precision, and TOCTOU races

### OWASP ZAP Dynamic Testing (4 Skills)
- [`zap-baseline-passive`](skills/zap-baseline-passive/SKILL.md) — Passive baseline strategy and alert exclusion templates
- [`zap-api-dast`](skills/zap-api-dast/SKILL.md) — OpenAPI/GraphQL/SOAP safe-mode planning and host overrides
- [`zap-automation-auth`](skills/zap-automation-auth/SKILL.md) — Automation Framework YAML plans and placeholder auth setup
- [`zap-active-daemon-triage`](skills/zap-active-daemon-triage/SKILL.md) — Guarded active policy triage and ZAP JSON to SARIF mapping

### Novel Zero-Day / CVE Research & Specialist Domains (6 Skills)
- [`novel-vuln-and-cve-research`](skills/novel-vuln-and-cve-research/SKILL.md) — CVE call-graph reachability and unknown bug / variant discovery
- [`ai-llm-mcp-security`](skills/ai-llm-mcp-security/SKILL.md) — RAG/memory integrity, tool binding, and static extension review
- [`cloud-containers-cicd-audit`](skills/cloud-containers-cicd-audit/SKILL.md) — CI workflow trust, container hardening, PaaS drift, and RLS
- [`secrets-deps-scanner-pipeline`](skills/secrets-deps-scanner-pipeline/SKILL.md) — Deterministic scanner setup, key triage, and 90-day suppressions
- [`native-memory-protocols-dos`](skills/native-memory-protocols-dos/SKILL.md) — C/C++/Rust memory safety, fuzzing harnesses, gRPC, and ReDoS
- [`blue-team-dfir-cti-purple`](skills/blue-team-dfir-cti-purple/SKILL.md) — PICERL incident response, log watch, Sigma/YARA QA, MITRE frameworks

## License

Released under the [MIT License](LICENSE).
