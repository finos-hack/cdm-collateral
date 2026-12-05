import re,sys,shutil,zipfile,subprocess,os
HERE=os.path.dirname(os.path.abspath(__file__))
SRC=os.path.join(HERE,"..","onchain-privacy.md")
OUT=os.path.join(HERE,"work"); IMG=os.path.join(OUT,"figs"); REF=os.path.join(HERE,"template")
os.makedirs(OUT,exist_ok=True)
VER="1.13"
caps=["Where each solution keeps the deal record","Architecture overview","Envelope structure","Key hierarchy and distribution","Member change",
"Step sequence","Step states","Asset encumbrance flow","Regulator access and dispute sequence","Prototype phases"]
s=open(SRC).read()
body=s[s.index("**How to read this document.**"):]
n=[0]
def img(m):
    n[0]+=1; i=n[0]
    return f'![](%s/fig-%d.png){{width=6.3in}}\n\n::: {{custom-style="Caption"}}\nFigure %d: %s\n:::\n' % (IMG,i,i,caps[i-1])
body=re.sub(r"```mermaid\n.*?\n```\n",img,body,flags=re.S)
assert n[0]==len(caps),n[0]
body=re.sub(r"^## (\d)", r"# \1",body,flags=re.M); body=re.sub(r"^### ",  "## ",body,flags=re.M)
body=body.replace("[`onchain-privacy-canton.md`](onchain-privacy-canton.md)","`onchain-privacy-canton.md`")
toc='::: {custom-style="TOCTitle"}\nContents\n:::\n\n::: {custom-style="TOC 1"}\nTOCPLACEHOLDER\n:::'
front=f'''::: {{custom-style="DocTitle"}}
On-Chain Privacy Design
:::

::: {{custom-style="DocSubtitle"}}
Encrypted Deal Streams with Shared-Chain Evidence and Selective Proofs
:::

::: {{custom-style="DocType"}}
Design Document — Revised
:::

::: {{custom-style="DocMeta"}}
Version {VER}  |  5 December 2026  |  Encumbrance proofs in phase 1
:::

| Status | Draft |
|---|---|
| Change in this version | Since version 1.12: encumbrance proofs and the holder of record move into phase 1; escrow, member change, key destruction and release amendment form phase 3; the remaining flows form phase 4 (section 15). |
| Source of record | `docs/architecture/onchain-privacy.md`, branch `investigation/onchain-data-protection`, repository `finos-hack/cdm-collateral` |
| Open items | Network rulebook items (section 16.2); conditions before production (section 16.3). |

{toc}

'''
def fix_tables(t):
    L=t.split("\n"); out=[]
    i=0
    while i<len(L):
        if i+1<len(L) and L[i].startswith("|") and re.fullmatch(r"\|(\s*:?-+:?\s*\|)+",L[i+1].strip()):
            j=i+2
            while j<len(L) and L[j].startswith("|"): j+=1
            rows=[[c.strip() for c in r.strip().strip("|").split("|")] for r in [L[i]]+L[i+2:j]]
            n=len(rows[0]); avg=[]
            for k in range(n):
                v=[len(r[k]) for r in rows if k<len(r)]
                avg.append(max(4,(sum(v)/len(v))**0.75+max(v)**0.25*2))
            lw=[max(len(x) for r in rows if k<len(r) for x in re.sub(r"[*`]","",r[k]).split() or [""]) for k in range(n)]
            tot=sum(avg); w=[max(4,round(60*a/tot),round((min(lw[k],22)+3)*60/95)) for k,a in enumerate(avg)]
            out+= [L[i], "|"+"|".join("-"*x for x in w)+"|"] + L[i+2:j]; i=j
        else: out.append(L[i]); i+=1
    return "\n".join(out)
