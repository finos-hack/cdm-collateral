```yaml
id: task-v2-2-4-proof-by-one-party
type: task
title: "2.4 Proof by one party"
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
# Task: 2.4 Proof by one party

**Proof by one party** (R14): a member regenerates epoch keys for a range of business days in its HSM and hands them over; the tool from 2.3 verifies the stream without the other members.

Depends on: 2.3. Done when: One member alone proves a disputed day's steps. Plan: `docs/plans/implementation-v2.md`.
