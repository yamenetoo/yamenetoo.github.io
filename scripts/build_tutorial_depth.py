#!/usr/bin/env python3
"""Generate tested mathematical teaching labs from the authored expressions.
No browser eval, no third-party dependencies in downloaded Python examples.
Original scientific results and package code remain untouched.
"""
import ast,itertools,json,math,random,re,subprocess,sys
from pathlib import Path
from html import escape as E
from bs4 import BeautifulSoup
LANGS=("en","ar","fa","ru")
UI={
"en":["Mathematics in depth","Numerical laboratory","Follow the derivation","Starting values","Intermediate calculations","Run the experiment","Change any input; the table and sensitivity plot update immediately.","Variable","Expression","Value","Reset inputs","Sensitivity of the result","Vary input","Plot output","Other inputs remain fixed. This is a deterministic sweep, not a confidence band.","Python: reproduce the calculation","Download standalone Python example","This example implements only the teaching equations, not the complete research package. It uses Python's standard library.","Scientific interpretation and limitations","Invalid combination. Check the assumptions and ranges.","No finite values in this sweep.","Open the interactive laboratory","Open mathematical derivation","Work through the reference values before changing inputs. Trace each row from the preceding variables.","These are new, hypothetical teaching calculations; they do not replace archived experiments or constitute independent validation.","Check the corresponding documented model, parameter conventions and evaluation design before applying this simplified calculation to research.","Minimum","Maximum","Default","Input","Output","Current inputs","No JavaScript is needed to read the solved reference case or download the Python script."],
"ar":["تعمّق في الرياضيات","مختبر عددي تفاعلي","تتبّع الاشتقاق","القيم الابتدائية","الحسابات الوسيطة خطوة بخطوة","نفّذ التجربة","غيّر أي مدخل؛ يتحدث الجدول ورسم الحساسية فورًا.","المتغير","العلاقة الرياضية","القيمة","إعادة ضبط المدخلات","حساسية النتيجة","المتغير الذي يتغير","المخرج المراد رسمه","تبقى المدخلات الأخرى ثابتة. هذا تغير عددي حتمي، وليس نطاق ثقة.","Python: أعد الحساب بنفسك","تنزيل مثال Python مستقل","ينفذ المثال المعادلات التعليمية فقط، لا الحزمة البحثية الكاملة. يعتمد على مكتبة Python القياسية.","التفسير العلمي والحدود","تركيبة غير صالحة. تحقق من الافتراضات ومجالات المدخلات.","لا توجد قيم منتهية في هذا النطاق.","افتح المختبر التفاعلي","افتح الاشتقاق الرياضي","اتبع القيم المرجعية قبل تغيير المدخلات. استخرج كل سطر من المتغيرات السابقة.","هذه حسابات تعليمية افتراضية جديدة؛ لا تستبدل التجارب المؤرشفة ولا تمثل تحققًا مستقلًا.","راجع النموذج الموثق وتعريف المعلمات وتصميم التقييم قبل تطبيق هذا الحساب المبسط في البحث.","الأدنى","الأعلى","القيمة الابتدائية","المدخل","المخرج","المدخلات الحالية","يمكن قراءة المثال المرجعي المحلول وتنزيل كود Python حتى دون JavaScript."],
"fa":["ریاضیات به‌صورت عمیق","آزمایشگاه عددی تعاملی","گام‌های استنتاج","مقادیر آغازین","محاسبات میانی گام‌به‌گام","اجرای آزمایش","هر ورودی را تغییر دهید؛ جدول و نمودار حساسیت به‌روز می‌شوند.","متغیر","رابطه","مقدار","بازنشانی ورودی‌ها","حساسیت نتیجه","ورودی متغیر","خروجی نمودار","سایر ورودی‌ها ثابت‌اند. این پیمایش قطعی است نه نوار اطمینان.","Python: بازتولید محاسبه","دریافت مثال مستقل Python","این مثال فقط روابط آموزشی را اجرا می‌کند، نه بسته کامل پژوهشی؛ از کتابخانه استاندارد Python استفاده می‌کند.","تفسیر علمی و محدودیت‌ها","ترکیب نامعتبر؛ فرض‌ها و دامنه را بررسی کنید.","در این دامنه مقدار متناهی نیست.","آزمایشگاه تعاملی","استنتاج ریاضی","پیش از تغییر ورودی‌ها، مقادیر مرجع را دنبال کنید؛ هر سطر از متغیرهای قبلی به‌دست می‌آید.","محاسبات فرضی آموزشی جدیدند؛ جایگزین آزمایش آرشیوی یا اعتبارسنجی مستقل نیستند.","پیش از کاربرد پژوهشی، مدل مستند، پارامترگذاری و طرح ارزیابی را بررسی کنید.","کمینه","بیشینه","آغازین","ورودی","خروجی","ورودی‌های جاری","مثال مرجع و دریافت کد بدون JavaScript نیز در دسترس است."],
"ru":["Математика подробно","Интерактивная численная лаборатория","Ход вывода","Начальные значения","Промежуточные вычисления","Выполните эксперимент","Меняйте входы: таблица и график чувствительности обновляются сразу.","Переменная","Выражение","Значение","Сбросить входы","Чувствительность результата","Изменяемый вход","Выход для графика","Остальные входы фиксированы. Это детерминированный перебор, не доверительная полоса.","Python: воспроизведите расчёт","Скачать самостоятельный пример Python","Пример реализует только учебные формулы, не весь исследовательский пакет; используется стандартная библиотека Python.","Научная интерпретация и ограничения","Недопустимое сочетание. Проверьте предпосылки и диапазоны.","Нет конечных значений в диапазоне.","Открыть лабораторию","Открыть математический вывод","Проследите эталонные значения перед изменением входов; каждый шаг использует предыдущие переменные.","Это новые условные учебные вычисления, не замена архивных экспериментов и не независимая валидация.","Перед применением в исследовании проверьте документированную модель, параметры и дизайн оценки.","Минимум","Максимум","По умолчанию","Вход","Выход","Текущие входы","Эталонное решение и скачивание Python доступны без JavaScript."]
}
# For each case define constraints on raw settings where a combination can be invalid.
GUARDS={
"artificial-neural-network-analysis-using-statistical-approaches":"full+extra<=n",
"deepdistg":"success<=reps",
"statistical-repository":"success<=n",
}
# Better sensitivity defaults for cases where the last output is constant or merely a flag.
PLOT={
"deepstatguard":("n","upper"),"fuzzyregkit":("alpha","width"),"stresssystems":("r1","series"),
"fuzzysample":("shape","mean_center"),"shapenovelty":("rho","distance"),
"nuclear-mass-peel-cqr":("correction","new_width"),"bootqcc":("p","alarm"),
"fractional-delayed-fault-model":("lag","relative_kernel"),
"fuzzyregkit/models/lms":("outlier","mean_sq"),"fuzzyregkit/models/gp":("noise","posterior_variance"),
"fuzzyregkit/models/ridge":("lam","ridge"),"fuzzyregkit/models/theilsen":("y3","slope"),
"fuzzyregkit/models/robust_m":("u","huber"),"fuzzyregkit/models/timeseries":("phi","two"),
"fuzzyregkit/models/spline":("w","fit"),"xgd":("e3","rmse"),"else/dle1":("h","after"),
"unittrans":("x","y"),"sup-score-growth":("exceed","p"),"seqgrow":("alpha","selected"),
"deepdistg":("reps","recovery"),"xgamma":("k2","bic2"),"else":("w","conditional_variance")
}
ROOT=Path("translations/academy")
labs=json.loads((ROOT/"labs-projects.json").read_text(encoding="utf-8"))
chapters=json.loads((ROOT/"labs-chapters.json").read_text(encoding="utf-8"))
assert len(labs)==44 and len(chapters)==50
# Use independently authored localized chapter descriptions as scientific context;
# keep exact numerical calculation new. Split only on the first two separators.
model_rows=[]
for fn in ("models-a.json","models-b.json"):
    model_rows+=json.loads((Path("translations/editorial")/fn).read_text(encoding="utf-8"))
