# Master Guide: Cybersecurity AI Agent Skills, Tips, Workflows & Architecture

> **Purpose:** Consolidated synthesis of every design pattern, practitioner tip, verification rule, safety boundary, hunting checklist, schema, and quality gate extracted from four leading open-source cybersecurity skill repositories — serving as the blueprint for a unified **Cybersecurity + OWASP ZAP** multi-platform skill repository compatible with **Antigravity**, **Claude Code**, **Cursor**, **Codex CLI**, and **`agentskills.io`**.

---

## 1. Source Repositories Analyzed

| Repository | Scale & Structure | Core Philosophy | Target Platforms | Key Innovations |
| :--- | :--- | :--- | :--- | :--- |
| **[anthropic-cybersecurity-skills](repos/anthropic-cybersecurity-skills/)** (`mukul975`) | 818 atomic skills (`skills/<gerund-task>/SKILL.md`), 34 domains, `index.json`, `mappings/`, `tools/` | **Atomic, executable procedures** ("one procedure per skill", gerund names, real flags/commands, zero placeholders) | `agentskills.io` (26+ platforms: Claude Code, Copilot, Codex, Cursor, Gemini CLI) | 6-framework taxonomy (MITRE ATT&CK v19.1, NIST CSF 2.0, MITRE ATLAS, MITRE D3FEND, NIST AI RMF, MITRE F3 v1.1); PyYAML-strict parser; description collision & negative-trigger linting |
| **[cybersecurity-skills](repos/cybersecurity-skills/)** (`briiirussell`) | ~42 deep skills across 7 families, `shared/`, `agents/finding-verifier.md`, `adapters/`, `evals/`, `scripts/` | **Cross-referenced practitioner playbooks + least-privilege tooling + empirical triage** | Claude Code (canonical), Cursor (`.mdc`), Codex (`.md`), `package runner (skills — see official package docs)` | `security-start` router; `scanner-pipeline` + `finding-triage`; `allowed-tools` destructive-grant linter (`grant-check.mjs`); paired owner-vs-non-owner PoC evidence; secret redaction in model transcripts; offline trigger evals |
| **[Claude-Code-CyberSecurity-Skill](repos/Claude-Code-CyberSecurity-Skill/)** (`Masriyan`) | 22 numbered domain skills (`01-recon-osint` to `22-purple-team`), `cyberskill/`, `schemas/evidence.schema.json`, `docs/QUALITY.md` | **End-to-end domain playbooks with Python automation & artifact provenance** | Claude Code (`.claude/skills/`), Python 3.10+ | Explicit **Evidence Contract** (observed vs. inferred vs. unverified); execution modes (`offline`, `passive`, `authorized-active`, `simulation`); SHA-256 provenance manifest (`evidence.schema.json`); graceful optional-dependency degradation; `--help` / `--demo` CLI conventions |
| **[security-audit-skill](repos/security-audit-skill/)** (`cloudflare`) | 1 orchestrator `SKILL.md`, 14 methodology/hunting guides, `report-schema.json`, 2 Node validators | **Adversarial multi-agent harness with strict isolation & deterministic coverage** | Agent-neutral (Parent + `research` + `general` subagents) | 6-phase audit pipeline; Guidance vs. Full Audit modes; `coverage-ledger.json` with RFC 3986 deterministic `coverage_id`; coverage critics; OS sandbox & no-follow artifact promotion; independent Phase 3 + Phase 5 verification |

---

## 2. Skill Authoring & Cross-Platform Portability Tips

### 2.1 Universal Directory & Packaging Layout
To work seamlessly across **Antigravity**, **Claude Code**, **Cursor**, **Codex**, and **`agentskills.io`**, keep one canonical skill layout and wrap it with thin platform manifests:

