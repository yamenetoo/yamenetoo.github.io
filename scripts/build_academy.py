#!/usr/bin/env python3
"""Build a multilingual learning platform over the actual project routes.
Retain original lessons, code, tables and interactive demos; add curriculum,
new applied cases, reproducibility deliverables, and navigable chapter progress.
"""
from pathlib import Path
from bs4 import BeautifulSoup
from html import escape as E
from urllib.parse import urlsplit
import collections,json,re,xml.etree.ElementTree as ET
SITE="https://yamenetoo.github.io"
LANGS={"en":"English","ar":"العربية","fa":"فارسی","ru":"Русский"}
U={
"en":{"academy":"Research Academy","subtitle":"Learn the mathematics, use the software, reproduce the evidence.","intro":"44 project-based learning paths: start with the scientific question, work through the method and examples, complete an applied check, and design a reproducible investigation. The examples are instructional; research results remain in their original documentation.","projects":"Learning paths","chapters":"Project lessons","languages":"Languages","progress":"My learning progress","completed":"Lessons marked complete","local":"Progress is saved only in this browser. It is shared across site languages, not across devices. Marking a lesson complete records reading, not a qualification.","search":"Find a project or topic","all":"All subjects","none":"No projects match the search.","start":"Start learning","practice":"Applied exercise","course":"Learning path","next":"Next lesson","prev":"Previous lesson","back":"All learning paths","done":"Mark lesson complete","undo":"Mark incomplete","curriculum":"Course curriculum","overview":"Foundations and overview","method":"Mathematics and method","example":"Worked example","technical":"Technical chapters","prereq":"Before you start","prereqText":"Read the project overview and check the mathematical notation, data support and assumptions before attempting the code. No external account is needed for the browser exercises.","goal":"Research objective","challenge":"Apply what you learned","teaching":"New teaching scenario, not a measured research result. Choose an answer, then read the reasoning.","check":"Check answer","correct":"Correct.","wrong":"Not quite. Read the explanation and try again.","choose":"Select one answer first.","solution":"Show solution","retry":"Try again","capstone":"Research practicum","assignment":"Your investigation","deliver":"What to submit","deliverables":["A short research question and the precise target quantity or system behavior.","A reproducible script/notebook or documented procedure with input provenance, revision, dependencies and seed where applicable.","A worked reference check plus a table or figure comparing appropriate alternatives; report failures and uncertainty rather than inventing numbers.","An interpretation of the output, assumptions, limitations and a link to the original source."],"capnote":"This is a proposed learning assignment. No package execution, dataset availability or new empirical result is implied. Use the documented interfaces and authorized data.","source":"Original project and documentation","self":"Review the project method","reading":"Read the lesson before marking it complete.","reset":"Reset local learning progress","resetConfirm":"Clear your lesson completion and exercise results in this browser?","saved":"Exercise solved","unsolved":"Exercise not yet solved","nav":"Learning navigation","path":"Course chapters","result":"Expected reasoning","formula":"Mathematical reference","home":"Home","browse":"Browse all projects","titlePrefix":"Research Academy — Mohamad Yamen Al-Mohamad","figure":"Learning sequence","levels":["Foundations","Method","Practice","Research"],"categories":{"Statistics":"Statistics","Deep learning":"Deep learning","Software":"Scientific software","Remote sensing":"Remote sensing","Seismology":"Seismology","Finance":"Finance","NLP":"Natural language processing","Computer vision":"Computer vision"}},
"ar":{"academy":"أكاديمية البحث العلمي","subtitle":"افهم الرياضيات، طبّق الكود، وأعد إنتاج الدليل العلمي.","intro":"44 مسارًا تعليميًا مبنيًا على المشروعات: ابدأ بالسؤال العلمي، وافهم المنهجية والأمثلة، وحل تدريبًا تطبيقيًا، ثم صمّم دراسة قابلة لإعادة الإنتاج. الأرقام التعليمية منفصلة عن نتائج البحوث الأصلية.","projects":"المسارات التعليمية","chapters":"دروس المشروعات","languages":"اللغات","progress":"تقدمي في التعلم","completed":"الدروس المعلّمة كمكتملة","local":"يُحفظ التقدم في هذا المتصفح فقط، ويُشارك بين لغات الموقع لا بين الأجهزة. إكمال الدرس يسجل القراءة ولا يمنح شهادة.","search":"ابحث عن مشروع أو موضوع","all":"جميع التخصصات","none":"لا توجد مشروعات مطابقة للبحث.","start":"ابدأ التعلم","practice":"التدريب التطبيقي","course":"المسار التعليمي","next":"الدرس التالي","prev":"الدرس السابق","back":"جميع المسارات التعليمية","done":"تحديد الدرس كمكتمل","undo":"إلغاء إكمال الدرس","curriculum":"منهج المسار","overview":"الأساسيات والمقدمة","method":"الرياضيات والمنهجية","example":"المثال المحلول","technical":"الفصول التقنية","prereq":"قبل البدء","prereqText":"اقرأ مقدمة المشروع وافهم الرموز الرياضية وحامل البيانات والافتراضات قبل تشغيل الكود. التدريبات داخل المتصفح لا تتطلب حسابًا خارجيًا.","goal":"الهدف البحثي","challenge":"طبّق ما تعلمته","teaching":"حالة تعليمية جديدة، وليست نتيجة بحث مقاسة. اختر إجابة ثم اقرأ التفسير.","check":"تحقق من الإجابة","correct":"إجابة صحيحة.","wrong":"ليست الإجابة الصحيحة. اقرأ التفسير وحاول مرة أخرى.","choose":"اختر إجابة أولًا.","solution":"عرض الحل","retry":"أعد المحاولة","capstone":"مشروع بحثي تطبيقي","assignment":"مهمتك البحثية","deliver":"المخرجات المطلوبة","deliverables":["سؤال بحثي مختصر وتعريف دقيق للكمية المستهدفة أو سلوك النظام.","كود أو دفتر قابل لإعادة الإنتاج، أو إجراء موثق بمصدر المدخلات وإصدار الكود والاعتماديات والبذرة عند الحاجة.","حالة مرجعية محلولة وجدول أو رسم يقارن بدائل مناسبة؛ أبلغ عن حالات الفشل وعدم اليقين دون اختلاق أرقام.","تفسير المخرجات والافتراضات والحدود، مع رابط للمصدر الأصلي."],"capnote":"هذه مهمة تعليمية مقترحة؛ لا تدّعي تنفيذ الحزمة أو توفر البيانات أو نتائج تجريبية جديدة. استخدم الواجهات الموثقة والبيانات المصرح بها.","source":"المشروع الأصلي والتوثيق","self":"راجع منهجية المشروع","reading":"اقرأ الدرس قبل تحديده كمكتمل.","reset":"مسح التقدم المحلي","resetConfirm":"هل تريد مسح إكمال الدروس ونتائج التمارين المحفوظة في هذا المتصفح؟","saved":"تم حل التدريب","unsolved":"لم يُحل التدريب بعد","nav":"التنقل بين الدروس","path":"فصول المسار","result":"تفسير الحل","formula":"المرجع الرياضي","home":"الرئيسية","browse":"استعراض جميع المشروعات","titlePrefix":"أكاديمية البحث العلمي — محمد يامن المحمد","figure":"تسلسل التعلم","levels":["الأساسيات","المنهجية","التطبيق","البحث"],"categories":{"Statistics":"الإحصاء","Deep learning":"التعلم العميق","Software":"البرمجيات العلمية","Remote sensing":"الاستشعار عن بعد","Seismology":"علم الزلازل","Finance":"المالية","NLP":"معالجة اللغة الطبيعية","Computer vision":"الرؤية الحاسوبية"}},
"fa":{"academy":"آکادمی پژوهش علمی","subtitle":"ریاضیات را بیاموزید، کد را اجرا کنید و شواهد را بازتولید کنید.","intro":"۴۴ مسیر یادگیری پروژه‌محور: از پرسش علمی، روش و مثال شروع کنید؛ تمرین کاربردی را حل و یک بررسی بازتولیدپذیر طراحی کنید. مثال‌های آموزشی از نتایج اصلی پژوهش جدا هستند.","projects":"مسیرهای یادگیری","chapters":"درس‌های پروژه","languages":"زبان‌ها","progress":"پیشرفت یادگیری من","completed":"درس‌های تکمیل‌شده","local":"پیشرفت فقط در این مرورگر ذخیره می‌شود و میان زبان‌ها مشترک است، نه دستگاه‌ها. تکمیل درس نشان مطالعه است، نه مدرک.","search":"جستجوی پروژه یا موضوع","all":"همه حوزه‌ها","none":"پروژه‌ای با جستجو مطابقت ندارد.","start":"آغاز یادگیری","practice":"تمرین کاربردی","course":"مسیر یادگیری","next":"درس بعدی","prev":"درس قبلی","back":"همه مسیرها","done":"ثبت تکمیل درس","undo":"لغو تکمیل","curriculum":"برنامه درس","overview":"مبانی و مقدمه","method":"ریاضیات و روش","example":"مثال حل‌شده","technical":"فصل‌های فنی","prereq":"پیش از آغاز","prereqText":"مقدمه پروژه را بخوانید و نمادها، دامنه داده و فرض‌ها را بررسی کنید. تمرین‌های مرورگر حساب خارجی نیاز ندارند.","goal":"هدف پژوهش","challenge":"کاربرد آموخته‌ها","teaching":"سناریوی آموزشی جدید، نه نتیجه اندازه‌گیری پژوهشی. پاسخ را انتخاب و استدلال را بخوانید.","check":"بررسی پاسخ","correct":"درست است.","wrong":"پاسخ درست نیست. توضیح را بخوانید و دوباره تلاش کنید.","choose":"ابتدا یک پاسخ انتخاب کنید.","solution":"نمایش حل","retry":"تلاش دوباره","capstone":"پروژه کاربردی پژوهشی","assignment":"تکلیف پژوهشی","deliver":"خروجی مورد انتظار","deliverables":["پرسش کوتاه پژوهشی و تعریف دقیق کمیت هدف یا رفتار سامانه.","کد یا دفترچه بازتولیدپذیر یا روش مستند شامل منبع ورودی، نسخه، وابستگی و بذر در صورت نیاز.","یک بررسی مرجع حل‌شده و جدول یا نمودار مقایسه گزینه‌ها؛ شکست‌ها و عدم قطعیت را بدون عدد ساختگی گزارش کنید.","تفسیر خروجی، فرض‌ها و محدودیت‌ها به همراه پیوند منبع اصلی."],"capnote":"این تکلیف پیشنهادی آموزشی است؛ اجرای بسته، دسترسی داده یا نتیجه تجربی جدید ادعا نشده است. از رابط مستند و داده مجاز استفاده کنید.","source":"پروژه و مستندات اصلی","self":"مرور روش پروژه","reading":"پیش از تکمیل درس را مطالعه کنید.","reset":"پاک کردن پیشرفت محلی","resetConfirm":"پیشرفت درس‌ها و تمرین‌های این مرورگر پاک شود؟","saved":"تمرین حل شده","unsolved":"تمرین هنوز حل نشده","nav":"پیمایش درس‌ها","path":"فصل‌های مسیر","result":"استدلال پاسخ","formula":"مرجع ریاضی","home":"خانه","browse":"همه پروژه‌ها","titlePrefix":"آکادمی پژوهش علمی — محمد یامن المحمد","figure":"ترتیب یادگیری","levels":["مبانی","روش","تمرین","پژوهش"],"categories":{"Statistics":"آمار","Deep learning":"یادگیری عمیق","Software":"نرم‌افزار علمی","Remote sensing":"سنجش از دور","Seismology":"زلزله‌شناسی","Finance":"مالی","NLP":"پردازش زبان طبیعی","Computer vision":"بینایی ماشین"}},
"ru":{"academy":"Исследовательская академия","subtitle":"Изучайте математику, применяйте код, воспроизводите доказательства.","intro":"44 проектных учебных маршрута: научная задача, метод, примеры, практическая проверка и воспроизводимое исследование. Учебные числа отделены от исходных результатов исследований.","projects":"Учебные маршруты","chapters":"Уроки проектов","languages":"Языки","progress":"Мой прогресс","completed":"Отмеченные уроки","local":"Прогресс хранится только в этом браузере и общий для языков, но не устройств. Отметка урока означает чтение, а не квалификацию.","search":"Найти проект или тему","all":"Все области","none":"Подходящих проектов нет.","start":"Начать обучение","practice":"Практическое задание","course":"Учебный маршрут","next":"Следующий урок","prev":"Предыдущий урок","back":"Все маршруты","done":"Отметить урок завершённым","undo":"Снять отметку","curriculum":"Программа обучения","overview":"Основы и обзор","method":"Математика и метод","example":"Разобранный пример","technical":"Технические главы","prereq":"Перед началом","prereqText":"Прочитайте обзор, уточните обозначения, область данных и предпосылки перед запуском кода. Браузерные упражнения не требуют внешней учётной записи.","goal":"Научная цель","challenge":"Примените знания","teaching":"Новый учебный сценарий, не измеренный результат исследования. Выберите ответ и прочитайте обоснование.","check":"Проверить ответ","correct":"Верно.","wrong":"Ответ неверен. Прочитайте объяснение и попробуйте снова.","choose":"Сначала выберите ответ.","solution":"Показать решение","retry":"Повторить","capstone":"Исследовательский практикум","assignment":"Ваша задача","deliver":"Что представить","deliverables":["Краткий научный вопрос и точное определение целевой величины или поведения системы.","Воспроизводимый скрипт, блокнот или процедура с источником входных данных, ревизией, зависимостями и seed при необходимости.","Решённый эталонный случай и таблица или график сравнения; укажите сбои и неопределённость без вымышленных чисел.","Интерпретация, предпосылки, ограничения и ссылка на первоисточник."],"capnote":"Это предлагаемое учебное задание, а не утверждение о запуске пакета, доступности данных или новых результатах. Используйте документированный интерфейс и разрешённые данные.","source":"Исходный проект и документация","self":"Повторить метод проекта","reading":"Прочитайте урок перед отметкой.","reset":"Сбросить локальный прогресс","resetConfirm":"Удалить отметки уроков и результаты упражнений в этом браузере?","saved":"Упражнение решено","unsolved":"Упражнение ещё не решено","nav":"Навигация по урокам","path":"Главы маршрута","result":"Обоснование ответа","formula":"Математическая справка","home":"Главная","browse":"Все проекты","titlePrefix":"Исследовательская академия — Mohamad Yamen Al-Mohamad","figure":"Последовательность обучения","levels":["Основы","Метод","Практика","Исследование"],"categories":{"Statistics":"Статистика","Deep learning":"Глубокое обучение","Software":"Научное ПО","Remote sensing":"Дистанционное зондирование","Seismology":"Сейсмология","Finance":"Финансы","NLP":"Обработка языка","Computer vision":"Компьютерное зрение"}}
}
def prefix(lang):return "" if lang=="en" else "/"+lang
def local(lang,r):return prefix(lang)+r
def disk(lang,r):return Path(local(lang,r).lstrip("/")+"index.html")
def read(p):return BeautifulSoup(p.read_text(encoding="utf-8"),"html.parser")
def save(p,s):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(str(s),encoding="utf-8")
def append_html(node,markup):node.append(BeautifulSoup(markup,"html.parser"))
def prepend_html(node,markup):node.insert(0,BeautifulSoup(markup,"html.parser"))
def a(href,text,cls=""):return '<a href="'+E(href,quote=True)+'"'+(' class="'+E(cls,quote=True)+'"' if cls else "")+'>'+E(text)+'</a>'
def txt(s):return s.get_text(" ",strip=True) if s else ""
def p(x):return "<p>"+E(x)+"</p>"
def sec(id,title,body,cls="academy-panel"):
    return '<section class="'+cls+'" id="'+id+'"><h2>'+E(title)+'</h2>'+body+'</section>'