for row in chapters:
    if "explanation" in row:continue
    key=row["slug"]
    if key.startswith("fuzzyregkit/models/"):
        model=next(x for x in model_rows if x[0]==key.split("/")[-1])
        source=model[3:]
    else:
        model=next(x for x in json.loads(Path("translations/editorial/special-chapters.json").read_text(encoding="utf-8")) if x[0]==key)
        source=model[2:]
    assert len(source)==4
    row["explanation"]={l:" — ".join(re.split(r"[;؛]",s,maxsplit=2)[:2]).strip() for l,s in zip(LANGS,source)}
    row["limits"]={l:re.split(r"[;؛]",s)[-1].strip() for l,s in zip(LANGS,source)}
for row in chapters:
    row.setdefault("limits",{l:UI[l][25] for l in LANGS})
all_labs={d["slug"]:d for d in labs+chapters}
assert len(all_labs)==94
manifest=json.loads(Path("assets/academy-manifest.json").read_text(encoding="utf-8"))
routes=manifest["routes"]
expected_chapters={r.removeprefix("/projects/").rstrip("/") for s,rs in routes.items() for r in rs if r not in (f"/projects/{s}/",f"/projects/{s}/method/",f"/projects/{s}/example/")}
assert set(x["slug"] for x in labs)==set(routes)
assert expected_chapters==set(x["slug"] for x in chapters),(expected_chapters-set(x["slug"] for x in chapters),set(x["slug"] for x in chapters)-expected_chapters)
FUNC={"sqrt":"Math.sqrt","exp":"Math.exp","log":"Math.log","ceil":"Math.ceil","floor":"Math.floor","abs":"Math.abs","min":"Math.min","max":"Math.max","acos":"Math.acos","atan2":"Math.atan2"}
OP={ast.Add:"+",ast.Sub:"-",ast.Mult:"*",ast.Div:"/",ast.Pow:"**"}
CMP={ast.Lt:"<",ast.LtE:"<=",ast.Gt:">",ast.GtE:">=",ast.Eq:"===",ast.NotEq:"!=="}
def expression_js(expr,allowed):
    def c(n):
        if isinstance(n,ast.Constant) and isinstance(n.value,(int,float)) and not isinstance(n.value,bool) and math.isfinite(n.value):return repr(n.value)
        if isinstance(n,ast.Name):
            if n.id=="pi":return "Math.PI"
            assert n.id in allowed,(expr,n.id)
            return n.id
        if isinstance(n,ast.BinOp) and type(n.op) in OP:return "("+c(n.left)+OP[type(n.op)]+c(n.right)+")"
        if isinstance(n,ast.UnaryOp) and isinstance(n.op,(ast.UAdd,ast.USub)):return "("+("+" if isinstance(n.op,ast.UAdd) else "-")+c(n.operand)+")"
        if isinstance(n,ast.Call) and isinstance(n.func,ast.Name) and n.func.id in FUNC and not n.keywords:return FUNC[n.func.id]+"("+",".join(c(a) for a in n.args)+")"
        if isinstance(n,ast.Compare) and all(type(o) in CMP for o in n.ops):
            values=[n.left]+n.comparators
            return "("+"&&".join("("+c(values[i])+CMP[type(o)]+c(values[i+1])+")" for i,o in enumerate(n.ops))+")"
        if isinstance(n,ast.BoolOp) and isinstance(n.op,(ast.And,ast.Or)):return "(" + ("&&" if isinstance(n.op,ast.And) else "||").join(c(x) for x in n.values)+")"
        if isinstance(n,ast.IfExp):return "("+c(n.test)+"?"+c(n.body)+":"+c(n.orelse)+")"
        raise ValueError((expr,ast.dump(n)))
    return c(ast.parse(expr,mode="eval").body)