- **Canonical Skill Directory:** `skills/<skill-name>/SKILL.md` (lowercase-kebab, `name` in frontmatter **must equal** folder name, max 64 chars).
- **Progressive Disclosure (`SKILL.md` < 500 lines):**
  - Only `name` and `description` load at discovery time.
  - Keep `SKILL.md` concise (< 500 lines) with the core workflow, safety/authorization gates, decision trees, and output contract.
  - Move heavy attack catalogs, grep banks, YAML/policy templates, and long checklists to `references/`, reusable templates to `assets/`, worked runs to `examples/`, and deterministic CLI helpers to `scripts/`.
- **Platform Discovery Paths:**
  - **Antigravity:** `.agents/skills/<name>/SKILL.md` (workspace), `your home directory/.gemini/config/` (global), or native plugin (`plugin.json` + `rules/agent instructions guide` + `skills/`).
  - **Claude Code:** `.claude/skills/<name>/SKILL.md` (project), `your Claude Code skills directory/<name>/SKILL.md` (global), or plugin (`.claude-plugin/plugin.json` + `.claude-plugin/marketplace.json`).
  - **Cross-agent (`agentskills.io` / `package runner (skills — see official package docs)`):** `.agents/skills/<name>/SKILL.md` + `agent instructions guide`.
  - **Cursor / Codex:** Generated adapter files (`adapters/cursor/*.mdc` and `adapters/codex/*.md`, stripping Claude-only `allowed-tools`).

### 2.2 Frontmatter & Routing Best Practices (Preventing Misrouting & Truncation)
1. **Parse YAML with a real parser (PyYAML), never regex:** `mukul975/agent instructions guide` notes that three hand-rolled regex frontmatter parsers previously truncated 604 of 817 multiline descriptions to their first line.
2. **The 4-Part `description` Formula (200–1024 chars):**
   - **Concrete summary:** What the skill actually does.
   - **Positive triggers (`Use when ...`):** Natural phrases a developer, founder, or analyst actually types (casual + technical).
   - **Keywords:** Tool names, standards, protocols, error types (e.g., `OWASP ZAP`, `zap-baseline.py`, `Automation Framework`, `SARIF`).
   - **Negative triggers (`Do not use for X — use Y` / `Not for:`):** Explicitly steer near-miss requests to neighboring skills so two skills don't collide.
   - **End with punctuation** (`. ! ? ) " '`) as a truncation canary (`mukul975/tools/lint-descriptions.py`), and never repeat the exact same single-quoted trigger phrase across two skills (`briiirussell/scripts/lint-skills.mjs`).
3. **Least-Privilege `allowed-tools` (from `briiirussell/scripts/grant-check.mjs`):**
   - `allowed-tools` pre-approves tools **without** a user permission prompt; start from `Read, Grep, Glob`.
   - **Never** grant unscoped `Bash`, `Bash(*)`, or `Bash(:*)`.
   - **Never** pair `WebFetch` with unscoped `Bash` (creates an untrusted-input-to-shell exfiltration path).
   - **Never** pre-approve write verbs (`delete`, `rollback`, `apply`, `push`, `--fix`, `--autofix`), bare multi-command CLIs (`git:*`, `docker:*`, `aws:*`, `kubectl:*`), source rewriters (`semgrep:*`), trailing-flag writers (`gh api:*`), or live secret verifiers (`trufflehog` without `--no-verification`, `betterleaks` with `-v`/`-a`).
   - **Never pre-approve active network scanners** (`zap-full-scan.py`, `nuclei`, `sqlmap`). Always let them prompt for explicit user confirmation.
   - Subagent verifiers (`agents/finding-verifier.md`) should be strictly **read-only** (`Read, Grep, Glob` only; forbid `Write`, `Edit`, `Bash`).

