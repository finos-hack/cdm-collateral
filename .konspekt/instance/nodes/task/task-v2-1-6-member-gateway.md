```yaml
id: task-v2-1-6-member-gateway
type: task
title: "1.6 Member gateway in Java"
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
# Task: 1.6 Member gateway in Java

**Member gateway in Java** (section 9): the operations of 9.2; submission through submission nodes from a fresh account per stream; re-sending; rotation; following the member's streams; time-out calls. No deal keys.

Depends on: 1.1, B3. Done when: A member submits, follows and acknowledges a stream through it; a gateway restart loses nothing. Plan: `docs/plans/implementation-v2.md`.
