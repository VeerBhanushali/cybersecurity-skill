# Concurrency & Race-Condition Methodology

## 1. High-Yield Source Race Patterns
- **Read-Modify-Write (Lost Update):** `const bal = await getBalance(id); if (bal >= amt) await setBalance(id, bal - amt);` -> Fix with single atomic `UPDATE accounts SET balance = balance - $1 WHERE id = $2 AND balance >= $1`.
- **`SELECT` then `INSERT` under `READ COMMITTED`:** Two concurrent requests both see 0 existing redemptions and both insert -> Fix with DB `UNIQUE (coupon_id, user_id)` + `ON CONFLICT DO NOTHING`.
- **Idempotency key scope flaw:** Keyed by `idempotency_key` alone rather than `(principal_id, endpoint, body_hash, idempotency_key)`, or caching responses before transaction commit.
- **Distributed lock flaws:** Redis `SET` without `NX` + `EX`, releasing another worker's lock on timeout without Lua owner-token check, or acting after lease expiry without fencing tokens.

## 2. Controlled Synchronization (Authorized Staging Only)
- **Connection warming:** Send 1 benign request first so TLS/pool/JIT warmup finishes.
- **HTTP/2 single-packet / HTTP/1.1 last-byte sync:** Hold final frames of 10–20 parallel requests and release in a single packet to eliminate network jitter.
- **Mandatory false-positive filter:** Read the database/balance back after the burst. If `ON CONFLICT` or `If-Match` collapsed 20 `200 OK` responses to 1 state change, mark `rejected` (`ruled_out_by` the DB constraint).
