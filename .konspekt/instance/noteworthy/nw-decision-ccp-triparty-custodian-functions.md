```yaml
id: nw-decision-ccp-triparty-custodian-functions
kind: decision
review: accepted
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;twgDlPKw21SkcF8GkJ0mO0Zbz7nBgSglDpT9nXrU65E
  timestamp: 2026-12-22T13:30:31Z
  confidence: 0.85
createdAt: 2026-12-22T13:30:31Z
updatedAt: 2026-12-23T18:06:06Z
```
# Decision: functions of the CCP, the triparty agent and the custodian

Accepted by the project owner (2026-12-22), as proposed by the maintainer (`concept-deal-functions`):

- **CCP:** after clearing it is each bank's counterparty, so it transacts and must validate.
- **Triparty agent:** transacts for the steps it calculates (allocations, revaluations, substitutions), validates,
  and carries out instructions in its books. It counts among the N transacting parties, so a triparty repo has N = 3
  for recovery (`nw-decision-recovery-from-n-minus-1`).
- **Custodian:** validates and carries out instructions; its settlement confirmation is a signed input recorded in
  the next step, not a step of its own.
