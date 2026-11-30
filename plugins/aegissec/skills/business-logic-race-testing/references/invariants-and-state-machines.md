# Business Invariants, State Machines & Numeric Arbitrage

## 1. The Four Invariant Families
1. **Conservation of Value:** Sum of debits/credits/refunds/inventory stays balanced (`total_refunded <= total_captured`).
2. **Uniqueness:** One-time tokens, coupons, invites, and idempotency keys commit at most once.
3. **Monotonicity:** Lifecycle states never regress (`redeemed -> available`, `shipped -> draft`).
4. **Exclusivity:** Mutually exclusive seats, locks, or pending approvals allow only one holder.

## 2. State-Machine & Value Attacks
- **Skip / Reorder / Replay:** Call `/complete` without `/pay`; apply discount after tax/total lock; re-submit terminal confirm/refund requests.
- **Limit-slicing:** Bypass per-request caps when aggregate daily/tenant totals aren't tracked atomically.
- **Numeric & FX:** Negative quantities (`-1`), `float` rounding (`0.1 + 0.2`) across many line items, discounts driving totals `< 0`, cross-currency charge-vs-refund FX spread arbitrage.
- **Missing step-up & stale gates:** Sensitive payouts/email/MFA changes lacking fresh re-auth; revoked roles or cancelled plans continuing to work via cached tokens.
