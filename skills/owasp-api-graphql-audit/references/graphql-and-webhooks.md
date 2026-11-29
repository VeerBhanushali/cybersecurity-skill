# Deep GraphQL & Webhook Security Playbook

## 1. GraphQL Authorization & Transport Pitfalls

1. **Schema inference when introspection is off:** Typo queries trigger `"Did you mean ...?"` suggestions in Apollo/GraphQL-js unless disabled.
2. **Aliased owned-vs-foreign IDOR:** Single query requesting `mine: invoice(id: "1") { pdfUrl } theirs: invoice(id: "2") { pdfUrl }` tests whether auth runs per resolver call or only once at top level.
3. **Resolver-cascade gaps:** `Query.organization` checks membership, but nested `Organization.billingSecret` or `User.privateNotes` resolver assumes caller is org admin.
4. **Relay `node(id:)` & Apollo Federation `_entities`:** Base64 `Type:ID` global IDs or `_entities(representations: [{__typename: "User", id: "victim"}])` often bypass top-level query guards.
5. **Batching, aliases & depth DoS:** 500 `login` aliases in one HTTP POST bypass IP/request-level rate limiters; circular nested fragments exhaust CPU without depth/cost analyzers.
6. **Subscriptions & Persisted Queries:** Verify auth is re-checked per WebSocket subscription topic/message (not only on connection init) and check APQ hash registration abuse.

## 2. Inbound Webhook Handler Checklist

- **Raw body HMAC:** Compute HMAC over exact raw request bytes (`req.rawBody`), never `JSON.stringify(req.body)` (whitespace/key-order parsing breaks or weakens verification).
- **Constant-time compare:** Use `crypto.timingSafeEqual` after checking byte-length equality (`Buffer.byteLength`).
- **Replay protection:** Validate signature timestamp header within a tight window (e.g., ≤ 5 minutes) and deduplicate event IDs atomically.
- **Multi-tenant webhook routing:** Bind the signing secret to the specific tenant/integration path before verifying — never loop over all tenants' secrets to accept whichever matches.