def attr(s,k,v):s[k]=v
def asset(s,name,kind):
    if kind=="css":
        if not s.select_one('link[href="'+name+'"]'):
            s.head.append(s.new_tag("link",rel="stylesheet",href=name))
    elif not s.select_one('script[src="'+name+'"]'):
        tag=s.new_tag("script",src=name);tag["defer"]="";s.head.append(tag)
def setup(s):
    asset(s,"/assets/academy.css","css");asset(s,"/assets/academy.js","js")
def route_of(path):
    return "/"+str(path.parent).replace("\\","/")+"/"
def slug(x):return re.sub(r"[^a-z0-9]+","-",x.lower()).strip("-")
def h1_title(s):return txt(s.select_one("main h1")) or txt(s.title).split(" | ")[0]
cases={x["slug"]:x for x in json.loads(Path("translations/academy/cases.json").read_text(encoding="utf-8"))}
home={}
for l in LANGS:
    raw=disk(l,"/").read_text(encoding="utf-8")
    home[l]={slug(x["n"]):x for x in json.loads(re.search(r"var REPOS=(\[[\s\S]*?\]);\s*var ORDER",raw).group(1))}
roots=sorted(home["en"])
assert len(roots)==44 and set(roots)==set(cases)
assert all(set(home[l])==set(roots) for l in LANGS)
routes={s:[] for s in roots}
for f in Path("projects").rglob("index.html"):
    s=f.parts[1];assert s in routes,f
    routes[s].append(route_of(f))
