#!/usr/bin/env python3
"""Render authored project lessons, retain source material and repair bad translation metadata.
No external model or generated scientific results. Run from repository root.
"""
from pathlib import Path
from bs4 import BeautifulSoup, NavigableString, Tag
from copy import deepcopy
from urllib.parse import urlsplit,urlunsplit
import re,json,html,collections
SITE="https://yamenetoo.github.io"
LANGS={"en":"English","ar":"العربية","fa":"فارسی","ru":"Русский"}
E=html.escape
UI={
"en":["Research project guide","Project catalogue","Start learning","Worked example","Source code","Contents","Problem and concepts","Mathematical method","Worked example","Interpreting evidence","Documented code and reproduction","Self-check exercise","Related chapters","Original research documentation","Source and reproducibility","Teaching numbers, not newly measured research results.","Show solution","Read the original English technical material, archived results and interactive examples.","Code excerpts are from the original documentation. They are not claimed to have been executed for this website revision.","This page provides an authored project-level explanation; the detailed source material below is in English.","No suitable runnable excerpt was available; use the linked source and its documented requirements.","Method","Interactive example","Research areas","Main website","Contact","Review status: original documentation in English; localized learning summary above.","Inputs and setup","Method and processing","Validation and interpretation","Technical chapter","Further reading"],
"ar":["دليل المشروع البحثي","فهرس المشروعات","ابدأ التعلم","مثال محلول","الكود المصدري","فصول الدليل","المشكلة والمفاهيم","المنهجية الرياضية","مثال محلول","تفسير الأدلة","الكود الموثق وإعادة الإنتاج","تمرين للفهم","الأدلة المرتبطة","التوثيق البحثي الأصلي","المصدر وإعادة الإنتاج","أرقام تعليمية، وليست نتائج بحثية جديدة.","عرض الحل","اقرأ المادة التقنية الأصلية بالإنجليزية والنتائج المؤرشفة والأمثلة التفاعلية.","المقتطفات من التوثيق الأصلي، ولم ندّع تشغيلها في هذا التحديث.","تقدم الصفحة شرحًا تحريريًا؛ المادة التقنية التفصيلية أدناه بالإنجليزية.","لا يوجد مقتطف تشغيل مناسب؛ راجع المصدر ومتطلباته.","المنهجية","مثال تفاعلي","المجالات البحثية","الموقع الرئيسي","التواصل","حالة المراجعة: التوثيق الأصلي بالإنجليزية، والملخص التعليمي بالعربية.","المدخلات والإعداد","المنهجية والمعالجة","التحقق والتفسير","فصل تقني","قراءة إضافية"],
"fa":["راهنمای پروژه پژوهشی","فهرست پروژه‌ها","شروع یادگیری","مثال حل‌شده","کد منبع","فصل‌های راهنما","مسئله و مفاهیم","روش ریاضی","مثال حل‌شده","تفسیر شواهد","کد مستند و بازتولید","تمرین یادگیری","فصل‌های مرتبط","مستندات اصلی پژوهش","منبع و بازتولید","اعداد آموزشی هستند، نه نتایج تجربی جدید.","نمایش پاسخ","مطالب فنی انگلیسی، نتایج آرشیوی و مثال‌های تعاملی اصلی را بخوانید.","قطعه‌کدها از مستندات اصلی‌اند؛ اجرای آن‌ها در این بازنگری ادعا نشده است.","این صفحه توضیح تألیفی دارد؛ مطالب فنی تفصیلی زیر به انگلیسی هستند.","نمونه اجرایی مناسب موجود نبود؛ به منبع و پیش‌نیازهای مستند مراجعه کنید.","روش‌شناسی","مثال تعاملی","حوزه‌های پژوهش","وب‌سایت اصلی","تماس","وضعیت بازبینی: مستندات اصلی انگلیسی و خلاصه آموزشی فارسی.","ورودی و آماده‌سازی","روش و پردازش","اعتبارسنجی و تفسیر","فصل فنی","مطالعه بیشتر"],
"ru":["Руководство по проекту","Каталог проектов","Начать изучение","Разобранный пример","Исходный код","Содержание","Задача и понятия","Математический метод","Разобранный пример","Интерпретация свидетельств","Документированный код и воспроизведение","Проверочное упражнение","Связанные главы","Исходная научная документация","Источники и воспроизводимость","Учебные числа, не новые результаты исследований.","Показать решение","Откройте исходные английские материалы, архивные результаты и интерактивные примеры.","Фрагменты взяты из документации; их выполнение в данной редакции сайта не утверждается.","На странице дано авторское учебное объяснение; подробные исходные материалы ниже на английском.","Подходящего исполняемого примера не найдено; см. исходники и требования.","Метод","Интерактивный пример","Направления исследований","Главный сайт","Контакты","Статус проверки: исходная документация на английском, учебное резюме на русском.","Входы и подготовка","Метод и обработка","Проверка и интерпретация","Техническая глава","Дополнительное чтение"]}
def read(path):return BeautifulSoup(Path(path).read_text(encoding="utf-8"),"html.parser")
def save(s,p):Path(p).write_text(str(s),encoding="utf-8")
def slug(n):return re.sub(r"[^a-z0-9]+","-",n.lower()).strip("-")
def local(l,path):return ("" if l=="en" else "/"+l)+path
def canon(p):return "/"+str(p.parent)+"/"
def page(l,p):return p if l=="en" else Path(l)/p
def setmeta(s,key,value,prop=False):
    attr="property" if prop else "name";m=s.find("meta",attrs={attr:key})
    if not m:m=s.new_tag("meta",attrs={attr:key});s.head.append(m)
    m["content"]=value
