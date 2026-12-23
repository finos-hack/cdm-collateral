```yaml
id: nw-decision-classical-crypto-pq-upgrade-later
kind: decision
review: accepted
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;TLcxBPJTnb4BlFEfNrjkG-ZhjCnheS-THaw7LnJoP4E
  timestamp: 2026-12-21T03:12:01Z
  confidence: 0.85
createdAt: 2026-12-21T03:12:01Z
updatedAt: 2026-12-23T18:06:06Z
```
# Decision: classical signatures and key exchange for the prototype, with a plan to move to post-quantum algorithms later

Stated by the project owner (2026-12-20) for both step signatures and session key exchange. The plan to upgrade means:
every signature, key and session names its algorithm, so a deal can move to ML-DSA (FIPS 204) signatures and ML-KEM
(FIPS 203) or hybrid key exchange later, by amendment, without ambiguity about which algorithm signed which step.
The classical algorithms are not yet named.
