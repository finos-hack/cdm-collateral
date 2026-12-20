```yaml
id: nw-decision-canonical-serialization-rfc8785
kind: decision
review: proposed
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;2Fp2OTba_uPIPyuxJK5XLLjeeixEsidt2890Q3gOefs
  timestamp: 2026-12-20T18:42:54Z
  confidence: 0.85
createdAt: 2026-12-20T18:42:54Z
updatedAt: 2026-12-20T18:42:54Z
```
# Decision: deal state is canonicalized with RFC 8785 (JSON Canonicalization Scheme) over CDM's JSON

Chosen by the project owner (2026-12-20). The state commitment is the salted hash of the RFC 8785 form of the deal
state's CDM JSON. Rules for the CDM JSON fed into it (number encoding, collection order, empty and meta fields) are
part of the spec and still to be fixed.
