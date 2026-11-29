# Protocols, Resource Exhaustion & Multi-Tenant Data Lifecycle

## 1. RPC, Serialization & Queue Protocols
- **gRPC / Protobuf / Thrift:** Verify per-method auth interceptors (not just TLS), message size caps, and unknown-field forwarding differentials.
- **Queues / Brokers / Pub-Sub:** Verify consumer re-checks tenant/principal authorization (don't trust producer-only checks), handle poisoned messages safely without infinite retry amplification, and enforce idempotency on redelivery.

## 2. Resource Exhaustion & Availability
- Check zip bombs / decompression bombs (stream-enforce output byte limit, never trust header `uncompressed_size`), catastrophic regex backtracking (ReDoS), XML entity expansion, unbounded image/PDF rendering dimensions, and shared queue/LLM/email spend quotas.

## 3. Multi-Tenant Data Isolation & Lifecycle
- **Caches & Search:** Every cache key and search/vector index query must include `tenant_id` and caller visibility scope.
- **Export / Backup / Migration:** Ensure bulk exports exclude soft-deleted/private/other-tenant columns; check undelete/restore paths re-apply current ownership.
- **Deletion & Retention:** Trace DSAR/account deletion across primary DB, caches, object storage, search indexes, backups, and third-party processors.
