---
name: web-protocol-auth-audit
description: "Deep HTTP-protocol framing, web cache poisoning/deception, browser session/CSRF, federated identity (JWT, OAuth/OIDC, SAML), MFA/WebAuthn passkeys, account recovery/linking, API-key scope, and mTLS authentication boundary audit. Use when asked to review 'HTTP request smuggling/desync,' 'web cache poisoning,' 'CSRF,' 'session fixation,' 'JWT/OAuth/OIDC/SAML verification,' 'passkey/WebAuthn,' 'password reset,' or 'mTLS authentication.' Do not use for general CRUD endpoint BOLA sweeps — use owasp-api-graphql-audit."
allowed-tools: Read, Grep, Glob
---

# Web Protocol & Authentication Audit (HTTP, Cache & Identity)

Audits whether the HTTP transport, edge cache, or authentication/identity layer can confuse **which principal, request, assurance level, or credential** an operation belongs to.

Cross-references: `owasp-web-audit`, `owasp-api-graphql-audit`, `finding-verification-triage`.

## When to use

- Auditing custom HTTP servers, reverse proxies, CDNs, cache policies, or `Host`/`X-Forwarded-*` handling
- Reviewing login, session lifecycle, CSRF, JWT, OAuth/OIDC, SAML, MFA/step-up, WebAuthn/passkeys, account linking/recovery, API keys, or mTLS

**Not for:** Standard per-route BOLA/mass-assignment checks → use `owasp-api-graphql-audit`.

## Authorization

- Source and config inspection only by default. Never send smuggling, cache-poisoning, or credential-stuffing payloads to live shared infrastructure or CDNs; validate parser/key differentials using local offline fixtures and mark unseen proxy/IdP behavior as `needs_validation`.

## Workflow

### Substep 1 — Map Credential Lifecycle & Proxy Topology
Walk `issue → store → transmit → consume → refresh → revoke` for every credential/challenge, and identify which proxy/CDN/IdP components sit outside the repository (`needs_validation` gate).

### Substep 2 — Check HTTP Framing, Headers & Cache Keys
Follow [references/http-framing-and-cache.md](references/http-framing-and-cache.md): request desync (`CL`/`TE`/H2 downgrade), unkeyed-header cache poisoning, private-response cache deception, `Host`/`X-Forwarded-*` trust, and response-header CRLF injection.

### Substep 3 — Check Sessions, Federated Identity, MFA/Passkeys & mTLS
Follow [references/identity-jwt-oauth-mfa-mtls.md](references/identity-jwt-oauth-mfa-mtls.md): ambient-cookie CSRF, session rotation/revocation, JWT claim/key binding, OAuth `state`/PKCE/`redirect_uri`, SAML signed-element wrapping, MFA step-up binding, WebAuthn `rpId`/`origin`/challenge binding, account linking collisions, API-key scope, and mTLS header spoofing.

### Substep 4 — Verify & Record Verdicts
Require two concrete component interpretations for framing/cache claims, and cite exact missing claim/session bindings for auth claims via `finding-verification-triage`.

## Output Format

Validated `findings.json` + Markdown summary distinguishing proven source-level auth/framing defects (`confirmed`), external proxy/IdP unknowns (`needs_validation`), and bare missing cookie/header flags (**Hardening Notes**).

## Boundaries

- Never test cache poisoning or request smuggling against live multi-user origins; use isolated local containers/fixtures only.

## References

- [references/http-framing-and-cache.md](references/http-framing-and-cache.md) — Desync, cache poisoning/deception, forwarded headers, CSRF, and session scope
- [references/identity-jwt-oauth-mfa-mtls.md](references/identity-jwt-oauth-mfa-mtls.md) — JWT, OAuth/OIDC, SAML, MFA/passkeys, account recovery/linking, API keys, and mTLS
