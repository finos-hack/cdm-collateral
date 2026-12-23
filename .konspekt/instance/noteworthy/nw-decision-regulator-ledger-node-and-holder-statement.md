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
updatedAt: 2026-12-23T00:58:07Z
```
# Decision: the regulator reads token ledgers through its own read-only node and checks holders' statements against them

Stated by the project owner (2026-12-22): option (c) works, and adding (d) makes sense and is better than a daily
report. Each holder of record states, per token, the total of its books and its omnibus balance; the regulator reads
the balances itself through a read-only node on each token ledger and compares. This replaces, for design #3, the
daily books-to-balance proof of section 11.7 of `artifact-onchain-privacy-design`.

Settled by the owner later the same day (source `ni:///sha-256;KvQcDE753w8CnVdORJ4W_Pec5Fu9QuCFVPH3eN_aB3k`): the holder sends an updated statement for a token
whenever its books for that token change, and the regulator can also ask for one at any time. The statement is not
part of any deal; it is a report from the holder to the regulator, outside the agreement rule.
