# Installation Guide (Antigravity, Claude Code, Cursor, Codex & agentskills.io)

## 1. Antigravity

**Workspace-level:** Copy all 18 skills into `.agents/skills/` (or mount the repo under `.agents/plugins/cybersecurity-zap-skills/`):
```bash
mkdir -p .agents/skills
cp -r skills/* .agents/skills/
```

**Global:** Copy into `~/.gemini/config/plugins/cybersecurity-zap-skills/` (or `~/.gemini/config/skills/`).

## 2. Claude Code

**Project or Global Skills + Read-Only Agents:**
```bash
mkdir -p ~/.claude/skills ~/.claude/agents
cp -r skills/* ~/.claude/skills/
cp agents/*.md ~/.claude/agents/
```

**Plugin Install:** Point Claude Code at `.claude-plugin/marketplace.json` or the repository root.

## 3. Cursor

Copy all 18 generated `.mdc` adapters into `.cursor/rules/`:
```bash
mkdir -p .cursor/rules
cp adapters/cursor/*.mdc .cursor/rules/
```

## 4. OpenAI Codex CLI

Copy `AGENTS.md` and all 18 skills into `~/.codex/skills/` (or use `adapters/codex/*.md`):
```bash
mkdir -p ~/.codex/skills
cp -r skills/* ~/.codex/skills/
```
