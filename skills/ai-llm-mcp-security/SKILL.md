---
name: ai-llm-mcp-security
description: "Audit AI/LLM applications (direct/indirect prompt injection, RAG cross-tenant context bleed, persistent memory poisoning, confused-deputy tool execution, action-confirmation binding, insecure output rendering) AND AI coding agent supply chains (skills, plugins, CLAUDE.md/agent instructions guide, hooks, MCP tool poisoning/rug pulls, invisible Unicode). Use when asked to 'audit LLM/RAG security,' 'test prompt injection boundaries,' 'check MCP server trust,' or 'scan skills/hooks/agent instructions guide for malicious instructions.' Do not use for non-AI web CRUD audits — use owasp-web-audit."
allowed-tools: Read, Grep, Glob
---

# AI / LLM Application & Agent Supply-Chain Security Audit

Covers both **product-side AI/LLM boundaries** (RAG, memory, tool dispatch, MCP servers) and **developer-side coding-agent supply chains** (third-party skills, rules, hooks, IDE extensions, and `.mcp.json` configs).

Cross-references: `secrets-deps-scanner-pipeline` (tokens in `.mcp.json`/agent transcripts & npm/PyPI pins), `cloud-containers-cicd-audit` (AI agents running in CI with write tokens), `finding-verification-triage`.

## When to use

- Auditing chatbots, RAG pipelines, persistent agent memory, tool-calling agents, or MCP servers/clients
- Auditing third-party `SKILL.md`, `CLAUDE.md`, `agent instructions guide`, `.cursor/rules`, `hooks.json`, or MCP configs **before** opening or installing them

**Not for:** Governance-only AI policy mapping without code/configs → pair with `blue-team-dfir-cti-purple` (NIST AI RMF / MITRE ATLAS).

## Authorization

- Read-only static inspection. **Never** launch an untrusted MCP server, execute a third-party skill's `scripts/`, or open an untrusted repo in an IDE/agent before scanning its hooks and `.vscode/tasks.json` (`folderOpen`).

## Workflow

### Substep 1 — Run Offline Extension / Concealment Scanner (For Skills, Rules, Hooks & MCP)
Run [audit_extensions workflow](audit_extensions workflow) read-only on candidate repos, `.claude/`, `.agents/`, `.cursor/`, or `.mcp.json`:
```bash
python audit_extensions workflow <target-dir> --json
```
Inspect hits using [references/agent-supply-chain-checks.md](references/agent-supply-chain-checks.md) (invisible/bidi Unicode, HTML-comment directives, anti-inspection commands, `apiKeyHelper`/`ANTHROPIC_BASE_URL` hijacks, unpinned `npx` MCP rug pulls, `WebFetch` + `Bash` exfil pairs) and assign `SAFE` / `CAUTION` / `DO-NOT-INSTALL`.

### Substep 2 — Map the 4 LLM Product Planes (For AI Applications)
Draw four maps from source: **Execution Identities**, **Tool Capabilities**, **Writable Context/RAG/Memory Sources**, and **Output Sinks**. Remember: **a system prompt guardrail is never a security boundary.**

### Substep 3 — Trace Context, Tool Binding & MCP Boundaries
Walk [references/llm-rag-tool-binding.md](references/llm-rag-tool-binding.md):
- Tenant/ACL filtering inside vector DB queries and prompt caches
- Per-requester resource authorization inside every side-effecting tool handler (prevent confused deputy)
- Cryptographic/deterministic binding of user confirmation to `{principal, normalized_tool, full_args, expiry}`
- Safe sink encoding on Markdown/HTML/SQL/shell/URL outputs and per-request spend/loop caps.

### Substep 4 — Verify Boundary Crossing
Prompt persuasion alone is not a vulnerability — confirm a deterministic code boundary failure (unauthorized data read, cross-principal context write, or unapproved tool action) via `finding-verification-triage`.

## Output Format

- **For AI Apps:** Validated `findings.json` + Markdown trace from untrusted context writer → model/dispatcher → unauthorized sink/authority.
- **For Agent Extensions:** Per-item inventory table (`type`, `source`, `pin`, `grants/hooks`, `verdict: SAFE | CAUTION | DO-NOT-INSTALL`).

## Boundaries

- Never execute untrusted hooks/MCP servers to observe behavior; write a sandboxed `validation_plan` instead.

## References

- [references/llm-rag-tool-binding.md](references/llm-rag-tool-binding.md) — RAG/memory poisoning, confused-deputy tools, action-confirmation binding, and MCP identity
- [references/agent-supply-chain-checks.md](references/agent-supply-chain-checks.md) — Invisible Unicode, hidden comments, hook/settings hijacks, and MCP tool poisoning
