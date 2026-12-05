```yaml
id: task-v2-4-10-retire-visible-path
type: task
title: "4.10 Retirement of the fully visible path"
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
# Task: 4.10 Retirement of the fully visible path

**Retirement of the fully visible path**: `RecordKeeperRegister` replaced by the record keeper's confirmation envelope; the oracle's public default flag replaced by notices in deal streams (`flow-oracle-update`); the TypeScript gateway and the per-flow contracts on the shared chain removed.

Depends on: 4.5 to 4.9. Done when: No deal data is readable on the shared chain by a non-member. Plan: `docs/plans/implementation-v2.md`.
