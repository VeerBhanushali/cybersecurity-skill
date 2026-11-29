# Incident Response, DFIR Provenance, Log Watch & Detection QA

## 1. PICERL Incident Triage & Evidence Provenance
- **Containment first:** Revoke compromised sessions/OAuth grants/IAM keys, block attacker IPs/tokens, snapshot affected disks/logs before destructive cleanup.
- **Evidence Contract (`shared/evidence.schema.json`):** Record `sha256`, `source`, `collected_at`, `producer`, `mode` (`offline` | `passive` | `authorized-active` | `simulation`), `epistemic_status` (`observed` | `inferred` | `unverified`), `maliciousness` (`unknown` | `benign` | `malicious`), and `validation`.
- **CTI / STIX 2.1:** Defang indicators in prose (`hxxps://`, `[.]`), preserve URL path/query case, preserve TLP 2.0 markings, emit STIX 2.1 cyber-observables with UUIDs, and keep MISP `to_ids: false` until verified.

## 2. Starter No-SIEM Log-Watch Detections
Monitor existing CloudTrail, GitHub Audit, Vercel/Nginx, Supabase, Sentry, and Stripe logs for:
- Unexpected new admin/owner role grants or OAuth app authorizations
- New API key / personal access token creation outside normal hours
- Repeated `.env` / `.git` / `/actuator` probing or credential-stuffing 401 bursts
- Invalid webhook signature spikes or sudden bulk CSV/JSON export volume spikes
- AWS CloudTrail root usage, IAM policy creation, or KMS key deletion schedules

## 3. Detection Engineering, PEAK Hunting & Purple Team QA
- **PEAK Threat Hunting:** Baseline, Hypothesis-driven, and Model-assisted hunts; every hunt produces either a validated rule, a documented dead-end, or a logged visibility gap.
- **Rule QA Gate:** Every Sigma, YARA, or Suricata rule stays **unverified** until tested against labeled positive (attack) and negative (goodware/benign) fixtures; track MTTD and false-positive rate in purple-team exercises.
