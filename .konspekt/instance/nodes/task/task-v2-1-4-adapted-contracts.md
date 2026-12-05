```yaml
id: task-v2-1-4-adapted-contracts
type: task
title: "1.4 Adapted contracts"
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
# Task: 1.4 Adapted contracts

**Adapted contracts.** `MarginCall` and `CollateralControl` without calls to shared-chain contracts, without token transfers, with roles from per-deal keys; prices and haircuts as transaction inputs (section 10.4). Built as the first logic release.

Depends on: 1.3, B4. Done when: The flow's existing scenarios pass inside the private EVM. Plan: `docs/plans/implementation-v2.md`.
