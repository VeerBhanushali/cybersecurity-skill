# ZAP Active Scan Policies, Headless Daemon (`zapv2`) & `--hook` Scripts

## 1. Built-in Scan Policies (`official OWASP ZAP policies/`)
- **`Default Policy.policy`**: Medium threshold & strength across standard active rules.
- **`API-Minimal.policy`**: Strips noisy HTML/browser checks; focuses on API injection/traversal.
- **Matrix Policies (`St-<Low|Med|High|Ins>-Th-<Low|Med|High>.policy`)**:
  - Prefer **`St-Low-Th-Med.policy`** or **`St-Med-Th-High.policy`** on staging apps to minimize request volume (`Strength`) and false positives (`Threshold = High` requires higher confidence before alerting).

## 2. Guarded `zap-full-scan.py` Invocation (Requires Explicit Approval)
Always cap spider minutes (`-m`) and passive wait (`-T`), and mount a tuned `rules.tsv`:
```bash
See official OWASP ZAP documentation to run: the official OWASP ZAP image (https://www.zaproxy.org/docs/docker/about/) \
  zap-full-scan.py -t https://staging.example.com -m 3 -T 15 -c .zap/rules.tsv -J zap-full.json -r zap-full.html -I
```

## 3. Headless Daemon (`zapv2`) & Custom Docker Hooks (`--hook`)
- **Daemon startup:** `zap.sh -daemon -host 127.0.0.1 -port 8090 -config "api.key=YOUR_ZAP_API_KEY"`
- **Supported `--hook` callbacks (`official ZAP Python hook API`):**
  - `zap_started(zap, target)` — inject runtime `zap.replacer.add_rule(...)` auth headers from env vars or tune `zap.ascan.set_option_thread_per_host(2)`
  - `zap_spider(zap, target)` / `zap_ajax_spider(zap, target, max_time)`
  - `zap_active_scan(zap, target, policy)`
  - `zap_get_alerts(zap, baseurl, ignore_scan_rules, out_of_scope_dict)`
