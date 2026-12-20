# LinkedIn announcements

LinkedIn posts and articles about CDM Collateral, kept under version control. The convention is the one the konspekt
repository uses (`finos-labs/konspekt`, `docs/announcements/linkedin/`). The posts are tracked in the konspekt graph
under `task-linkedin-posts` (goal `goal-adoption`), one sub-task per post.

## Convention

- **One directory per post:** `post_YYYY-MM-DD/`, where the date is the intended or actual publish date.
- Each post directory contains one or both of:
  - `post.md`: a feed post, frontmatter plus body (see `TEMPLATE/`), with `format: feed`.
  - `article.md`: a long-form LinkedIn Article, with `format: article`, a `title` and a `cover` image. Articles support
    headings, bullet lists, hyperlinks and inline images with captions. When both files are present, publish the
    article first, then link it from the feed post (its `first_comment`).
- `article.html`: a paste-ready copy of `article.md`. LinkedIn's Article editor has no file import; open this file in a
  browser, copy, and paste into the editor so headings, links and lists carry across (Markdown pasted as plain text
  does not). Images are inserted in the editor by hand. Generate it with `python article_html.py post_YYYY-MM-DD/article.md post_YYYY-MM-DD/article.html` (needs the `markdown` package).
- `images/`: the images as published (rendered PNGs, screenshots), with `CAPTURE.md` recording how each was produced.
- `carousel.pdf`: an optional multi-page PDF uploaded to LinkedIn as a document, assembled from the images. When
  present, the post's frontmatter records it in a `carousel:` field.
- The `assets` list in the frontmatter records what went into the post. Each entry can carry a `file` (the published
  image, local to the post directory) and a `source` (the repository path it was rendered from).
- A draft lives on a branch `post/linkedin-YYYY-MM-DD`. A post is **published when its directory is merged into
  `main`**. The `url` field is filled in once the post is live on LinkedIn.

To start a post, copy `TEMPLATE/` to `post_YYYY-MM-DD/` and edit.

## Posts

| Date | Announces | Format | Live URL |
| --- | --- | --- | --- |
| 2026-11-29 | The CDM Collateral prototype at FINOS, how konspekt recorded it, and what it has built | article | [LinkedIn](https://www.linkedin.com/pulse/cdm-collateral-finos-tokenized-workflows-permissioned-denis-urusov-snexc/) |
| 2026-12-21 | The on-chain privacy design, version 1.14: the article reproduces it, the feed post says what it is and why | article and feed | [LinkedIn article](https://www.linkedin.com/pulse/cdm-collateral-on-chain-privacy-design-denis-urusov-kj3fc); [feed post](https://www.linkedin.com/feed/update/urn:li:activity:7540437817873641473/) |
