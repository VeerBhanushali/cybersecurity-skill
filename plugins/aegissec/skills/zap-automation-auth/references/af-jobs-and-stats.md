# ZAP Automation Framework Jobs & Stats Gates

## 1. Standard Job Execution Order
1. `passiveScan-config` (`maxAlertsPerRule: 10`, `scanOnlyInScope: true`; enable `10111`, `10112`, `10113` when using `autodetect` auth/session)
2. `requestor` (probe authenticated `/api/me` endpoint as `user` to verify login before crawling)
3. `openapi` / `graphql` / `soap` / `spider` / `spiderAjax` / `spiderClient`
4. `passiveScan-wait` (`maxDuration: 5`)
5. `activeScan` *(only when Tier-3 active testing is explicitly approved)*
6. `alertFilter` (targeted false-positive risk overrides by `ruleId` + `url` regex)
7. `report` (`traditional-json`, `traditional-html`, `sarif-json`) + `outputSummary`

## 2. Essential Inline `tests:` Assertions
Attach `tests:` to jobs so broken auth or empty crawls fail loudly (`onFail: "ERROR"`):
- `stats.auth.success >= 1`
- `stats.auth.state.loggedin >= 1`
- `openapi.urls.added >= 1` / `spider.urls.added >= 5` / `spiderAjax.urls.added >= 5`
