```yaml
id: task-linkedin-post-2026-12-21
type: task
title: On-chain privacy design post
status: open
review: proposed
provenance:
  conversationId: linkedin-post-2026-12-21
  sourceRef: ni:///sha-256;jf4h6xVGEC9F-S2RWjbG39Tolpt1NeHup-U3s0ixrGM
  timestamp: 2026-12-20T00:46:05Z
  confidence: 0.8
createdAt: 2026-12-20T00:46:05Z
updatedAt: 2026-12-20T00:46:05Z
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