def meta(s,key):
    m=s.find("meta",attrs={"name":key});return m.get("content","") if m else ""
def text(t):return t.get_text(" ",strip=True) if t else ""
def pathological(s):
    words=re.findall(r"[^\W\d_]+",s.casefold())
    if re.search(r"(?iu)\b([^\W\d_]{2,})\b(?:[\s,،.!;:–-]+\1\b){3,}",s):return True
    return len(words)>=16 and max(collections.Counter(words).values(),default=0)/len(words)>.55
def safe_title(t):
    return bool(t) and len(t)<=180 and not pathological(t)
def add_css(s):
    for href in ("/assets/project-reader.css","/assets/tutorials.css"):
        if not s.find("link",href=href):s.head.append(s.new_tag("link",rel="stylesheet",href=href))
def linkify(s,l):
    for a in s.find_all("a",href=True):
        if a.find_parent(class_="site-languages"):continue
        u=urlsplit(a["href"]);path=u.path
        if u.netloc not in ("","yamenetoo.github.io") or not path.startswith("/"):continue
        path=re.sub(r"^/(ar|fa|ru)(?=/)","",path)
        if path in ("/","/cv/","/services/","/collaboration/") or path.startswith(("/projects/","/research/")):
            p=local(l,path)
            if Path(p.lstrip("/")+"index.html").is_file():a["href"]=urlunsplit((u.scheme,u.netloc,p,u.query,u.fragment))
def nav(s,l,p):
    route="/"+str(p.parent)+"/"
    for n in s.select(".site-languages,.locale-notice"):n.decompose()
    for a in list(s.find_all("link",rel="alternate")):
        if a.get("hreflang"):a.decompose()
    for key in list(LANGS)+["x-default"]:
        s.head.append(s.new_tag("link",rel="alternate",hreflang=key,href=SITE+local("en" if key=="x-default" else key,route)))
    n=s.new_tag("nav",attrs={"class":"site-languages","aria-label": {"en":"Website language","ar":"لغة الموقع","fa":"زبان وب‌سایت","ru":"Язык сайта"}[l],"dir":"ltr"})
    for k,v in LANGS.items():
        a=s.new_tag("a",lang=k,hreflang=k,href=local(k,route));a.string=v
        if k==l:a["aria-current"]="page"
        n.append(a)
    h=s.select_one("header.top")
    if h:h.append(n)
    else:s.body.insert(0,n)
