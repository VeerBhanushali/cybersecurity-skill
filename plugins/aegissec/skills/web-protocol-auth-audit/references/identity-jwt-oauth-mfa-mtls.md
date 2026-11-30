# Federated Identity, MFA/Passkeys, Account Transitions & mTLS

## 1. JWT, OAuth/OIDC & SAML
- **JWT:** Verify signature with pinned `alg` (never header-driven `none` or RSA-public-key HMAC confusion), validate `iss`, `aud`, `exp`, `nbf`, and treat `kid`/`jku`/`x5u` as untrusted input (no path traversal or SSRF).
- **OAuth/OIDC:** Exact `redirect_uri` match (Authorization Server), session-bound `state`, PKCE verifier binding, ID-token `aud`/`iss`/`nonce` check, and IdP binding in multi-tenant SSO.
- **SAML:** Disable XML external entities (XXE), ensure signature verification wraps the exact `<Assertion>` element consumed as identity (no XML Signature Wrapping), and enforce `Recipient`/`Audience`/`NotOnOrAfter` + one-time assertion ID replay cache.

## 2. MFA, Passkeys (WebAuthn), Account Linking & Recovery
- **MFA & step-up:** Enrolling/disabling MFA must require fresh assurance; step-up challenges must bind `{principal, session, target_action, expiry, single_use}` so a challenge solved in one flow cannot upgrade another session/API call.
- **WebAuthn / Passkeys:** Bind server-generated `challenge`, `rpId`, and expected `origin` to the initiating session on both registration and assertion; check `userHandle` to account mapping in discoverable-credential flows.
- **Account linking & recovery:** Linking an external IdP/email/phone requires an authenticated session + verified ownership of the new identifier + session-bound OAuth `state` (prevent pre-account takeover / verified-email collision). Password-reset tokens require CSPRNG entropy, short TTL, single-use consumption, and session invalidation on reset.

## 3. API Keys & mTLS
- **API keys:** Constant-time hash lookup, strict tenant/environment/scope enforcement on bulk and secondary routes, revocation cache TTL.
- **mTLS:** Never trust `X-SSL-Client-Cert` / `X-Client-DN` headers unless network policy proves only the mTLS-terminating proxy can reach the backend and strips client-supplied copies; verify fail-closed behavior on expired/revoked certs.
