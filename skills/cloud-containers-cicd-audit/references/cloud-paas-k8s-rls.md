# Cloud IAM, PaaS Drift, Docker/Kubernetes & Database RLS Checks

## 1. Cloud IAM & PaaS Deployment Drift
- **IAM & Network:** Wildcard `Action: "*"` / `Resource: "*"`, `iam:PassRole` + compute creation privesc, public S3/GCS buckets, `0.0.0.0/0` admin ports (22, 3389, 5432, 6379), IMDSv1 enabled on EC2 (`HttpTokens: optional`).
- **PaaS (Vercel / Netlify / Render / Railway / Fly):** Stale manual CLI prod deploys diverging from `main`, broken Git webhooks leaving prod unpatched, unauthenticated deploy-preview URLs connected to staging/prod APIs, `NEXT_PUBLIC_*` / `VITE_*` vars bundling server secrets.

## 2. Docker & Kubernetes Workload Hardening
- **Dockerfile:** Pin base image digests, use multi-stage builds, never pass secrets in `ARG`/`ENV`/`RUN`, exclude `.env`/`.git` in `.dockerignore`, run as non-root `USER`.
- **Kubernetes:** Enforce `securityContext` (`runAsNonRoot: true`, `allowPrivilegeEscalation: false`, `readOnlyRootFilesystem: true`, `capabilities.drop: ["ALL"]`), forbid `privileged: true` / `hostNetwork` / `hostPID` / Docker socket mounts, set `automountServiceAccountToken: false` where unneeded, avoid `ClusterRole` `*` verbs on `secrets`/`pods/exec`, and define default-deny `NetworkPolicy`.

## 3. Supabase / PostgreSQL Row-Level Security (RLS)
- Every table in exposed schemas (`public`) must have `ALTER TABLE ... ENABLE ROW LEVEL SECURITY;` (otherwise the public `anon` key reads/writes all rows!).
- Grep migrations for self-comparing tautologies (`(?i)\b([a-z_]+\.[a-z_]+)\s*=\s*\1\b`) and literal `USING (true)` on non-public tables; check `SECURITY DEFINER` functions missing `SET search_path = public`.
