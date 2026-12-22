```yaml
id: nw-decision-rosetta-add-only
kind: decision
review: proposed
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;AReGcZzVpuLYtK1G6rtADvxz9OEZ_oECkWRMjs4ccAQ
  timestamp: 2026-12-22T15:59:30Z
  confidence: 0.8
createdAt: 2026-12-22T15:59:30Z
updatedAt: 2026-12-22T17:09:34Z
```
# Decision: the final design only adds Rosetta; it never changes what the original prototype uses

Chosen by the project owner (2026-12-22, option (a)). Applies `nw-constraint-rosetta-no-conflicts`. The final
design does not change the behaviour of any existing `cdmx` function or type. Changed behaviour goes into new
functions or a new namespace; new attributes on existing types are optional only, so the prototype's data stays
valid. The prototype's `cdm-ext` tests run on every change.

On 2026-12-22 the owner accepted the maintainer's suggestion (source `ni:///sha-256;8jfRuRe_-wV0KM8ruGL3hm5aIstAA888CAvOrDm040k`): everything the final design adds goes
into one new namespace.