def number(x):
    if abs(x)<1e-14:x=0
    return format(x,".7g")
def safe_name(s):
    assert re.fullmatch(r"[a-z][a-z0-9_]*",s),s
    assert s not in FUNC and s!="pi",s
    return s
def code_for(d):
    slug=d["slug"];names=[safe_name(x["name"]) for x in d["inputs"]];allowed=set(names)
    assert len(allowed)==len(names)
    for i in d["inputs"]:assert i["min"]<=i["value"]<=i["max"] and i["step"]>0,(slug,i)
    js=["const "+n+"=Number(__values__["+json.dumps(n)+"]);"+ "if(!Number.isFinite("+n+"))return null;" for n in names]
    py=["from math import sqrt, exp, log, ceil, floor, acos, atan2, pi","","def calculate("+", ".join(names)+"):"]
    guard=GUARDS.get(slug)
    if guard:
        js.append("if(!("+expression_js(guard,allowed)+"))return null;")
        py.append("    if not ("+guard+"): raise ValueError('Invalid input combination')")
    outs=[]
    for name,expr in d["steps"]:
        safe_name(name);assert name not in allowed,(slug,name)
        js.append("const "+name+"="+expression_js(expr,allowed)+";if(!Number.isFinite("+name+"))return null;")
        py.append("    "+name+" = "+expr)
        allowed.add(name);outs.append(name)
    py.append("    return {"+", ".join(repr(n)+": "+n for n in outs)+"}")
    py.extend(["","if __name__ == '__main__':","    values = "+repr({x["name"]:x["value"] for x in d["inputs"]}),"    for name, value in calculate(**values).items():","        print(f'{name}: {value:.10g}')",""])
    js.append("return {"+",".join(outs)+"};")
    return "(__values__)=>{"+"".join(js)+"}", "\n".join(py)
