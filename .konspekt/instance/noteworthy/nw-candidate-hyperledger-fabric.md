```yaml
id: nw-candidate-hyperledger-fabric
kind: statement
review: proposed
provenance:
  conversationId: simpler-deal-privacy
  sourceRef: ni:///sha-256;RlpW5Wn1b8441_cL9uIMnMacEG9sTzg7tUYYHOLc0-k
  timestamp: 2026-12-07T16:18:26Z
  confidence: 0.7
createdAt: 2026-12-07T16:18:26Z
updatedAt: 2026-12-07T16:18:26Z
```
# Candidate: Hyperledger Fabric (Go chaincode) for the simpler mechanism

Raised by the project owner on 2026-12-07. Maintainer's first assessment against `nw-requirements-simpler-deal-privacy`:

- Fabric's own features cover most of the custom design: private data collections (data shared peer-to-peer among
  collection members, hashes ordered on the channel ledger), endorsement policies (members execute chaincode and
  sign), a BFT ordering service (Fabric 3.0), and purging of private data.
- a) Tamper evidence beyond the parties is by hashes only; the data itself is held by collection members.
- b) Met by collections; a regulator can be a member of a header-level collection only.
- c) Execution guaranteed by the endorsing members, as in the current design.
- Single encumbrance can use a salted public key per lot with Fabric's version checks and the holder's endorsement,
  without a zero-knowledge circuit.
- To verify: managing collections per deal at scale (collections are part of the chaincode definition); moving deal
  logic from Solidity to Go; assets off Besu or bridged.