assert sum(map(len,routes.values()))==182
# Read all real localized pages and establish exact titles before writing.
titles={}
for l in LANGS:
    for s in roots:
        for r in routes[s]:
            f=disk(l,r);assert f.exists(),f
            titles[l,r]=h1_title(read(f))
def sort_key(r,s):
    tail=r.removeprefix("/projects/"+s+"/").strip("/")
    rank={"":0,"method":1,"example":2,"data":3,"models":4,"metrics":5,"comparison":6,"r":7}
    if tail.startswith("models/"):return (8,tail)
    return (rank.get(tail,9),tail)
for s in roots:routes[s].sort(key=lambda r:sort_key(r,s))
def lesson_label(l,r,s):
    tail=r.removeprefix("/projects/"+s+"/").strip("/")
    if tail in ("","method","example"):return U[l][{"":"overview","method":"method","example":"example"}[tail]]
    return titles[l,r].replace(" | Mohamad Yamen Al-Mohamad","").strip()
def course_links(l,s,current=None):
    u=U[l]
    links=[]
    for i,r in enumerate(routes[s]):
        link='<a data-academy-lesson-link="'+E(r,quote=True)+'" href="'+E(local(l,r),quote=True)+'"'+(' aria-current="page"' if r==current else "")+'><span class="academy-lesson-index" dir="ltr">'+str(i+1).zfill(2)+'</span><span>'+E(lesson_label(l,r,s))+'</span><span class="academy-tick" aria-hidden="true"></span></a>'
        links.append("<li>"+link+"</li>")
    return '<ol class="academy-curriculum">'+"".join(links)+'</ol>'
