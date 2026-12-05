#!/usr/bin/env bash
# Builds the Word version of docs/architecture/onchain-privacy.md.
# Needs: python3, pandoc, rsvg-convert, LibreOffice (soffice), poppler-utils (pdfinfo, pdftotext), zip.
# Output: docs/architecture/OnChain-Privacy-Design-v<VER>.docx, where VER is set in build.py.
set -euo pipefail
cd "$(dirname "$0")"
VER=$(python3 -c 'import re;print(re.search(r"^VER=\"([^\"]+)\"",open("build.py").read(),re.M).group(1))')
export VER
mkdir -p work
python3 figs.py work/figs
rm -f work/pages.json
# Page numbers in the table of contents come from a rendered PDF; repeat until they stop changing.
for i in 1 2 3 4 5; do
  python3 build.py >/dev/null
  soffice --headless --convert-to pdf --outdir work "work/OnChain-Privacy-Design-v$VER.docx" >/dev/null 2>&1
  cp -f work/pages.json work/pages.prev 2>/dev/null || true
  python3 pages.py >/dev/null
  if [ "$i" -gt 1 ] && cmp -s work/pages.json work/pages.prev; then break; fi
done
(cd work && zip -d "OnChain-Privacy-Design-v$VER.docx" '*/' >/dev/null 2>&1 || true)
cp "work/OnChain-Privacy-Design-v$VER.docx" ..
echo "built docs/architecture/OnChain-Privacy-Design-v$VER.docx"
