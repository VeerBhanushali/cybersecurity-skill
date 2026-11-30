# Secrets Classification, CVE Signals & Fleet Patch Sweep

## 1. Key Authority Classification (Never Rate by Prefix Alone)
- **Publishable** (publishable live client key, Firebase web config, Google Maps browser key, Supabase `anon`): Not a finding on its own — rate only if missing restrictions/RLS allow unauthorized billing or data reads/writes.
- **Restricted** (scoped restricted token, read-only scoped token): Rate strictly by the scope it unlocks.
- **Secret** (server secret key, AWS secret access key, Supabase `service_role`, DB connection URI with password): Production write/admin authority is High/Critical. **Rotate live keys BEFORE rewriting git history.**

## 2. CVE Prioritization Signals (Keep `overall <= impact`)
- **CISA KEV:** Listed in Known Exploited Vulnerabilities → Likelihood is **High**.
- **EPSS:** `> 0.7` → High likelihood; `0.1–0.7` → Medium; `< 0.1` → CVSS exploitability.
- **Reachability:** Verify whether the vulnerable function is actually imported/called in runtime code (`govulncheck` / call-site grep) vs. `devDependencies`/test-only tooling.

## 3. Fleet `patch-sweep` Checklist
1. Map `repo → deploy platform project (Vercel/Fly/K8s) → live domain` and verify the real production branch (catch stale manual deploys!).
2. Decide affectedness per app (`runtime + lockfile version + reachable code path`).
3. Apply immediate platform/WAF mitigation if patching takes longer, ship patches, and verify prod is serving the new digest/commit.
