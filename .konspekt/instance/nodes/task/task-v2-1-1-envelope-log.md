```yaml
id: task-v2-1-1-envelope-log
type: task
title: "1.1 Envelope log contract"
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
# Task: 1.1 Envelope log contract

**Envelope log contract** (section 8): stream state, functions, events, deadline and ruling handling. State-machine and property tests, for example: a step is never Final without every acknowledgement; a Voided step never becomes Final.

Depends on: B3. Done when: Contract and property tests pass in CI. Plan: `docs/plans/implementation-v2.md`.