def metadata(s,l,p,title,desc,status):
    s.html["lang"]=l;s.html["dir"]="rtl" if l in ("ar","fa") else "ltr"
    if not s.title:s.head.append(s.new_tag("title"))
    s.title.string=title
    setmeta(s,"description",desc);setmeta(s,"og:title",title,True);setmeta(s,"og:description",desc,True)
    url=SITE+local(l,"/"+str(p.parent)+"/")
    can=s.find("link",rel="canonical")
    if not can:can=s.new_tag("link",rel="canonical");s.head.append(can)
    can["href"]=url;setmeta(s,"og:url",url,True);setmeta(s,"editorial-status",status)
    for node in s.find_all("script",type="application/ld+json"):
        try:d=json.loads(node.string or node.get_text())
        except ValueError:continue
        if isinstance(d,dict):
            d["url"]=url;d["inLanguage"]=l
            for key in ("name","headline"):
                if key in d:d[key]=title
            if "description" in d:d["description"]=desc
            if isinstance(d.get("isPartOf"),dict) and d["isPartOf"].get("url","").startswith(SITE):
                path=urlsplit(d["isPartOf"]["url"]).path;path=re.sub(r"^/(ar|fa|ru)(?=/)","",path)
                d["isPartOf"]["url"]=SITE+local(l,path)
            node.string=json.dumps(d,ensure_ascii=False).replace("<","\\u003c")
def header(s,l):
    u=UI[l]
    h=s.select_one("header.top")
    if h:
        n=h.find("nav",class_=lambda x:not x or "site-languages" not in x)
        if n:
            n.clear()
            for href,name in [(local(l,"/"),u[1]),(local(l,"/")+"#work",u[23]),(local(l,"/collaboration/"),u[25])]:
                a=s.new_tag("a",href=href);a.string=name;n.append(a)
    foot=s.find("footer")
    if foot:
        for a in foot.find_all("a",href=True):
            if a["href"].startswith("mailto:"):a.string=u[25]
            elif a["href"].startswith("/"):a.string=u[24]
def sec(id,title,body):return f'<section class="reader-section" id="edu-{E(id)}"><h2>{E(title)}</h2>{body}</section>'
def p(s):return "<p>"+E(s)+"</p>"
def formula(s):return '<div class="formula" dir="ltr" role="math">'+E(s)+'</div>'
def ol(items):return '<ol class="reader-steps">'+''.join('<li>'+E(x.strip())+'</li>' for x in items)+'</ol>'
def exercise(u,q,a):return p(q)+'<details><summary>'+E(u[16])+'</summary>'+p(a)+'</details>'
def insert_main(s,markup):
    main=s.find("main");new=BeautifulSoup(markup,"html.parser").find("main");main.replace_with(new)
def source_appendix(s):
    m=s.find("main");nodes=[]
    for n in list(m.children):
        if isinstance(n,Tag) and ("crumbs" in n.get("class",[]) or "branch-hero" in n.get("class",[])):continue
        if isinstance(n,Tag):
            copy=deepcopy(n)
            if copy.name=="h1":copy.name="h3"
            for heading in copy.find_all("h1"):heading.name="h3"
            nodes.append(copy)
    # Keep original figures, tables, archived results, examples, and scripts.
    # Prefix IDs only when they collide with the edu- prefix (none in original pages).
    return ''.join(str(x) for x in nodes)
def code_from(ar,orig):
    section=ar.select_one("#code")
    pre=(section.find_all("pre") if section else ar.find_all("pre"))
    if not pre:pre=orig.find_all("pre")
    out=[];seen=set()
    for t in pre:
        value=t.get_text()
        if not value.strip() or value in seen:continue
        seen.add(value);out.append('<pre dir="ltr" lang="en"><code>'+E(value)+'</code></pre>')
        if len(out)>=3:break
    return "".join(out)
