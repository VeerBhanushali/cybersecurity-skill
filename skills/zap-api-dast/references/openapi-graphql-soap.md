# `ZAP API workflow` OpenAPI, GraphQL & SOAP Reference

## 1. Critical Flags (`official OWASP ZAP ZAP API workflow`)
- `-t <target>`: Local file (`/zap/wrk/openapi.json`) or URL for OpenAPI/SOAP, or endpoint URL for GraphQL
- `-f <openapi|soap|graphql>`: Mandatory API format selector
- `-S`: **Safe Mode** — skips active scanning and runs passive baseline only (**always run first!**)
- `-O <hostname_or_url>`: Overrides the server host inside a remote/local OpenAPI spec (prevents accidentally hitting `https://api.prod.example.com` listed in `servers:`)
- `--schema <file_or_url>`: Supplies GraphQL SDL/introspection schema when live introspection is disabled
- `-z "-config replacer..."` or `--hook`: Inject `Authorization: Bearer ...` or `X-API-Key` headers from environment variables at runtime

## 2. What `API-Minimal.policy` Enables (Active Mode)
By default (without `-S`), `ZAP API workflow` loads `docker/policies/API-Minimal.policy`, setting general HTML/UI scanners `OFF` and enabling targeted API active rules at `MEDIUM` threshold/strength (Directory/Path Traversal `0`/`6`, Remote File Inclusion `7`, Server-Side Code/Command/SQL/XSS injection plugins `20019`, `30001`–`30003`, `40003`, `40008`, `40009`, `40012`, `40014`, `40018`, `90019`, etc.).

## 3. Known DAST Blind Spots on APIs (Pair with `owasp-api-graphql-audit`)
- **401 Gate Trap:** If auth headers expire mid-scan, ZAP receives fast `401`s on every route and reports `"0 FAIL"` — always assert `openapi.urls.added >= 1` and authenticated 2xx responses!
- **BOLA / IDOR & Mass Assignment:** ZAP does not know whether User B is allowed to read Order `#42`. Always pair API DAST with `owasp-api-graphql-audit` owner-vs-non-owner checks.
