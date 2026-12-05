```yaml
id: task-v2-1-5-keys-envelopes
type: task
title: "1.5 Keys and envelopes"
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
# Task: 1.5 Keys and envelopes

**Keys and envelopes.** SoftHSM through PKCS#11 as the prototype HSM; deal root key exchange (simulated offline); header and body keys; one-business-day epoch keys by HKDF in the HSM; per-deal signing keys; encryption, padding and signing of envelopes (sections 5, 6).

Depends on: B3. Done when: An envelope built by one member opens on another member and not on a third node. Plan: `docs/plans/implementation-v2.md`.
