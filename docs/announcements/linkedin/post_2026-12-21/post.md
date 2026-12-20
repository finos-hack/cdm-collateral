---
platform: linkedin
format: feed
date: 2026-12-21
url:                            # live post URL, filled in once posted
announces: "the on-chain privacy design of CDM Collateral (version 1.14): what it is and why it was written; links the article that reproduces it"
assets:
  - file: images/cover.png
    source: docs/announcements/linkedin/post_2026-12-21/images/cover.html (figure 1 of the design)
    alt: Where the deal record is kept under Canton, Paladin on Besu and this design. Under this design every validator holds the full ciphertext, commitments, proofs and acknowledgements, and any key holder can rebuild the history from the chain.
first_comment: |
  The full design, as a LinkedIn article: <article URL, filled in once the article is live>
  Source of record: https://github.com/finos-hack/cdm-collateral/blob/main/docs/architecture/onchain-privacy.md
  CDM Collateral: https://github.com/finos-hack/cdm-collateral
---

We published the on-chain privacy design for CDM Collateral, our FINOS prototype of collateral workflows on a shared Hyperledger Besu network. The full document, version 1.14, is in the article linked in the comments.

Why we wrote it. In the prototype every participant runs a validator, so every participant reads every deal: counterparties, amounts, margin disputes, default notices. Collateral counterparties are competitors, and a visible default signal about a firm can itself cause harm. We also wanted to keep the property that made a shared chain worth using: a deal's record and its evidence do not depend on the deal's own two or three parties.

What it does.
1. Each deal step goes on the shared chain as an encrypted envelope. Every validator stores it, and every participant sees that a step was recorded and in what order, with no content and no party names.
2. The deal's members hold the keys, exchanged offline. Each member runs the deal's existing Solidity contracts in a private EVM, executes the step, and signs the state it reached. A step is final only when every member has acknowledged it; silence never counts as acceptance.
3. One small zero-knowledge proof, on pledge steps only, stops the same collateral lot from being pledged in two deals, without revealing the lot or the deals.
4. A regulator holds a key that opens only the header: the parties, agreement type, CDM event type and date.
5. One member can prove a deal's content and history to an arbitrator or court without the other side's cooperation.

Why not an existing product. We compared Canton, Paladin, Besu private transactions, an Avalanche L1 or a Besu network per deal, and field-level measures on the current contracts against 19 requirements. Canton hides more, and with a retained multi-operator synchronizer it also keeps the record outside the parties, but the flow is not visible to the network and the logic is not public. Paladin keeps deal data only with its members. Besu private transactions are deprecated. A chain per deal leaves the record with the deal's parties.

What it costs, as the document states. Outsiders can see that steps happen and infer from timing and volume. Every rule except single encumbrance (no lot pledged twice) is enforced by the deal's members, as in Canton and Paladin. The protocol is new and the project would own it.

The design is a draft. It is built in four phases, starting with one margin call flow, and no requirement counts as met until its phase has run. We would like review from collateral, legal and cryptography practitioners, especially on initial margin segregation in the holder's books and on the encumbrance proof.

#FINOS #CDM #CommonDomainModel #CDMCollateral #Besu #Privacy #Collateral
