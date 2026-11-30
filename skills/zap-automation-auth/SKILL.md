---
name: zap-automation-auth
description: "OWASP ZAP Sub-Skill 3: Author and run modern ZAP Automation Framework YAML plans (-autorun plan.yaml) with scoped contexts, excludePaths, Form/JSON-Bearer/OAuth2/Browser/Client-Script authentication, session verification stats gates, and offline plan generation. Use when asked to 'create a ZAP Automation Framework YAML plan,' 'configure authenticated ZAP scanning,' 'set up OAuth2 or Bearer login in ZAP,' or 'verify ZAP login state.' Do not use for quick unauthenticated baseline runs — use zap-baseline-passive."
allowed-tools: Read, Grep, Glob
---

# OWASP ZAP Automation Framework & Authentication (ZAP Sub-Skill 3)

Generates reproducible, secret-free **ZAP Automation Framework (`plan.yaml`)** workflows covering context scoping, JSON Bearer, OAuth2, Form, and Headless Browser authentication, plus inline `stats` gates that fail early if login fails.

Cross-references: `zap-baseline-passive`, `zap-api-dast`, `zap-active-daemon-triage` (active scan policies & alert triage).

## When to use

- Building multi-job ZAP Automation Framework YAML pipelines (`ZAP Automation Framework runner (`-autorun plan.yaml`)`)
- Scanning behind login gates (JSON `/api/login` Bearer JWTs, OAuth2 password/client_credentials grants, SPA browser logins, Zest/JS client scripts)
- Preventing ZAP from logging itself out or hitting out-of-scope domains via `includePaths` / `excludePaths`

**Not for:** One-liner unauthenticated passive checks → use `zap-baseline-passive`.

## Authorization

1. **Confirm target ownership & test-account safety:** Use dedicated non-privileged staging test accounts only.
2. **Zero plaintext secrets in YAML:** Always reference `YOUR_USERNAME`, `YOUR_PASSWORD`, `YOUR_CLIENT_ID`, and `YOUR_API_KEY` environment variables inside `plan.yaml` — ZAP's Automation Framework expands `YOUR_PLACEHOLDER_VALUE` natively at runtime.

## Workflow

### Substep 1 — Generate Offline YAML Skeleton
Customize [assets/zap-auth-bearer-plan.yaml](assets/zap-auth-bearer-plan.yaml) (or use the offline `zap_plan_generator` helper on the `cross-platform-tools` branch) to build `env.contexts` with strict `includePaths` and logout/static `excludePaths` targeting your staging environment (`https://staging.example.com`).

### Substep 2 — Configure Authentication & Session Management
Select the exact auth pattern from [references/auth-json-oauth2-browser.md](references/auth-json-oauth2-browser.md) (`json`, `oauth2`, `browser` with `firefox-headless`, or client script) and pair with `headers` (`Bearer YOUR_API_KEY`) or `autodetect` session management.

### Substep 3 — Add Pre-Scan Auth Verification Gate (`requestor` + `stats`)
Never run a 20-minute scan against `401 Unauthorized`! Add passive rules `10111`/`10112`/`10113` and a `requestor` job asserting `stats.auth.state.loggedin >= 1` ([references/af-jobs-and-stats.md](references/af-jobs-and-stats.md)).

### Substep 4 — Execute Headless with Official ZAP Automation Framework
Follow the official OWASP ZAP Automation Framework docs (https://www.zaproxy.org/docs/desktop/addons/automation-framework/) to execute `-autorun zap-auth-plan.yaml`, supplying runtime credentials securely without hardcoding secrets in YAML.

## Output Format

1. Secret-free `zap-auth-plan.yaml` (`YOUR_API_KEY` placeholders only)
2. Auth verification `tests:` block (`stats.auth.success` / `stats.auth.state.loggedin` / `urls.added`)
3. Docker execution command passing env vars without echoing values

## Boundaries

- Never commit plaintext credentials in `.context` or `.yaml` files, and always add logout/signout/delete routes to `excludePaths`.

## References

- [references/af-jobs-and-stats.md](references/af-jobs-and-stats.md) — Complete Automation Framework `jobs:` catalog and `stats` test assertions
- [references/auth-json-oauth2-browser.md](references/auth-json-oauth2-browser.md) — Verified ZAP YAML patterns for JSON Bearer, OAuth2, and Browser authentication
- [assets/zap-auth-bearer-plan.yaml](assets/zap-auth-bearer-plan.yaml) — Ready-to-run authenticated YAML plan template