def progress_html(l,s=None):
    u=U[l];key=s or "all";count=len(routes[s]) if s else 182
    return '<div class="academy-progress" data-academy-progress="'+E(key,quote=True)+'" data-total="'+str(count)+'"><div class="academy-progress-label"><span>'+E(u["completed"])+'</span><strong data-academy-count dir="ltr">0 / '+str(count)+'</strong></div><progress max="'+str(count)+'" value="0" aria-label="'+E(u["completed"],quote=True)+'"></progress></div>'
def sequence(l):
    return '<ol class="academy-sequence" aria-label="'+E(U[l]["figure"],quote=True)+'">'+"".join('<li><span dir="ltr">'+str(i+1)+'</span><strong>'+E(x)+'</strong></li>' for i,x in enumerate(U[l]["levels"]))+"</ol>"
def challenge(l,s):
    c=cases[s];u=U[l];q=c["question"][l];options=[]
    for i,ch in enumerate(c["choices"]):
        label=ch
        if s=="jamsml-templates":label=ch.split(" / ")[list(LANGS).index(l)]
        if s=="seqgrow":
            label=({"en":["1 only","1 and 3","2 and 3"],"ar":["1 فقط","1 و3","2 و3"],"fa":["فقط 1","1 و3","2 و3"],"ru":["Только 1","1 и 3","2 и 3"]}[l][i])
        options.append('<label class="academy-option"><input type="radio" name="academy-answer" value="'+str(i)+'"><span dir="auto">'+E(label)+'</span></label>')
    return sec("academy-practice",u["challenge"],p(u["teaching"])+'<div class="academy-formula formula" dir="ltr">'+E(c["formula"])+'</div><form class="academy-quiz" data-academy-quiz="'+s+'" data-correct="'+str(c["correct"])+'"><fieldset><legend>'+E(q)+'</legend>'+"".join(options)+'</fieldset><div class="academy-buttons"><button type="submit" class="academy-button">'+E(u["check"])+'</button><button type="reset" class="academy-button secondary">'+E(u["retry"])+'</button></div><p class="academy-feedback" role="status" aria-live="polite"></p><details class="academy-solution"><summary>'+E(u["solution"])+'</summary><p>'+E(c["feedback"][l])+'</p></details></form><p class="academy-exercise-state" data-academy-solved="'+s+'">'+E(u["unsolved"])+'</p>')