catalog=json.loads(re.search(r"var REPOS=(\[[\s\S]*?\]);\s*var ORDER",Path("index.html").read_text()).group(1))
by_slug={slug(r["n"]):r for r in catalog}
lessons={}
for f in sorted(Path("translations/editorial").glob("part*.json")):
    for s,form,en,fa,ru in json.loads(f.read_text()):
        if s in lessons:raise ValueError("duplicate "+s)
        assert all(len(a)==7 and all(a) for a in (en,fa,ru)),s
        lessons[s]=(form,{"en":en,"fa":fa,"ru":ru})
assert set(lessons)==set(by_slug),(set(by_slug)-set(lessons),set(lessons)-set(by_slug))
originals={p:read(p) for p in sorted(Path("projects").rglob("index.html"))}
report={"roots":collections.Counter(),"chapters":collections.Counter(),"repaired_metadata":[],"fallback_pages":[],"preserved_editorial":[]}
def description(l,row,lesson):
    if l=="en":return row["d"]
    a=lesson[l][1]
    # Complete sentence, avoid an arbitrary truncated word.
    return re.split(r"(?<=[.!؟。])\s+",a)[0][:300]
def chapter_title(p,l):
    tail=p.parent.parts[2:];u=UI[l]
    if not tail:return by_slug[p.parts[1]]["n"]
    if tail==("method",):return u[21]
    if tail==("example",):return u[22]
    # Preserve verified model identifiers instead of translating names.
    if tail[0]=="models" and len(tail)>1:
        h=text(originals[p].find("h1")).split(" — ")[0];return h if safe_title(h) else tail[-1]
    if tail==("models",):return {"en":"Model catalogue","ar":"فهرس النماذج","fa":"فهرست مدل‌ها","ru":"Каталог моделей"}[l]
    h=text(originals[p].find("h1"));return h if safe_title(h) else " / ".join(tail)
