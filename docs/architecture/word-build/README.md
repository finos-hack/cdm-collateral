# Word build of the on-chain privacy design

Builds `docs/architecture/OnChain-Privacy-Design-v<VER>.docx` from `docs/architecture/onchain-privacy.md`.

```
./build.sh
```

- `build.py` converts the markdown with pandoc, replaces the Mermaid diagrams with the figures from `figs.py`, adds
  the cover page and a table of contents with page numbers, and fixes table widths. The version number and the
  cover-page text are set at the top and in the front-matter table of `build.py`.
- `figs.py` draws the ten figures as SVG and converts them to PNG. Edit it when a diagram in the markdown changes.
- `pages.py` reads the page of each heading from a PDF rendering; `build.sh` repeats the build until the page
  numbers stop changing.
- `template/` holds the styles, header and footer used as pandoc's reference document.

Requires python3, pandoc, rsvg-convert, LibreOffice (`soffice`), poppler-utils and zip. Intermediate files go to
`work/`, which is not committed.

## Design #3

`build-v3.sh` builds `docs/architecture/Ephemeral-Deal-Replication-Design-v<VER>.docx` from
`docs/architecture/ephemeral-deal-replication.md` with the same template. `build-v3.py` and `pages-v3.py` are adapted
from `build.py` and `pages.py`, which are not changed; design #3 has no figures, so `figs.py` is not used. The version
number and cover-page text are set at the top and in the front-matter table of `build-v3.py`.

```
./build-v3.sh
```
