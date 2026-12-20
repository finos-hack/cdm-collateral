```yaml
id: task-linkedin-post-2026-12-21
type: task
title: On-chain privacy design post
status: resolved
review: accepted
provenance:
  conversationId: linkedin-post-2026-12-21
  sourceRef: ni:///sha-256;jf4h6xVGEC9F-S2RWjbG39Tolpt1NeHup-U3s0ixrGM
  timestamp: 2026-12-20T00:46:05Z
  confidence: 0.8
createdAt: 2026-12-20T00:46:05Z
updatedAt: 2026-12-20T15:31:40Z
```
# Task: On-chain privacy design post

Under [[task-linkedin-posts]].

A LinkedIn post about the on-chain privacy design (project owner, 2026-12-19). Two parts: an article that reproduces
version 1.14 of the design (`docs/architecture/onchain-privacy.md`, Word build
`docs/architecture/OnChain-Privacy-Design-v1.14.docx`), and a feed post that states what the design is and why it was
written, linking the article.

Draft directory `docs/announcements/linkedin/post_2026-12-21/`, branch `post/linkedin-2026-12-21`. The date
2026-12-21 was confirmed by the project owner on 2026-12-19, who bound this conversation to this task. Tables are
rendered as images, as in the Word version, because LinkedIn articles have no tables (project owner, 2026-12-19).

**Progress 2026-12-19:** draft written in `docs/announcements/linkedin/post_2026-12-21/`. `article.md` reproduces
version 1.14 from "How to read this document" to the end. `build_article.py` generates its body, with the 10 figures
copied from the Word file and the 38 tables rendered as images. `article.html` is the paste-ready copy, `post.md` is
the feed post (what the design is and why), and `images/cover.png` uses figure 1 of the design.

**Article live 2026-12-20:** the project owner published the article at
<https://www.linkedin.com/pulse/cdm-collateral-on-chain-privacy-design-denis-urusov-kj3fc>, recorded in `article.md`
(`url`). The project owner shortened the feed post to three parts: why the prototype needs privacy, the first cut of
the design (linking the article), and a request for review.

**Accepted** by the project owner on 2026-12-20 (source `ni:///sha-256;VX_kCS_lHc1m1IoWh0aMU7VWsoy_3NTKSRe5fP__4sg`), with its decomposes edge.

**Resolved 2026-12-20** by the project owner (source `ni:///sha-256;fWkC-ojYFpSw1-_3OmcmqwET19DIRMk3-S-DReV6Z1o`). Both parts are live on LinkedIn: the
article at <https://www.linkedin.com/pulse/cdm-collateral-on-chain-privacy-design-denis-urusov-kj3fc> and the feed
post at <https://www.linkedin.com/feed/update/urn:li:activity:7540437817873641473/>, recorded in `article.md`,
`post.md` and the README posts table. Draft in PR #101. The design document's stale branch reference, found while
preparing the article, is fixed in PR #102 under [[investigation-onchain-data-protection]].
