# Deterministic Scanner Pipeline & Expiring Suppressions

## 1. Per-Layer Non-Interactive Commands (`.security/out/` Gitignored)

- **Secrets (full history, redacted):** `gitleaks git . --redact --report-format sarif --report-path .security/out/gitleaks.sarif`
- **SAST (code):** `semgrep scan --config p/default --config .semgrep/ --metrics=off --sarif --output .security/out/semgrep.sarif`
- **Dependencies (all lockfiles at once):** `osv-scanner scan source -r . --format sarif --output .security/out/osv.sarif`
- **IaC / Containers:** `trivy fs --scanners vuln,misconfig,secret --format sarif --output .security/out/trivy.sarif .` and `checkov -d . -o sarif --output-file-path .security/out/`
- **Database (Supabase):** `supabase db advisors --linked` + custom Semgrep rule for `using (t.col = t.col)` self-comparing RLS policies.

*(In CI on PRs, read `.betterleaks.toml` and `.semgrep/` from the **base** branch `origin/YOUR_BASE_BRANCH_REF`, never the PR head, and always keep `BETTERLEAKS_VALIDATE=false`.)*

## 2. Cross-Tool Deduplication Fingerprints (No Line Numbers)

| Layer | Fingerprint Format |
|---|---|
| Dependency | `dep:<ecosystem>:<package>:<CVE-or-GHSA-or-OSV>` |
| Secret | `secret:<detector>:<sha256(value)[:12]>` (use `--hmac-key` if artifacts leave machine) |
| SAST | `sast:<cwe>:<repo-file>:<enclosing-function-or-route>` |
| IaC | `iac:<resource-address>:<check-family>` |

## 3. Expiring Suppression Contract (`.security/suppressions.yml`)

```yaml
- fingerprint: dep:npm:next:CVE-2026-XXXXX
  tool: osv-scanner
  reason: "Static export only; advisory requires Server Actions runtime."
  owner: "@security-owner"
  added: 2026-11-29
  expires: 2027-02-27   # Max 90 days; expired entries automatically resurface
```
