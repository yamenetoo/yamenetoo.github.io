#!/usr/bin/env python3
"""Editorial quality guard: detectable defects, not a substitute for scientific peer review."""
from pathlib import Path
from bs4 import BeautifulSoup
import json,re,collections,subprocess
pages=[Path(x) for x in subprocess.check_output(["git","ls-files","-z"]).decode().split("\0") if x.endswith(".html")]
findings=[];roots=collections.Counter();statuses=collections.Counter()
def finding(level,kind,p,msg):findings.append({"level":level,"kind":kind,"page":str(p),"detail":msg})
def repeated(s):
    words=re.findall(r"[^\W\d_]+",s.casefold())
    return bool(re.search(r"(?iu)\b([^\W\d_]{2,})\b(?:[\s,،.!;:–-]+\1\b){3,}",s)) or (len(words)>=16 and max(collections.Counter(words).values(),default=0)/len(words)>.55)
for p in pages:
    s=BeautifulSoup(p.read_text(encoding="utf-8"),"html.parser");title=s.title.get_text(" ",strip=True) if s.title else ""
    if len(title)>180 or repeated(title):finding("error","corrupt-title",p,title[:160])
    m=s.find("meta",attrs={"name":"editorial-status"});status=m.get("content","") if m else ""
    lang=s.html.get("lang","") if s.html else ""
    parts=p.parts;is_project="projects" in parts and parts[-1]=="index.html"
    if not is_project:continue
    statuses[status or "not-reviewed"]+=1
    if len(parts)==(3 if lang=="en" else 4):
        roots[lang]+=1
        if status!="authored-root":finding("error","missing-editorial-root",p,status)
        main=s.find("main")
        if not main or len(main.get_text(" ",strip=True))<400:finding("error","thin-project-root",p,"Under 400 visible characters")
    for key,attr in (("description","name"),("og:description","property"),("og:title","property")):
        tag=s.find("meta",attrs={attr:key})
        v=tag.get("content","") if tag else ""
        if repeated(v) or len(v)>400:finding("error","corrupt-metadata",p,key)
    main=s.find("main")
    if main:
        for n in main.find_all(string=True):
            if any(t.name in ("script","style","pre","code","svg","math") for t in n.parents):continue
            if repeated(str(n)):finding("error","repeated-text",p,str(n)[:120]);break
    if status in ("machine-review-needed","source-fallback-review"):finding("warning","translation-review",p,status)
    if status=="authored-chapter-with-source" and lang!="en":finding("warning","english-source-supplement",p,"Detailed source retained in English; local lesson authored")
for l in ("en","ar","fa","ru"):
    if roots[l]!=44:finding("error","project-root-count",l,str(roots[l]))
out=Path("quality-reports/static");out.mkdir(parents=True,exist_ok=True)
report={"pages":len(pages),"roots":dict(roots),"editorial_status":dict(statuses),"errors":sum(x["level"]=="error" for x in findings),"warnings":sum(x["level"]=="warning" for x in findings),"findings":findings}
(out/"editorial-report.json").write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
print(json.dumps({k:v for k,v in report.items() if k!="findings"},ensure_ascii=False))
for x in findings:
    if x["level"]=="error":print(x)
raise SystemExit(bool(report["errors"]))