def visual(s,l,form):
    # Accessible, project-specific mathematical illustrations; only analytic/teaching data.
    captions={
      "deepstatguard":{"en":"Exact 95% intervals for 3% observed error; dashed threshold 5%.","fa":"بازه دقیق ۹۵٪ برای خطای ۳٪؛ آستانه ۵٪.","ru":"Точные интервалы 95% для ошибки 3%; порог 5%."},
      "fuzzyregkit":{"en":"Triangular response: nested cuts at 0, 0.5 and 1.","fa":"پاسخ مثلثی: برش‌های تودرتو در 0، 0.5 و1.","ru":"Треугольный отклик: вложенные срезы 0, 0.5 и 1."},
      "fuzzysample":{"en":"Same centre, different imprecision: supports [4,6] and [3,7].","fa":"مرکز یکسان و نادقتی متفاوت: [4,6] و[3,7].","ru":"Одинаковый центр, разная неточность: [4,6] и [3,7]."},
      "bootqcc":{"en":"Illustrative subgroup statistic 12.8 crosses UCL=12.4.","fa":"آماره آموزشی 12.8 از UCL=12.4 می‌گذرد.","ru":"Учебная статистика 12.8 превышает UCL=12.4."},
      "neural-distribution-transformation":{"en":"Known analytic transport T(x)=exp(x), not a fitted result.","fa":"انتقال تحلیلی معلوم T(x)=exp(x)، نه نتیجه برازش.","ru":"Известный аналитический перенос T(x)=exp(x), не результат подгонки."},
      "unittransformdist":{"en":"Reciprocal map: positive X becomes bounded Y.","fa":"تبدیل معکوس: X مثبت به Y محدود تبدیل می‌شود.","ru":"Обратное отображение: положительный X становится ограниченной Y."},
      "unittrans":{"en":"Example decreasing transformation Y=1/(1+X).","fa":"نمونه تبدیل نزولی Y=1/(1+X).","ru":"Пример убывающего преобразования Y=1/(1+X)."},
      "fuzzymfd":{"en":"Triangular membership: μ(3)=μ(7)=0.6.","fa":"عضویت مثلثی: μ(3)=μ(7)=0.6.","ru":"Треугольная принадлежность: μ(3)=μ(7)=0.6."},
    }
    if s not in captions or l=="ar":return ""
    from math import exp
    paths="";labels=""
    if s=="deepstatguard":
        paths='<path d="M60 112H540 M60 55H540" stroke="currentColor" opacity=".18"/><path d="M300 20V145" stroke="#b77927" stroke-width="2" stroke-dasharray="5 5"/><path d="M89.76 55H468.96 M188.16 112H220.8" stroke="#268c83" stroke-width="10" stroke-linecap="round"/><circle cx="204" cy="55" r="6" fill="currentColor"/><circle cx="204" cy="112" r="6" fill="currentColor"/>'
        labels='<text x="60" y="43">n=100</text><text x="60" y="100">n=10,000</text><text x="60" y="170">0%</text><text x="290" y="170">5%</text><text x="510" y="170">10%</text>'
    elif s in ("fuzzyregkit","fuzzysample","fuzzymfd"):
        paths='<path d="M60 145H540 M60 145V20" stroke="currentColor" opacity=".45" fill="none"/>'
        if s=="fuzzyregkit":
            paths+='<path d="M120 145L240 25L480 145Z" fill="#268c8326" stroke="#268c83" stroke-width="3"/><path d="M180 85H360" stroke="#b77927" stroke-width="3" stroke-dasharray="7 4"/>'
            labels='<text x="110" y="170">8</text><text x="230" y="170">10</text><text x="470" y="170">14</text><text x="66" y="80">α=.5</text>'
        elif s=="fuzzysample":
            paths+='<path d="M100 145L300 25L500 145" stroke="#268c83" stroke-width="3" fill="none"/><path d="M200 145L300 25L400 145" stroke="#b77927" stroke-width="3" fill="none"/>'
            labels='<text x="95" y="170">3</text><text x="295" y="170">5</text><text x="495" y="170">7</text>'
        else:
            paths+='<path d="M60 145L300 25L540 145Z" fill="#268c8326" stroke="#268c83" stroke-width="3"/><path d="M204 73H396" stroke="#b77927" stroke-dasharray="5 5" stroke-width="2"/>'
            labels='<text x="55" y="170">0</text><text x="195" y="170">3</text><text x="295" y="170">5</text><text x="390" y="170">7</text><text x="530" y="170">10</text>'
    elif s=="bootqcc":
        paths='<path d="M60 35H540 M60 135H540" stroke="#b77927" stroke-width="2" stroke-dasharray="6 5"/><path d="M60 85L180 95L300 65L420 26" fill="none" stroke="#268c83" stroke-width="3"/><circle cx="420" cy="26" r="7" fill="#b77927"/>'
        labels='<text x="440" y="20">12.8</text><text x="445" y="52">UCL 12.4</text><text x="445" y="129">LCL 8.1</text>'
    else:
        points=[]
        for i in range(101):
            x=(-2+4*i/100) if s=="neural-distribution-transformation" else (5*i/100)
            y=exp(x) if s=="neural-distribution-transformation" else 1/(1+x)
            points.append(f"{60+480*i/100:.1f},{145-120*y/(exp(2) if s=='neural-distribution-transformation' else 1):.1f}")
        paths='<path d="M60 145H540 M60 145V20" stroke="currentColor" opacity=".45" fill="none"/><polyline points="'+' '.join(points)+'" fill="none" stroke="#268c83" stroke-width="3"/>'
        labels='<text x="55" y="170">'+('-2' if s=="neural-distribution-transformation" else '0')+'</text><text x="530" y="170">'+('2' if s=="neural-distribution-transformation" else '5')+'</text>'
    cap=captions[s][l]
    return '<figure class="edu-figure"><svg viewBox="0 0 600 185" width="600" height="185" role="img" aria-label="'+E(cap)+'" xmlns="http://www.w3.org/2000/svg"><g font-size="13" fill="currentColor">'+paths+labels+'</g></svg><figcaption>'+E(cap)+'</figcaption></figure>'
