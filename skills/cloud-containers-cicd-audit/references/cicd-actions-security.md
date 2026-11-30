# CI/CD Pipeline Security Checklist (GitHub Actions, GitLab CI, CircleCI)

- **Pwn Requests (`pull_request_target` / `workflow_run`):** Checking out `github.event.pull_request.head.sha` and running `deterministic lockfile check (see npm docs)` / build / test / linters executes attacker fork code with base-repo secrets and write `repository CI write token`.
- **Script / Expression Injection:** Untrusted context (`github.event.issue.title`, `pull_request.body`, `head_ref`, `commits[*].message`) interpolated directly inside `run: |` -> Move to `env: TITLE: ${{ ... }}` and quote `"YOUR_PR_TITLE"`.
- **Token Permissions & SHA Pinning:** Set workflow-level `permissions: {}` or `contents: read`; pin every third-party `uses:` Action to a full 40-character commit SHA (never mutable `@v4` or `@main`).
- **Cloud OIDC Trust Subjects:** Verify AWS/GCP/Azure OIDC role trust restricts `sub` to exact repo + protected ref/environment (`repo:org/app:ref:refs/heads/main`), never `repo:org/*` or `pull_request` refs for prod roles.
- **AI Agents in CI:** Workflows invoking coding agents on issues/PRs while holding `contents: write`, `pull-requests: write`, or deploy secrets enable indirect prompt-injection repo takeover from any public commenter.
- **Self-Hosted Runners & Caches:** Public repos with persistent self-hosted runners, or release jobs restoring caches written by unprivileged PR branches.
