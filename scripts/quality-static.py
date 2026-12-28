#!/usr/bin/env python3
"""Static, link, metadata and registry checks for every tracked HTML page."""
import concurrent.futures as cf
import json, os, re, subprocess, sys, time
from pathlib import Path
from urllib.parse import urljoin, urlsplit, unquote
from xml.etree import ElementTree as ET
import requests
from bs4 import BeautifulSoup

ROOT = Path.cwd()
SITE = "https://yamenetoo.github.io/"
HOST = urlsplit(SITE).netloc
OUT = Path("quality-reports/static")
OUT.mkdir(parents=True, exist_ok=True)
tracked = set(subprocess.check_output(["git","ls-files","-z"]).decode().split("\0")) - {""}
pages = sorted(p for p in tracked if p.endswith(".html"))
issues, external, registries, documents = [], {}, {}, {}
def issue(level, kind, page, detail):
    issues.append(dict(level=level, kind=kind, page=page, detail=str(detail)))
def route(p):
    return "/" if p == "index.html" else "/" + (p[:-10] if p.endswith("/index.html") else p)
def local_target(path):
    p = unquote(path).lstrip("/")
    if not p or path.endswith("/"): p += "index.html"
    if p in tracked: return p
    if p + "/index.html" in tracked: return p + "/index.html"
    return None
def check_url(raw, source, base):
    raw = raw.strip()
    if not raw or raw.startswith(("mailto:","tel:","data:","javascript:","blob:")): return
    u = urlsplit(urljoin(base, raw))
    if u.scheme not in ("http","https"): return
    if u.netloc.lower() == HOST:
        t = local_target(u.path)
        if not t:
            issue("error","internal-link",source,raw)
        elif u.fragment and t.endswith(".html") and not u.fragment.startswith(":~:text="):
            s = documents.get(t)
            if s and not (s.find(id=unquote(u.fragment)) or s.find("a",attrs={"name":unquote(u.fragment)})):
                issue("error","fragment",source,raw)
        return
    url = u._replace(fragment="").geturl()
    external.setdefault(url,set()).add(source)
    if u.netloc == "pypi.org":
        m = re.match(r"/project/([^/]+)",u.path)
        if m: registries[("PyPI",m[1])] = url
    if u.netloc in ("cran.r-project.org","cloud.r-project.org","cran.rstudio.com"):
        m = re.search(r"(?:[?&]package=|/packages/|/web/packages/)([A-Za-z0-9.]+)",url)
        if m: registries[("CRAN",m[1])] = url
def css_urls(text):
    return [m.group(2).strip() for m in re.finditer(r"""url\(\s*(['"]?)(.*?)\1\s*\)""",text,re.I) if m.group(2).strip()]
for p in pages:
    documents[p] = BeautifulSoup(Path(p).read_text(encoding="utf-8"),"html.parser")
for p,s in documents.items():
    base = urljoin(SITE,route(p))
    if not s.title or not s.title.get_text(strip=True): issue("error","seo-title",p,"Missing title")
    if len(s.find_all("h1")) != 1: issue("warning","seo-h1",p,"Expected exactly one H1")
    if not s.html or not s.html.get("lang"): issue("error","language",p,"Missing html lang")
    for key in ("description","viewport"):
        if not s.find("meta",attrs={"name":key,"content":True}): issue("warning","seo-"+key,p,"Missing metadata")
    if p != "404.html":
        can = s.find("link",rel="canonical")
        if not can or can.get("href") != base: issue("error","canonical",p,"Expected "+base)
        for key in ("og:title","og:description","og:image"):
            if not s.find("meta",property=key): issue("warning","social-metadata",p,key)
    for img in s.find_all("img"):
        if not img.has_attr("alt"): issue("error","image-alt",p,img.get("src",""))
    ids = set()
    for tag in s.find_all(id=True):
        if tag["id"] in ids: issue("error","duplicate-id",p,tag["id"])
        ids.add(tag["id"])
    for tag in s.find_all(True):
        for attr in ("href","src","poster","data-src"):
            if tag.get(attr): check_url(tag[attr],p,base)
        for src in tag.get("srcset","").split(","):
            if src.strip() and not src.strip().startswith("data:"): check_url(src.strip().split()[0],p,base)
        for u in css_urls(tag.get("style","")): check_url(u,p,base)
    for style in s.find_all("style"):
        for u in css_urls(style.get_text()): check_url(u,p,base)
    for i,tag in enumerate(s.find_all("script")):
        if tag.get("src"): continue
        typ = tag.get("type","").lower()
        body = tag.string or tag.get_text()
        if typ == "application/ld+json":
            try: json.loads(body)
            except Exception as e: issue("error","structured-data",p,e)
        if typ not in ("","text/javascript","application/javascript","module") or not body.strip(): continue
        cmd = ["node","--check"] + (["--input-type=module"] if typ=="module" else [])
        r = subprocess.run(cmd,input=body,text=True,capture_output=True)
        if r.returncode: issue("error","javascript-syntax",p,f"script {i}: {r.stderr[:500]}")
