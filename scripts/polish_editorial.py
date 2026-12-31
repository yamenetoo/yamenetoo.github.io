#!/usr/bin/env python3
from pathlib import Path
from bs4 import BeautifulSoup
import json
paths=sorted(Path("projects").rglob("index.html"))
changed=[]
def read(p):return BeautifulSoup(p.read_text(encoding="utf-8"),"html.parser")
def save(p,s):p.write_text(str(s),encoding="utf-8")
def status(s,value):
    s.find("meta",attrs={"name":"editorial-status"})["content"]=value
for p in paths:
    for l in ("en","ar","fa","ru"):
        f=p if l=="en" else Path(l)/p
        s=read(f);hs=s.find_all("h1")
        if len(hs)>1:
            for h in hs[1:]:h.name="h3"
            save(f,s);changed.append(str(f))
# Fully localize the two known fallback chapters; keep all API identifiers and links.
p=Path("fa/projects/fuzzyregkit/models/index.html");s=read(p)
descriptions={
"glm":"مدل خطی تعمیم‌یافته فازی برای پاسخ‌های دارای ساختار میانگین و تابع پیوند؛ خانواده توزیع را متناسب با داده انتخاب کنید.",
"additive":"رگرسیون جمعی فازی با توابع هموار B-اسپلاین و جریمه پیچیدگی برای اثرهای غیرخطی.",
"gp":"فرایند گاوسی برای هر مؤلفه پاسخ فازی؛ مناسب بررسی روابط غیرخطی با هسته مشخص.",
"beta":"رگرسیون بتا برای پاسخ‌های درون بازه (0,1) با پیوند لوجیت؛ مقادیر مرزی نیاز به بررسی دارند.",
"pcr":"رگرسیون مؤلفه‌های اصلی؛ کاهش بُعد پیش‌بین‌های همبسته پیش از برازش.",
"pls":"حداقل مربعات جزئی؛ مؤلفه‌هایی را می‌سازد که با پاسخ ارتباط دارند.",
"gbm":"تقویت گرادیانی مؤلفه‌ای؛ ترکیب مدل‌های ضعیف برای برازش روابط پیچیده.",
"tls":"حداقل مربعات کل؛ هنگامی که پیش‌بین‌ها نیز خطای اندازه‌گیری دارند.",
"svr":"رگرسیون بردار پشتیبان برای مؤلفه‌های پاسخ فازی با کنترل پیچیدگی.",
"diamond":"حداقل مربعات فازی با فاصله Diamond؛ مرجع خطی مناسب برای مقایسه.",
"logistic":"رگرسیون لجستیک فازی برای پاسخ محدود به [0,1] با برازش شبه‌دوجمله‌ای مؤلفه‌ها.",
"neural":"شبکه پیش‌خور برای پیش‌بینی مرکز و گستردگی‌های چپ و راست.",
"nonlinear":"رگرسیون غیرخطی تک‌پیش‌بین با حداقل مربعات غیرخطی.",
"local":"هموارسازی خطی محلی در همسایگی هر نقطه پیش‌بینی.",
"kernel":"رگرسیون هسته‌ای Nadaraya–Watson با میانگین وزنی مشاهدات.",
"knn":"رگرسیون k نزدیک‌ترین همسایه؛ حساس به مقیاس پیش‌بین‌ها و انتخاب k.",
"panel":"رگرسیون پانل فازی با اثر ثابت واحد و تبدیل درون‌گروهی.",
"lasso":"رگرسیون لاسوی فازی با جریمه قدرمطلق ضرایب؛ امکان تنک‌سازی.",
"ridge":"رگرسیون ریج فازی با جریمه مربع ضرایب برای هم‌خطی.",
"polynomial":"رگرسیون چندجمله‌ای فازی؛ درجه چندجمله‌ای را با اعتبارسنجی تعیین کنید.",
"tanaka":"رگرسیون امکانی خطی Tanaka با قیود پوشش فازی.",
"quantile":"رگرسیون چندکی مؤلفه‌ای با تابع زیان check-loss.",
"robust_m":"برآورد M مقاوم Huber برای کاهش اثر باقیمانده‌های بزرگ.",
"lms":"کمینه‌سازی میانه مربعات و برازش وزن‌دار مجدد.",
"theilsen":"برآورد مقاوم Theil–Sen به‌صورت مؤلفه‌ای.",
"tsk":"سامانه قواعد فازی Takagi–Sugeno–Kang برای پاسخ فازی.",
"kriging":"کریجینگ فازی برای پیش‌بین‌های مکانی و ساختار وابستگی فضایی.",
"spline":"رگرسیون تک‌پیش‌بین B-اسپلاین با جریمه ریج.",
"timeseries":"خودرگرسیون مؤلفه‌های مرکز و گستردگی‌های سری زمانی فازی.",
"wls":"حداقل مربعات وزن‌دار فازی؛ وزن مشاهدات باید توجیه شود."
}
from html import escape
rows=[]
for a in s.select(".original-doc .steps a[href]"):
    key=a["href"].rstrip("/").split("/")[-1]
    if key in descriptions:
        rows.append(f'<a class="step" href="{escape(a["href"])}"><strong dir="ltr">{escape(a.find("strong").get_text(strip=True))}</strong><span>{descriptions[key]}</span></a>')
