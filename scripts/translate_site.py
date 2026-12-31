#!/usr/bin/env python3
"""Generate static multilingual technical pages, without a paid inference API.
English is the source. Never execute or translate source code or equations.
Machine translations are explicitly labelled and must be reviewed before publication.
"""
import argparse, collections, json, os, re, unicodedata
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit
from bs4 import BeautifulSoup, NavigableString, Comment
SITE="https://yamenetoo.github.io"
LANGS={"en":"English","ar":"العربية","fa":"فارسی","ru":"Русский"}
RTL={"ar","fa"}
MODEL="facebook/m2m100_418M"
NOTICE={
"ar":"ترجمة آلية للمحتوى التقني؛ راجع الأصل الإنجليزي للتحقق من المصطلحات والنتائج. المقاطع غير المؤكدة والأكواد والمعادلات تبقى بلغتها الأصلية.",
"fa":"ترجمه ماشینی محتوای فنی؛ برای بررسی اصطلاحات و نتایج به نسخه انگلیسی مراجعه کنید. بخش‌های نامطمئن، کد و فرمول‌ها به زبان اصلی باقی می‌مانند.",
"ru":"Машинный перевод технического материала; сверяйте термины и результаты с английским оригиналом. Код, формулы и сомнительные фрагменты сохранены в оригинале."}
CHECK={
"ar":("خطوات مقترحة لإعادة إنتاج الدراسة","ثبّت إصدار الكود والاعتماديات وحدد البذرة العشوائية ومصدر البيانات. ابدأ بمثال صغير، ثم احفظ المخرجات وافحص الافتراضات والمقاييس وحدود التطبيق. افصل نتائجك الجديدة عن النتائج الموثقة للمشروع."),
"fa":("گام‌های پیشنهادی برای بازتولید","نسخه کد و وابستگی‌ها، بذر تصادفی و منبع داده را ثبت کنید. از مثال کوچک آغاز کنید، خروجی‌ها را ذخیره و فرض‌ها، معیارها و حدود کاربرد را بررسی کنید. نتایج تازه را از نتایج مستند پروژه جدا کنید."),
"ru":("Рекомендуемые шаги воспроизведения","Зафиксируйте версию кода, зависимости, случайное зерно и источник данных. Начните с небольшого примера, сохраните результаты и проверьте предположения, метрики и границы применимости. Отделяйте новые результаты от документированных.")}
NAV={
"Home":["الرئيسية","خانه","Главная"],"Projects":["المشروعات","پروژه‌ها","Проекты"],"All projects":["جميع المشروعات","همه پروژه‌ها","Все проекты"],"Collaborate":["التعاون","همکاری","Сотрудничество"],"Research divisions":["الأقسام البحثية","بخش‌های پژوهشی","Направления исследований"],"Research areas":["المجالات البحثية","حوزه‌های پژوهشی","Области исследований"],"Project catalogue":["فهرس المشروعات","فهرست پروژه‌ها","Каталог проектов"],"Method and interpretation":["المنهجية والتفسير","روش و تفسیر","Метод и интерпретация"],"Step by step":["خطوة بخطوة","گام به گام","Шаг за шагом"],"Illustrative example":["مثال توضيحي","مثال توضیحی","Иллюстративный пример"],"Interactive example":["مثال تفاعلي","مثال تعاملی","Интерактивный пример"],"What to watch for":["محاذير","نکات احتیاطی","На что обратить внимание"],"Source code and repository":["الكود المصدري والمستودع","کد منبع و مخزن","Исходный код и репозиторий"],"Contact":["التواصل","تماس","Контакты"],"Reset example":["إعادة ضبط المثال","بازنشانی مثال","Сбросить пример"],"Scope":["نطاق الصلاحية","دامنه اعتبار","Область применимости"],"Method":["المنهجية","روش","Метод"],"Calculation":["الحساب","محاسبه","Расчёт"],"Next steps":["الخطوات التالية","گام‌های بعدی","Следующие шаги"],"Models":["النماذج","مدل‌ها","Модели"],"All languages":["جميع لغات البرمجة","همه زبان‌های برنامه‌نویسی","Все языки программирования"],"Statistics":["الإحصاء","آمار","Статистика"],"Deep learning":["التعلم العميق","یادگیری عمیق","Глубокое обучение"],"Software":["البرمجيات","نرم‌افزار","Программное обеспечение"],"Research projects":["المشروعات البحثية","پروژه‌های پژوهشی","Исследовательские проекты"]}
SKIP={"script","style","pre","code","kbd","samp","math","svg","noscript","textarea"}
source_pages=sorted(Path("projects").rglob("index.html"))
manual=set(json.loads(Path("translations/manual-project-pages.json").read_text()))
descriptions=json.loads(Path("translations/project-descriptions.json").read_text())
home=Path("index.html").read_text()
rows=json.loads(re.search(r"var REPOS=(\[[\s\S]*?\]);\s*var ORDER",home).group(1))
names=set(["Python","R","C++","LaTeX","HTML","GitHub","Google Colab","BibTeX","Jupyter Notebook","PyPI","CRAN","MYA / RESEARCH","Mohamad Yamen Al-Mohamad"]+[x["n"] for x in rows]+[x["title"] for x in rows if x["title"]==x["n"]])
localized_routes={("/"+str(p.parent)+"/") for p in source_pages}|{"/","/cv/","/services/","/collaboration/"}|{"/"+str(p.parent)+"/" for p in Path("research").rglob("index.html")}
def read(p): return BeautifulSoup(Path(p).read_text(encoding="utf-8"),"html.parser")
def save(s,p): p=Path(p);p.parent.mkdir(parents=True,exist_ok=True);p.write_text(str(s),encoding="utf-8")
def route(p):
    p=Path(p);return "/" if str(p)=="index.html" else "/"+str(p.parent)+"/"
