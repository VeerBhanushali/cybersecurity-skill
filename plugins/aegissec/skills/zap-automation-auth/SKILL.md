---
name: zap-automation-auth
description: "OWASP ZAP Sub-Skill 3: Author and run modern ZAP Automation Framework YAML plans (zap.sh -cmd -autorun plan.yaml) with scoped contexts, excludePaths, Form/JSON-Bearer/OAuth2/Browser/Client-Script authentication, session verification stats gates, and offline plan generation. Use when asked to 'create a ZAP Automation Framework YAML plan,' 'configure authenticated ZAP scanning,' 'set up OAuth2 or Bearer login in ZAP,' or 'verify ZAP login state.' Do not use for quick unauthenticated baseline runs — use zap-baseline-passive."
allowed-tools: Read, Grep, Glob
---

# OWASP ZAP Automation Framework & Authentication (ZAP Sub-Skill 3)

Generates reproducible, secret-free **ZAP Automation Framework (`plan.yaml`)** workflows covering context scoping, JSON Bearer, OAuth2, Form, and Headless Browser authentication, plus inline `stats` gates that fail early if login fails.

Cross-references: `zap-baseline-passive`, `zap-api-dast`, `zap-active-daemon-triage` (active scan policies & alert triage).

## When to use

- Building multi-job ZAP Automation Framework YAML pipelines (`zap.sh -cmd -autorun /zap/wrk/plan.yaml`)
- Scanning behind login gates (JSON `/api/login` Bearer JWTs, OAuth2 password/client_credentials grants, SPA browser logins, Zest/JS client scripts)
- Preventing ZAP from logging itself out or hitting out-of-scope domains via `includePaths` / `excludePaths`

**Not for:** One-liner unauthenticated passive checks → use `zap-baseline-passive`.

## Authorization

1. **Confirm target ownership & test-account safety:** Use dedicated non-privileged staging test accounts only.
2. **Zero plaintext secrets in YAML:** Always reference `YOUR_ZAP_USERNAME`, `YOUR_ZAP_PASSWORD`, `YOUR_ZAP_CLIENT_ID`, and `YOUR_ZAP_CLIENT_SECRET` environment variables inside `plan.yaml` — ZAP's Automation Framework expands `YOUR_PLACEHOLDER_VALUE` natively at runtime.

## Workflow

### Substep 1 — Generate Offline YAML Skeleton
Use [zap_plan_generator workflow](zap_plan_generator workflow) (or customize [assets/zap-auth-bearer-plan.yaml](assets/zap-auth-bearer-plan.yaml)) to build `env.contexts` with strict `includePaths` and logout/static `excludePaths`:
```bash
python zap_plan_generator workflow --mode baseline --target https://staging.example.com --auth json --ajax-spider -o zap-auth-plan.yaml
```

### Substep 2 — Configure Authentication & Session Management
Select the exact auth pattern from [references/auth-json-oauth2-browser.md](references/auth-json-oauth2-browser.md) (`json`, `oauth2`, `browser` with `firefox-headless`, or client script) and pair with `headers` (`Bearer {%json:access_token%}`) or `autodetect` session management.

### Substep 3 — Add Pre-Scan Auth Verification Gate (`requestor` + `stats`)
Never run a 20-minute scan against `401 Unauthorized`! Add passive rules `10111`/`10112`/`10113` and a `requestor` job asserting `stats.auth.state.loggedin >= 1` ([references/af-jobs-and-stats.md](references/af-jobs-and-stats.md)).

### Substep 4 — Execute Headless with Runtime Env Vars
```bash
Using OWASP ZAP CLI (`zap-cli` — see official ZAP docs): -e ZAP_USERNAME -e ZAP_PASSWORD -v "$(pwd):/zap/wrk/:rw" \
  -t the official OWASP ZAP image (https://www.zaproxy.org/docs/docker/about/) zap.sh -cmd -autorun /zap/wrk/zap-auth-plan.yaml
```

## Output Format

1. Secret-free `zap-auth-plan.yaml` (`YOUR_ZAP_SECRET_CONFIG` placeholders only)
2. Auth verification `tests:` block (`stats.auth.success` / `stats.auth.state.loggedin` / `urls.added`)
3. Docker execution command passing env vars without echoing values

## Boundaries

- Never commit plaintext credentials in `.context` or `.yaml` files, and always add logout/signout/delete routes to `excludePaths`.

## References

- [references/af-jobs-and-stats.md](references/af-jobs-and-stats.md) — Complete Automation Framework `jobs:` catalog and `stats` test assertions
- [references/auth-json-oauth2-browser.md](references/auth-json-oauth2-browser.md) — Verified ZAP YAML patterns for JSON Bearer, OAuth2, and Browser authentication
- [assets/zap-auth-bearer-plan.yaml](assets/zap-auth-bearer-plan.yaml) — Ready-to-run authenticated YAML plan template
