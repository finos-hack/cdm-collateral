```yaml
id: task-v2-1-13-replay-findings
type: task
title: "1.13 Replay review findings"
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
# Task: 1.13 Replay review findings

**Replay review findings.** Fix findings 1 to 7 and 9 to 11 of `docs/analysis/replay-determinism-review.md` (finding 8 is B4): values read live are carried in the transaction; dates from the envelope; locale and rounding fixed.

Depends on: 1.4. Done when: The findings' locations no longer read live values or the local clock. Plan: `docs/plans/implementation-v2.md`.