def local(l,r): return r if l=="en" else "/"+l+r
def trim(s): return str(s).strip()
def rootpath(p):
    x=urlsplit(p)
    if x.netloc and x.netloc!="yamenetoo.github.io": return None
    if not x.path.startswith("/"): return None
    a=x.path
    for l in ("ar","fa","ru"):
        if a.startswith("/"+l+"/"): a=a[len(l)+1:];break
    return a
def url_local(v,l):
    x=urlsplit(v);a=rootpath(v)
    if a not in localized_routes:return v
    return urlunsplit((x.scheme,x.netloc,local(l,a),x.query,x.fragment))
def protected(s):
    if s in names or not re.search(r"[A-Za-z]",s):return True
    # Code identifiers, scientific formula-only strings and numeric labels stay verbatim.
    if re.fullmatch(r"[A-Za-z0-9_.+\-/]+",s) and (len(s)<4 or re.search(r"[A-Z].*[A-Z]|[_\d]|[a-z][A-Z]",s)):return True
    if re.match(r"^(https?://|doi:|arXiv:|mailto:)",s,re.I):return True
    return False
def digits(s):
    s="".join(str(unicodedata.decimal(c)) if c.isdecimal() else c for c in s)
    return collections.Counter(re.findall(r"\d+",s))
def check(original,translated):
    if not translated or translated.strip()==original.strip():return False
    if len(translated)>max(180,len(original)*4):return False
    if re.search(r"(?iu)\b([^\W\d_]{2,})\b(?:[\s,،.!;:–-]+\1\b){3,}",translated):return False
    if digits(original)!=digits(translated):return False
    # Explicit URLs, DOIs, acronyms and common scientific formula operators cannot disappear.
    tokens=re.findall(r"https?://[^\s]+|\b[A-Z][A-Z0-9-]{1,}\b|\b[A-Za-z][A-Za-z0-9]*_[A-Za-z0-9_]+\b",original)
    if any(t not in translated for t in tokens):return False
    for symbol in ("√","≤","≥","≠","∑","∫","∞","α","β","ρ","τ","μ","σ"):
        if original.count(symbol)!=translated.count(symbol):return False
    return True
def candidates(s):
    # Collect visible text and presentation attributes. No JS, CSS, code, math or SVG edits.
    for node in list(s.find_all(string=True)):
        if isinstance(node,Comment) or any(t.name in SKIP for t in node.parents):continue
        if not node.parent or node.parent.name in ("[document]","html","head"):continue
        text=trim(node)
        if text and not protected(text):yield ("text",node,None,text)
    for tag in s.find_all(True):
        if tag.name in SKIP or any(t.name in SKIP for t in tag.parents):continue
        for a in ("alt","aria-label","placeholder","title"):
            v=tag.get(a)
            if isinstance(v,str) and trim(v) and not protected(trim(v)):yield ("attr",tag,a,trim(v))
        if tag.name=="meta" and (tag.get("name")=="description" or tag.get("property") in ("og:title","og:description")):
            v=tag.get("content")
            if v and not protected(trim(v)):yield ("attr",tag,"content",trim(v))
def add_language(s,l,r,notice=False):
    for tag in s.select(".site-languages,.locale-notice"):tag.decompose()
    for tag in s.find_all("link",rel="alternate"):
        if tag.get("hreflang"):tag.decompose()
    if not s.find("link",href="/assets/languages.css"):
        s.head.append(s.new_tag("link",rel="stylesheet",href="/assets/languages.css"))
    for k in (*LANGS,"x-default"):
        s.head.append(s.new_tag("link",rel="alternate",hreflang=k,href=SITE+local("en" if k=="x-default" else k,r)))
    nav=s.new_tag("nav",attrs={"class":"site-languages","aria-label":"Website language","dir":"ltr"})
    for k,name in LANGS.items():
        a=s.new_tag("a",href=local(k,r),lang=k,hreflang=k);a.string=name
        if k==l:a["aria-current"]="page"
        nav.append(a)
    h=s.find("header") or s.body.find("nav")
    if h:h.insert_after(nav)
    else:s.body.insert(0,nav)
    if notice:
        p=s.new_tag("p",attrs={"class":"locale-notice"});p.string=NOTICE[l];nav.insert_after(p)
