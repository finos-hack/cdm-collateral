```yaml
id: nw-decision-transport-direct-mtls
kind: decision
review: accepted
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;dwNRWesGUV3zcY9dkjbkU3hPeiKIb9p4GYZXPLossuY
  timestamp: 2026-12-23T12:32:33Z
  confidence: 0.8
createdAt: 2026-12-23T12:32:33Z
updatedAt: 2026-12-23T18:06:06Z
```
# Decision: for now, messages travel over direct APIs between each pair of parties, with mutual TLS 1.3

Chosen by the project owner (2026-12-23), "for now". Steps, acknowledgements, rejections, cancellation records, test
results and deal-specific Rosetta go directly between parties over TLS 1.3 with both sides authenticated by
certificate. TLS 1.3 gives a fresh key per connection (forward secrecy), which covers the per-session keys of R6. A
party that is briefly unreachable is covered by the agreed retries. A relay or an existing financial network may be
added later as another route.

Open: the message format (maintainer's suggestion: a DSSE envelope signed with P-256, with canonical CDM JSON inside,
for every message).