open(f"{OUT}/formal.md","w").write(fix_tables(front+body))
# reference doc with added styles
ref=f"{OUT}/refun"; shutil.rmtree(ref,ignore_errors=True); shutil.copytree(REF,ref)
st=open(f"{ref}/word/styles.xml").read()
F='<w:rFonts w:ascii="Arial" w:cs="Arial" w:eastAsia="Arial" w:hAnsi="Arial"/>'
def p(id,name,rpr,ppr): return f'<w:style w:type="paragraph" w:customStyle="1" w:styleId="{id}"><w:name w:val="{name}"/><w:basedOn w:val="Normal"/><w:pPr>{ppr}</w:pPr><w:rPr>{F}{rpr}</w:rPr></w:style>'
add=(p("DocTitle","DocTitle",'<w:b/><w:bCs/><w:color w:val="1F4E79"/><w:sz w:val="48"/><w:szCs w:val="48"/>','<w:spacing w:before="400" w:after="100"/>')
+p("DocSubtitle","DocSubtitle",'<w:color w:val="2E75B6"/><w:sz w:val="28"/><w:szCs w:val="28"/>','<w:spacing w:after="200"/>')
+p("DocType","DocType",'<w:i/><w:iCs/><w:sz w:val="22"/><w:szCs w:val="22"/>','<w:spacing w:after="60"/>')
+p("DocMeta","DocMeta",'<w:color w:val="666666"/><w:sz w:val="18"/><w:szCs w:val="18"/>','<w:spacing w:after="300"/>')
+p("TOCTitle","TOC Title",'<w:b/><w:bCs/><w:color w:val="1F4E79"/><w:sz w:val="32"/><w:szCs w:val="32"/>','<w:keepNext/><w:pageBreakBefore/><w:spacing w:before="0" w:after="200"/>')
+p("Compact","Compact",'','<w:spacing w:before="20" w:after="40"/>')
+p("TableText","TableText",'<w:sz w:val="17"/><w:szCs w:val="17"/>','<w:spacing w:before="30" w:after="30"/>')
+p("BodyText","Body Text",'','<w:spacing w:before="60" w:after="120"/>')
+p("FirstParagraph","First Paragraph",'','<w:spacing w:before="60" w:after="120"/>')
+'<w:style w:type="character" w:customStyle="1" w:styleId="VerbatimChar"><w:name w:val="Verbatim Char"/><w:rPr><w:rFonts w:ascii="Consolas" w:hAnsi="Consolas" w:cs="Consolas"/><w:sz w:val="17"/></w:rPr></w:style>'
+'<w:style w:type="table" w:customStyle="1" w:styleId="Table"><w:name w:val="Table"/><w:basedOn w:val="TableNormal"/><w:tblPr><w:tblBorders>'
+"".join(f'<w:{e} w:val="single" w:sz="4" w:space="0" w:color="CCCCCC"/>' for e in ["top","left","bottom","right","insideH","insideV"])
+'</w:tblBorders><w:tblCellMar><w:top w:w="50" w:type="dxa"/><w:left w:w="90" w:type="dxa"/><w:bottom w:w="50" w:type="dxa"/><w:right w:w="90" w:type="dxa"/></w:tblCellMar></w:tblPr>'
+'<w:tblStylePr w:type="firstRow"><w:rPr><w:b/><w:bCs/><w:color w:val="FFFFFF"/></w:rPr><w:tcPr><w:shd w:val="clear" w:color="auto" w:fill="2E75B6"/></w:tcPr></w:tblStylePr></w:style>')
assert "</w:styles>" in st; open(f"{ref}/word/styles.xml","w").write(st.replace("</w:styles>",add+"</w:styles>"))
ft=open(f"{ref}/word/footer1.xml").read(); assert "Confidential — Production Design v1.3" in ft
open(f"{ref}/word/footer1.xml","w").write(ft.replace("Confidential — Production Design v1.3",f"On-Chain Privacy Design v{VER}"))
hd=open(f"{ref}/word/header1.xml").read(); open(f"{ref}/word/header1.xml","w").write(hd.replace(" — Revised",""))
refdoc=f"{OUT}/ref.docx"
if os.path.exists(refdoc): os.remove(refdoc)
subprocess.check_call(f"cd {ref} && zip -XrDyq {refdoc} .",shell=True)
out=f"{OUT}/OnChain-Privacy-Design-v{VER}.docx"
subprocess.check_call(["pandoc",f"{OUT}/formal.md","-f","markdown+pipe_tables","-o",out,f"--reference-doc={refdoc}","--columns=10"])
import zipfile, json
PAGES=json.load(open(f"{OUT}/pages.json")) if os.path.exists(f"{OUT}/pages.json") else {}
def make_toc(d):
    heads=[]
    for m in re.finditer(r'<w:bookmarkStart w:id="\d+" w:name="([^"]+)" /><w:p><w:pPr><w:pStyle w:val="Heading([12])" /></w:pPr>(.*?)</w:p>',d):
        txt="".join(re.findall(r'<w:t[^>]*>([^<]*)</w:t>',m.group(3)))
        heads.append((m.group(1),int(m.group(2)),txt))
    json.dump([h for h in heads],open(f"{OUT}/heads.json","w"))
    R='<w:r><w:fldChar w:fldCharType="%s"/></w:r>'
    ps=[]
    for i,(bm,lvl,txt) in enumerate(heads):
        pg=str(PAGES.get(bm,"00"))
        ppr=f'<w:pPr><w:pStyle w:val="TOC{lvl}"/><w:tabs><w:tab w:val="right" w:leader="dot" w:pos="9350"/></w:tabs><w:spacing w:before="{80 if lvl==1 else 0}" w:after="20"/>{"<w:ind w:left=\"360\"/>" if lvl==2 else ""}</w:pPr>'
        pre=(R%"begin"+'<w:r><w:instrText xml:space="preserve"> TOC \\o "1-2" \\h \\z \\u </w:instrText></w:r>'+R%"separate") if i==0 else ""
        rb='<w:rPr><w:b/></w:rPr>' if lvl==1 else ''
        t=txt.replace("&","&amp;") if "&amp;" not in txt else txt
        link=(f'<w:hyperlink w:anchor="{bm}" w:history="1"><w:r>{rb}<w:t xml:space="preserve">{t}</w:t></w:r><w:r><w:tab/></w:r>'
              +R%"begin"+f'<w:r><w:instrText xml:space="preserve"> PAGEREF {bm} \\h </w:instrText></w:r>'+R%"separate"
              +f'<w:r>{rb}<w:t>{pg}</w:t></w:r>'+R%"end"+'</w:hyperlink>')
        ps.append(f'<w:p>{ppr}{pre}{link}</w:p>')
    ps.append('<w:p><w:pPr><w:pStyle w:val="TOC1"/></w:pPr>'+R%"end"+'</w:p>')
    ps.append('<w:p><w:r><w:br w:type="page"/></w:r></w:p>')
    m=re.search(r'<w:p><w:pPr><w:pStyle w:val="TOC1" /></w:pPr><w:r><w:t xml:space="preserve">TOCPLACEHOLDER</w:t></w:r></w:p>',d)
    assert m, "placeholder"
    return d[:m.start()]+"".join(ps)+d[m.end():]
