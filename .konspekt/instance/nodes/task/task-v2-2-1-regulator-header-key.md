```yaml
id: task-v2-2-1-regulator-header-key
type: task
title: "2.1 Regulator header key"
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
# Task: 2.1 Regulator header key

**Regulator header key** in every opening envelope, encrypted to the regulator's public key; a regulator reader that decrypts headers, checks each stream's logic release hash against the registry, and reports any opening it cannot open (section 13).

Depends on: Phase 1. Done when: The regulator sees parties, agreement type and event types of every stream, and nothing else. Plan: `docs/plans/implementation-v2.md`.
