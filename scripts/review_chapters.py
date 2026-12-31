#!/usr/bin/env python3
"""Replace the remaining machine-translated technical chapters with authored, route-specific lessons.
Preserve exact code and numerical tables, without claiming new execution or peer review.
"""
from pathlib import Path
from bs4 import BeautifulSoup
from html import escape as E
import json,re,collections,copy
LANGS=("en","ar","fa","ru")
UI={
"en":("Project guide","Model catalogue","Scientific idea and method","Mathematical principle","Worked example","Interpretation and limitations","Documented implementation","Original archived comparison","Source and further study","Teaching example, not a newly executed package result.","Preserved code from the original English documentation; consult installation and dependency requirements.","Choose a model by its scientific assumptions and compare candidates using identical evaluation splits.","The mathematical expression is a standard illustrative principle, not a complete specification of the implementation.","Review the original project source for exact parameter conventions and supported inputs.","Archived numerical results, unchanged."),
"ar":("دليل المشروع","فهرس النماذج","الفكرة العلمية والمنهجية","المبدأ الرياضي","مثال محلول","التفسير والحدود","التنفيذ الموثق","المقارنة المؤرشفة الأصلية","المصدر والقراءة الإضافية","مثال تعليمي وليس نتيجة تنفيذ جديدة للحزمة.","الكود محفوظ من التوثيق الإنجليزي الأصلي؛ راجع متطلبات التثبيت والاعتماديات.","اختر النموذج بحسب افتراضاته العلمية وقارن المرشحين على تقسيمات تقييم متطابقة.","المعادلة مبدأ رياضي توضيحي وليست وصفًا كاملًا لجميع تفاصيل التنفيذ.","راجع مصدر المشروع للاطلاع على المعلمات والمدخلات المدعومة.","النتائج العددية المؤرشفة، دون تغيير."),
"fa":("راهنمای پروژه","فهرست مدل‌ها","ایده و روش علمی","اصل ریاضی","مثال حل‌شده","تفسیر و محدودیت‌ها","پیاده‌سازی مستند","مقایسه آرشیوی اصلی","منبع و مطالعه بیشتر","مثال آموزشی است، نه نتیجه اجرای جدید بسته.","کد از مستندات اصلی انگلیسی حفظ شده است؛ شرایط نصب و وابستگی را بررسی کنید.","مدل را بر اساس فرض‌های علمی و بخش‌بندی یکسان ارزیابی انتخاب کنید.","رابطه یک اصل ریاضی آموزشی است، نه شرح کامل همه جزئیات پیاده‌سازی.","پارامتردهی و ورودی‌های پشتیبانی‌شده را در منبع پروژه بررسی کنید.","نتایج عددی آرشیوی بدون تغییر."),
"ru":("Руководство проекта","Каталог моделей","Научная идея и метод","Математический принцип","Разобранный пример","Интерпретация и ограничения","Документированная реализация","Исходное архивное сравнение","Источник и дальнейшее изучение","Учебный пример, не результат нового запуска пакета.","Код сохранён из английской документации; проверьте установку и зависимости.","Выбирайте модель по научным предположениям и сравнивайте на одинаковых разбиениях.","Формула иллюстрирует стандартный математический принцип, а не все детали реализации.","Смотрите исходники для точных параметров и поддерживаемых входов.","Архивные численные результаты без изменений.")}
def read(p):return BeautifulSoup(p.read_text(encoding="utf-8"),"html.parser")
def save(p,s):p.write_text(str(s),encoding="utf-8")
def loc(l,r):return ("" if l=="en" else "/"+l)+r
def path(l,r):return Path(("" if l=="en" else l+"/")+"projects/"+r+"/index.html")
def meta(s,k,v,prop=False):
    key="property" if prop else "name";m=s.find("meta",attrs={key:k})
    if not m:m=s.new_tag("meta",attrs={key:k});s.head.append(m)
    m["content"]=v
def current(s):
    m=s.find("meta",attrs={"name":"editorial-status"});return m.get("content","") if m else ""
def header(s,title,desc,l):
    s.title.string=title
    for k,v,prop in [("description",desc,False),("og:title",title,True),("og:description",desc,True),("editorial-status","authored-chapter",False)]:meta(s,k,v,prop)
    for n in s.select(".locale-notice,.editorial-review-note"):n.decompose()
    for n in s.find_all("script",type="application/ld+json"):
        try:d=json.loads(n.string or n.get_text())
        except ValueError:continue
        if isinstance(d,dict):
            for k in ("name","headline"):
                if k in d:d[k]=title
            if "description" in d:d["description"]=desc
            n.string=json.dumps(d,ensure_ascii=False).replace("<","\\u003c")
    for href in ("/assets/project-reader.css","/assets/tutorials.css"):
        if not s.find("link",href=href):s.head.append(s.new_tag("link",rel="stylesheet",href=href))
    s.html["lang"]=l;s.html["dir"]="rtl" if l in ("ar","fa") else "ltr"
