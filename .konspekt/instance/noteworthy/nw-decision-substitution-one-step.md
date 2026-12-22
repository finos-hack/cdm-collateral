```yaml
id: nw-decision-substitution-one-step
kind: decision
review: proposed
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;YGYmFfIoJDnrCQckoB3WardfRDhvLSQP_n2VtcJL4MI
  timestamp: 2026-12-22T18:11:25Z
  confidence: 0.85
createdAt: 2026-12-22T18:11:25Z
updatedAt: 2026-12-22T18:11:25Z
```
# Decision: a substitution is one step and the holder books both legs together, as in the on-chain design

Agreed by the project owner (2026-12-22). As in sections 11.2 and 11.6 of `artifact-onchain-privacy-design`: a
substitution is one deal step carrying both legs; the holder of record validates it under the agreement rule and,
once it is final, makes both book entries together; its signed confirmation goes into the next step. A failed
settlement is an ordinary step the logic handles. Tying together the two legs of a substitution across two holders is
open in both designs.
