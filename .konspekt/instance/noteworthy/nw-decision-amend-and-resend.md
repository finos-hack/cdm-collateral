```yaml
id: nw-decision-amend-and-resend
kind: decision
review: proposed
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;OAhbcL4yV8cgSTNY3R70cTxd8hG3xhjk-7a2-pWu_0o
  timestamp: 2026-12-22T17:18:13Z
  confidence: 0.8
createdAt: 2026-12-22T17:18:13Z
updatedAt: 2026-12-22T17:18:13Z
```
# Decision: a rejected step may be sent again after an amendment of the logic, which is retested and re-agreed

Stated by the project owner (2026-12-22), choosing option (a). After a step is rejected for breaking the agreed logic,
the parties may amend the deal's Rosetta and send the step again, as two new steps (the amendment, then the step); the
rejected step stays in every validator's copy. The new logic has to be retested and re-agreed by all other transacting
parties and at least one extra validator, the same pattern as for finality and recovery
(`nw-decision-recovery-from-n-minus-1`).

Open: whether this changes `nw-decision-amendment-all-participants`, under which validators acknowledge an amendment
but have no veto; and whether retesting is each party's own process before it signs.