def capstone(l,s):
    u=U[l];c=cases[s]
    return sec("academy-capstone",u["capstone"],'<h3>'+E(u["assignment"])+'</h3>'+p(c["practicum"][l])+'<h3>'+E(u["deliver"])+'</h3><ol class="academy-deliverables">'+"".join("<li>"+E(x)+"</li>" for x in u["deliverables"])+'</ol>'+p(u["capnote"])+p_link(l,s))
def p_link(l,s):
    return "<p>"+a(home[l][s]["u"],U[l]["source"]+" ↗")+"</p>"
def nav_bar(l,s,r):
    u=U[l];i=routes[s].index(r);base="/projects/"+s+"/"
    crumbs='<nav class="academy-lesson-nav" aria-label="'+E(u["nav"],quote=True)+'">'+a(local(l,"/academy/"),u["back"])+a(local(l,base)+"#academy-curriculum",u["curriculum"])+'<span dir="ltr">'+str(i+1)+" / "+str(len(routes[s]))+'</span></nav>'
    buttons='<div class="academy-buttons"><button type="button" class="academy-button" data-academy-complete="'+E(r,quote=True)+'" aria-pressed="false">'+E(u["done"])+'</button>'+a(local(l,base)+"#academy-practice",u["practice"],"academy-button secondary")+'</div>'
    return '<aside id="academy-navigation" class="academy-strip" aria-label="'+E(u["nav"],quote=True)+'">'+crumbs+progress_html(l,s)+buttons+'<small>'+E(u["reading"])+'</small></aside>'
