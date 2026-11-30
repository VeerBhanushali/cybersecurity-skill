# AegisSec Security Plugin (`aegissec`)

19 modular cybersecurity audit skills and 2 read-only verification agents for Claude Code, built by [Veer Bhanushali](https://github.com/VeerBhanushali).

- **Website:** https://aegissec.veerbhanushali.com
- **Full Repository (including optional local Python utilities & adapters):** https://github.com/VeerBhanushali/cybersecurity-skill
- **Security Contact / Audits:** hello@veerbhanushali.com
- **License:** MIT

## Capabilities

1. **Audit Harness & Coverage Ledger (4 Skills):** `security-start`, `security-recon-coverage`, `security-audit-harness`, `finding-verification-triage` (`confirmed`, `needs_validation`, `rejected`).
2. **OWASP & AppSec (5 Skills):** `owasp-web-audit` (OWASP Top 10:2025), `owasp-api-graphql-audit` (API Top 10:2023), `web-protocol-auth-audit`, `client-side-mobile-ipc-audit`, `business-logic-race-testing`.
3. **OWASP ZAP DAST Suite (4 Skills):** `zap-baseline-passive`, `zap-api-dast`, `zap-automation-auth`, `zap-active-daemon-triage` (refer to official OWASP ZAP documentation at https://www.zaproxy.org/docs/ for container/CLI execution).
4. **CVE Reachability, 0-Day & Ops (6 Skills):** `novel-vuln-and-cve-research`, `ai-llm-mcp-security`, `cloud-containers-cicd-audit`, `secrets-deps-scanner-pipeline`, `native-memory-protocols-dos`, `blue-team-dfir-cti-purple`.
5. **Read-Only Subagents (2):** `agents/finding-verifier.md` and `agents/coverage-critic.md`.

## Authorized Defensive Use Only

Designed exclusively for defensive code auditing, authorized staging/local testing, CVE reachability analysis, and remediation verification.