# Reference implementation tests: only validated expressions are executed in Python.
# Compare generated JS against Python on defaults, all one-input extremes and random grid points.
outdir=Path("assets/tutorial-labs");outdir.mkdir(parents=True,exist_ok=True)
rng=random.Random(2601)
compiled={};test_vectors=[];static={}
for slug,d in all_labs.items():
    js,py=code_for(d);compiled[slug]=js
    env={"__name__":"tutorial_lab"}
    exec(compile(py,slug,"exec"),env)
    fn=env["calculate"];defaults={x["name"]:x["value"] for x in d["inputs"]}
    static[slug]=fn(**defaults);assert all(math.isfinite(v) for v in static[slug].values())
    path=outdir/(slug.replace("/","--")+".py");path.write_text("# Teaching calculation only; not a package implementation.\n"+py,encoding="utf-8")
    points=[defaults]
    for i in d["inputs"]:
        for val in (i["min"],i["max"]):points.append({**defaults,i["name"]:val})
    for _ in range(30):
        points.append({i["name"]:round(i["min"]+rng.randrange(round((i["max"]-i["min"])/i["step"])+1)*i["step"],10) for i in d["inputs"]})
    for v in points:
        try:
            y=fn(**v)
            if not all(math.isfinite(z) for z in y.values()):raise ValueError("not finite")
        except ValueError:
            assert slug in GUARDS and not eval(GUARDS[slug],{"__builtins__":{}},v),(slug,v)
            y=None
        test_vectors.append([slug,v,y])
calc_path=Path("assets/tutorial-calculations.js")
calc_path.write_text("/* Generated, tested instructional calculations. */\n"+"globalThis.TUTORIAL_CALCULATIONS={\n"+",\n".join(json.dumps(s)+":"+c for s,c in compiled.items())+"\n};\n",encoding="utf-8")
# Node parity checks avoid embedding arbitrary expressions at runtime.
node_code="""const fs=require('fs');require('./assets/tutorial-calculations.js');const tests=JSON.parse(fs.readFileSync(0,'utf8'));for(const [slug,v,want] of tests){const got=globalThis.TUTORIAL_CALCULATIONS[slug](v);if(want===null){if(got!==null)throw Error(slug+' guard');continue}if(got===null)throw Error(slug+' invalid JS output');for(const [k,w] of Object.entries(want)){const g=got[k];if(!Number.isFinite(g)||Math.abs(g-w)>1e-8*Math.max(1,Math.abs(w)))throw Error(slug+' '+k+' '+g+' != '+w)}}console.log('Python/JavaScript parity: '+tests.length+' cases');"""
subprocess.run(["node","-e",node_code],input=json.dumps(test_vectors),text=True,check=True)
def local(l,r):return ("" if l=="en" else "/"+l)+r
def path(l,r):return Path(local(l,r).lstrip("/")+"index.html")
def read(p):return BeautifulSoup(p.read_text(encoding="utf-8"),"html.parser")
def save(p,s):p.write_text(str(s),encoding="utf-8")
def p(t):return "<p>"+E(t)+"</p>"
def tag(node,html):node.append(BeautifulSoup(html,"html.parser"))
def section(id,heading,body):return '<section class="tutorial-depth academy-panel" id="'+id+'"><h2>'+E(heading)+'</h2>'+body+'</section>'
def table(headers,rows,id=""):
    return '<div class="tablewrap lab-table"'+(' id="'+id+'"' if id else '')+'><table><thead><tr>'+''.join('<th scope="col">'+E(h)+'</th>' for h in headers)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(('<th scope="row">' if j==0 else '<td>')+str(v)+('</th>' if j==0 else '</td>') for j,v in enumerate(row))+'</tr>' for row in rows)+'</tbody></table></div>'
