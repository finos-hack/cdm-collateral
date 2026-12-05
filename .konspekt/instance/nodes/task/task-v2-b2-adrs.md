```yaml
id: task-v2-b2-adrs
type: task
title: "B2 Architecture decision records"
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
# Task: B2 Architecture decision records

**Architecture decision records.** Encrypted deal streams; private EVM per deal; member gateway; omnibus holding (supersedes the record on initial margin segregation by the control contract); envelope log versioning; update of the record on prototype ledgers (Canton no longer planned).

Depends on: B1. Done when: Each record exists with links to the records it supersedes. Plan: `docs/plans/implementation-v2.md`.
