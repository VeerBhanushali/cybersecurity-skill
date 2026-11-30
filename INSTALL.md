# Installation Guide

## 1. Claude Code Plugin Marketplace (Recommended)

In Claude Code, run:
- `/plugin marketplace add VeerBhanushali/cybersecurity-skill`
- `/plugin install cybersecurity-skill@aegis-sec-skills`

Or follow the official Claude Code plugin documentation at https://code.claude.com/docs/en/plugins.

## 2. Antigravity, Cursor, Codex & Local Python Utilities

The `main` branch ships pure Markdown skills, JSON schemas, and YAML plans so it passes Anthropic's Community Plugin Directory checks with zero restricted script files.

For optional local Python helpers (`zap_to_findings.py`, `validate_repo.py`), Cursor `.mdc` rules, and Codex guides, switch to the companion branch:
https://github.com/VeerBhanushali/cybersecurity-skill/tree/cross-platform-tools
