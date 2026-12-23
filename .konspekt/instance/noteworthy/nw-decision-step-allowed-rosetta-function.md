```yaml
id: nw-decision-step-allowed-rosetta-function
kind: decision
review: accepted
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;fkkGm0lpsiOs0cyyOjIWLUaWqT1L1DXgcVrfs2y4mjs
  timestamp: 2026-12-22T17:05:40Z
  confidence: 0.85
createdAt: 2026-12-22T17:05:40Z
updatedAt: 2026-12-23T18:06:06Z
```
# Decision: who may send each step is a Rosetta function every validator runs; simultaneous steps settled by ranking

Confirmed by the project owner (2026-12-22). Rosetta has no built-in state machine or permission construct, so:

- a Rosetta function (illustration name `StepAllowed`) takes the deal state, the step and the sender's role and says
  whether that sender may send that step; every validator runs it before replaying a step, and a step that fails is
  rejected by all and discarded (`nw-decision-rejected-by-all-or-limbo`);
- where two parties may act in the same state and both send a step, a Rosetta ranking function decides; validators
  reject the lower-ranked step;
- no separate check that every state names a sender; the function ends in `else False`, so an uncovered state allows
  nobody.

The sender's role comes from matching the step's signature against the parties named at opening. Letting the first
step to reach the extra validator win was rejected. Applies `nw-constraint-single-proposer-per-state`.
