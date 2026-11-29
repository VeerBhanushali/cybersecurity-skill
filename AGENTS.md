# AGENTS.md

AegisSec (`aegis-sec-skills`) — Unified Modular Cybersecurity, OWASP ZAP DAST & Novel Vulnerability Research Suite (19 sub-skills + 2 read-only agents).

## Skill Families

1. **Audit Harness & Triage:** `security-start`, `security-recon-coverage`, `security-audit-harness`, `finding-verification-triage`
2. **OWASP & AppSec:** `owasp-web-audit`, `owasp-api-graphql-audit`, `web-protocol-auth-audit`, `client-side-mobile-ipc-audit`, `business-logic-race-testing`
3. **OWASP ZAP DAST:** `zap-baseline-passive`, `zap-api-dast`, `zap-automation-auth`, `zap-active-daemon-triage`
4. **Zero-Day / CVE & Specialist Domains:** `novel-vuln-and-cve-research`, `ai-llm-mcp-security`, `cloud-containers-cicd-audit`, `secrets-deps-scanner-pipeline`, `native-memory-protocols-dos`, `blue-team-dfir-cti-purple`

## Maintenance Commands

```bash
python scripts/build_repo.py      # Sync shared/ files and regenerate Cursor/Codex adapters
python scripts/validate_repo.py   # Validate all 19 skills, manifests, links, schemas, and smoke tests
```