for p in sorted(tracked):
    if p.endswith(".css"):
        for u in css_urls(Path(p).read_text(encoding="utf-8")): check_url(u,p,urljoin(SITE,p))
    if p.endswith(".js") and not p.startswith("scripts/"):
        r = subprocess.run(["node","--check",p],capture_output=True,text=True)
        if r.returncode: issue("error","javascript-syntax",p,r.stderr[:500])
try:
    loc = [x.text for x in ET.parse("sitemap.xml").getroot().findall("{*}url/{*}loc")]
    expected = {urljoin(SITE,route(p)) for p in pages if p!="404.html"}
    for x in sorted(expected-set(loc)): issue("error","sitemap","sitemap.xml","Missing "+x)
    for x in sorted(set(loc)-expected): issue("error","sitemap","sitemap.xml","Unexpected "+str(x))
    if len(loc)!=len(set(loc)): issue("error","sitemap","sitemap.xml","Duplicate entries")
except Exception as e: issue("error","sitemap","sitemap.xml",e)
if "Sitemap: "+SITE+"sitemap.xml" not in Path("robots.txt").read_text(): issue("error","robots","robots.txt","Missing sitemap reference")
if "404.html" not in pages: issue("error","404","404.html","Missing custom error page")
# External sites can block automated clients. Distinguish confirmed 404/410 from transient responses.
UA = {"User-Agent":"AcademicPortfolioQualityGuard/1.0 (+https://yamenetoo.github.io/)"}
def fetch(url, stream=True):
    for attempt in range(2):
        try:
            r = requests.get(url,headers=UA,timeout=(6,15),stream=stream,allow_redirects=True)
            if r.status_code not in (429,500,502,503,504) or attempt==1: return r
            r.close()
        except requests.RequestException:
            if attempt==1: raise
        time.sleep(1)
def external_check(item):
    url,sources = item
    kind = "doi" if urlsplit(url).netloc in ("doi.org","dx.doi.org") else "external-link"
    try:
        # DOI registry resolution avoids publisher bot blocks.
        target = url
        if kind=="doi": target = "https://doi.org/api/handles/"+urlsplit(url).path.lstrip("/")
        with fetch(target,stream=kind!="doi") as r:
            code = r.status_code
            if kind=="doi" and code==200 and r.json().get("responseCode")!=1:
                return dict(url=url,sources=sorted(sources),status=code,kind=kind,level="warning",detail="DOI handle not confirmed")
            level = "error" if code in (404,410) else "warning" if code>=400 else "pass"
            return dict(url=url,sources=sorted(sources),status=code,kind=kind,level=level,detail=r.url)
    except Exception as e:
        return dict(url=url,sources=sorted(sources),status=None,kind=kind,level="warning",detail=str(e))
with cf.ThreadPoolExecutor(max_workers=8) as pool:
    results = list(pool.map(external_check,sorted(external.items())))
for r in results:
    if r["level"]!="pass": issue(r["level"],r["kind"],", ".join(r["sources"]),f'{r["url"]}: {r["status"]} {r["detail"]}')
versions=[]
for (registry,name),url in sorted(registries.items()):
    api = f"https://pypi.org/pypi/{name}/json" if registry=="PyPI" else f"https://crandb.r-pkg.org/{name}"
    try:
        with fetch(api,False) as r:
            r.raise_for_status()
            d=r.json()
            v=d["info"]["version"] if registry=="PyPI" else d["Version"]
            versions.append(dict(registry=registry,name=name,version=v,status="verified"))
    except Exception as e:
        versions.append(dict(registry=registry,name=name,version=None,status="unverified"))
        issue("warning","registry",name,e)
report=dict(pages=len(pages),content_pages=len(pages)-int("404.html" in pages),external_links=len(external),external_results=results,versions=versions,issues=issues)
(OUT/"report.json").write_text(json.dumps(report,indent=2,ensure_ascii=False))
errors=sum(x["level"]=="error" for x in issues)
warnings=sum(x["level"]=="warning" for x in issues)
lines=["# Website Quality Guard — static",f"Pages: {len(pages)} | External URLs: {len(external)} | Errors: {errors} | Warnings: {warnings}","","## Registry versions"]+[f'- {v["registry"]}: {v["name"]} — {v["version"] or "unverified"}' for v in versions]+["","## Findings"]+[f'- **{i["level"]}** {i["kind"]}: {i["page"]} — {i["detail"]}' for i in issues]
(OUT/"report.md").write_text("\n".join(lines)+"\n")
if os.getenv("GITHUB_STEP_SUMMARY"):
    with open(os.environ["GITHUB_STEP_SUMMARY"],"a") as f: f.write("\n".join(lines[:100])+"\n")
print(lines[1])
for item in issues:
    print(f'{item["level"].upper()} {item["kind"]}: {item["page"]} — {item["detail"]}')
sys.exit(bool(errors))