def bottom_nav(l,s,r):
    u=U[l];i=routes[s].index(r)
    prev=a(local(l,routes[s][i-1]),u["prev"],"academy-button secondary") if i>0 else a(local(l,"/academy/"),u["back"],"academy-button secondary")
    nxt=a(local(l,routes[s][i+1]),u["next"],"academy-button") if i+1<len(routes[s]) else a(local(l,"/projects/"+s+"/")+"#academy-practice",u["practice"],"academy-button")
    return '<nav class="academy-bottom" aria-label="'+E(u["nav"],quote=True)+'">'+prev+'<button type="button" class="academy-button secondary" aria-pressed="false" data-academy-complete="'+E(r,quote=True)+'">'+E(u["done"])+'</button>'+nxt+'</nav>'
def home_link(s,l):
    nav=s.select_one("header.top nav:not(.site-languages)")
    if nav and not nav.select_one('a[href="'+local(l,"/academy/")+'"]'):
        nav.append(BeautifulSoup(a(local(l,"/academy/"),U[l]["academy"]),"html.parser"))
def root_course(l,s,r):
    u=U[l];row=home[l][s]
    return sec("academy-curriculum",u["curriculum"],sequence(l)+'<h3>'+E(u["goal"])+'</h3>'+p(row["d"])+'<h3>'+E(u["prereq"])+'</h3>'+p(u["prereqText"])+progress_html(l,s)+'<div class="academy-buttons">'+a("#academy-practice",u["practice"],"academy-button")+a("#academy-capstone",u["capstone"],"academy-button secondary")+'</div><details class="academy-chapters" open><summary>'+E(u["path"])+' ('+str(len(routes[s]))+')</summary>'+course_links(l,s,r)+'</details>'+p_link(l,s))