def metadata(s,l,r):
    s.html["lang"]=l;s.html["dir"]="rtl" if l in RTL else "ltr"
    can=s.find("link",rel="canonical")
    if can:can["href"]=SITE+local(l,r)
    else:s.head.append(s.new_tag("link",rel="canonical",href=SITE+local(l,r)))
    og=s.find("meta",property="og:url")
    if og:og["content"]=SITE+local(l,r)
    for tag in s.find_all("script",type="application/ld+json"):
        try:
            d=json.loads(tag.string or tag.get_text())
            if not isinstance(d,dict):continue
            d["url"]=SITE+local(l,r);d["inLanguage"]=l
            for key,prop in (("name","og:title"),("headline","og:title"),("description","og:description")):
                m=s.find("meta",property=prop)
                if key in d and m:d[key]=m["content"]
            if isinstance(d.get("isPartOf"),dict) and d["isPartOf"].get("url"):
                d["isPartOf"]["url"]=url_local(d["isPartOf"]["url"],l)
            tag.string=json.dumps(d,ensure_ascii=False).replace("<","\\u003c")
        except (ValueError,TypeError):pass
def links(s,l):
    for tag in s.find_all("a",href=True):
        if tag.find_parent(class_="site-languages"):continue
        tag["href"]=url_local(tag["href"],l)
def extension(s,l,p):
    if len(p.parts)!=3:return
    main=s.find("main")
    if not main:return
    sec=s.new_tag("section",attrs={"class":"study"});h=s.new_tag("h2");h.string=CHECK[l][0];para=s.new_tag("p");para.string=CHECK[l][1];sec.append(h);sec.append(para);main.append(sec)
def main():
    parser=argparse.ArgumentParser();parser.add_argument("--lang",required=True,choices=["ar","fa","ru"]);parser.add_argument("--model",required=True);parser.add_argument("--out",required=True);args=parser.parse_args()
    l=args.lang;idx=["ar","fa","ru"].index(l);out=Path(args.out)
    import ctranslate2
    from transformers import AutoTokenizer
    tok=AutoTokenizer.from_pretrained(MODEL);tok.src_lang="en"
    engine=ctranslate2.Translator(args.model,device="cpu",compute_type="int8",intra_threads=2)
    glossary={k:v[idx] for k,v in NAV.items()};glossary.update({k:v[l] for k,v in descriptions.items()})
    soups={}
    for p in source_pages:
        if str(p) in manual or read(Path(l)/p).find("meta",attrs={"name":"editorial-status","content":re.compile(r"^authored-")}):continue
        soups[p]=read(p)
    # Complete the research-division cards in each existing localized overview.
    for p in Path("research").rglob("index.html"):
        soups[p]=read(Path(l)/p)
    unique=sorted({text for s in soups.values() for _,_,_,text in candidates(s) if text not in glossary and re.search(r"[A-Za-z]{2,}",text) and not re.search(r"[\u0600-\u06ff\u0400-\u04ff]",text)})
    translations=dict(glossary);fallback={}
    prefix=[tok.lang_code_to_token[l]]
    for start in range(0,len(unique),24):
        batch=unique[start:start+24]; valid=[]
        for x in batch:
            ids=tok.encode(x)
            if len(ids)>350:fallback[x]="long segment preserved"
            else:valid.append((x,tok.convert_ids_to_tokens(ids)))
        if valid:
            result=engine.translate_batch([v for _,v in valid],target_prefix=[prefix]*len(valid),beam_size=3,max_decoding_length=420)
            for (x,_),y in zip(valid,result):
                t=tok.decode(tok.convert_tokens_to_ids(y.hypotheses[0][1:]),skip_special_tokens=True).strip()
                if check(x,t):translations[x]=t
                else:fallback[x]="numeric, symbol, acronym or translation validation"
        if start%240==0:print(f"{l}: {start}/{len(unique)} segments",flush=True)
    stats=[]
    for p,s in soups.items():
        missing=[]
        for kind,node,a,x in list(candidates(s)):
            t=translations.get(x)
            if t:
                if kind=="attr":node[a]=t
                else:
                    raw=str(node);node.replace_with(NavigableString(raw.replace(x,t,1)))
            elif x in fallback:
                missing.append(x)
                if kind=="text" and node.parent and node.parent.name not in ("title","option"):
                    span=s.new_tag("span",lang="en",attrs={"data-translation-review":"true"});span.string=str(node);node.replace_with(span)
        r=route(p);metadata(s,l,r);links(s,l);add_language(s,l,r,notice=True);extension(s,l,p)
        save(s,out/l/p);stats.append({"page":str(p),"review_segments":len(missing),"examples":missing[:4]})
    for p in source_pages:
        if p in soups:continue
        s=read(Path(l)/p);links(s,l);metadata(s,l,route(p));add_language(s,l,route(p),notice=False);save(s,out/l/p)
    report={"language":l,"source_project_pages":len(source_pages),"manual_pages":len(manual),"translated_segments":len(translations),"flagged_segments":len(fallback),"pages":stats}
    (out/f"translation-{l}.json").write_text(json.dumps(report,ensure_ascii=False,indent=2))
    print(json.dumps({k:v for k,v in report.items() if k!="pages"}))
if __name__=="__main__":main()
