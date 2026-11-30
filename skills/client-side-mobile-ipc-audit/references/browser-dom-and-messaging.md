# Browser, SPA, Extension & Cross-Window Messaging Checks

- **DOM XSS & Redirect Sinks:** Trace `location.search`, `location.hash`, `document.referrer`, `window.name`, and hydrated state into `innerHTML`, `outerHTML`, `document.write`, `dangerouslySetInnerHTML`, `v-html`, `{@html}`, dynamic code-evaluation sinks, and `location.assign()` (`javascript:` / `data:` schemes).
- **`postMessage` Origin & Source Trust:**
  - Receiving: Require strict equality check on `event.origin === "https://trusted.example.com"` (watch unanchored regexes like `/trusted\.com/` matched by `evil-trusted.com`).
  - Sending: Never send tokens or state with `targetWindow.postMessage(secret, "*")`.
- **Client-Side Prototype Pollution:** Recursive merge/clone/query-string parsers writing `__proto__` or `constructor.prototype`, feeding script/template/sanitizer gadgets.
- **Browser Extensions (MV3):** Check `externally_connectable`, `web_accessible_resources`, content-script-to-background message validation (`sender.url` spoofing from compromised renderer), and over-broad host permissions.