def p(t):return "<p>"+E(t)+"</p>"
def sec(title,b):return '<section class="reader-section"><h2>'+E(title)+'</h2>'+b+'</section>'
def split(t):
    # Delimiters may occur in a sentence; keep every segment and preserve its original order.
    chunks=[x.strip() for x in re.split(r"[;؛]",t) if x.strip()]
    if len(chunks)<4:raise ValueError(t)
    return chunks[0],chunks[1],chunks[2], "؛ ".join(chunks[3:]) if "؛" in t else "; ".join(chunks[3:])
models={}
for f in ("models-a.json","models-b.json"):
    for k,name,form,*lang in json.loads((Path("translations/editorial")/f).read_text()):
        assert k not in models
        models[k]=(name,form,dict(zip(LANGS,lang)))
assert len(models)==29
special={}
for r,form,*lang in json.loads(Path("translations/editorial/special-chapters.json").read_text()):
    special[r]=(form,dict(zip(LANGS,lang)))
assert len(special)==18
root=Path("translations/editorial")
before=[]
for l in LANGS[1:]:
    for f in (Path(l)/"projects").rglob("index.html"):
        if current(read(f))=="machine-review-needed":before.append(str(f))
assert len(before)==142,len(before)
# Source data are taken from the actual English chapters before replacement.
routes={**{f"fuzzyregkit/models/{k}":(v[0],v[1],v[2]) for k,v in models.items()},**{k:(None,*v) for k,v in special.items()}}
source={r:read(path("en",r)) for r in routes}
source["fuzzyregkit/models"]=read(path("en","fuzzyregkit/models"))
updated=[];counts=collections.Counter()
def links(l,r):
    project=r.split("/")[0];u=UI[l]
    root_link=f'<a class="step" href="{loc(l,"/projects/"+project+"/")}">{E(u[0])} · {E(project)}</a>'
    if project=="fuzzyregkit":
        root_link+=f'<a class="step" href="{loc(l,"/projects/fuzzyregkit/models/")}">{E(u[1])}</a>'
        root_link+=f'<a class="step" href="{loc(l,"/projects/fuzzyregkit/comparison/")}">{E(UI[l][7])}</a>'
        root_link+=f'<a class="step" href="{loc(l,"/projects/fuzzyregkit/metrics/")}">{E(UI[l][5])} · RMSE / IoU</a>'
        repo="https://github.com/yamenetoo/fuzzyregkit"
    elif project in ("bootqcc","else","xgd"):repo="https://github.com/yamenetoo/Statistical-Repository"
    elif project=="rremotesensing":repo="https://github.com/yamenetoo/RremoteSensing"
    elif project=="sismic-v1":repo="https://github.com/yamenetoo/Sismic-V1"
    else:repo="https://github.com/yamenetoo/Fast-Face-tracking"
    if project!="fuzzyregkit":root_link+=f'<a class="step" href="{loc(l,"/projects/"+project+"/example/")}">{E(u[4])}</a>'
    return '<div class="reader-chapters">'+root_link+'</div><p><a href="'+repo+'">GitHub ↗</a></p>'
def archived(s,r,l):
    u=UI[l];out=""
    # Preserve all original code exactly as visible in the English source.
    pres=s.main.find_all("pre")
    if pres:
        out+=sec(u[6],p(u[10])+''.join('<pre dir="ltr" lang="en"><code>'+E(x.get_text())+'</code></pre>' for x in pres))
    if r=="fuzzyregkit/comparison":
        table=copy.deepcopy(s.main.find("table"))
        heads={"en":["Model","RMSE","Fuzzy R²","Coverage","Overlap","Width"],"ar":["النموذج","RMSE","R² الضبابي","الاحتواء","التداخل","العرض"],"fa":["مدل","RMSE","R² فازی","دربرگیری","همپوشانی","عرض"],"ru":["Модель","RMSE","Нечёткий R²","Включение","Перекрытие","Ширина"]}[l]
        for x,v in zip(table.thead.find_all("th"),heads):x.string=v
        if table.caption:table.caption.string=u[14]
        img=s.main.find("img")
        chart=""
        if img:chart='<figure><img src="'+E(img["src"])+'" alt="'+E({"en":"Archived full-sample fuzzy regression fits","ar":"ملاءمات الانحدار الضبابي المؤرشفة على كامل العينة","fa":"برازش‌های آرشیوی رگرسیون فازی روی کل نمونه","ru":"Архивные нечёткие регрессии на полной выборке"}[l])+'"/><figcaption>'+E({"en":"Full-sample figure, distinct from the held-out comparison.","ar":"رسم كامل العينة، مختلف عن مقارنة الاختبار.","fa":"شکل کل نمونه، متفاوت از مقایسه آزمون.","ru":"Рисунок полной выборки, не таблица теста."}[l])+'</figcaption></figure>'
        out+=sec(u[7],'<div class="tablewrap">'+str(table)+'</div>'+chart)
    return out
