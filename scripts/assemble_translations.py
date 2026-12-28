#!/usr/bin/env python3
"""Integrate generated HTML into a review branch, never overwrite main automatically."""
import json,re,shutil,sys
from pathlib import Path
from xml.etree import ElementTree as ET
from bs4 import BeautifulSoup
from translate_site import LANGS, SITE, source_pages, manual, add_language, read, save, route, localized_routes
bundle=Path(sys.argv[1])
langs=("ar","fa","ru")
for l in langs:
    expected={Path(l)/p for p in source_pages}
    actual={p.relative_to(bundle) for p in (bundle/l/"projects").rglob("index.html")}
    if expected!=actual:raise RuntimeError(f"{l}: {len(actual)}/{len(expected)} pages; missing {expected-actual}")
    shutil.copytree(bundle/l,l,dirs_exist_ok=True)
for p in source_pages:
    s=read(p);add_language(s,"en",route(p));save(s,p)
# Update localized home links, including dynamically rendered project cards.
for l in langs:
    p=Path(l)/"index.html";s=p.read_text()
    s=re.sub(r"const projectPath='/projects/'[^;]+; const url=[^;]+;",lambda m:m.group(0).split(";")[0]+"; const url='/"+l+"'+projectPath;",s)
    s=s.replace("const url='/projects/'+r.n.toLowerCase()", "const url='/"+l+"/projects/'+r.n.toLowerCase()")
    def update(m):
        v=m.group(1)
        if v.startswith("/projects/"):return 'href="/'+l+v+'"'
        return m.group(0)
    s=re.sub(r'href="(/projects/[^"]*)"',update,s)
    pattern=r"var REPOS=(\[[\s\S]*?\]);\s*var ORDER"
    m=re.search(pattern,s)
    data=json.loads(m.group(1))
    for row in data:
        row["sub"]=[["/"+l+url if url.startswith("/projects/") else url,t] for url,t in row["sub"]]
    s=re.sub(pattern,lambda _: "var REPOS="+json.dumps(data,ensure_ascii=False)+";\n  var ORDER",s)
    p.write_text(s)
    soup=read(p)
    for note in soup.select(".locale-notice"):
        note.string={"ar":"صفحات المشروعات التقنية متاحة أيضًا بالعربية؛ الترجمات الآلية تحمل تنبيهًا مستقلًا.","fa":"صفحه‌های فنی پروژه‌ها به فارسی نیز در دسترس‌اند؛ ترجمه‌های ماشینی با هشدار مشخص شده‌اند.","ru":"Технические страницы доступны также на русском; машинные переводы помечены отдельно."}[l]
    save(soup,p)
# Generate sitemap from all actual static routes, excluding the custom error page.
urls=[]
for p in sorted(Path(".").rglob("*.html")):
    if p.name=="404.html" or any(part.startswith(".") or part in ("quality-reports","generated","collected") for part in p.parts):continue
    if p.name=="index.html":urls.append(SITE+route(p))
    else:urls.append(SITE+"/"+str(p))
ns="http://www.sitemaps.org/schemas/sitemap/0.9"
ET.register_namespace("",ns)
root=ET.Element("{"+ns+"}urlset")
for url in sorted(set(urls)):
    ET.SubElement(ET.SubElement(root,"{"+ns+"}url"),"{"+ns+"}loc").text=url
ET.ElementTree(root).write("sitemap.xml",encoding="utf-8",xml_declaration=True)
# Increase audit parallelism to account for four complete project catalogues.
workflow=Path(".github/workflows/website-quality.yml")
s=workflow.read_text().replace("max-parallel: 8","max-parallel: 12").replace("shard: [0, 1, 2, 3, 4, 5, 6, 7]","shard: ["+", ".join(map(str,range(24)))+"]").replace("SHARD_COUNT: 8","SHARD_COUNT: 24").replace("len(b)==8","len(b)==24")
workflow.write_text(s)
Path("translations/reports").mkdir(parents=True,exist_ok=True)
for l in langs:shutil.copy(bundle/f"translation-{l}.json",f"translations/reports/translation-{l}.json")
print(f"Verified project route coverage: {len(source_pages)} per language; {len(set(urls))} sitemap entries")
