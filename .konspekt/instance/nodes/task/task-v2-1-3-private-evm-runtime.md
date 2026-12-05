```yaml
id: task-v2-1-3-private-evm-runtime
type: task
title: "1.3 Private EVM runtime"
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
# Task: 1.3 Private EVM runtime

**Private EVM runtime** in the Java service: Besu EVM library, one world state per deal, the execution parameters and block context of section 10.8, salted state commitment

Depends on: B3. Done when: A recorded transaction gives the same commitment on two machines. Plan: `docs/plans/implementation-v2.md`.
