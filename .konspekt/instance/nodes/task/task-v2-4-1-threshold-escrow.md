```yaml
id: task-v2-4-1-threshold-escrow
type: task
title: "4.1 Threshold escrow"
status: open
review: proposed
provenance:
  conversationId: onchain-data-protection
  sourceRef: ni:///sha-256;WYeWlJ5SHYbXzGdAmKm6z-rd5LqWdr4efXPnmg3Taek
  timestamp: 2026-12-05T21:02:35Z
  confidence: 0.7
createdAt: 2026-12-05T21:02:35Z
updatedAt: 2026-12-05T21:02:35Z
```
# Task: 4.1 Threshold escrow

**Threshold escrow**: Shamir 2-of-3 split of the body key inside the HSM; shares encrypted to the three holders; escrow release record contract; release conditions (section 6.1).

Depends on: Phase 3. Done when: Two holders recover a body key; one holder alone cannot. Plan: `docs/plans/implementation-v2.md`.
