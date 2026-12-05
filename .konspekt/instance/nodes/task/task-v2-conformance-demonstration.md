```yaml
id: task-v2-conformance-demonstration
type: task
title: "1.15 Conformance demonstration"
status: open
review: proposed
provenance:
  conversationId: onchain-data-protection
  sourceRef: ni:///sha-256;tBSAVEq7WB0z7bzcyIn4RVdx2l4rb9yGG8DPnLSc0b8
  timestamp: 2026-12-05T20:49:42Z
  confidence: 0.95
createdAt: 2026-12-05T20:49:42Z
updatedAt: 2026-12-05T21:43:11Z
```
# Task: 1.15 Conformance demonstration

Phase 1 must actually demonstrate that private-EVM conformance holds across members under the stated library and
compiler constraints. The design correctly makes this a gate; the risk remains until the suite passes.

**Conformance demonstration** (section 10.8): conformance suite, determinism check, soak run.

Depends on: 1.4, 1.14. Done when: The four acceptance criteria of section 10.8 pass. Plan: `docs/plans/implementation-v2.md`.
