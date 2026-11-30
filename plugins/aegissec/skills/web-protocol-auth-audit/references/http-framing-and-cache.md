# HTTP Framing, Web Cache & Browser Session Hunting

## 1. HTTP Framing & Cache Differentials
*(Require naming both components and their divergent parsed value or cache key.)*
- **Request framing / desync:** Duplicate `Content-Length`, `Transfer-Encoding` obfuscation, HTTP/2 → HTTP/1.1 downgrade header injection, CR/LF normalization mismatches.
- **Web cache poisoning:** Unkeyed headers (`X-Forwarded-Host`, `X-Original-URL`, custom locale/tenant headers) reflected into cached HTML/JS/redirects.
- **Cache deception:** Edge treats `/api/me/profile.css` or `/account;v=1.js` as a static public cacheable path while backend router strips the suffix and serves private user JSON.
- **Forwarded-header trust:** Client-supplied `X-Forwarded-For` / `Host` bypassing IP allowlists, poisoning password-reset links, or selecting tenants when ingress fails to strip untrusted copies.

## 2. Browser Sessions & CSRF
- **Ambient-credential CSRF:** Cookie-authenticated state changes (`POST`/`PUT`/`DELETE`, form/multipart, method-override, GraphQL mutations accepting `GET` or `text/plain`) lacking anti-CSRF tokens, custom header enforcement, or strict `Origin` checks (`SameSite=Lax` alone does not block top-level `GET` mutations or same-site subdomain attacks).
- **Session fixation & incomplete revocation:** Session ID unrotated on login, MFA step-up, or role change; refresh tokens, WebSocket connections, or cached sessions remaining active after logout, password reset, or user deactivation.