z=zipfile.ZipFile(out); files={n:z.read(n) for n in z.namelist()}; z.close()
d=files["word/document.xml"].decode()
d=re.sub(r"<w:tc>.*?</w:tc>",lambda m:m.group(0).replace('<w:pStyle w:val="Compact" />','<w:pStyle w:val="TableText" />').replace('<w:pStyle w:val="Compact"/>','<w:pStyle w:val="TableText"/>'),d,flags=re.S)
d=make_toc(d)
files["word/document.xml"]=d.encode()
st=files["word/styles.xml"].decode()
m=re.search(r'<w:style [^>]*w:styleId="Caption"[^>]*>.*?</w:style>',st,flags=re.S); cs=m.group(0)
cs2=re.sub(r'<w:jc [^>]*/>','',cs).replace('</w:pPr>','<w:jc w:val="center"/></w:pPr>',1)
st=st[:m.start()]+cs2+st[m.end():]
for hid in ["Heading1","Heading2","Heading3","Heading4"]:
    m=re.search(r'<w:style [^>]*w:styleId="%s"[^>]*>.*?</w:style>'%hid,st,flags=re.S)
    if m and "<w:keepNext" not in m.group(0):
        blk=m.group(0)
        blk2=blk.replace("<w:pPr>","<w:pPr><w:keepNext/><w:keepLines/>",1) if "<w:pPr>" in blk else blk.replace("<w:rPr>","<w:pPr><w:keepNext/><w:keepLines/></w:pPr><w:rPr>",1)
        st=st.replace(blk,blk2)
