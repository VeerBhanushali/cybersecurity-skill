---
name: cloud-containers-cicd-audit
description: "Audit cloud infrastructure (AWS/GCP/Azure IAM, Terraform/IaC, Vercel/Netlify/Render/Fly PaaS deploy drift, Supabase/Postgres RLS), Dockerfiles and Kubernetes manifests (RBAC, PodSecurity, NetworkPolicy), and CI/CD pipelines (GitHub Actions pull_request_target pwn requests, expression injection, SHA pinning, OIDC trust). Use when asked to 'audit cloud/Terraform/IAM,' 'review Dockerfile or Kubernetes security,' 'check Supabase RLS,' or 'audit GitHub Actions / CI/CD workflows.' Do not use for application-layer SQLi/XSS — use owasp-web-audit."
allowed-tools: Read, Grep, Glob
---

# Cloud, Containers, PaaS, Database RLS & CI/CD Security Audit

Audits cloud IAM/IaC, PaaS deployment drift, Postgres/Supabase Row-Level Security, Docker/Kubernetes workloads, and CI/CD pipelines (GitHub Actions, GitLab CI, CircleCI).

Cross-references: `secrets-deps-scanner-pipeline` (`trivy`, `checkov`, secret rotation, fleet `patch-sweep`), `ai-llm-mcp-security` (AI agents running inside CI workflows), `finding-verification-triage`.

## When to use

- Reviewing Terraform, CloudFormation, Pulumi, `Dockerfile`, `docker-compose.yml`, Helm/Kubernetes manifests, or Supabase `migrations/`
- Auditing `.github/workflows/*.yml` or GitLab/CircleCI configs for pipeline takeover and supply-chain leaks
- Checking PaaS projects (Vercel, Netlify, Heroku, Render, Railway, Fly) for stale manual deploys or exposed previews

**Not for:** Application business logic or HTTP route BOLA → use `owasp-api-graphql-audit` or `business-logic-race-testing`.

## Authorization

- Read-only review of repo IaC, container, SQL migration, and CI workflow files. Any live cloud CLI query (`aws`, `gcloud`, `az`, `kubectl`, `supabase`) must use read-only `describe`/`list` calls only after explicit user approval.

## Workflow

### Substep 1 — Audit CI/CD Workflows & Release Trust
Walk [references/cicd-actions-security.md](references/cicd-actions-security.md) across every `.github/workflows/*.yml`:
- `pull_request_target` / `workflow_run` checking out untrusted PR head code
- `${{ github.event.* }}` shell expression injection inside `run:` blocks
- Missing top-level `permissions: contents: read`, unpinned Action tags (`@v4` instead of 40-char SHA), overly broad cloud OIDC `sub` claims, fork cache/artifact poisoning, and AI CI bots reading untrusted issue text with write tokens.

### Substep 2 — Audit Containers, Kubernetes & IaC
Walk [references/cloud-paas-k8s-rls.md](references/cloud-paas-k8s-rls.md): non-root `USER`, `@sha256` base image digests, K8s `runAsNonRoot`/`allowPrivilegeEscalation: false`/`capabilities.drop: ["ALL"]`/`NetworkPolicy`/RBAC wildcards, and public S3/GCS/SG/IAM `*` policies.

### Substep 3 — Check PaaS Drift & Database RLS
Check PaaS configs for stale manual production deploys, public preview environments, and Postgres/Supabase migrations for public tables missing `ENABLE ROW LEVEL SECURITY` or tautological `USING (t.id = t.id)` / `USING (true)` policies.

### Substep 4 — Verify Blast Radius & Record Findings
Trace who can reach the misconfiguration and what authority/data they gain (`finding-verification-triage`), separating hardening nits (e.g., missing `HEALTHCHECK`) from exploitable boundary failures.

## Output Format

Validated `findings.json` + Markdown report grouped by CI/CD, Cloud/PaaS, Containers/K8s, and Database RLS.

## Boundaries

- Never run `terraform apply`, `kubectl apply/delete`, `gh workflow run`, or cloud state-mutating commands.

## References

- [references/cicd-actions-security.md](references/cicd-actions-security.md) — GitHub Actions / GitLab CI pwn-request, injection, SHA-pinning, OIDC, and CI-agent checks
- [references/cloud-paas-k8s-rls.md](references/cloud-paas-k8s-rls.md) — Cloud IAM, PaaS drift, Docker/K8s hardening, and Postgres/Supabase RLS checks
