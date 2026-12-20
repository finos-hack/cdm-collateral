"""Build the body of article.md from version 1.14 of the on-chain privacy design.

    python build_article.py            (needs markdown and playwright; uses Microsoft Edge)

LinkedIn articles have no tables and do not render Mermaid. The script therefore:
- copies the ten figures out of docs/architecture/OnChain-Privacy-Design-v1.14.docx into images/fig-NN.png, in the
  order the Word build placed them (one per Mermaid block, captions as in word-build/build.py);
- renders every Markdown table of docs/architecture/onchain-privacy.md to images/table-NN.png with Edge headless;
- writes the text between the BEGIN and END markers of article.md, with each figure and table replaced by an image
  line, so that article_html.py turns it into a captioned image and an insertion marker.
The text is otherwise the design document as it stands, from "How to read this document" to the end, as in the Word
build.
"""
import os, re, zipfile
import markdown
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", "..", ".."))
SRC = os.path.join(ROOT, "docs", "architecture", "onchain-privacy.md")
DOCX = os.path.join(ROOT, "docs", "architecture", "OnChain-Privacy-Design-v1.14.docx")
IMG = os.path.join(HERE, "images")
ART = os.path.join(HERE, "article.md")
BEGIN, END = "<!-- BEGIN GENERATED: build_article.py -->", "<!-- END GENERATED -->"

# Figure captions, in document order, as in docs/architecture/word-build/build.py.
CAPS = ["Where each solution keeps the deal record", "Architecture overview", "Envelope structure",
        "Key hierarchy and distribution", "Member change", "Step sequence", "Step states",
        "Asset encumbrance flow", "Regulator access and dispute sequence", "Prototype phases"]

CSS = """
body{margin:0;padding:24px;background:#fff;font:15px/1.4 Arial,Helvetica,sans-serif;color:#1a1a1a}
table{border-collapse:collapse;width:100%}
th,td{border:1px solid #ccc;padding:6px 9px;text-align:left;vertical-align:top}
th{background:#1F4E79;color:#fff;font-weight:bold}
tr:nth-child(even) td{background:#f5f8fb}
code{font:13px Consolas,monospace;background:#eef1f4;padding:0 3px;border-radius:2px}
"""


def figures_from_docx():
    """Return the docx's figure images in document order."""
    z = zipfile.ZipFile(DOCX)
    doc = z.read("word/document.xml").decode("utf-8")
    rels = z.read("word/_rels/document.xml.rels").decode("utf-8")
    target = dict(re.findall(r'Id="(rId\d+)"[^>]*Target="(media/[^"]+)"', rels))
    ids = re.findall(r'r:embed="(rId\d+)"', doc)
    assert len(ids) == len(CAPS), ids
    return [z.read("word/" + target[i]) for i in ids]


def main():
    os.makedirs(IMG, exist_ok=True)
    src = open(SRC, encoding="utf-8").read().replace("\r\n", "\n")
    body = src[src.index("**How to read this document.**"):]

    for i, png in enumerate(figures_from_docx(), 1):
        open(os.path.join(IMG, f"fig-{i:02d}.png"), "wb").write(png)

    lines = body.split("\n")
    out, tables = [], []
    heading, nfig, i = "", 0, 0
    while i < len(lines):
        line = lines[i]
        m = re.match(r"^#{2,4} (.*)", line)
        if m:
            heading = m.group(1)
        if line.startswith("```mermaid"):
            i += 1
            while not lines[i].startswith("```"):
                i += 1
            nfig += 1
            out.append(f"![Figure {nfig}: {CAPS[nfig - 1]}](images/fig-{nfig:02d}.png)")
            i += 1
            continue
        if (line.startswith("|") and i + 1 < len(lines)
                and re.fullmatch(r"\|(\s*:?-+:?\s*\|)+", lines[i + 1].strip())):
            j = i + 2
            while j < len(lines) and lines[j].startswith("|"):
                j += 1
            tables.append("\n".join(lines[i:j]))
            n = len(tables)
            where = re.sub(r"[`*]", "", heading)
            out.append(f"![Table {n}, section {where}](images/table-{n:02d}.png)")
            i = j
            continue
        out.append(line)
        i += 1
    assert nfig == len(CAPS), nfig

    with sync_playwright() as p:
        b = p.chromium.launch(channel="msedge")
        page = b.new_page(viewport={"width": 1200, "height": 800}, device_scale_factor=2)
        for n, t in enumerate(tables, 1):
            page.set_content(f"<!doctype html><meta charset='utf-8'><style>{CSS}</style>"
                             + markdown.markdown(t, extensions=["tables"]))
            page.locator("body").screenshot(path=os.path.join(IMG, f"table-{n:02d}.png"))
        b.close()

    gen = "\n".join(out).rstrip() + "\n"
    art = open(ART, encoding="utf-8").read()
    a, z = art.index(BEGIN) + len(BEGIN), art.index(END)
    open(ART, "w", encoding="utf-8", newline="\n").write(art[:a] + "\n\n" + gen + "\n" + art[z:])
    print(f"{nfig} figures, {len(tables)} tables, {len(gen)} characters of text")


if __name__ == "__main__":
    main()
