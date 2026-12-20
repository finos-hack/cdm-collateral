---
platform: linkedin
format: feed
date: 2026-12-21
url: https://www.linkedin.com/feed/update/urn:li:activity:7540437817873641473/
announces: "why CDM Collateral needs on-chain privacy, the first cut of its design (the article, version 1.14), and a request for review"
assets:
  - file: images/cover.png
    source: docs/announcements/linkedin/post_2026-12-21/images/cover.html (figure 1 of the design)
    alt: Where the deal record is kept under Canton, Paladin on Besu and this design. Under this design every validator holds the full ciphertext, commitments, proofs and acknowledgements, and any key holder can rebuild the history from the chain.
first_comment: |
  Source of record: https://github.com/finos-hack/cdm-collateral/blob/main/docs/architecture/onchain-privacy.md
---

In the CDM Collateral prototype (https://github.com/finos-hack/cdm-collateral) every participant runs a validator, so every participant reads every deal: counterparties, amounts, margin disputes, default notices. While this setup works fine for demos, in reality collateral counterparties are often competitors, and a decent degree of privacy is required.

The first cut of the target design (https://www.linkedin.com/pulse/cdm-collateral-on-chain-privacy-design-denis-urusov-kj3fc) compares Canton, Paladin, Besu private transactions and Avalanche L1s, and borrows Paladin's execution model.

The design is a draft and feels heavy, calling for a non-trivial implementation. We would like review from collateral, legal and cryptography practitioners, especially on initial margin segregation in the holder's books and on the encumbrance proof.

#FINOS #CDM #CommonDomainModel #CDMCollateral #Besu #Privacy #Collateral
