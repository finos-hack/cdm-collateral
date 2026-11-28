"""Generate a paste-ready article.html from an article.md: python article_html.py <post_dir>/article.md <post_dir>/article.html (needs the markdown package)."""
import re, sys, markdown
src = open(sys.argv[1], encoding='utf-8').read()
fm = re.match(r'^---\n(.*?)\n---\n', src, re.S)
body = src[fm.end():]
body = re.sub(r'<!--.*?-->\n*', '', body, flags=re.S)
title = re.search(r'^title: "(.*)"', fm.group(1), re.M).group(1)
cover = re.search(r'^cover: (.*)', fm.group(1), re.M).group(1)
html = markdown.markdown(body)
html = re.sub(r'<p><img alt="([^"]*)" src="([^"]*)" /></p>',
              r'<p class="marker">[IMAGE \2: \1. Insert in the editor here]</p>', html)
out = f'''<!doctype html>
<meta charset="utf-8">
<title>{title}</title>
<!--
  PASTE-READY COPY of article.md for LinkedIn's Article editor. Generated from article.md; edit that file and
  regenerate this one.
  1. Open this file in a browser. 2. Select all, copy. 3. In LinkedIn "Write article", paste into the body; move the
  <h1> into the title field. 4. Set the cover to {cover} with the cover button, and insert each marked image by hand
  (pasted images are stripped). Check the formatting after pasting.
-->
<style>
  body{{max-width:720px;margin:2rem auto;padding:0 1rem;font:17px/1.6 Georgia,serif;color:#1a1a1a}}
  h1{{font-size:2rem;line-height:1.2}}
  h2{{font-size:1.35rem;margin-top:2rem}}
  .marker{{font:13px/1.4 system-ui,sans-serif;color:#a00}}
  code{{font:15px/1.5 ui-monospace,Menlo,Consolas,monospace;background:#f4f4f4;padding:.1em .3em;border-radius:3px}}
</style>

<p class="marker">[COVER {cover}: set as the article cover with LinkedIn's cover button]</p>
{html}
'''
open(sys.argv[2], 'w', encoding='utf-8', newline='\n').write(out)
