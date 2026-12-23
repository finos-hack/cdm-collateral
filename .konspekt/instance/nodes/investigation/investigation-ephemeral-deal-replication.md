```yaml
id: investigation-ephemeral-deal-replication
type: investigation
title: Off-chain replication of deal state among the deal's parties, with no shared online view
status: active
review: accepted
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;7fQB-2NQzQs39F7sWiLHRBHyJK8WHwcMt8n-pomEdsg
  timestamp: 2026-12-20T17:35:44Z
  confidence: 0.8
createdAt: 2026-12-20T17:35:44Z
updatedAt: 2026-12-23T18:06:06Z
summary:
  origin: maintainer
  pinned: false
  updatedAt: 2026-12-20T17:35:44Z
```
# Investigation: ephemeral deal replication

Opened by the project owner on 2026-12-19 as a candidate under `investigation-simpler-deal-privacy`. Deal privacy is
treated separately from the privacy and maintenance of tokenized assets. There is no blockchain for the deal and no
shared online view of it: each party (Bank A, Bank B, the regulator) keeps the deal state locally, every state change
is replayed by every party, and each party confirms the resulting state commitment.

Design document: `artifact-ephemeral-deal-replication-design`. Settled points are in the `notes` edges. Open items
(twelve, from the conversation of 2026-12-20) are carried by the conversation and its checkpoint, not by this node.

How it relates to the current design: `investigation-onchain-data-protection` and Word version 1.15 of
`artifact-onchain-privacy-design` are unchanged. Whether this design replaces the Besu design or runs beside it as a
second profile is not decided.