for s,(form,ls) in lessons.items():
    pth=Path("projects")/s/"index.html";row=by_slug[s];orig=originals[pth];ar=read(page("ar",pth));ar_main=ar.find("main")
    ar_title=text(ar.title)
    if not safe_title(ar_title):ar_title=row["n"]+" — دليل المشروع البحثي | Mohamad Yamen Al-Mohamad"
    ar_desc=meta(ar,"description")
    if not ar_desc or len(ar_desc)>330 or pathological(ar_desc):ar_desc="دليل تعليمي وبحثي لمشروع "+row["n"]+"، مع المنهجية والأمثلة والتوثيق البرمجي."
    metadata(ar,"ar",pth,ar_title,ar_desc,"authored-root");add_css(ar);nav(ar,"ar",pth)
    # Keep existing Arabic editorial material, including unique experiments and code.
    if ar.select_one(".reader-chapters"):
        for a in ar.select(".reader-chapters a[href]"):
            rel=Path(a["href"].removeprefix("/ar/")+"index.html")
            if rel in originals:
                if rel.parent.name=="method":a.string=UI["ar"][21]
                elif rel.parent.name=="example":a.string=UI["ar"][22]
    save(ar,page("ar",pth));report["roots"]["ar"]+=1
    codes=code_from(ar,orig)
    for l in ("en","fa","ru"):
        u=UI[l];title,problem,method,example,interpret,q,a=ls[l];steps=method.split(";")
        # Use the original English document structure, preserving its exact archival sections.
        soup=deepcopy(orig);appendix=source_appendix(orig);cover=orig.select_one(".branch-hero");cover_style=cover.get("style","") if cover else ""
        chapters=[]
        for href,lab in row["sub"]:
            subpath=Path(href.lstrip("/")+"index.html")
            lab=chapter_title(subpath,l) if subpath in originals else lab
            chapters.append(f'<a href="{E(local(l,href))}">{E(lab)}</a>')
        toc=[("problem",u[6]),("method",u[7]),("example",u[8]),("interpretation",u[9]),("code",u[10]),("exercise",u[11]),("chapters",u[12]),("source",u[13])]
        side='<nav class="reader-sidebar" aria-label="'+E(u[5])+'"><strong>'+E(u[5])+'</strong>'+''.join(f'<a href="#edu-{i}">{E(t)}</a>' for i,t in toc)+'</nav>'
        flow='<div class="reader-pipeline">'+''.join('<article><small>'+E(u[27+i] if i<3 else str(i+1))+'</small>'+p(x)+'</article>' for i,x in enumerate(steps))+'</div>'
        hero=f'<div class="branch-hero projecthead" style="{E(cover_style)}"><p class="eyebrow">{E(u[0])}</p><h1>{E(row["n"])}</h1><p class="research-subtitle">{E(title)}</p><div class="reader-actions"><a class="action" href="#edu-problem">{E(u[2])}</a><a class="action" href="#edu-example">{E(u[3])}</a><a class="action" href="{E(row["u"])}">GitHub ↗</a></div></div>'
        src='<p><a href="'+E(row["u"])+'">'+E(u[4])+' ↗</a></p>'
        body=sec("problem",u[6],p(problem))+sec("method",u[7],flow+formula(form))+sec("example",u[8],p(u[15])+p(example)+visual(s,l,form))+sec("interpretation",u[9],p(interpret))+sec("code",u[10],p(u[18])+src+(codes or p(u[20])))
        body+=sec("exercise",u[11],exercise(u,q,a))+sec("chapters",u[12],'<div class="reader-chapters">'+''.join(chapters)+'</div>')
        body+=sec("source",u[13],src+p(u[17])+('<div lang="en" dir="ltr" class="original-doc">'+appendix+'</div>'))
        markup=f'<main class="guide project-reader"><nav class="crumbs" aria-label="{E(u[1])}"><a href="{local(l,"/")}#repos">{E(u[1])}</a><span dir="ltr">{E(row["n"])}</span></nav>{hero}<div class="reader-layout">{side}<div class="reader-main">{body}</div></div></main>'
        insert_main(soup,markup);header(soup,l);linkify(soup,l);nav(soup,l,pth);add_css(soup)
        metadata(soup,l,pth,row["n"]+" — "+title+" | Mohamad Yamen Al-Mohamad",description(l,row,ls),"authored-root")
        save(soup,page(l,pth));report["roots"][l]+=1
