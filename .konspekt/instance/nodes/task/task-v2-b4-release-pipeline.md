```yaml
id: task-v2-b4-release-pipeline
type: task
title: "B4 Release pipeline"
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
# Task: B4 Release pipeline

**Release pipeline.** Release versions for `cdm-ext` in place of the snapshot; fixed build output timestamp; pinned Solidity compiler and settings; a release workflow publishing artifact digests, the logic release hash and SLSA provenance (replay review finding 8; section 10.1).

Depends on: B3. Done when: Two clean builds of the same commit give the same digests and the same release hash. Plan: `docs/plans/implementation-v2.md`.
