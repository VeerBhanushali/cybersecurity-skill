# `ZAP baseline workflow` Flags, Spider Modes, Rules TSV & CI Gates

## 1. Key CLI Flags (`official OWASP ZAP ZAP baseline workflow`)
- `-t <target>`: Full target URL including scheme (`https://...`)
- `-m <mins>`: Spider duration in minutes (default `1`)
- `-j`: Enable modern JS spider (`--client-spider` by default; pass `--ajax-spider` for headless browser Ajax spider)
- `-c <file>` / `-u <url>` / `-g <gen_file>`: Load or generate TSV rule config (`IGNORE`, `INFO`, `WARN`, `FAIL`, or `<id>\tOUTOFSCOPE\t<regex>`)
- `-J <json>` / `-r <html>` / `-w <md>` / `-x <xml>`: Report files written inside `/zap/wrk/`
- `-a`: Include alpha passive scan rules
- `-I`: Ignore warnings for exit code (exit `0` on `WARN`, `1` on `FAIL`)
- `-T <mins>` / `-D <secs>`: Max passive scan wait timeout / pre-passive-scan delay
- `--auto` (default) / `--autooff` / `--plan-only`: Automation Framework execution or YAML preview
- `-n <context>` & `-U <user>`: Load authentication context & user (prefer `zap-automation-auth` for modern YAML auth)

## 2. Exit Codes
`0` = Success | `1` = ≥1 `FAIL` | `2` = ≥1 `WARN` (unless `-I`) | `3` = Operational/arg failure (e.g., `/zap/wrk` not mounted when file flags are passed).

## 3. Hardened CI/CD Workflow Snippet
- Always pin GitHub Actions to full 40-char commit SHAs and container images by digest in production pipelines.
- Verify crawled URL count > 0 in job logs so a misconfigured network/DNS target doesn't silently pass with 0 alerts.
