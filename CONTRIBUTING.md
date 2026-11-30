# Contributing to AegisSec Skills

1. **Skill Quality Rules:**
   - Keep `SKILL.md` strictly under **500 lines**; move deep checklists and templates into `references/` and `assets/`.
   - Write `description` between **200–1024 characters**, ending in punctuation, including both `Use when ...` triggers and a `Do not use for ...` negative trigger.
   - Never pre-approve unscoped `Bash`, `WebFetch`, write verbs, or active network scanners in `allowed-tools`.
   - Include `## When to use`, `## Authorization`, `## Workflow`, `## Output Format`, `## Boundaries`, and `## References`.
2. **Shared Assets:** Edit canonical schemas and Python helpers inside `shared/`, then run `build_repo helper (on cross-platform-tools branch)` to propagate updates and regenerate Cursor/Codex adapters.
3. **Verification:** Every pull request must pass `validate_repo helper (on cross-platform-tools branch)` with zero errors.
