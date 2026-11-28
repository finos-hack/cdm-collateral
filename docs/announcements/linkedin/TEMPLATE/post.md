---
platform: linkedin
format: feed                    # feed or article
title:                          # article only
cover:                          # article only: images/NAME.png
date: 2026-01-01                # YYYY-MM-DD, intended or actual publish date
url:                            # live post URL, filled in once posted
announces:                      # what this post is about
assets:                         # what went in the post; omit if text-only
  - file: images/NAME.png       # image as published, local to this post directory
    source: docs/...            # repository path it was rendered from (optional)
    alt: short description
first_comment: |                # feed only: links posted as the first comment
---

<post text exactly as it will be published>