report={"roots":collections.Counter(),"chapter_navigation":collections.Counter(),"applied_assessments":collections.Counter(),"practicums":collections.Counter(),"hubs":0}
for l in LANGS:
    for s in roots:
        base="/projects/"+s+"/"
        for r in routes[s]:
            f=disk(l,r);soup=read(f);m=soup.main
            assert m is not None,f
            # Idempotence. Do not change original chapter markup or its scripts.
            for tag in m.select("#academy-navigation,#academy-curriculum,#academy-practice,#academy-capstone,.academy-bottom"):
                tag.decompose()
            setup(soup);home_link(soup,l)
            m["data-academy-course"]=s
            m["data-academy-page"]=r
            # Keep the title/hero as the first major landmark; insert after it, or after h1 wrapper.
            hero=m.select_one(":scope > .branch-hero, :scope > .intro, :scope > .projecthead")
            h=m.find("h1")
            anchor=hero or h
            if anchor:
                anchor.insert_after(BeautifulSoup(nav_bar(l,s,r),"html.parser"))
            else:prepend_html(m,nav_bar(l,s,r))
            if r==base:
                # Append learning activities after the existing scientific exposition.
                append_html(m,root_course(l,s,r)+challenge(l,s)+capstone(l,s))
                report["roots"][l]+=1;report["applied_assessments"][l]+=1;report["practicums"][l]+=1
            else:
                report["chapter_navigation"][l]+=1
            append_html(m,bottom_nav(l,s,r));save(f,soup)
    u=U[l];navs="".join(a(local(k,"/academy/"),name) for k,name in LANGS.items())
    langs='<nav class="site-languages" aria-label="Language" dir="ltr">'+"".join('<a href="'+E(local(k,"/academy/"),quote=True)+'" hreflang="'+k+'" lang="'+k+'"'+(' aria-current="page"' if k==l else '')+'>'+E(name)+'</a>' for k,name in LANGS.items())+"</nav>"
    cards=[]
    for s in roots:
        row=home[l][s];cat=row["t"][0];base="/projects/"+s+"/";c=cases[s]
        cards.append('<article class="academy-card" id="course-'+s+'" data-academy-card data-category="'+E(cat,quote=True)+'"><p class="academy-kicker">'+E(u["categories"].get(cat,cat))+' · <span dir="ltr">'+E(row["l"])+'</span></p><h3 dir="auto">'+E(row["n"])+'</h3>'+p(row["d"])+progress_html(l,s)+'<p class="academy-exercise-state" data-academy-solved="'+s+'">'+E(u["unsolved"])+'</p><div class="academy-buttons">'+a(local(l,base),u["start"],"academy-button")+a(local(l,base)+"#academy-practice",u["practice"],"academy-button secondary")+'</div><details class="academy-chapters"><summary>'+E(u["path"])+' ('+str(len(routes[s]))+')</summary>'+course_links(l,s)+'</details></article>')
    options='<option value="">'+E(u["all"])+'</option>'+"".join('<option value="'+E(k,quote=True)+'">'+E(v)+'</option>' for k,v in u["categories"].items())
    hero='<div class="academy-hero"><p class="academy-kicker">MYA RESEARCH · A–Z</p><h1>'+E(u["academy"])+'</h1><p class="academy-lede">'+E(u["subtitle"])+'</p>'+p(u["intro"])+sequence(l)+'<div class="academy-numbers"><div><strong>44</strong><span>'+E(u["projects"])+'</span></div><div><strong>182</strong><span>'+E(u["chapters"])+'</span></div><div><strong>4</strong><span>'+E(u["languages"])+'</span></div></div></div>'
    dashboard=sec("academy-dashboard",u["progress"],progress_html(l)+p(u["local"])+'<button class="academy-button secondary" type="button" data-academy-reset>'+E(u["reset"])+'</button>')
    cat=sec("academy-catalogue",u["projects"],'<div class="academy-filters"><div><label for="academy-search">'+E(u["search"])+'</label><input type="search" id="academy-search" autocomplete="off" placeholder="'+E(u["search"],quote=True)+'"></div><div><label for="academy-category">'+E(u["all"])+'</label><select id="academy-category">'+options+'</select></div></div><p id="academy-filter-count" role="status" aria-live="polite"></p><p id="academy-empty" hidden>'+E(u["none"])+'</p><div class="academy-grid">'+"".join(cards)+'</div>')
    can=SITE+local(l,"/academy/")
    head='<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+E(u["titlePrefix"])+'</title><meta name="description" content="'+E(u["intro"],quote=True)+'"><link rel="canonical" href="'+can+'"><meta property="og:title" content="'+E(u["titlePrefix"],quote=True)+'"><meta property="og:description" content="'+E(u["intro"],quote=True)+'"><meta property="og:url" content="'+can+'"><meta property="og:image" content="'+SITE+'/assets/portrait.jpg"><link rel="icon" href="/assets/icon.svg"><link rel="stylesheet" href="/assets/divisions.css"><link rel="stylesheet" href="/assets/portfolio.css"><link rel="stylesheet" href="/assets/languages.css"><link rel="stylesheet" href="/assets/academy.css"><script defer src="/assets/portfolio.js"></script><script defer src="/assets/academy.js"></script>'+"".join('<link rel="alternate" hreflang="'+k+'" href="'+SITE+local(k,"/academy/")+'">' for k in LANGS)+'<link rel="alternate" hreflang="x-default" href="'+SITE+'/academy/">'
    markup='<!DOCTYPE html><html lang="'+l+'" dir="'+("rtl" if l in ("ar","fa") else "ltr")+'"><head>'+head+'</head><body><div class="wrap"><header class="top"><strong>MYA / RESEARCH</strong><nav aria-label="'+E(u["nav"],quote=True)+'">'+a(local(l,"/"),u["home"])+a(local(l,"/")+"#repos",u["browse"])+'</nav>'+langs+'</header><main class="academy-home">'+hero+dashboard+cat+'</main><footer>'+a(local(l,"/"),u["home"])+'</footer></div></body></html>'
    disk(l,"/academy/").parent.mkdir(parents=True,exist_ok=True)
    disk(l,"/academy/").write_text(markup,encoding="utf-8")
    report["hubs"]+=1
    # Edit homepage only at the existing menu and project catalogue entry point,
    # preserving the inline JavaScript byte-for-byte rather than reserializing it.
    f=disk(l,"/");raw=f.read_text(encoding="utf-8")
    link=a(local(l,"/academy/"),u["academy"])
    if link not in raw:
        raw,n=re.subn(r'(<nav id="sections"[^>]*>[\s\S]*?)(</nav>)',lambda m:m[1]+link+m[2],raw,count=1)
        assert n==1,f
        raw,n=re.subn(r'(<section id="repos"[^>]*>)',lambda m:m[1]+'<p class="academy-entry">'+a(local(l,"/academy/"),u["academy"]+" · "+u["start"],"btn")+'</p>',raw,count=1)
        # Some home markup uses a differently named catalogue section; menu is sufficient.
        f.write_text(raw,encoding="utf-8")
