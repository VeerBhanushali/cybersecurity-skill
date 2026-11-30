---
name: client-side-mobile-ipc-audit
description: "Audit browser/SPA client-side surfaces (DOM XSS, postMessage/origin trust, prototype pollution, browser extensions, WebSockets, UI redress) and desktop/mobile/local-IPC targets (OWASP MASVS Android/iOS, deep links, WebView JS bridges, exported intents, Electron/Tauri, local Unix/XPC/D-Bus daemons). Use when asked to review 'DOM XSS,' 'postMessage,' 'prototype pollution,' 'browser extension security,' 'Android APK / iOS MASVS,' 'WebView bridge,' 'deep links,' 'Electron security,' or 'local IPC privilege escalation.' Do not use for backend REST/SQL reviews — use owasp-web-audit."
allowed-tools: Read, Grep, Glob
---

# Client-Side, Mobile (MASVS) & Local-IPC Security Audit

Audits untrusted web origins, DOM sinks, cross-window messaging, browser extensions, mobile apps (Android/iOS OWASP MASVS), embedded WebViews, deep links, Electron/Tauri desktop apps, and local privileged IPC helpers.

Cross-references: `owasp-web-audit`, `owasp-api-graphql-audit` (mobile/SPA backend APIs), `finding-verification-triage`.

## When to use

- Reviewing React/Vue/Svelte/vanilla SPAs, browser extensions, or Service Workers
- Auditing Android (`AndroidManifest.xml`, intents, WebViews) / iOS (`Info.plist`, Universal Links, Keychain) against OWASP MASVS
- Auditing Electron, Tauri, macOS XPC, Linux D-Bus/Unix sockets, or Windows named pipes

**Not for:** Pure server-side SQL/ORM/REST endpoint audits → use `owasp-web-audit` or `owasp-api-graphql-audit`.

## Authorization

- Source, manifest, and static APK/IPA/bundle inspection is read-only. Run emulators or browser harnesses only inside an isolated local sandbox with dummy accounts.

## Workflow

### Substep 1 — Inventory Client, Mobile & IPC Entry Surfaces
Map URL query/hash/referrer reads, `window.addEventListener("message")`, extension `onMessageExternal`, deep-link URI schemes, exported Android activities/receivers/providers, WebView `addJavascriptInterface` / `ipcRenderer` bridges, and local socket/pipe listeners.

### Substep 2 — Audit Browser & SPA Attack Classes
Follow [references/browser-dom-and-messaging.md](references/browser-dom-and-messaging.md): DOM XSS & sanitizer bypasses, `postMessage` wildcard/regex origin flaws, client-side prototype pollution → gadget sinks, `localStorage` sensitive token exposure, and CSS/iframe UI redress.

### Substep 3 — Audit Mobile (MASVS), Desktop & Local IPC
Follow [references/mobile-masvs-and-local-ipc.md](references/mobile-masvs-and-local-ipc.md): exported components, intent redirection, WebView arbitrary URL + native bridge access, insecure local storage/cert-pinning bypasses, Electron `nodeIntegration`/`contextIsolation`, and local daemon peer-UID verification.

### Substep 4 — Refute & Record Findings
Remember: self-XSS where the victim must type the payload into their own console is **not** a finding. Require cross-origin, deep-link, stored-content, or lower-privilege local user reachability via `finding-verification-triage`.

## Output Format

Validated `findings.json` + Markdown report mapped to CWE and OWASP MASVS controls where applicable.

## Boundaries

- Never treat publishable frontend keys (publishable live client key, Firebase config) as leaked secrets unless backend restrictions/RLS are missing and cause demonstrable impact.

## References

- [references/browser-dom-and-messaging.md](references/browser-dom-and-messaging.md) — DOM sinks, `postMessage`, prototype pollution, extensions, and client storage
- [references/mobile-masvs-and-local-ipc.md](references/mobile-masvs-and-local-ipc.md) — OWASP MASVS, deep links, WebView/Electron bridges, and local daemon IPC
