# Installation Guide (Antigravity, Claude Code, Cursor, Codex & agentskills.io)

## 1. Antigravity

**Workspace-level:** Copy all 19 skills into `.agents/skills/` (or mount the repo under `~/.gemini/config/plugins/cybersecurity-skill/`):
```bash
mkdir -p .agents/skills
cp -r skills/* .agents/skills/
```

**Global:** Copy into `~/.gemini/config/plugins/cybersecurity-skill/` (or `~/.gemini/config/skills/`).

## 2. Claude Code (Marketplace Plugin or Manual)

**Plugin Marketplace Install (Recommended):**
```text
/plugin marketplace add VeerBhanushali/cybersecurity-skill
/plugin install cybersecurity-skill@aegis-sec-skills
```

**Project or Global Skills + Read-Only Agents (Manual):**
```bash
mkdir -p ~/.claude/skills ~/.claude/agents
cp -r skills/* ~/.claude/skills/
cp agents/*.md ~/.claude/agents/
```

## 3. Cursor

Copy all 19 generated `.mdc` adapters into `.cursor/rules/`:
```bash
mkdir -p .cursor/rules
cp adapters/cursor/*.mdc .cursor/rules/
```

## 4. OpenAI Codex CLI

Copy `AGENTS.md` and all 19 skills into `~/.codex/skills/` (or use `adapters/codex/*.md`):
```bash
mkdir -p ~/.codex/skills
cp -r skills/* ~/.codex/skills/
```
