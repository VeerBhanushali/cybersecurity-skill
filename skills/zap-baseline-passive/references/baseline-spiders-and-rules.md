# `ZAP baseline workflow` Flags, Spider Modes, Rules TSV & CI Gates

## 1. Key CLI Flags (`official OWASP ZAP ZAP baseline workflow`)
- Target URL option: pass full staging target URL including HTTPS scheme and authorized hostname
- Duration cap: spider duration in minutes (default `1`)
- Modern JS spider option: enable Client spider (`--client-spider` default) or `--ajax-spider` for headless browser Ajax spider
- Rule config option: load or generate rule config (`IGNORE`, `INFO`, `WARN`, `FAIL`, or `OUTOFSCOPE` regex)
- Report output flags: write JSON, HTML, Markdown, or XML inside local working directory
- `-a`: Include alpha passive scan rules
- `-I`: Ignore warnings for exit code (exit `0` on `WARN`, `1` on `FAIL`)
- `-T <mins>` / `-D <secs>`: Max passive scan wait timeout / pre-passive-scan delay
- `--auto` (default) / `--autooff` / `--plan-only`: Automation Framework execution or YAML preview
- Authenticated context option: load staging test context via `zap-automation-auth` YAML plans

## 2. Exit Codes
`0` = Success | `1` = ≥1 `FAIL` | `2` = ≥1 `WARN` (unless `-I`) | `3` = Operational/arg failure (e.g., `/zap/wrk` not mounted when file flags are passed).

## 3. Hardened CI/CD Workflow Snippet
- Always pin GitHub Actions to full 40-char commit SHAs and container images by digest in production pipelines.
- Verify crawled URL count > 0 in job logs so a misconfigured network/DNS target doesn't silently pass with 0 alerts.