# Publish a small route/progress manifest; only browser state, no accounts or tracking.
Path("assets/academy-manifest.json").write_text(json.dumps({"routes":routes,"labels":{l:{k:U[l][k] for k in ("done","undo","correct","wrong","choose","saved","unsolved","resetConfirm")} for l in LANGS}},ensure_ascii=False,separators=(",",":"))+"\n",encoding="utf-8")
# Extend existing sitemap without reformatting other entries.
pmap=Path("sitemap.xml");raw=pmap.read_text(encoding="utf-8")
for l in LANGS:
    url=SITE+local(l,"/academy/")
    if "<loc>"+url+"</loc>" not in raw:raw=raw.replace("</urlset>","  <url><loc>"+url+"</loc></url>\n</urlset>")
pmap.write_text(raw,encoding="utf-8")
assert sum(report["roots"].values())==176 and sum(report["chapter_navigation"].values())==552
assert sum(report["applied_assessments"].values())==176 and sum(report["practicums"].values())==176
# Validate every new internal link, all quiz data, and uniqueness of new anchors.
for l in LANGS:
    for s in roots:
        for r in routes[s]:
            f=disk(l,r);soup=read(f);m=soup.main
            assert len(m.select("#academy-navigation"))==1 and len(m.select(".academy-bottom"))==1,f
            assert m.get("data-academy-page")==r,f
            if r==routes[s][0]:
                assert len(m.select("#academy-practice"))==1 and len(m.select(".academy-quiz input[type=radio]"))==3,f
                assert len(m.select("#academy-capstone"))==1 and len(m.select("#academy-curriculum"))==1,f
            for sel in ("#academy-navigation a",".academy-bottom a","#academy-curriculum a"):
                for el in m.select(sel):
                    url=urlsplit(el["href"])
                    if url.scheme:continue
                    if not url.path:continue
                    target=Path(url.path.lstrip("/")+"index.html") if url.path.endswith("/") else Path(url.path.lstrip("/"))
                    assert target.exists(),(f,el["href"])
    hub=read(disk(l,"/academy/"));assert len(hub.select(".academy-card"))==44
    assert len(hub.select("[data-academy-lesson-link]"))==182
report["scope"]="New authored practical cases, research assignments, course navigation and local completion tracking. Not an independent scientific peer review or execution of all project packages."
Path("translations/academy/report.json").write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print(json.dumps(report,ensure_ascii=False))
