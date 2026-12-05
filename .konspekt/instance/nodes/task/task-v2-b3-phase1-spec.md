```yaml
id: task-v2-b3-phase1-spec
type: task
title: "B3 Phase 1 specification"
status: open
review: proposed
provenance:
  conversationId: onchain-data-protection
  sourceRef: ni:///sha-256;WYeWlJ5SHYbXzGdAmKm6z-rd5LqWdr4efXPnmg3Taek
  timestamp: 2026-12-05T21:02:35Z
  confidence: 0.7
createdAt: 2026-12-05T21:02:35Z
updatedAt: 2026-12-05T21:43:11Z
```
# Task: B3 Phase 1 specification

**Phase 1 specification.** Envelope encoding and size classes; envelope log functions, events and storage (section 8); cryptographic suite: authenticated encryption for header and body, HKDF parameters for epoch keys, signature scheme for per-deal keys, post-quantum or hybrid encryption for header-key delivery and escrow shares (R17); state commitment and salt derivation (section 10.8); private EVM execution parameters; member gateway API (section 9.2); signed reference data format (section 10.5).

Depends on: B2. Done when: A developer can implement the envelope log, the gateway and the private EVM runtime from it without further decisions. Plan: `docs/plans/implementation-v2.md`.