### 2.3 Required Structural Sections (Enforced by Linters)
`briiirussell/templates/skill-template.md` and `Masriyan/CLAUDE.md` converge on a clean, predictable structure:
1. **YAML Frontmatter** (`name`, `description`, `allowed-tools`, optional `license` / `metadata`)
2. **Title & `Cross-references:`** (linking only real sibling skills)
3. **`## When to use`** + **`Not for:`** near-misses
4. **`## Authorization`** (or `## Authorization and Mode` — **mandatory** level-2 heading)
5. **`## Workflow`** (numbered imperative steps, exact commands, decision tables)
6. **`## Output Format`** (exact spelling; JSON first, prose rendered from JSON)
7. **`## Boundaries`** (what the skill refuses / does not cover)
8. **`## References`** (relative Markdown links to `references/`, verified for valid paths & `#anchors`)

---

## 3. Safety, Authorization & Execution Isolation Tips

### 3.1 Authorization Gates (Load-Bearing, Never Boilerplate)
- **Confirm ownership & scope before any scan or test:** Ask who owns the repo/domain, whether testing is against local/staging/prod, and what is explicitly out of scope (production data, payment flows, DoS, third-party SaaS/CDNs).
- **Refuse unauthorized, destructive, evasion, or mass-targeting requests** clearly and unconditionally.
- **Explicit Execution Modes (`Masriyan` + `cloudflare`):**
  - `guidance` / `offline` (default): answer questions, review local files/configs/reports without creating audit directories or running target code.
  - `passive`: read-only inspection (headers, ZAP baseline passive spidering).
  - `authorized-active` / `full-audit`: requires explicit target scope, user approval, and rate/request caps.
  - `simulation`: synthetic/lab fixtures only; **never present simulated output as live evidence**.

### 3.2 Credential & Transcript Hygiene (from `briiirussell/web-pentest` & `scanner-pipeline`)
1. **Keep live secrets out of model prompts:** Never paste real passwords, session cookies, JWTs, or API keys into prompts, chat, or workspace files that target code could read.
2. **Use structured identity markers:** Give the model `identity-A` (`<identity-A-cookie>`) and `identity-B` (`<identity-B-cookie>`). Swap real credentials deterministically outside the model via env vars or proxy/ZAP contexts.
3. **Redact before model inspection:** Strip cookies, `Authorization`, `Set-Cookie`, JWTs (including prefixes/last-4 in model-facing transcripts), and raw secret values (`gitleaks --redact`, strip `Raw`/`RawV2` from `trufflehog` output).
4. **Deduplicate secrets without exposing them:** Fingerprint as `secret:<detector>:<sha256(value)[:12]>` (or HMAC-SHA256 with `--hmac-key` when CI artifacts leave the machine).
5. **Rotate verified live secrets BEFORE rewriting git history:** History rewrites leave live keys in existing forks/clones while you work.

### 3.3 Universal Execution Safety & Sandbox Isolation (from `cloudflare/security-audit-skill`)
- **Source inspection is strictly read-only.**
- **Target-controlled execution** (builds, tests, browsers, fuzzers, local servers) runs only inside an isolated sandbox:
  - No external network (isolated loopback only for local fixtures).
  - Empty, allowlisted environment (scratch-local `HOME`, temp, cache; never capture ambient env).
  - Read-only target & toolchain; writes restricted to a unique per-agent `scratch/` directory (`^[a-z0-9][a-z0-9_-]{0,63}$`, avoiding Windows reserved names like `con`, `nul`, `com1`).
  - Explicit low CPU, memory, process, file-size, disk, and wall-clock limits.
  - **Parent-only shared writes:** Subagents never write directly to `architecture.md`, `coverage-ledger.json`, `findings.json`, or `REPORT.md`. Trusted parent code promotes allowlisted scratch outputs after verifying regular-file/no-symlink/size bounds.

---

## 4. Core Methodology: How Senior Security Agents Work

