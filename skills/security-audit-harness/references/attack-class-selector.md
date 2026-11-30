# Attack-Class Companion Selector, Wildcard & Obvious Things

Select domain companions strictly from **source-visible trust boundaries** identified in Phase 1 (not merely because a language or package exists):

| Detected Boundary in `architecture.md` | Companion Skill to Load |
|---|---|
| Web routes, SSRF sinks, templates, file uploads, ORM queries | `owasp-web-audit` |
| REST, GraphQL, tRPC, webhooks, DTO serialization | `owasp-api-graphql-audit` |
| HTTP proxies/caches, sessions, CSRF, JWT, OAuth/OIDC, SAML, MFA/passkeys, mTLS | `web-protocol-auth-audit` |
| Browser DOM, `postMessage`, extensions, mobile MASVS, WebViews, local IPC | `client-side-mobile-ipc-audit` |
| Balances, coupons, orders, state transitions, concurrent claims | `business-logic-race-testing` |
| Prompts, RAG, agent memory, tool calling, MCP servers/skills/hooks | `ai-llm-mcp-security` |
| Cloud IAM, Terraform/K8s/Docker, PaaS, Supabase RLS, CI/CD workflows | `cloud-containers-cicd-audit` |
| Lockfiles, secrets in git/bundles, CI security scanners | `secrets-deps-scanner-pipeline` |
| C/C++/Rust `unsafe`, binary/archive parsers, queues/Protobuf, tenant lifecycle, DoS | `native-memory-protocols-dos` |

## Always Include Two Cross-Cutting Units on Full Audits

1. **Wildcard Hunter:** Inspect strange, half-finished, `legacy`/`hack`/`temp`, or undocumented code paths; API calls the UI never makes; unsafe feature combinations (preview + cache + localization, OAuth + impersonation); and untested edge cases.
2. **Obvious Things Hunter:** Literally verify hardcoded secrets, `TODO: auth`/`FIXME` security comments, `/debug`/`/metrics`/`/actuator`/environment-file exposure, `.gitignore` gaps, dynamic code evaluation or shell sinks, CORS `*` + credentials, open redirects, and production stack traces — tracing full impact before reporting.
