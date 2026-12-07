```yaml
id: artifact-fabric-requirements-assessment
name: Hyperledger Fabric against the deal-privacy requirements
kind: doc
location: docs/analysis/fabric-requirements-assessment.md
createdAt: 2026-12-07T16:20:33Z
updatedAt: 2026-12-07T16:20:33Z
review: proposed
provenance:
  sourceRef: ni:///sha-256;0YpjAtYt81tzwyfNZPxoeCweRKkwR_QHFxx_KebXP7o
  conversationId: simpler-deal-privacy
  timestamp: 2026-12-07T16:20:33Z
  confidence: 0.7
```
# Artifact: Fabric requirements assessment

Fabric (implicit private data collections per member, key-level endorsement by every member, salted public key per
lot for single encumbrance, Go chaincode) tested against `nw-requirements-simpler-deal-privacy` and R1 to R19.
Result: requirement c met; a and b partly met. Main gaps: endorser identities show the parties to every channel
member (R3); deal data held only by members (R4); logic identity by agreement and matching results, not code hash.
