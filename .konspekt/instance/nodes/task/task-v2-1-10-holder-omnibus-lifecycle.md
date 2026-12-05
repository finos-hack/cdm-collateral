```yaml
id: task-v2-1-10-holder-omnibus-lifecycle
type: task
title: "1.10 Holder of record, omnibus holding and lot lifecycle"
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
# Task: 1.10 Holder of record, omnibus holding and lot lifecycle

**Holder of record, omnibus holding and lot lifecycle**: tokens minted into the holder's omnibus account; the holder's books; book entries on Final steps; `TokenizedCollateral` mint restricted to the issuer; daily inventory commitment; nullifier derivation in the HSM; lot lifecycle (split, retire and renumber, substitution, enforcement); decommission records in the encrypted body (sections 11.2, 11.3, 11.6).

Depends on: 1.4, 1.6, 1.9. Done when: Each lifecycle event of section 11.2 runs on the flow, changing the holder's books and moving no token on-chain. Plan: `docs/plans/implementation-v2.md`.
