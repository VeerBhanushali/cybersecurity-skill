# Six-Framework Mapping & Compliance Crosswalk

Only attach framework IDs verified as real and relevant to the artifact (omit rather than guess):

| Framework | Scope & Key Structure |
|---|---|
| **MITRE ATT&CK v19.1** | Enterprise / Mobile / ICS tactics & techniques (note v19.1 split Defense Evasion into **Stealth `TA0005`** and **Defense Impairment `TA0112`**) |
| **NIST CSF 2.0** | 6 Functions: **Govern (`GV`)**, **Identify (`ID`)**, **Protect (`PR`)**, **Detect (`DE`)**, **Respond (`RS`)**, **Recover (`RC`)** |
| **MITRE D3FEND** | Defensive countermeasures (`D3-*`) mapped directly against ATT&CK TTPs |
| **MITRE ATLAS + NIST AI RMF** | Adversarial ML/LLM techniques (`AML.T*`) paired with AI RMF lifecycle governance (`Govern / Map / Measure / Manage`) |
| **MITRE F3 v1.1 (Fight Fraud)** | Fraud-specific tactics **Positioning (`FA0001`)** and **Monetization (`FA0002`)** with `F1XXX` IDs alongside reused `T1XXX` ATT&CK IDs |

## Compliance & Privacy Quick Anchors (Evidence-First)
- **SOC 2 / ISO 27001 / NIST 800-53:** Map each control to inquiry/observation/inspection/reperformance evidence and hand technical checks to the owning skill (`owasp-web-audit`, `cloud-containers-cicd-audit`).
- **Privacy (GDPR / CCPA):** Verify data minimization, consent gates, DSAR deletion fan-out across all vendors/backups, and retention limits.
- **PCI DSS v4.0.1 / HIPAA:** Determine Cardholder Data / ePHI scope boundary first (segmentation, encryption-at-rest/transit, BAA chain, 60-day breach clock, MFA/logging).