files["word/styles.xml"]=st.encode()
d=files["word/document.xml"].decode()
d=re.sub(r'<w:pPr>(<w:numPr>.*?</w:numPr>)(<w:pStyle [^>]*/>)',r'<w:pPr>\2\1',d)
d=re.sub(r"<w:tr>\s*<w:trPr>","<w:tr><w:trPr><w:cantSplit/>",d)
d=re.sub(r"<w:tr>\s*<w:tc>","<w:tr><w:trPr><w:cantSplit/></w:trPr><w:tc>",d)
d=re.sub(r'(<w:tblPr>.*?)(<w:jc [^>]*/>)(.*?</w:tblPr>)',lambda m: m.group(1)+m.group(3) if False else m.group(1).replace('<w:tblW','JCMARK<w:tblW',0)+m.group(3),d)
d=d.replace('<w:jc w:val="start" />','')
files["word/document.xml"]=d.encode()
nb=files["word/numbering.xml"].decode()
nb=re.sub(r'(<w:nsid w:val=")([0-9A-Fa-f]+)(")',lambda m:m.group(1)+m.group(2).zfill(8)[-8:]+m.group(3),nb)
files["word/numbering.xml"]=nb.encode()
sg=('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:settings xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math">'
 '<w:zoom w:percent="100"/><w:proofState w:spelling="clean" w:grammar="clean"/><w:defaultTabStop w:val="720"/>'
 '<w:characterSpacingControl w:val="doNotCompress"/><w:compat><w:compatSetting w:name="compatibilityMode" w:uri="http://schemas.microsoft.com/office/word" w:val="15"/></w:compat>'
 '<m:mathPr><m:mathFont m:val="Cambria Math"/></m:mathPr><w:themeFontLang w:val="en-US"/>'
 '<w:clrSchemeMapping w:bg1="light1" w:t1="dark1" w:bg2="light2" w:t2="dark2" w:accent1="accent1" w:accent2="accent2" w:accent3="accent3" w:accent4="accent4" w:accent5="accent5" w:accent6="accent6" w:hyperlink="hyperlink" w:followedHyperlink="followedHyperlink"/>'
 '<w:decimalSymbol w:val="."/><w:listSeparator w:val=","/></w:settings>')
files["word/settings.xml"]=sg.encode()
rels=files["word/_rels/document.xml.rels"].decode()
for n in [n for n in files if n.startswith("word/media/")]:
    if n[5:] not in rels: del files[n]
ct=files["[Content_Types].xml"].decode()
if 'Extension="png"' not in ct: ct=ct.replace("<Default ",'<Default Extension="png" ContentType="image/png"/><Default ',1)
files["[Content_Types].xml"]=ct.encode()
z=zipfile.ZipFile(out,"w",zipfile.ZIP_DEFLATED)
for n,b in files.items():
    if not n.endswith("/"): z.writestr(n,b)
z.close(); print(out, d.count('w:val="TableText"'))
