```yaml
id: nw-decision-envelope-log-scale
kind: decision
review: proposed
provenance:
  conversationId: onchain-data-protection
  sourceRef: ni:///sha-256;_E8nR4FQ0OpjF_5PKTDSyq3DSLAo8qm4qqBJiBvDxiU
  timestamp: 2026-12-05T13:42:28Z
  confidence: 0.85
createdAt: 2026-12-05T13:42:28Z
updatedAt: 2026-12-05T13:42:28Z
```
# Decision: scale levers for the single envelope log

Agreed by the project owner (2026-12-05): the chain's sustained throughput, not the single contract, limits scale.
Levers in order: (1) the submission node batches acknowledgements from unrelated members; batching by member is ruled
out because it links a member's streams; (2) block period and gas limit; (3) more than one network. Phase 1 measures
sustained throughput with envelope-sized transactions and whether Besu runs same-contract transactions in parallel.

Recorded in `docs/architecture/onchain-privacy.md` section 8.5.
