```yaml
id: nw-decision-regulator-ledger-node-and-holder-statement
kind: decision
review: proposed
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;nnkOXsPDqz28X2uywfDqY6VPI9P9EXz6kVWXf8SBu44
  timestamp: 2026-12-23T00:55:33Z
  confidence: 0.7
createdAt: 2026-12-23T00:55:33Z
updatedAt: 2026-12-23T00:55:33Z
```
# Decision: the regulator reads token ledgers through its own read-only node and checks holders' statements against them

Stated by the project owner (2026-12-22): option (c) works, and adding (d) makes sense and is better than a daily
report. Each holder of record states, per token, the total of its books and its omnibus balance; the regulator reads
the balances itself through a read-only node on each token ledger and compares. This replaces, for design #3, the
daily books-to-balance proof of section 11.7 of `artifact-onchain-privacy-design`.

Open: how often the holder's statement is sent now that the regulator can read balances at any time; and whether the
statement is a report outside any one deal (maintainer's suggestion) rather than a deal step under the agreement rule.