def code(v):return '<code dir="ltr">'+E(str(v))+'</code>'
def inp_table(l,d):
    u=UI[l]
    return table([u[7],u[26],u[27],u[28]],[[code(i["name"]),code(i["min"]),code(i["max"]),code(i["value"])] for i in d["inputs"]])
def step_table(l,d,live=False):
    u=UI[l];s=static[d["slug"]]
    return table([u[7],u[8],u[9]],[[code(n),code(e),'<output dir="ltr"'+(' data-lab-result="'+E(n,quote=True)+'"' if live else "")+'>'+E(number(s[n]))+'</output>'] for n,e in d["steps"]])
def script_file(d):return "/assets/tutorial-labs/"+d["slug"].replace("/","--")+".py"
def implementation(l,d):
    u=UI[l];py=Path(script_file(d).lstrip("/")).read_text()
    return '<h3>'+E(u[15])+'</h3>'+p(u[17])+'<pre dir="ltr"><code>'+E(py)+'</code></pre><p><a class="academy-button secondary" href="'+script_file(d)+'" download>'+E(u[16])+'</a></p>'
def note(l,d):
    u=UI[l]
    return '<h3>'+E(u[18])+'</h3>'+p(d["limits"][l])+p(u[24])+p(u[25])
def derivation(l,d):
    u=UI[l];project=d["slug"];b=p(d["explanation"][l])+p(u[23])+'<h3>'+E(u[3])+'</h3>'+inp_table(l,d)+'<h3>'+E(u[4])+'</h3>'+step_table(l,d)+note(l,d)+implementation(l,d)
    b+='<p><a class="academy-button" href="'+local(l,"/projects/"+project+"/example/")+'#tutorial-lab">'+E(u[21])+'</a></p>'
    return section("tutorial-derivation",u[0],b)
def laboratory(l,d,technical=False):
    u=UI[l];slug=d["slug"];inputs=d["inputs"];outputs=[x[0] for x in d["steps"]]
    first,last=PLOT.get(slug,(inputs[0]["name"],outputs[-1]))
    fields=[]
    for i in inputs:
        name=E(i["name"],quote=True)
        fields.append('<label class="lab-input" for="tdlab-'+name+'"><span><code dir="ltr">'+name+'</code><output dir="ltr" data-lab-input-value="'+name+'">'+E(str(i["value"]))+'</output></span><input type="range" id="tdlab-'+name+'" data-lab-input="'+name+'" min="'+str(i["min"])+'" max="'+str(i["max"])+'" step="'+str(i["step"])+'" value="'+str(i["value"])+'"><span class="lab-range" dir="ltr">'+E(str(i["min"]))+' — '+E(str(i["max"]))+'</span></label>')
    def options(items,sel):return "".join('<option value="'+E(x,quote=True)+'"'+(" selected" if x==sel else "")+'>'+E(x)+'</option>' for x in items)
    settings='<div class="lab-plot-settings"><label for="tdlab-plot-input">'+E(u[12])+'<select id="tdlab-plot-input" dir="ltr">'+options([i["name"] for i in inputs],first)+'</select></label><label for="tdlab-plot-output">'+E(u[13])+'<select id="tdlab-plot-output" dir="ltr">'+options(outputs,last)+'</select></label></div>'
    # Chart is generated with real calculated values, with a table alternative for assistive readers.
    plot='<h3>'+E(u[11])+'</h3>'+p(u[14])+settings+'<figure class="lab-figure"><svg id="tdlab-plot" role="img" aria-label="'+E(u[11],quote=True)+'" viewBox="0 0 600 280" preserveAspectRatio="xMidYMid meet"></svg><figcaption id="tdlab-plot-caption" dir="ltr" aria-live="polite"></figcaption></figure><details><summary>'+E(u[11])+' · '+E(u[9])+'</summary><div class="tablewrap"><table id="tdlab-sweep-table"><thead><tr><th scope="col">'+E(u[29])+'</th><th scope="col">'+E(u[30])+'</th></tr></thead><tbody></tbody></table></div></details>'
    guard=GUARDS.get(slug)
    guard_note='<p dir="ltr"><code>'+E(guard)+'</code></p>' if guard else ""
    b=p(d["explanation"][l])+p(u[24])+p(u[32])+'<h3>'+E(u[5])+'</h3>'+p(u[6])+guard_note+'<div class="lab-widget" data-lab-key="'+E(slug,quote=True)+'" data-invalid="'+E(u[19],quote=True)+'" data-empty="'+E(u[20],quote=True)+'"><div class="lab-inputs">'+''.join(fields)+'</div><button type="button" class="academy-button secondary" id="tdlab-reset">'+E(u[10])+'</button><p id="tdlab-status" role="status" aria-live="polite"></p><h3>'+E(u[4])+'</h3>'+step_table(l,d,True)+plot+'</div>'+note(l,d)+implementation(l,d)
    if not technical:b+='<p><a class="academy-button secondary" href="'+local(l,"/projects/"+slug+"/method/")+'#tutorial-derivation">'+E(u[22])+'</a></p>'
    return section("tutorial-lab",u[1],b)
