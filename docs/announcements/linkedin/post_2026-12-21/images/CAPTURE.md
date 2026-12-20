# Images for the 2026-12-21 article and post

- `fig-01.png` to `fig-10.png`: the ten figures of version 1.14 of the on-chain privacy design, copied unchanged out of
  `docs/architecture/OnChain-Privacy-Design-v1.14.docx` by `../build_article.py`, in document order. They were drawn
  by `docs/architecture/word-build/figs.py`. 2800 px wide.
- `table-01.png` to `table-38.png`: every Markdown table of `docs/architecture/onchain-privacy.md` (version 1.14), in
  document order, rendered by `../build_article.py` with Edge headless through Playwright: 1200 CSS px wide at device
  scale 2, Arial 15 px, header row in the Word version's blue (#1F4E79). LinkedIn articles have no tables (project
  owner's choice of images, 2026-12-19).
- `cover.png`: the cover, 1920 x 1080. Figure 1 of the design with the title, laid out by `cover.html` in this
  directory. Rendered with Edge headless, from this directory:

  ```
  msedge --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 --window-size=1920,1080 --virtual-time-budget=6000 --allow-file-access-from-files --screenshot=<abs path>/cover.png file:///<abs path>/cover.html
  ```

To regenerate after the design changes: run `python build_article.py`, then
`python ../article_html.py article.md article.html` (both from the post directory), and re-render the cover if
figure 1 changed.