assert len(rows)==30,len(rows)
m=BeautifulSoup('<main class="guide project-reader"><nav class="crumbs" aria-label="مسیر پیمایش"><a href="/fa/#repos">همه پروژه‌ها</a><a href="/fa/projects/fuzzyregkit/">fuzzyregkit</a></nav><div class="intro"><h1>فهرست ۳۰ خانواده رگرسیون فازی در Python</h1><p>انتخاب مدل باید با نوع داده، پرسش علمی و طرح اعتبارسنجی سازگار باشد؛ هیچ مدل واحدی برای همه کاربردها بهترین نیست.</p></div><section class="reader-section"><h2>چگونه مدل مناسب را انتخاب کنیم؟</h2><p>ابتدا پاسخ را به مرکز و گستردگی‌های چپ و راست یا برش‌های عضویت تبدیل کنید. برای هم‌خطی از Ridge یا PCR، برای رابطه غیرخطی از Spline یا مدل جمعی، برای نقاط پرت از روش مقاوم و برای پاسخ‌های محدود از مدل سازگار با تکیه‌گاه استفاده کنید.</p><p>همه نامزدها را روی بخش‌بندی یکسان ارزیابی کنید. خطای مرکز، عرض، همپوشانی و دربرگیری را جدا گزارش دهید. درجه عضویت احتمال نیست.</p></section><section class="reader-section"><h2>مدل‌ها و کاربرد آن‌ها</h2><div class="steps">'+''.join(rows)+'</div></section><section class="reader-section"><h2>مطالعه و مقایسه</h2><p><a href="/fa/projects/fuzzyregkit/comparison/">مقایسه مدل‌ها</a> · <a href="/fa/projects/fuzzyregkit/metrics/">معیارهای ارزیابی</a> · <a href="https://github.com/yamenetoo/fuzzyregkit">مخزن اصلی</a></p></section></main>',"html.parser").main
s.main.replace_with(m);status(s,"authored-chapter");save(p,s);changed.append(str(p))
p=Path("fa/projects/fuzzyregkit/models/ridge/index.html");s=read(p)
markup='''<main class="guide project-reader"><nav class="crumbs" aria-label="مسیر پیمایش"><a href="/fa/projects/fuzzyregkit/">fuzzyregkit</a><a href="/fa/projects/fuzzyregkit/models/">مدل‌ها</a></nav><div class="intro"><h1>RidgeFuzzy — رگرسیون ریج فازی</h1><p>کاهش ناپایداری ضرایب در حضور پیش‌بین‌های همبسته.</p></div><section class="reader-section"><h2>مسئله و مفاهیم</h2><p>در رگرسیون خطی با پیش‌بین‌های بسیار همبسته، تغییر کوچک در داده می‌تواند تغییر بزرگی در ضرایب ایجاد کند. ریج با جریمه مجموع مربعات ضرایب، واریانس برآورد را کاهش می‌دهد؛ در مقابل ممکن است اریبی افزایش یابد. پاسخ مثلثی فازی سه مؤلفه دارد: مرکز c و گستردگی‌های نامنفی l,r.</p></section><section class="reader-section"><h2>روش ریاضی</h2><div class="formula" dir="ltr">β̂ = argminβ { ‖y−Xβ‖² + λ‖β‖² }</div><p>برای مثال آموزشی با طراحی مرکز‌شده و بدون جریمه عرض از مبدأ، λ غیرمنفی قدرت جریمه را تعیین می‌کند. در RidgeFuzzy همین روش برای مرکز و دو گستردگی به صورت مؤلفه‌ای اعمال و پاسخ فازی بازسازی می‌شود. جزئیات پیاده‌سازی و پیش‌پردازش را از منبع بررسی کنید.</p><ol class="reader-steps"><li>مقیاس پیش‌بین‌ها و بخش‌بندی آموزش را مشخص کنید.</li><li>مقدار alpha را فقط با داده توسعه انتخاب کنید.</li><li>مؤلفه‌ها را برازش دهید و اعتبار برش‌ها را بررسی کنید.</li><li>با مدل بدون جریمه روی داده مستقل مقایسه کنید.</li></ol></section><section class="reader-section"><h2>مثال حل‌شده</h2><p>در حالت تک‌پیش‌بین مرکز‌شده با XᵀX=4 و Xᵀy=8، ضریب بدون جریمه 8/4=2 است. اگر λ=4 باشد ضریب ریج 8/(4+4)=1 می‌شود. این محاسبه آموزشی است و نتیجه تجربی بسته نیست.</p><div class="formula" dir="ltr">β̂λ=8/(4+λ); β̂₀=2; β̂₄=1</div><figure class="edu-figure"><svg viewBox="0 0 440 120" role="img" aria-label="ضریب بدون جریمه ۲ و ضریب ریج ۱"><rect x="80" y="15" width="300" height="28" rx="4" fill="#268c83"/><rect x="80" y="65" width="150" height="28" rx="4" fill="#b77927"/><g fill="currentColor" font-size="14"><text x="5" y="34">λ=0</text><text x="5" y="84">λ=4</text><text x="390" y="34">2</text><text x="240" y="84">1</text></g></svg><figcaption>اثر جریمه بر کوچک شدن ضریب در مثال آموزشی.</figcaption></figure><details><summary>تمرین: اگر λ=12 باشد؟</summary><p>8/(4+12)=0.5. افزایش جریمه ضریب را کوچک می‌کند.</p></details></section><section class="reader-section"><h2>رابط Python مستند</h2><pre dir="ltr"><code>RidgeFuzzy(alpha=1.0, **kw)</code></pre><pre dir="ltr"><code>import fuzzyregkit as fr
methods = fr.list_methods()
print(methods[methods["name"] == "ridge"])
print(fr.references_of("ridge"))</code></pre><p>این رابط از مستندات اصلی گرفته شده است؛ اجرای آن در بازنگری سایت ادعا نمی‌شود.</p></section><section class="reader-section"><h2>تفسیر و حدود</h2><p>کاهش اندازه ضریب به معنای حذف قطعی متغیر نیست. استانداردسازی، شدت جریمه و همبستگی پیش‌بین‌ها مهم‌اند. خطای مرکز را همراه با عرض و دربرگیری پاسخ فازی بسنجید؛ عملکرد بهتر روی داده آموزش کافی نیست.</p><p><a href="/fa/projects/fuzzyregkit/comparison/">مقایسه مدل‌ها</a> · <a href="/fa/projects/fuzzyregkit/metrics/">معیارها</a> · <a href="https://github.com/yamenetoo/fuzzyregkit">کد منبع</a></p></section></main>'''
s.main.replace_with(BeautifulSoup(markup,"html.parser").main);status(s,"authored-chapter");save(p,s);changed.append(str(p))
r=Path("translations/editorial/report.json");j=json.loads(r.read_text());j["heading_repairs"]=len(set(changed)-{"fa/projects/fuzzyregkit/models/index.html","fa/projects/fuzzyregkit/models/ridge/index.html"});j["additional_authored_chapters"]=["fa/projects/fuzzyregkit/models/index.html","fa/projects/fuzzyregkit/models/ridge/index.html"];j["chapters"]["source-fallback-review"]=0;j["chapters"]["authored-chapter"]+=2;j["fallback_pages"]=[];r.write_text(json.dumps(j,ensure_ascii=False,indent=2),encoding="utf-8")
print(json.dumps({"headings_repaired":j["heading_repairs"],"additional_authored_chapters":2,"changed":len(set(changed))}))
