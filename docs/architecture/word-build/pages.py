import json,subprocess,re,sys
import os
W=os.path.join(os.path.dirname(os.path.abspath(__file__)),"work"); os.chdir(W)
VER=os.environ["VER"]; heads=json.load(open("heads.json")); pdf=f"OnChain-Privacy-Design-v{VER}.pdf"
n=int(re.search(r"Pages:\s+(\d+)",subprocess.check_output(["pdfinfo",pdf]).decode()).group(1))
pages=[subprocess.check_output(["pdftotext","-f",str(i),"-l",str(i),"-layout",pdf,"-"]).decode() for i in range(1,n+1)]
norm=lambda x: re.sub(r"\s+"," ",x).strip()
start=next(i for i,p in enumerate(pages) if "How to read this document" in p)
res={}; cur=start
for bm,lvl,txt in heads:
    key=norm(txt)[:28]
    for i in range(cur,n):
        if any(norm(l).startswith(key) for l in pages[i].splitlines()):
            res[bm]=i+1; cur=i; break
    else: print("MISSING",txt)
json.dump(res,open("pages.json","w")); print(len(res), list(res.items())[:4])
