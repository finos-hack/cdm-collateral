```yaml
id: task-linkedin-post-2026-11-29
type: task
title: 11/29 post
status: resolved
review: accepted
provenance:
  conversationId: linkedin-post-2026-11-29
  sourceRef: ni:///sha-256;5uqexw1jKWpZPtGD1qLrxYv0MNvJ2JTyzV1ohQDtHpc
  timestamp: 2026-11-28T15:14:42Z
  confidence: 0.8
createdAt: 2026-11-28T15:14:42Z
updatedAt: 2026-12-04T13:45:29Z
```
# Task: 11/29 post

Under [[task-linkedin-posts]].

The LinkedIn post planned for 2026-11-29: an article only, no feed post (project owner, 2026-11-28). Three parts:
introducing the CDM Collateral project at FINOS, with the source articles and the CDM and Working Group links; how
konspekt helped, with the whole graph and the project narrative; and what the project has built, linking
`docs/index.html` as published on GitHub Pages.

Convention: the konspekt repository's `docs/announcements/linkedin/`, adopted under
`docs/announcements/linkedin/`. The draft is on branch `post/linkedin-2026-11-29`; the post is published when its
directory merges into `main`, with no CI run on that merge (project owner, 2026-11-28).

**Progress 2026-11-28:** `docs/presentations/project-narrative.md` brought to 28 November (`c0459da`, on `main`).
Draft `article.md` and `article.html` written (`68587dc`). Cover and graph images to be supplied by the project
owner.

**Scheduled 2026-11-28** on LinkedIn by the project owner, with edits made in the LinkedIn editor that are not yet in
the repository. Draft in PR #98 (branch `post/linkedin-2026-11-29`). Checkpoint `ni:///sha-256;lWFK4yBucipiLIqqjIPbcgCP8_qc8aE-hKhE9qeGBBU`.

**Resolved 2026-12-04** by the project owner (source `ni:///sha-256;i7gd5XKWinovjCtJ8dJhWrojwVD3bb0prqHoIFkUqeU`): the article is live on LinkedIn at
<https://www.linkedin.com/pulse/cdm-collateral-finos-tokenized-workflows-permissioned-denis-urusov-snexc/>, recorded
in `article.md` (`url`) and the posts table in `docs/announcements/linkedin/README.md`. The draft merged in PR #98
(`c2c3836`); the later article edits, the URL and this resolution go in a follow-up PR from the same branch, rebased
on `main`.