# Repair detailed chapters. Retain genuinely authored pages; for general method/example pages
# add an authored lesson and preserve the English interactive apparatus and source intact.
manual=set(json.loads(Path("translations/manual-project-pages.json").read_text()))
for pth,orig in originals.items():
    if len(pth.parts)==3:continue
    s=pth.parts[1];form,ls=lessons[s];row=by_slug[s];tail=pth.parent.parts[2:]
    for l in LANGS:
        pfile=page(l,pth);old=read(pfile);u=UI[l];old_title=text(old.title)
        good_title=safe_title(old_title)
        # Existing manually authored model-specific guides retain their content and metadata.
        model_editorial=tail[0]=="models" and len(tail)>1 and (
            old.find(string=re.compile(r"The idea from first principles|الفكرة الأساسية|ایده اصلی|Основная идея"))
            or len(text(old.find("main")))>1600 and len(old.find_all("pre"))>=3 and good_title)
        arabic_deep=l=="ar" and s=="deepstatguard" and tail in (("method",),("example",))
        authored=(str(pth) in manual or bool(model_editorial) or arabic_deep)
        if l=="ar":
            # Arabic overview already contains an authored equation, example and exercise.
            root=read(Path("ar")/"projects"/s/"index.html")
            root_section=root.select_one("#pipeline") or root.select_one("#workflow")
            if tail==("method",):extract=root_section
            elif tail==("example",):extract=root.select_one("#example") or root.select_one("#worked-risk")
            else:extract=None
            lesson_text=text(extract)
            extra=""
            if extract:
                extra="".join(str(deepcopy(x)) for x in extract.children if isinstance(x,Tag) and x.name!="h2")
        else:
            title,problem,method,example,interpret,q,a=ls[l]
            if tail==("method",):extra=p(problem)+ol(method.split(";"))+formula(form)+p(interpret)
            elif tail==("example",):extra=p(u[15])+formula(form)+p(example)+visual(s,l,form)+exercise(u,q,a)
            else:extra=""
        repeated=[n for n in old.find("main").find_all(string=True) if not any(x.name in ("script","style","code","pre","svg") for x in n.parents) and pathological(str(n))]
        # Method/example pages get an authored local lesson (not merely translated buttons).
        # Non-authored pages with severe degeneration use an explicitly marked English source.
        rebuild=not authored and tail in (("method",),("example",)) and bool(extra)
        fallback=bool(repeated) and not authored and not rebuild
        if rebuild or fallback:
            soup=deepcopy(orig);m=soup.find("main");source=source_appendix(orig)
            label=chapter_title(pth,l)
            if fallback:extra=p(u[19])
            hero=f'<div class="branch-hero projecthead" style="--cover:url(\'/assets/images/mathematics.webp\')"><p class="eyebrow">{E(u[0])}</p><h1>{E(row["n"]+" · "+label)}</h1><p>{E(u[26])}</p><a class="action" href="{local(l,"/projects/"+s+"/")}">{E(u[1])} ↗</a></div>'
            # Original interactive scripts stay in their original DOM position inside the appendix.
            body=sec("lesson",label,extra)+sec("source",u[13],p(u[17])+'<div lang="en" dir="ltr" class="original-doc">'+source+'</div>')
            insert_main(soup,f'<main class="guide project-reader">{hero}<div class="reader-main">{body}</div></main>')
            header(soup,l);linkify(soup,l);nav(soup,l,pth);add_css(soup)
            status="authored-chapter-with-source" if rebuild else "source-fallback-review"
            if fallback:report["fallback_pages"].append(str(pfile))
        else:
            soup=old;status="authored-chapter" if authored else ("original" if l=="en" else "machine-review-needed")
            if authored:report["preserved_editorial"].append(str(pfile))
            if not authored and l!="en":
                # Keep available translation, but make remaining editorial review explicit.
                tag=soup.new_tag("p",attrs={"class":"editorial-review-note"})
                tag.string={"ar":"هذه الصفحة التقنية تحتاج إلى مراجعة المصطلحات؛ راجع المصدر الإنجليزي عند وجود اختلاف.","fa":"این فصل فنی هنوز نیازمند بازبینی اصطلاحات است؛ در صورت اختلاف به منبع انگلیسی مراجعه کنید.","ru":"Терминология этой технической главы ещё требует редакционной проверки; сверяйте английский оригинал."}[l]
                if not soup.select_one(".editorial-review-note"):soup.find("main").insert(0,tag)
        if not good_title or rebuild or fallback:
            title=row["n"]+" · "+chapter_title(pth,l)+" | Mohamad Yamen Al-Mohamad"
            if not safe_title(title):title=row["n"]+" · "+" / ".join(tail)+" | Mohamad Yamen Al-Mohamad"
            report["repaired_metadata"].append(str(pfile))
        else:title=old_title
        desc=meta(soup,"description")
        if not desc or len(desc)>330 or pathological(desc):desc=meta(orig,"description") or row["d"]
        metadata(soup,l,pth,title,desc,status)
        if l!="en":
            # Fix a small set of verified mistranslations in prose only, not code/identifiers.
            fixes={"fa":{"مدل یخ زده":"مدل ثابت","پیش بینی های حذف شده":"پیش‌بینی‌های مدل ثابت","هشدار جعلی":"هشدار کاذب","تحذیر مزيف":"هشدار کاذب","خواندن محصول":"تفسیر خروجی","محدودیت ها را ارزیابی کنید":"برآورد حدود","راهپیمایی":"راهنمای عملی","بوتاکس":"bootqcc","نظارت چشم انداز":"پایش آینده‌نگر","آمار هدف":"آماره هدف"},"ru":{"фузических":"нечётких","фузические":"нечёткие","замороженной модели":"фиксированной модели","Репродуктивное сравнение":"Воспроизводимое сравнение","случайное зерно":"начальное состояние генератора","фюзи-пробы":"нечёткие выборки"},"ar":{"بوتكسي":"bootqcc","قراءة الإنتاج":"تفسير المخرجات","الإحصاءات الإحصائية":"المستودع الإحصائي","تحذير مزيف":"إنذار كاذب"}}[l]
            for node in list(soup.find("main").find_all(string=True)):
                if any(t.name in ("script","style","pre","code","svg","math") or t.get("lang")=="en" for t in node.parents):continue
                x=str(node);y=x
                for a,b in fixes.items():y=y.replace(a,b)
                if x!=y:node.replace_with(NavigableString(y))
        save(soup,pfile);report["chapters"][status]+=1
Path("translations/editorial/report.json").write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
assert sum(report["roots"].values())==176
print(json.dumps({k:(len(v) if isinstance(v,list) else v) for k,v in report.items()},ensure_ascii=False))
