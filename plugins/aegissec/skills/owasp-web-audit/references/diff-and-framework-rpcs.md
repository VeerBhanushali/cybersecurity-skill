# Diff / PR Security Review & Hidden Framework RPC Surfaces

## 1. Diff / PR-Scoped Audit Rules

When reviewing `git diff <base>...<head>`:
1. **Expand context beyond changed lines:** Read the full enclosing handler, middleware chain, and data model for every touched file. A PR that adds one field to a DTO can introduce mass assignment (`A08`) or FK IDOR (`A01`) in an untouched controller.
2. **Check removed guards:** Flag deleted middleware, widened CORS/RLS policies, relaxed regexes, and newly added dependencies/Actions.
3. **Explicitly scope the ledger:** Seed `planned` units only for changed/affected surfaces and mark untouched subsystems `out_of_scope` (never claim the whole app is clean from a PR diff).

## 2. Hidden Framework RPC & BaaS Surfaces

| Stack | Hidden Public Entrypoints to Enumerate | Common Trap |
|---|---|---|
| **Next.js App Router** | Every exported `async function` in files with `'use server'`; `app/api/**/route.ts` | `middleware.ts` matcher skipped or server action trusts client-passed `userId` |
| **Remix / React Router** | Exported `loader` and `action` functions | Checking auth in parent layout loader (loaders run in parallel!) |
| **tRPC** | `publicProcedure` vs `protectedProcedure` routers | Using `publicProcedure` on an internal-looking sub-router |
| **Supabase / Postgres** | Client SDK direct table access + Edge Functions | `public` schema table with RLS off or `using (col = col)` tautology |
| **Prisma / Drizzle** | `findUnique({ where: { id } })` + `include` / `with` | Checking `id` without `tenantId` in compound predicate |
