```yaml
id: nw-decision-finality-participants-and-k-of-m-observers
kind: decision
review: accepted
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;AWuV89B8rdM5ru5Msi3QGMBoo1JP9OHKAwjG3vCdW_E
  timestamp: 2026-12-20T18:26:07Z
  confidence: 0.85
createdAt: 2026-12-20T18:26:07Z
updatedAt: 2026-12-23T18:06:06Z
```
# Decision: a step is final with every participant's signature and acknowledgements from k of the deal's m observers

Confirmed by the project owner (2026-12-20). Observers must receive every step before it is final, so participants
cannot build a history the observers have not seen. Every party checks that all signatures and acknowledgements cover
the same step commitment. Prototype default: k = 1, m = 2, so either observer being available is enough.
Replaces `nw-decision-finality-all-to-all-commitments`, which required the regulator as a third signer.
