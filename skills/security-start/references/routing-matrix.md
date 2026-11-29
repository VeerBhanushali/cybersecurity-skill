# 19-Skill Routing Matrix

| User Situation / Detected Stack | Start With (Step 1) | Follow With (Step 2–3) |
|---|---|---|
| Full end-to-end adversarial codebase audit | `security-recon-coverage` | `security-audit-harness` → `finding-verification-triage` |
| Web app source review (OWASP Top 10:2025) | `owasp-web-audit` | `secrets-deps-scanner-pipeline` → `finding-verification-triage` |
| REST / GraphQL / tRPC / Webhook endpoints | `owasp-api-graphql-audit` | `business-logic-race-testing` → `zap-api-dast` |
| Sessions, JWT, OAuth/OIDC, SAML, Passkeys, HTTP cache/desync | `web-protocol-auth-audit` | `owasp-web-audit` |
| SPA DOM, `postMessage`, Mobile APK/IPA, WebViews, Local IPC | `client-side-mobile-ipc-audit` | `owasp-api-graphql-audit` |
| Payments, coupons, quotas, state machines, TOCTOU races | `business-logic-race-testing` | `finding-verification-triage` |
| Live web URL — safe passive DAST / CI baseline | `zap-baseline-passive` | `zap-automation-auth` → `zap-active-daemon-triage` |
| Live OpenAPI / Swagger / GraphQL / SOAP API DAST | `zap-api-dast` | `zap-automation-auth` → `finding-verification-triage` |
| Authenticated ZAP YAML plans (Bearer, OAuth2, Browser) | `zap-automation-auth` | `zap-active-daemon-triage` |
| ZAP active scan, `zapv2` daemon, hooks, or ZAP JSON triage | `zap-active-daemon-triage` | `finding-verification-triage` |
| Emerging CVEs + reachability, or novel 0-day / variant / fuzz hunting | `novel-vuln-and-cve-research` | `finding-verification-triage` → `secrets-deps-scanner-pipeline` |
| LLM chatbot, RAG, tool-calling agent, MCP, or `.claude`/`.agents` | `ai-llm-mcp-security` | `secrets-deps-scanner-pipeline` |
| AWS/GCP/Azure, Vercel/Supabase RLS, Docker/K8s, GitHub Actions | `cloud-containers-cicd-audit` | `secrets-deps-scanner-pipeline` |
| Leaked keys, CVE lockfile sweep, CI SARIF pipeline, suppressions | `secrets-deps-scanner-pipeline` | `novel-vuln-and-cve-research` → `finding-verification-triage` |
| C/C++/Rust `unsafe`, binary parsers, fuzzing, RPC/queues, DoS | `native-memory-protocols-dos` | `novel-vuln-and-cve-research` → `finding-verification-triage` |
| Active incident, malware/log triage, Sigma/YARA, ATT&CK/CSF/F3 | `blue-team-dfir-cti-purple` | `finding-verification-triage` |
| Single scanner/audit finding needing proof, severity, or SARIF | `finding-verification-triage` | — |