def model_context(l):
    return {"en":"For a triangular response (c,l,r), reconstruct the membership cut [c−l(1−α), c+r(1−α)] with nonnegative spreads. Membership level α is not a probability. Dedicated models may impose additional constraints.","ar":"للاستجابة المثلثية (c,l,r)، أعد بناء مقطع الانتماء [c−l(1−α), c+r(1−α)] بانتشارين غير سالبين. مستوى الانتماء ليس احتمالًا، وقد تفرض النماذج المخصصة قيودًا إضافية.","fa":"برای پاسخ مثلثی (c,l,r)، برش [c−l(1−α), c+r(1−α)] را با گستردگی نامنفی بسازید. سطح عضویت احتمال نیست و مدل اختصاصی ممکن است قیود اضافی داشته باشد.","ru":"Для треугольного отклика (c,l,r) восстановите срез [c−l(1−α), c+r(1−α)] с неотрицательными разбросами. Уровень принадлежности не вероятность; специальные модели имеют дополнительные ограничения."}[l]
for r,(name,form,lessons) in routes.items():
    for l in LANGS:
        f=path(l,r);s=read(f)
        # Preserve more extensive manually authored versions (notably Persian ridge).
        if current(s)=="authored-chapter":continue
        if l!="en" and current(s)!="machine-review-needed":continue
        u=UI[l];title,method,example,limits=split(lessons[l])
        label=(name+" — " if name else "")+title
        project=r.split("/")[0]
        crumb=f'<nav class="crumbs" aria-label="{E(u[0])}"><a href="{loc(l,"/projects/"+project+"/")}">{E(project)}</a>'
        if name:crumb+=f'<a href="{loc(l,"/projects/fuzzyregkit/models/")}">{E(u[1])}</a>'
        crumb+='</nav>'
        body=sec(u[2],p(method)+(p(model_context(l)) if name else ""))+sec(u[3],'<div class="formula" dir="ltr">'+E(form)+'</div>'+p(u[12]))
        body+=sec(u[4],p(u[14] if r=="fuzzyregkit/comparison" else u[9])+p(example))
        body+=sec(u[5],p(limits))+archived(source[r],r,l)+sec(u[8],p(u[13])+links(l,r))
        markup='<main class="guide project-reader">'+crumb+'<div class="intro"><h1>'+E(label)+'</h1><p>'+E(u[0])+'</p></div>'+body+'</main>'
        s.main.replace_with(BeautifulSoup(markup,"html.parser").main);header(s,label+" | Mohamad Yamen Al-Mohamad",method[:260],l);save(f,s);updated.append(str(f));counts[l]+=1
# Localized model directory, retaining all 30 actual model routes.
for l in LANGS:
    f=path(l,"fuzzyregkit/models");s=read(f)
    if current(s)=="authored-chapter":continue
    u=UI[l];rows=[]
    for a in source["fuzzyregkit/models"].select("main .steps a[href]"):
        key=a["href"].rstrip("/").split("/")[-1]
        name=a.find("strong").get_text(strip=True)
        label=split(models[key][2][l])[0] if key in models else {"en":"Additive spline regression","ar":"الانحدار الضبابي الجمعي بشرائح spline","fa":"رگرسیون جمعی فازی با اسپلاین","ru":"Аддитивная нечёткая сплайн-регрессия"}[l]
        rows.append(f'<a class="step" href="{loc(l,a["href"])}"><strong dir="ltr">{E(name)}</strong><span>{E(label)}</span></a>')
    assert len(rows)==30,len(rows)
    title={"en":"30 Python fuzzy regression families","ar":"30 عائلة من نماذج الانحدار الضبابي في Python","fa":"۳۰ خانواده رگرسیون فازی در Python","ru":"30 семейств нечёткой регрессии Python"}[l]
    markup='<main class="guide project-reader"><nav class="crumbs" aria-label="'+E(u[0])+'"><a href="'+loc(l,"/projects/fuzzyregkit/")+'">fuzzyregkit</a></nav><div class="intro"><h1>'+E(title)+'</h1><p>'+E(u[11])+'</p></div>'+sec(u[2],p(model_context(l)))+sec(u[1],'<div class="steps">'+''.join(rows)+'</div>')+sec(u[8],links(l,"fuzzyregkit/models"))+'</main>'
    s.main.replace_with(BeautifulSoup(markup,"html.parser").main);header(s,title+" | Mohamad Yamen Al-Mohamad",u[11],l);save(f,s);updated.append(str(f));counts[l]+=1
remaining=[str(f) for l in LANGS[1:] for f in (Path(l)/"projects").rglob("index.html") if current(read(f))=="machine-review-needed"]
assert not remaining,remaining
assert set(before).issubset(updated),set(before)-set(updated)
report={"previous_review_flags":len(before),"rewritten_flagged_chapters":len(set(before)&set(updated)),"additional_english_chapters":counts["en"],"updated_by_language":dict(counts),"remaining_machine_review_needed":len(remaining),"updated_paths":updated,"scope":"Authored localized explanations and exact original code/archived tables; no independent peer review or package execution claimed."}
(root/"chapter-review-report.json").write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
r=root/"report.json";d=json.loads(r.read_text());d["chapters"]["machine-review-needed"]=0;d["chapters"]["authored-chapter"]+=len(before)+counts["en"];d["chapters"]["original"]-=counts["en"];d["chapter_review"]=report;r.write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding="utf-8")
print(json.dumps({k:v for k,v in report.items() if k!="updated_paths"},ensure_ascii=False))
