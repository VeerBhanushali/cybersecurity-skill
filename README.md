# AegisSec Skills (`cybersecurity-skill`)

<div align="center">

### The Complete Open-Source Cybersecurity Audit Harness, OWASP ZAP DAST Suite, Emerging CVE Reachability & Novel Zero-Day Research Library for AI Agents

[![Skills](https://img.shields.io/badge/Modular_Skills-19-0ea5e9?style=for-the-badge)](https://github.com/VeerBhanushali/cybersecurity-skill)
[![Read-Only Agents](https://img.shields.io/badge/Adversarial_Agents-2-10b981?style=for-the-badge)](agents/)
[![OWASP ZAP](https://img.shields.io/badge/OWASP_ZAP-Baseline_%7C_API_%7C_AF_%7C_Active-f59e0b?style=for-the-badge)](skills/zap-baseline-passive/SKILL.md)
[![Platforms](https://img.shields.io/badge/Antigravity_%7C_Claude_Code_%7C_Cursor_%7C_Codex-8b5cf6?style=for-the-badge)](INSTALL.md)
[![License: MIT](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)

**19 modular skills · 2 read-only verifier & critic agents · OWASP Top 10:2025 & API Top 10:2023 · OWASP ZAP Automation Framework · New CVE & 0-Day Variant Hunting · SARIF 2.1.0**

[Quick Install](INSTALL.md) · [Architecture](#architecture) · [19-Skill Catalog](#19-skill-catalog) · [OWASP ZAP DAST](#owasp-zap-dast-suite) · [CVE & 0-Day Research](#novel-bug--emerging-cve-research) · [FAQ (AEO / LLMO)](#frequently-asked-questions) · [llms.txt](llms.txt)

</div>

---

> **Authorized & Defensive Use Only:** Built strictly for defensive code auditing, authorized staging/local DAST scanning, CVE reachability analysis, and coordinated remediation. See [SECURITY.md](SECURITY.md).

## What Is `cybersecurity-skill` (AegisSec Skills)?

**`cybersecurity-skill`** is an open-source, cross-platform cybersecurity skill suite (`agentskills.io`-compatible) for **Antigravity**, **Claude Code**, **Cursor**, **OpenAI Codex CLI**, **GitHub Copilot**, and **Gemini CLI**. Instead of generic one-shot prompts that hallucinate findings, it provides **19 specialized sub-skills** with structured substeps, deterministic coverage tracking (`coverage-ledger.json`), adversarial candidate verification (`finding-verifier`), full **OWASP ZAP DAST** automation, and **emerging CVE + novel vulnerability research**.

### Why Teams & Security Engineers Choose It
- **Zero-Hallucination 3-Verdict Gate:** Every candidate passes an independent read-only `finding-verifier` refutation check and closes as `confirmed`, `needs_validation` (with concrete blockers and validation steps, never a fake severity), or `rejected`. Missing security headers and cookie flags are separated into **Hardening Notes**.
- **Deterministic Coverage Ledger:** Phase 1 reconnaissance maps principals, trust boundaries, hidden RPCs (`'use server'`, GraphQL, tRPC), and sinks into RFC 3986 `coverage-ledger.json` before hunting, audited by `coverage-critic`.
- **Complete OWASP ZAP DAST Automation:** Covers passive `zap-baseline.py`, OpenAPI/GraphQL/SOAP `zap-api-scan.py -S`, secret-free Automation Framework YAML plans (`zap.sh -cmd -autorun`), OAuth2/JSON/Browser auth, `zapv2` daemon hooks, and ZAP JSON → validated `findings.json` + SARIF 2.1.0.
- **New CVEs + Unknown Bug Hunting:** Combines OSV/NVD/GHSA/CISA KEV/EPSS reachability tracing with first-principles parser-differential hunting, custom tested Semgrep variant sweeps, and sandboxed fuzzing harnesses.
- **Ready for Search & AI Discovery:** Ships with [llms.txt](llms.txt), machine-readable [index.json](index.json), Cursor `.mdc` rules, Codex `.md` adapters, and Claude/Antigravity plugin manifests.

---

## Architecture

```mermaid
flowchart LR
    A["security-start (<=3 Questions)"] --> B["security-recon-coverage (architecture.md + coverage-ledger.json)"]
    B --> C["security-audit-harness (Isolated Hunting Waves + coverage-critic)"]
    C --> D["AppSec & OWASP: Web 2025 / API 2023 / Auth / Client / Business Logic"]
    C --> E["OWASP ZAP DAST: Baseline / API / Auth YAML / Daemon & Triage"]
    C --> F["Zero-Day & CVE: novel-vuln-and-cve-research / AI-MCP / Cloud / Native / DFIR"]
    D & E & F --> G["finding-verification-triage (finding-verifier Refutation Pass)"]
    G --> H["Validated findings.json + SARIF 2.1.0 + REPORT.md"]
```

---

## Quick Start

### Clone & Verify Locally
```bash
download repository from GitHub https://github.com/VeerBhanushali/cybersecurity-skill.git
cd cybersecurity-skill
validate_repo helper (on cross-platform-tools branch)
```

### Install for Your AI Agent
- **Antigravity:** Copy `skills/*` into `.agents/skills/` (workspace) or `your Antigravity plugins directory/cybersecurity-skill/` (global).
- **Claude Code Marketplace:** Run `/plugin marketplace add VeerBhanushali/cybersecurity-skill` then `/plugin install cybersecurity-skill@aegis-sec-skills` (or copy `skills/*` & `agents/*.md` manually).
- **Cursor:** Copy `adapters/cursor/*.mdc` into `.cursor/rules/`.
- **OpenAI Codex CLI:** Copy `skills/*` into `your Codex skills directory/` alongside `agent instructions guide`.

Full instructions: [INSTALL.md](INSTALL.md).

---

## 19-Skill Catalog

### 1. Audit Harness, Routing & Verification (4 Skills)
| Skill | Key Capabilities |
|---|---|
| [`security-start`](skills/security-start/SKILL.md) | Stack discovery + ≤3-question router picking the best 1–3 sub-skills |
| [`security-recon-coverage`](skills/security-recon-coverage/SKILL.md) | Phase 1 parallel recon, `architecture.md`, white-box↔black-box Target Map, & `coverage-ledger.json` |
| [`security-audit-harness`](skills/security-audit-harness/SKILL.md) | Phase 2 isolated hunting waves, OS sandbox rules, Wildcard/Obvious passes, & `coverage-critic` |
| [`finding-verification-triage`](skills/finding-verification-triage/SKILL.md) | Phases 3–6 `finding-verifier` refutation, `overall <= impact` calibration, `findings.json`, & SARIF 2.1.0 |

### 2. OWASP & Application Security (5 Skills)
| Skill | Key Capabilities |
|---|---|
| [`owasp-web-audit`](skills/owasp-web-audit/SKILL.md) | OWASP Top 10:2025 (`A01`–`A10`), auth-check ordering, FK IDOR, `'use server'`/tRPC RPCs, PR diff mode |
| [`owasp-api-graphql-audit`](skills/owasp-api-graphql-audit/SKILL.md) | OWASP API Top 10:2023 (BOLA, BFLA, BOPLA), GraphQL resolver/alias/federation attacks, webhook HMACs |
| [`web-protocol-auth-audit`](skills/web-protocol-auth-audit/SKILL.md) | HTTP request desync, web cache poisoning/deception, CSRF, JWT, OAuth/OIDC, SAML, MFA/passkeys, mTLS |
| [`client-side-mobile-ipc-audit`](skills/client-side-mobile-ipc-audit/SKILL.md) | DOM XSS, `postMessage`, prototype pollution, MV3 extensions, OWASP MASVS mobile, Electron & local IPC |
| [`business-logic-race-testing`](skills/business-logic-race-testing/SKILL.md) | 4 invariant families, state-machine abuse, float/FX arbitrage, HTTP/2 single-packet TOCTOU races |

### 3. OWASP ZAP DAST Suite (4 Skills)
| Skill | Key Capabilities |
|---|---|
| [`zap-baseline-passive`](skills/zap-baseline-passive/SKILL.md) | Safe passive `zap-baseline.py` (the official OWASP ZAP image (see https://www.zaproxy.org/docs/docker/about/)), Client/Ajax SPA spiders, `rules.tsv`, CI gates |
| [`zap-api-dast`](skills/zap-api-dast/SKILL.md) | `zap-api-scan.py` for OpenAPI, GraphQL & SOAP (`-S` safe mode, `-O` host override, `API-Minimal.policy`) |
| [`zap-automation-auth`](skills/zap-automation-auth/SKILL.md) | Automation Framework YAML plans (`zap.sh -cmd -autorun`), JSON/OAuth2/Browser auth (`YOUR_ZAP_SECRET_CONFIG`) & stats gates |
| [`zap-active-daemon-triage`](skills/zap-active-daemon-triage/SKILL.md) | Guarded `zap-full-scan.py`, `zapv2` daemon, `--hook` callbacks, & ZAP JSON → `findings.json` + SARIF 2.1.0 |

### 4. Novel Zero-Day / CVE Research & Specialist Domains (6 Skills)
| Skill | Key Capabilities |
|---|---|
| [`novel-vuln-and-cve-research`](skills/novel-vuln-and-cve-research/SKILL.md) | Emerging CVE call-graph reachability (OSV/NVD/KEV/EPSS) + unknown bug hunting (parser diffs, Semgrep variants, fuzzing) |
| [`ai-llm-mcp-security`](skills/ai-llm-mcp-security/SKILL.md) | RAG/memory poisoning, confused-deputy tools, MCP trust, plus offline Unicode/comment/hook extension scanner |
| [`cloud-containers-cicd-audit`](skills/cloud-containers-cicd-audit/SKILL.md) | GitHub Actions (`pull_request_target`, SHA pinning, OIDC), Docker/K8s, PaaS drift, & Postgres/Supabase RLS |
| [`secrets-deps-scanner-pipeline`](skills/secrets-deps-scanner-pipeline/SKILL.md) | `gitleaks`, `semgrep`, `osv-scanner`, `trivy`, `checkov`, key authority triage, & 90-day `.security/suppressions.yml` |
| [`native-memory-protocols-dos`](skills/native-memory-protocols-dos/SKILL.md) | C/C++/Rust `unsafe`/FFI, `libFuzzer`/`cargo-fuzz`, gRPC/queues, ReDoS, & multi-tenant data lifecycle |
| [`blue-team-dfir-cti-purple`](skills/blue-team-dfir-cti-purple/SKILL.md) | PICERL IR, no-SIEM log watch, static malware/STIX 2.1 provenance, Sigma/YARA QA, ATT&CK/CSF/D3FEND/ATLAS/F3 |

---

## Frequently Asked Questions

### How do I run an OWASP ZAP scan safely with an AI coding agent?
Start with `zap-baseline-passive` (passive HTTP analysis only) or `zap-api-dast` with `-S` (safe mode) and `-O` (override OpenAPI host to staging/local). Generate a secret-free Automation Framework YAML plan with `python `zap_plan_generator` helper (on `cross-platform-tools` branch), then convert the JSON report using `python `zap_to_findings` helper (on `cross-platform-tools` branch) so missing security headers become Hardening Notes instead of false-positive High/Medium alerts.

### How does this skill find new CVEs and previously unknown bugs?
The `novel-vuln-and-cve-research` skill separates noisy dependency alerts from real risk by checking OSV/NVD/GHSA/CISA KEV/EPSS advisories and tracing upstream patch diffs to live call sites in your repository. To uncover previously unknown bugs, it guides first-principles parser-differential analysis, cross-component assumption audits, custom tested Semgrep variant sweeps, and sandboxed fuzzing (`libFuzzer`, `cargo-fuzz`, Go fuzz, `Hypothesis`).

### Which AI coding agents and IDEs are supported?
Every skill follows the open `agentskills.io` `SKILL.md` standard and ships with native plugin manifests and generated adapters for **Antigravity**, **Claude Code**, **Cursor** (`.mdc`), **OpenAI Codex CLI**, **GitHub Copilot**, and **Gemini CLI**.

### Recommended GitHub Repository Topics (SEO / Discoverability)
`cybersecurity` · `owasp-zap` · `owasp-top-10` · `application-security` · `devsecops` · `dast` · `sast` · `sarif` · `claude-code-skills` · `antigravity-skills` · `ai-agents` · `cve-research` · `vulnerability-scanner` · `mcp-security` · `mitre-attack`

---

## License

Released under the [MIT License](LICENSE).
