# Images for the 2026-11-29 article

- `cover.png`: the cover, 1920 x 1080. A collage of the five collateral flow diagrams in `docs/analysis/diagrams/`
  (CSA, repo, securities lending, triparty, CCP; drawn 2026-10-16 by `collateral_diagrams.py`, with CDM coverage colours,
  relabelled to CDM 7.7.0 on 2026-11-28) and a title tile, laid out by `cover.html` in this directory (project owner's request, 2026-11-28).
  Rendered with Edge headless, from this directory:

  ```
  msedge --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1     --window-size=1920,1080 --virtual-time-budget=6000 --allow-file-access-from-files     --screenshot=<abs path>/cover.png file:///<abs path>/cover.html
  ```

  To regenerate after the diagrams change, re-run against `cover.html`.
- `graph.png`: the whole cdm-collateral konspekt graph, for the section on konspekt. Captured by the project owner on
  2026-11-28 in the konspekt view's pop-out graph, centered on `task-linkedin-post-2026-11-29` with depth all: 291 of
  291 entities, 468 edges, all edge kinds shown. 1410 x 940 px. An earlier capture of the same view (274 entities,
  442 edges, 2026-11-21) is `finos-labs/konspekt`, `docs/announcements/linkedin/post_2026-11-21/images/7_graph_cdm_full.png`.

Record here how each image was produced (tool, view, date and the graph counts it shows) when it is added.
