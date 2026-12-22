```yaml
id: nw-decision-validators-may-refuse-amendment
kind: decision
review: proposed
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;-EQA22CpF2W7hDK6Pkt9gw5bblPNS8Ia8CUqqFtsVQI
  timestamp: 2026-12-22T17:21:11Z
  confidence: 0.85
createdAt: 2026-12-22T17:21:11Z
updatedAt: 2026-12-22T17:21:11Z
```
# Decision: an amendment needs all transacting parties and at least one extra validator; validators may refuse it

Chosen by the project owner (2026-12-22, option (a)). An amendment, including a change of the deal's Rosetta, is signed
by every transacting party and agreed by at least one extra validator. An extra validator may refuse it, and a refusal
counts like any rejection: if every validator refuses, the amendment is discarded; if they disagree, the deal is in
limbo. Replaces the "no veto" of `nw-decision-amendment-all-participants`.

Retesting new logic is done by every party, each in its own way, before it signs; the protocol records the signatures.
The owner raised, as a possibility, requiring test results to be signed and published.
