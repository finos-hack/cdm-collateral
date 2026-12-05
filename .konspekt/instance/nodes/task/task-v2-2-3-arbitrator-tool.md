```yaml
id: task-v2-2-3-arbitrator-tool
type: task
title: "2.3 Arbitrator and verifier tool"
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
# Task: 2.3 Arbitrator and verifier tool

**Arbitrator and verifier tool.** Takes epoch keys, reads a stream in chain order, executes it in a private EVM under the deal's release and checks every commitment (sections 10.3, 13).

Depends on: 2.2. Done when: The tool reproduces every commitment of a recorded stream. Plan: `docs/plans/implementation-v2.md`.
