#!/usr/bin/env bash
# Builds the Word version of docs/architecture/ephemeral-deal-replication.md (design #3).
# Needs: python3, pandoc, rsvg-convert, LibreOffice (soffice), poppler-utils (pdfinfo, pdftotext), zip.
# Output: docs/architecture/Ephemeral-Deal-Replication-Design-v<VER>.docx, where VER is set in build-v3.py.
set -euo pipefail
cd "$(dirname "$0")"
VER=$(python3 -c 'import re;print(re.search(r"^VER=\"([^\"]+)\"",open("build-v3.py").read(),re.M).group(1))')
export VER
mkdir -p work
rm -f work/pages-v3.json
# Page numbers in the table of contents come from a rendered PDF; repeat until they stop changing.
for i in 1 2 3 4 5; do
  python3 build-v3.py >/dev/null
  soffice --headless --convert-to pdf --outdir work "work/Ephemeral-Deal-Replication-Design-v$VER.docx" >/dev/null 2>&1
  cp -f work/pages-v3.json work/pages-v3.prev 2>/dev/null || true
  python3 pages-v3.py >/dev/null
  if [ "$i" -gt 1 ] && cmp -s work/pages-v3.json work/pages-v3.prev; then break; fi
done
(cd work && zip -d "Ephemeral-Deal-Replication-Design-v$VER.docx" '*/' >/dev/null 2>&1 || true)
cp "work/Ephemeral-Deal-Replication-Design-v$VER.docx" ..
echo "built docs/architecture/Ephemeral-Deal-Replication-Design-v$VER.docx"