def assets(s,interactive):
    for name in ("/assets/tutorial-depth.css",):
        if not s.select_one('link[href="'+name+'"]'):s.head.append(s.new_tag("link",rel="stylesheet",href=name))
    if interactive:
        for name in ("/assets/tutorial-calculations.js","/assets/tutorial-labs.js"):
            if not s.select_one('script[src="'+name+'"]'):
                t=s.new_tag("script",src=name);t["defer"]="";s.head.append(t)
def insert(s,html):
    m=s.main
    for x in m.select("#tutorial-derivation,#tutorial-lab,#tutorial-deep-links"):x.decompose()
    bottom=m.select_one(".academy-bottom")
    if bottom:bottom.insert_before(BeautifulSoup(html,"html.parser"))
    else:tag(m,html)
counts={"methods":0,"examples":0,"technical":0,"roots":0}
for l in LANGS:
    for d in labs:
        slug=d["slug"];r="/projects/"+slug+"/"
        for suffix,markup,key,interactive in [("method/",derivation(l,d),"methods",False),("example/",laboratory(l,d),"examples",True)]:
            f=path(l,r+suffix);s=read(f);insert(s,markup);assets(s,interactive);save(f,s);counts[key]+=1
        # Prominent direct links from every overview to the newly enriched tutorial chapters.
        f=path(l,r);s=read(f);u=UI[l]
        body='<div class="academy-buttons"><a class="academy-button" href="'+local(l,r+"method/")+'#tutorial-derivation">'+E(u[22])+'</a><a class="academy-button secondary" href="'+local(l,r+"example/")+'#tutorial-lab">'+E(u[21])+'</a></div>'+p(d["explanation"][l])
        # Keep overview's complete original content; insert immediately before its existing curriculum.
        for x in s.select("#tutorial-deep-links"):x.decompose()
        anchor=s.select_one("#academy-curriculum")
        markup=BeautifulSoup(section("tutorial-deep-links",u[0],body),"html.parser")
        if anchor:anchor.insert_before(markup)
        else:tag(s.main,str(markup))
        assets(s,False);save(f,s);counts["roots"]+=1
    for d in chapters:
        r="/projects/"+d["slug"]+"/";f=path(l,r);s=read(f);insert(s,laboratory(l,d,True));assets(s,True);save(f,s);counts["technical"]+=1
assert counts=={"methods":176,"examples":176,"technical":200,"roots":176},counts
# Validate every altered tutorial. IDs, inputs, output cells, downloadable code and backlinks.
for l in LANGS:
    for d in labs+chapters:
        slug=d["slug"];technical="/" in slug
        r="/projects/"+slug+"/"
        f=path(l,r if technical else r+"example/");s=read(f)
        assert len(s.select("#tutorial-lab"))==1 and len(s.select("[data-lab-input]"))==len(d["inputs"]),f
        assert len(s.select("[data-lab-result]"))==len(d["steps"]),f
        assert s.select_one('a[download][href="'+script_file(d)+'"]'),f
        ids=[n["id"] for n in s.select("[id]")]
        assert len(ids)==len(set(ids)),(f,"duplicate ID")
        if not technical:
            assert len(read(path(l,r+"method/")).select("#tutorial-derivation"))==1
            assert len(read(path(l,r)).select("#tutorial-deep-links"))==1
report={"unique_project_labs":len(labs),"unique_technical_labs":len(chapters),"localized_interactive_labs":(len(labs)+len(chapters))*4,"localized_derivation_pages":counts["methods"],"root_links":counts["roots"],"updated_pages":sum(counts.values()),"python_examples":len(all_labs),"python_js_comparison_cases":len(test_vectors),"counts":counts,"scope":"Executable instructional formula examples only; no new package validation or experimental claims."}
(ROOT/"tutorial-depth-report.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
print(json.dumps(report,ensure_ascii=False))
