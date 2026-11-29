# Security Policy & Authorized Use

## Authorized & Defensive Use Only

All skills, playbooks, OWASP ZAP templates, and research helpers in this repository are strictly intended for **defensive security auditing, vulnerability remediation, authorized penetration testing, and security education** on systems you own or have **explicit written authorization** to test.

- Never run `zap-*` live scanners or active tests against third-party, shared, or unowned domains.
- Never paste live passwords, API keys, JWTs, or session cookies into prompts, YAML plans, or reports.
- Never weaponize novel vulnerability discoveries; use findings solely to patch defects, add regression tests, and perform coordinated vulnerability disclosure (CVD).

## Reporting Vulnerabilities in This Repository

If you discover a security flaw in any helper script, schema validator, or skill instruction (such as unsafe tool pre-approvals or prompt-injection hazards), please report it privately to the repository maintainers with reproduction steps before public disclosure.
