```yaml
id: task-v2-conformance-demonstration
type: task
title: Demonstrate private-EVM conformance across members in phase 1
status: open
review: proposed
provenance:
  conversationId: onchain-data-protection
  sourceRef: ni:///sha-256;tBSAVEq7WB0z7bzcyIn4RVdx2l4rb9yGG8DPnLSc0b8
  timestamp: 2026-12-05T20:49:42Z
  confidence: 0.95
createdAt: 2026-12-05T20:49:42Z
updatedAt: 2026-12-05T20:49:42Z
```
# Task: Demonstrate private-EVM conformance across members in phase 1

Phase 1 must actually demonstrate that private-EVM conformance holds across members under the stated library and
compiler constraints. The design correctly makes this a gate; the risk remains until the suite passes.

Done when the phase 1 acceptance criteria of section 10.8 are met: the `MarginCall` and `CollateralControl` corpus
matches on three member nodes across at least two operating system and JVM combinations; the rebuilt bytecode matches
the release hash; the determinism check passes; a 10,000-step soak run has no step contested because of divergence.