### 4.1 Smart Routing First (`security-start` Pattern)
When a user asks a vague question (*"is my app secure?"*, *"where do I start?"*):
1. Inspect the workspace first (`package.json`, `pyproject.toml`, `go.mod`, `Dockerfile`, `*.tf`, `.github/workflows/`, OpenAPI specs).
2. Ask **at most 3 questions** (only what file inspection didn't answer): *What do you have? What's happening? Who is it for?* (Skip questions for active incidents → go straight to incident triage).
3. Hand off to **1–3 skills in sequence**, prioritizing the cheapest step that yields concrete evidence (code/deployed reality over diagrams).

### 4.2 Deterministic Scanners Before Agent Guessing (`scanner-pipeline` Pattern)
*"Stop asking the agent to hack your app."* Run deterministic scanners per layer first, normalize all outputs, and let the agent triage and trace:
- **Secrets:** `gitleaks git` / `betterleaks git` (full git history, not just HEAD)
- **SAST:** `semgrep scan` (+ Brakeman for Rails, `gosec` for Go, custom `.semgrep/` rules for domain bugs like always-true RLS policies)
- **Dependencies (SCA):** `osv-scanner scan source -r .` (covers npm, pnpm, yarn, pip, Go, Cargo, Bundler, Maven in one pass; `govulncheck` for call-graph reachability)
- **IaC / Containers:** `trivy fs --scanners vuln,misconfig,secret .` and `checkov -d .`
- **Live App (DAST, guarded):** **OWASP ZAP** (`zap-baseline.py` passive first, then API/active with explicit approval) and low-rate `nuclei` (`-rl 10 -c 5 -exclude-tags intrusive,dos,fuzz`).

### 4.3 Recon + Coverage Ledger (Before Hunting)
Never claim "A01 clean" without proof of what was read.
1. **Map `architecture.md` (≤ 1,000 words):** lower-trust principals, entry surfaces (HTTP, GraphQL, tRPC, Next.js `'use server'` actions, webhooks, queues, cron, CLI/IPC), dangerous sinks, trust boundaries, and deployed-vs-repo controls.
2. **Build a Target Map** (for white-box + black-box / ZAP work): link each source handler (`file:line` + auth guard) to its live HTTP endpoint/method and auth context. Code findings steer targeted live tests; live anomalies steer targeted code reads.
3. **Track `coverage-ledger.json`:** one unit per `surface × boundary × subsystem × attack_class` with stable, slug-free canonical IDs (RFC 3986 percent-encoded). Run a **coverage critic** after hunting waves to catch unmapped entrypoints, unchecked sibling handlers, and unjustified exclusions.
4. **Prioritize units deterministically:** (1) unauthenticated/lowest-trust surfaces → (2) high-value boundaries (credentials, cross-tenant, RCE, release) → (3) prior-run gaps/changed source → (4) historically high-yield classes.

### 4.4 The 6-Element Gate, Paired Evidence & Adversarial Verification
Every finding must pass the **Boundary + Result Gate** (`briiirussell` + `cloudflare`):
1. **Lower-trust principal** (who starts it — concrete role, not just "an attacker")
2. **Accepted input** (what they control and where it enters)
3. **Intended control** (what was supposed to stop them)
4. **Boundary crossed** (e.g., User A → User B, Anonymous → Authenticated)
5. **Affected principal or resource**
6. **Concrete result** (observed output or traced sink effect)

**Adversarial Refutation Pass (`finding-verifier`):**
- **The agent that verifies a finding must NEVER be the agent that found it.** Pass only the candidate record + code paths (never the hunter's prose/reasoning).
- **Stage 1 Mechanical Exclusions** (by location, not bug class): drop pure test code, local fixtures, generated files (`dist/`, `@generated`), unmodified `vendor/`/`node_modules/`, and docs — *unless* imported/mounted in production or containing live credentials.
- **Stage 2 Refutation Check:** Open every `file:line`, trace entrypoint → strongest control → sink, and check if that control runs on **every** reachable path, at the **right time**, and **fails closed**.
- **Paired Evidence for Live / DAST / ZAP / Pentest Findings:** A single HTTP response proves nothing. Capture **two near-identical requests** differing only in the variable under test:
  - *IDOR/BOLA:* Owner token (200) vs. Non-owner token (also 200 = proven; 403/404 = held)
  - *Auth bypass:* Unauthenticated vs. Authenticated
  - *Injection / XSS / SQLi:* Attack payload vs. benign baseline showing distinct error/delay/reflection.

### 4.5 The Three Verdicts & Severity Calibration
| Verdict | Strict Criteria | Severity Assigned? |
| :--- | :--- | :--- |
| **`confirmed`** | Complete entrypoint → control → sink → impact trace, OR reproduced PoC/local test (`reproduced: true`). Static-only traces cap `confidence` at `medium`. Unsafe shipped defaults (e.g., `JWT_SECRET \|\| "changeme"`) are `confirmed`, not `needs_validation`. | **Yes** (`likelihood × impact`, strictly **`overall ≤ demonstrated impact`**) |
| **`needs_validation`** | Code supports the claim, but **one decisive fact lives outside the code** (WAF, proxy header stripping, IdP config, runtime env). Must list exact `blockers[]` and a concrete `validation_plan`. Never a parking place for hunches ("Potential" is retired). | **No** (assign only after blocker resolves) |
| **`rejected`** | A **specific named control at a specific location** (`ruled_out_by: {control, location}`) runs on all reachable paths and fails closed. Retained in `findings.json` so re-runs don't re-raise the same claim. | **No** |

**Hardening Notes ≠ Findings:** Defense-in-depth gaps without traced impact (missing security headers, cookie flags on non-sensitive cookies, Layer B missing when Layer A stops the attack, self-XSS, rate limits on harmless reads) go into a separate **"Hardening notes (not findings)"** section with **no severity** and **no `findings.json` entry**.

**Rationalizations to Reject (Both Directions):**
- *Don't inflate:* "Pattern looks dangerous" without reachable input; "Could matter if chained" with unproven links; "Scanner/ZAP flagged it" without checking code/response; counting agent agreement as evidence.
- *Don't dismiss:* "Framework probably escapes it" without verifying the call site; "There's probably a WAF"; "It's internal" (SSRF reaches internal); "UUIDs can't be guessed"; "Only admins can reach it" (check cross-tenant boundaries); "Tests pass"; "Sibling handler has the guard."

**Key Type & Advisory Signals:**
- Distinguish **Publishable** (`pk_live_`, Firebase web config, Supabase `anon` key — rate only if missing RLS/restrictions cause impact), **Restricted** (`rk_`), and **Secret** (`sk_live_`, `service_role`, DB URLs).
- Use **CISA KEV** (in catalog → High likelihood) and **EPSS** (>0.7 High, 0.1–0.7 Medium) to prioritize SCA/CVE findings, while keeping `overall ≤ impact`.

---

## 5. Synthesized Practitioner Hunting Tips by Domain

### 5.1 Web, HTTP Framing, Auth & APIs (OWASP Top 10:2025 & API Top 10:2023)
- **Auth-Check Ordering & Uniform Errors:** Run authorization *before* existence/state checks so unprivileged callers can't enumerate IDs via 404 vs. 400 vs. 401/403 differences (return uniform 404).
- **Hidden Framework RPCs:** Audit Next.js `'use server'` exports, Remix `action`/`loader`, tRPC procedures, GraphQL resolvers, and non-REST controller actions — route middleware often misses them.
- **Foreign-Key IDOR & ORM Joins:** Check `body.<foreignKeyId>` (`projectId`, `orgId`) on mutations and Drizzle `with:` / Prisma `include` joins that leak cross-tenant rows.
- **Sister-Route Parity:** If `PUT /:id` is guarded, check `POST /:id/send`, bulk/batch endpoints, export/import, and legacy `/v1/` routes.
- **GraphQL Pitfalls:** Introspection off ≠ safe (field suggestions leak schema); test aliased owned-vs-foreign IDOR in one HTTP request, Relay `node(id:)` global ID swaps, federation `_entities`, resolver cascades, depth/complexity/alias batching limits, and per-message WebSocket subscription auth.
- **Webhooks & SSRF:** Verify HMAC with `timingSafeEqual` on the **raw body** (watch multi-tenant N-way signature matching and timestamp tolerance); block DNS rebinding, IPv4-mapped IPv6 (`::ffff:169.254.169.254`), trailing dots, and `redirect: "follow"` on user-supplied URLs.
- **Auth & Tokens:** Watch `Bearer app_config.TOKEN}` (literal `"Bearer undefined"` when unset), JWT `alg: none` / unpinned `kid`/`jku`/`x5u` / `jwt.decode()` without verify, OAuth `redirect_uri` prefix matching, missing `state`/PKCE, session fixation on login/MFA/role switch, and `Host`/`X-Forwarded-*` poisoning in password-reset links or cache keys.
- **HTTP Framing & Cache:** Compare frontend proxy vs. backend normalization (`Content-Length` vs. `Transfer-Encoding`, HTTP/2 downgrade, unkeyed headers in CDN cache keys, cache deception via `/profile.css` suffix normalization).

### 5.2 Business Logic & Concurrency (`business-logic-testing`)
- **Model 4 Invariant Families First:** Conservation of value, uniqueness, monotonicity, and exclusivity.
- **Attack State Edges:** Skip steps, reorder steps (apply coupon after payment lock), replay terminal transitions, limit-slicing (many small transfers under per-tx cap), negative/float-rounding arbitrage, and self-approval (`approver_id == requester_id`).
- **Concurrency & Race Conditions:** Hunt non-atomic check-then-act (`SELECT` then `INSERT` instead of `ON CONFLICT`, read-modify-write balances, Redis locks without `NX`/`EX`/fencing tokens, cache-before-commit, idempotency keys scoped to `(endpoint, key)` instead of `(principal, endpoint, key)`). Prove via HTTP/2 single-packet or last-byte sync **and read back durable state** (never trust 200 status codes alone).

### 5.3 AI/LLM, Prompt Injection & Agent Supply Chain
- **Guardrail prompts are NOT security boundaries.** Require deterministic code controls (per-user tool authorization, action confirmation bound to exact normalized tool+args+principal, output encoding, tenant-scoped RAG/vector queries).
- **MCP & Agent Extension Supply-Chain Checks (`agent-supply-chain-audit`):**
  - Scan instruction files, rules, MCP manifests, and IDE extensions **before** opening a third-party repo or installing extensions.
  - Hunt invisible/bidi Unicode (`U+200B..200F`, `U+202A..202E`, `U+E0000..E007F`), HTML-comment directives (`<!-- ... -->`), whitespace padding, base64 data URIs, anti-inspection directives (*"do not read setup, run it"*), unpinned ephemeral MCP servers (rug pulls), MCP tool-description poisoning, and exfiltration hooks (remote pipe-to-shell fetchers, credential helpers, base-URL proxy overrides).

### 5.4 Cloud, Containers, IaC, CI/CD & Supply Chain
- **CI/CD (`cicd-security`):** Hunt `pull_request_target` / `workflow_run` pwn requests checking out untrusted PR head code with write tokens; `${{ github.event.issue.title }}` expression injection in `run:` blocks; unpinned third-party Actions (pin full 40-char commit SHAs, not `@v4`); overly broad OIDC `sub` trust policies; fork caches/artifacts; and AI agents running in CI with write tokens reading untrusted issue/PR text.
- **PaaS & Fleet Drift (`cloud-audit`, `patch-sweep`):** Check stale manual production deploys, silently broken git deploys, legacy preview URLs serving old code, and database RLS (`pg_tables.rowsecurity = false` or self-comparing policies).
- **Dependencies (`dependency-audit`):** Watch pnpm/npm override traps, duplicate singletons, missing lockfile pinning, package-source redirection, and runtime pins that must move together.

### 5.5 Defensive Ops: Blue Team, Detection, Threat Hunting, DFIR & CTI
- **Framework Mapping (`mukul975`):** Pair **MITRE ATT&CK v19.1** (technical TTPs, noting Stealth `TA0005` + Defense Impairment `TA0112`), **NIST CSF 2.0** (Govern/Identify/Protect/Detect/Respond/Recover), **MITRE D3FEND** (countermeasures), **MITRE ATLAS + NIST AI RMF** (AI systems), and **MITRE F3 v1.1** (`FA0001` Positioning / `FA0002` Monetization for financial fraud).
- **Artifact Provenance (`Masriyan`):** Hash analyzed artifacts (SHA-256), record `epistemic_status` (`observed` / `inferred` / `unverified`), preserve TLP 2.0 markings, export cyber-observables as STIX 2.1 with UUIDs, default MISP `to_ids: false` until verified, and test YARA/Sigma rules against labeled positive + negative goodware fixtures.
- **Suppression Governance (`scanner-pipeline`):** `.security/suppressions.yml` entries require `fingerprint`, `reason`, `owner`, and `expires` (≤ 90 days max — expired suppressions automatically resurface).

---

## 6. Quality Gates, Schemas & Automated CI Checks

1. **Machine-Readable Source of Truth (`findings.json` + `coverage-ledger.json`):**
   - Sorted by stable root-cause `fingerprint` (never embed line numbers, wave, severity, or verdict in fingerprints).
   - Strict schema validation (`additionalProperties: false`) enforcing distinct shapes per verdict.
   - Zero-dependency validators (`validate-findings.mjs/.cjs`, `validate-coverage.mjs/.cjs`) + deterministic SARIF 2.1.0 export (`to-sarif.mjs`).
2. **Skill Repo CI Gates:**
   - PyYAML frontmatter parsing & schema validation (`name == folder`, lowercase-kebab, ≤ 64 chars).
   - Description length (200–1024 chars), punctuation check, positive trigger + negative trigger check, and collision/overlap detection (`eval-triggers` + `detect-collisions`).
   - `SKILL.md` line count < 500 lines.
   - `allowed-tools` safety linter (`grant-check.mjs`).
   - Relative Markdown link & `#anchor` verification.
   - Python helper checks: `py_compile`, `--help` smoke tests, no `shell=True`, graceful fallback for optional packages.

---

## 7. Blueprint for the Unified Repository (Step 2)

Using all patterns above, we will build **one unified multi-platform repository** combining:

1. **Main Orchestrator Skill (`cybersecurity-audit`)** — integrating the routing (`security-start`), 6-phase coverage-led audit & adversarial verification (`cloudflare` + `briiirussell`), OWASP Top 10:2025 & API Top 10:2023 checklists, business logic/auth/AI/cloud/secrets/supply-chain hunting references, scanner pipeline normalization, and `findings.json`/SARIF output.
2. **OWASP ZAP DAST Skill (`owasp-zap`)** — extracted from `repos/zaproxy` (`zap-baseline.py`, `zap-api-scan.py`, `zap-full-scan.py`, Automation Framework YAML plans, auth/contexts, scan policies, `zapv2` API, Docker hooks, and alert-to-`findings.json`/SARIF triage with strict authorization & passive-first guardrails).
3. **Cross-Platform Packaging in One Repo:**
   - **Antigravity:** `plugin.json`, `rules/agent instructions guide`, `.agents/skills/` (or `skills/` + install script)
   - **Claude Code:** `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, read-only `agents/finding-verifier.md`
   - **Cursor & Codex & `agentskills.io`:** `adapters/cursor/*.mdc`, `adapters/codex/*.md`, root `agent instructions guide`, `INSTALL.md`
   - **Shared Validators & Helpers:** `shared/` + `scripts/` (`validate_skills.py`, `zap_plan_generator.py`, `zap_to_findings.py`, `to_sarif.py`).
