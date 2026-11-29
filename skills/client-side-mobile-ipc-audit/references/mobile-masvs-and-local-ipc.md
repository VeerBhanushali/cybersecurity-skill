# Mobile (OWASP MASVS), Desktop WebViews & Local IPC

## 1. Android & iOS (OWASP MASVS)
- **MASVS-PLATFORM (IPC & Deep Links):** Exported Android `activity`/`service`/`receiver`/`provider` missing permissions; intent redirection (extracting nested `Intent` extras and calling `startActivity`); custom URL schemes (`myapp://`) hijacked vs. verified App Links / Universal Links; deep-link params routed straight into authenticated WebViews (stealing OAuth codes or injecting headers).
- **WebViews:** `setJavaScriptEnabled(true)` + `addJavascriptInterface` (Android) or `WKScriptMessageHandler` (iOS) loaded with untrusted HTTP/deep-link URLs, or `setAllowFileAccessFromFileURLs(true)`.
- **MASVS-STORAGE & NETWORK:** Plaintext tokens/PII in `SharedPreferences`, `NSUserDefaults`, SQLite, logs, or auto-backups (`allowBackup="true"`) instead of Android Keystore / iOS Keychain; disabled TLS hostname/certificate verification (`TrustManager` accepting all certs, `NSAllowsArbitraryLoads`).

## 2. Desktop (Electron / Tauri) & Privileged Local IPC
- **Electron / Tauri:** Require `nodeIntegration: false`, `contextIsolation: true`, `sandbox: true`, narrow `contextBridge.exposeInMainWorld` APIs (never expose raw `ipcRenderer.invoke` or `shell.openExternal` without URL scheme allowlisting), and restricted `navigation`/`setWindowOpenHandler`.
- **Local Daemons & Helpers (Unix sockets, XPC, D-Bus, Named Pipes):** Verify socket file mode (`0600`/`0660`), peer caller identity (`SO_PEERCRED` / macOS XPC audit token — **never PID**, which races!), and Windows named-pipe DACLs against unprivileged local callers.
