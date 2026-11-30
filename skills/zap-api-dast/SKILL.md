---
name: zap-api-dast
description: "OWASP ZAP Sub-Skill 2: Dynamic API security testing with ZAP API workflow and ZAP Automation Framework for OpenAPI/Swagger, GraphQL, and SOAP/WSDL APIs — including safe passive mode (-S), host override (-O), schema import (--schema), and API-Minimal.policy tuning. Use when asked to 'scan an OpenAPI spec with ZAP,' 'run ZAP API workflow,' 'DAST test a REST, GraphQL, or SOAP API with ZAP,' or 'import Swagger into OWASP ZAP.' Do not use for source-code API BOLA/resolver audits — use owasp-api-graphql-audit."
allowed-tools: Read, Grep, Glob
---

# OWASP ZAP API DAST — OpenAPI, GraphQL & SOAP (ZAP Sub-Skill 2)

Automates dynamic API security testing using OWASP ZAP's `ZAP API workflow` and Automation Framework `openapi`/`graphql`/`soap` jobs, starting in safe passive mode (`-S`) before any authorized active API probing.

Cross-references: `owasp-api-graphql-audit` (source-code BOLA/BFLA/GraphQL audit), `zap-automation-auth` (Bearer/OAuth2 API authentication), `zap-active-daemon-triage` (ZAP JSON-to-`findings.json` triage).

## When to use

- Scanning an API defined by an OpenAPI/Swagger JSON/YAML file or URL (`-f openapi`)
- Scanning a GraphQL endpoint + schema (`-f graphql --schema ...`) or SOAP WSDL (`-f soap`)
- Overriding spec server hostnames (`-O`) to target local Docker or staging containers safely

**Not for:** Static source-code review of controllers/resolvers → use `owasp-api-graphql-audit`.

## Authorization

1. **Explicit target & spec host check:** OpenAPI specs often embed production `servers:` URLs! Always inspect the spec first and pass `-O <authorized_staging_or_local_host>` so ZAP never sends traffic to production unintentionally.
2. **Safe Mode (`-S`) first:** Unlike `ZAP baseline workflow`, `ZAP API workflow` runs `API-Minimal.policy` active attacks **by default** unless `-S` is passed! Always start with `-S` (passive safe mode) and require explicit user confirmation before omitting `-S`.

## Workflow

### Substep 1 — Inspect Spec & Pin Target Host (`-O`)
Read the local OpenAPI/Swagger/GraphQL/WSDL file to verify `servers` / base URLs, authentication schemes, and state-mutating endpoints (`DELETE`, payment/webhook routes to exclude).

### Substep 2 — Run Safe Passive API Scan First (`-S`)
Refer to the official OWASP ZAP API scan guide (https://www.zaproxy.org/docs/docker/about/) and run in safe mode (`-S`):
- **OpenAPI Safe Mode:** Target local spec (`/zap/wrk/openapi.yaml`, `-f openapi`), pass `-O https://staging.example.com:8080` to override production hosts, enable `-S` (skips active attacks), and write `-J zap-api-safe.json` with `-I`.
- **GraphQL Safe Mode:** Pass the GraphQL endpoint with `-f graphql --schema /zap/wrk/schema.graphqls`, `-S`, and `-J zap-gql.json -I`.

### Substep 3 — Add Bearer / OAuth2 Auth or Automation Plan
For authenticated APIs (required to reach post-auth 200/4xx handlers instead of 401 gates), customize [assets/zap-api-plan.yaml](assets/zap-api-plan.yaml) (or use the `zap_plan_generator` helper on the `cross-platform-tools` branch) and configure `YOUR_API_KEY` placeholders via `zap-automation-auth`.

### Substep 4 — Optional Authorized Active API Scan (`API-Minimal.policy`) & Triage
Only after explicit user approval on staging/local targets, run active API checks and convert `zap-api.json` via `zap-active-daemon-triage` + `owasp-api-graphql-audit` (note: ZAP cannot detect multi-tenant BOLA on its own without paired owner/non-owner verification!).

## Output Format

1. Verified target host override (`-O`), API format (`openapi` | `graphql` | `soap`), and scan tier (`-S` passive vs. active `API-Minimal.policy`)
2. Ready-to-run Docker command or generated `zap-api-plan.yaml`
3. Imported endpoint count (`openapi.urls.added`) + triaged findings summary

## Boundaries

- Never run `ZAP API workflow` without `-S` unless the user explicitly approves active API fuzzing against that host, and always verify `-O` does not point at production.

## References

- [references/openapi-graphql-soap.md](references/openapi-graphql-soap.md) — `ZAP API workflow` flags, `-O` host override traps, `API-Minimal.policy` plugins, and GraphQL/SOAP configs
- [assets/zap-api-plan.yaml](assets/zap-api-plan.yaml) — Automation Framework OpenAPI import + stats verification template
