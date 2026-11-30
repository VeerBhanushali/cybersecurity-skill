# Contextual Severity Calibration & Dispositions

## 1. Core Rule: `overall <= demonstrated impact`

Rate `likelihood` (`low` | `medium` | `high`) and `impact` (`low` | `medium` | `high` | `critical`) separately, then choose `overall <= impact`. Never assign severity to `needs_validation` or Hardening Notes.

| Severity | Anchor | Examples |
|---|---|---|
| **Critical** | Defeats core control with broad severe impact and minimal precondition | Pre-auth RCE, auth bypass to any account, cross-tenant full DB access, live prod write secret |
| **High** | Defeats explicit security control with real consequences | IDOR/BOLA reading or mutating another user's data, privilege escalation, SSRF to cloud metadata |
| **Medium** | Weakens a control or defeats one with bounded consequences | Missing OTP/login rate limit with no lockout, CSRF on low-impact state change |
| **Low** | Real boundary crossing with minor impact or unlikely preconditions | User enumeration, internal path/hostname disclosure, standalone open redirect |

## 2. Usually NOT High/Critical (Without Proven Chain)
Self-XSS, non-sensitive clickjacking, missing CSP/HSTS/cookie flags alone (Hardening Notes), standalone open redirect, issues requiring existing admin/shell access, verbose banners without secret leak.

## 3. Key Classification & CVE Signals
- **Keys:** Distinguish **Publishable** (publishable live client key, Supabase `anon`, Firebase web config — rate only if missing RLS/quotas cause abuse), **Restricted** (scoped restricted token), and **Secret** (server secret key, `service_role`, DB URL).
- **CVEs:** Check **CISA KEV** (listed → High likelihood) and **EPSS** (`>0.7` High, `0.1–0.7` Medium) while keeping `overall <= impact`.
- **Unsafe shipped defaults** (`app runtime configuration.JWT_SECRET || "changeme"`): Verdict is `confirmed` (with `confidence: "medium"` if prod env is unseen), never `needs_validation`.

## 4. Five Confirmed Finding Dispositions
- **`Fixed`** — Patched in code/config and verified by re-running the check.
- **`Deferred`** — Real finding scheduled with an SLA deadline (changes deadline, never severity).
- **`Accepted Risk`** — Signed off by risk owner with business rationale and review date.
- **`Mitigated (platform/config)`** — Blocked in deployment by verified WAF/network/IdP control.
- **`Requires major migration`** — Architectural rework tracked with interim compensating controls.
*(False positives use `verdict: "rejected"`, never a disposition.)*
