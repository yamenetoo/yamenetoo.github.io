#!/usr/bin/env python3
"""Add beginner-first Arabic instruction; retain existing technical material and labs."""
import ast, collections, json, math, re, runpy
from pathlib import Path
from html import escape as E
from bs4 import BeautifulSoup
ROOT=Path("translations/academy")
content={d["slug"]:d for f in ("from-zero-ar-projects.json","from-zero-ar-chapters.json") for d in json.loads((ROOT/f).read_text(encoding="utf-8"))}
labs={d["slug"]:d for f in ("labs-projects.json","labs-chapters.json") for d in json.loads((ROOT/f).read_text(encoding="utf-8"))}
assert set(content)==set(labs) and len(labs)==94
for slug,d in labs.items():
    assert set(i["name"] for i in d["inputs"])<=set(content[slug]["symbols"]),(slug,"symbol dictionary incomplete")
    assert all(content[slug][k] for k in ("problem","concept","method","interpret","experiment"))
# Reuse the exact mathematical identifier convention used by the previously validated renderer.
# Only the pure notation definitions are loaded; no page conversion occurs at this point.
source=Path("scripts/typeset_math.py").read_text(encoding="utf-8")
namespace={}
exec(source.split("# Common inline mathematical symbols only;")[0],namespace)
ident=namespace["ident"];tex=namespace["tex"]
# Supplement the notation with project-specific meaning, leaving the original computational names intact.
LABELS={
"serial":"الزمن التسلسلي","parallel":"الزمن المتوازي أو موثوقية التوازي","speedup":"نسبة التسريع","saved":"الزمن الموفر","error_full":"نسبة خطأ النموذج الكامل","error_reduced":"نسبة خطأ النموذج المختزل","loss_pp":"فرق الخطأ بالنقاط المئوية",
"available":"زمن توفر الخبر","minutes_before":"الفارق بين القرار والتوفر بالدقائق","eligible":"أهلية إدخال الخبر (1 نعم، 0 لا)","posterior_mean":"المتوسط البعدي","posterior_var":"التباين البعدي",
"power":"رفع احتمال الأساس إلى القوة a","kw":"قيمة تحويل Kumaraswamy","cdf":"قيمة دالة التوزيع","arl":"متوسط طول التشغيل","survival":"البقاء دون إشارة أو دالة البقاء","alarm":"احتمال ظهور إشارة واحدة على الأقل",
"precision":"نسبة الاكتشافات المعلنة الصحيحة","recall":"نسبة الحالات الحقيقية المكتشفة","f1":"المتوسط التوافقي للدقة الإيجابية والاسترجاع","work":"العمل الكلي","path":"زمن المسار المعتمد","foreign_amount":"المبلغ بالوحدة الأجنبية","round_trip":"المبلغ المعاد بعد التحويل العكسي",
"total":"العدد الكلي","recovery":"نسبة استعادة العمق الصحيح","mcse":"الخطأ المعياري لمونت كارلو","delta":"احتمال الخطأ المخصص للذيل","upper":"الحد الأعلى","required_n":"أصغر حجم عينة مطلوب عند صفر أخطاء","within":"تحقق الحد (1 نعم، 0 لا)",
"z":"القيمة الموزونة","conditional_variance":"التباين الشرطي","arrival":"زمن وصول النبضة","relative_kernel":"وزن الذاكرة النسبي غير المطبع","r1":"المؤشر الأول","r2":"المؤشر الثاني","r3":"المؤشر الثالث","rejections":"عدد الفرضيات المرفوضة",
"rising":"قيمة الخط الصاعد","falling":"قيمة الخط الهابط","membership":"درجة الانتماء","lower":"الطرف أو الحد الأدنى","width":"عرض المجال","mean_center":"متوسط المراكز","sd_center":"الانحراف المعياري للمراكز","cut_lower":"طرف مقطع الانتماء الأدنى","cut_upper":"طرف مقطع الانتماء الأعلى",
"unique":"عدد المعرفات المميزة","missing":"العدد الناقص وفق المقارنة العددية","coverage":"نسبة العدد الفريد إلى المخطط، مقيدة بواحد","equation_rate":"نسبة المعادلات القابلة للتحرير","reference_rate":"نسبة الإحالات المحلولة","reliability":"الموثوقية المقدرة","halfwidth":"نصف العرض التقريبي لخطأ المحاكاة",
"lower_prob":"مستوى الكمية السفلى","upper_prob":"مستوى الكمية العليا","tail_draws":"عدد سحوبات الذيل المتوقع","ideal_arl":"متوسط طول التشغيل المثالي","equation_preservation":"نسبة حفظ بنية المعادلات","table_preservation":"نسبة حفظ بنية الجداول","combined":"النسبة البنيوية المجمعة",
"mean":"المتوسط","sd":"الانحراف المعياري","left_endpoint":"طرف المقطع الأيسر","right_endpoint":"طرف المقطع الأيمن","midpoint":"منتصف المقطع","asymmetry":"إزاحة منتصف المقطع عن المركز",
"kept":"عدد الوحدات المخفية المتبقية","original_params":"عدد المعلمات قبل التقليم","reduced_params":"عدد المعلمات بعد التقليم","retained":"نسبة المعلمات المتبقية","linear_quantile":"القيمة على المقياس اللوغاريتمي","target":"الكمية المستهدفة المحولة","derivative":"المشتقة المحلية",
"lo":"الحد الأدنى","hi":"الحد الأعلى","new_width":"عرض الفترة بعد التصحيح","covered":"احتواء المشاهدة (1 نعم، 0 لا)","area_before":"المساحة السابقة بالهكتار","area_after":"المساحة اللاحقة بالهكتار","share_change":"فرق الحصة بالنقاط المئوية","hectare_change":"فرق المساحة بالهكتار",
"ideal_time":"الحد الأدنى للزمن المثالي","speedup_bound":"الحد الأعلى للتسريع","parallelism":"العمل مقسومًا على المسار الحرج","selected":"عدد المرشحين المقبولين في الجدول التعليمي","squared_distance":"مربع مسافة الشكل","distance":"مسافة الشكل",
"record1":"مؤشر السجل الأول","record2":"مؤشر السجل الثاني","record3":"مؤشر السجل الثالث","record4":"مؤشر السجل الرابع","weighted_sum":"مجموع الانعكاسات الموزونة","weight_total":"مجموع الأوزان","band":"انعكاس النطاق","proportion":"نسبة النجاح","se":"الخطأ المعياري للنسبة","range_width":"عرض المجال المستمر",
"series":"موثوقية النظام التسلسلي","two_of_three":"موثوقية نظام اثنين من ثلاثة","p":"قيمة p","resolution":"أصغر خطوة في شبكة قيم p","reject":"مؤشر رفض الفرضية","conditional":"احتمال النجاح الشرطي لجميع الأحمال","single":"احتمال النجاح الشرطي لحمل واحد","difference":"الفرق الموقع","interval_prob":"احتمال مجال الرقابة","log_interval":"لوغاريتم مساهمة الرقابة","log_exact":"لوغاريتم مساهمة المشاهدة الدقيقة",
"y":"القيمة المحولة","inverse":"القيمة المستعادة بالمعكوس","abs_derivative":"القيمة المطلقة لمشتقة التحويل","baseline_pdf":"كثافة القانون الأساسي","transformed_pdf":"كثافة القانون المحول","aic1":"AIC للنموذج الأول","aic2":"AIC للنموذج الثاني","bic1":"BIC للنموذج الأول","bic2":"BIC للنموذج الثاني","bias":"التحيز التجريبي","mse":"متوسط مربع الخطأ","rmse":"جذر متوسط مربع الخطأ","variance":"التباين",
"term1":"مساهمة المتنبئ الأول","term2":"مساهمة المتنبئ الثاني","prediction":"التنبؤ التعليمي","mu":"المتوسط بعد الرابط","a":"المعامل أو الطرف الأول","b":"المعامل أو الطرف الثاني",
"obs_a":"طرف الحامل المشاهد الأيسر","pred_a":"طرف الحامل المتنبأ به الأيسر","obs_b":"طرف الحامل المشاهد الأيمن","pred_b":"طرف الحامل المتنبأ به الأيمن","distance2":"مربع المسافة بين التمثيلين","update":"مقدار تحديث التنبؤ","before":"القيمة قبل التغيير","after":"القيمة بعد التغيير","pearson":"متبقي Pearson المعياري","gain":"معامل الكسب أو الانكماش","posterior_variance":"تباين الدالة الكامنة بعد الرصد",
"w1":"الوزن الأول","w2":"الوزن الثاني","threshold":"العتبة","beta":"المعامل المقدر","median_sq":"وسيط مربعات المتبقيات","mean_sq":"متوسط مربعات المتبقيات","offset":"إزاحة التقييم عن مركز الجوار","slope":"الميل","odds":"الأرجحية","preactivation":"المدخل الخطي للعصبون","hidden":"خرج العصبون المخفي","residual":"المتبقي الموقع","squared":"مربع المتبقي",
"xmean":"متوسط المتنبئ داخل الوحدة","ymean":"متوسط الاستجابة داخل الوحدة","within_slope":"الميل من التغير داخل الوحدة","demeaned_y1":"انحراف المشاهدة الأولى عن متوسط وحدتها","eig1":"القيمة الذاتية الأولى","eig2":"القيمة الذاتية الثانية","variance_share":"نسبة تباين المتنبئين المفسرة بالمركبة الأولى","norm":"معيار متجه التغاير","cov_projection":"التغاير مع الاتجاه المعياري",
"linear":"الجزء الخطي مع الثابت","quadratic":"الحد أو الخسارة التربيعية","u":"المتبقي الموقع","loss":"قيمة الخسارة","absolute":"قدر المتبقي المطلق","ols":"معامل المربعات الصغرى","ridge":"معامل Ridge المنتظم","shrinkage":"عامل الانكماش","huber":"خسارة Huber","score":"مشتقة الخسارة بالنسبة للمتبقي","fit":"القيمة الملائمة","penalty":"قيمة العقوبة","weighted":"القيمة الموزونة","needed_spread":"أصغر انتشار يحقق الاحتواء",
"s12":"ميل الزوج الأول والثاني","s13":"ميل الزوج الأول والثالث","s23":"ميل الزوج الثاني والثالث","one":"تنبؤ خطوة واحدة","two":"تنبؤ خطوتين","long_run":"المتوسط المستقر","vertical2":"مربع المسافة الرأسية","orthogonal2":"مربع المسافة العمودية هندسيًا","normalized1":"الوزن الأول بعد التطبيع","unweighted":"المتوسط غير الموزون",
"check":"خسارة الكمية","objective":"قيمة الهدف التعليمي","rmse_change":"فرق خطأ المركز بين النموذجين","width_change":"فرق العرض بين النموذجين","expected_tail":"العدد المتوقع في الذيل","tail_sd":"انحراف عدد سحوبات الذيل","no_signal":"احتمال عدم الإشارة","signal":"الإشارة أو احتمالها حسب المثال","merged":"وزن الخرج بعد الدمج","maximum":"أكبر درجة بين النوافذ","margin":"فرق الإحصاء عن العتبة",
"cut_left":"الطرف الأيسر لمقطع الانتماء","cut_right":"الطرف الأيمن لمقطع الانتماء","pl":"طرف التنبؤ الأدنى","pu":"طرف التنبؤ الأعلى","intersection":"طول التقاطع","union":"طول الاتحاد","iou":"نسبة التقاطع إلى الاتحاد","contains":"مؤشر الاحتواء","base":"الحجم الأساسي للطية","larger":"عدد الطيات الأكبر","small_test":"حجم الطية الصغيرة","large_test":"حجم أكبر طية","min_train":"أقل حجم تدريب",
"test":"عدد مشاهدات الاختبار","train":"عدد مشاهدات التدريب","nx":"عدد خلايا العرض","ny":"عدد خلايا الارتفاع","cells":"عدد خلايا الشبكة","approx_mb":"الحجم التقريبي بالميغابايت قبل الضغط","changed":"العدد المتوقع انتقاله","remain":"العدد المتوقع بقاؤه","km2":"المساحة بالكيلومتر المربع","share":"الحصة المئوية","dot":"الجداء الداخلي للطيفين","cosine":"جيب تمام الزاوية","angle":"الزاوية الطيفية بالدرجات","count2":"العدد المتوقع عند المقدار الأعلى","censored_wait":"مدة المتابعة المراقبة يمينًا","success":"عدد الملاءمات الناجحة","convergence":"معدل التقارب","conditional_mse":"MSE المشروط بنجاح الملاءمة","relative":"الفرق النسبي بالمئة"
}
OVERRIDE={
"stresssystems":{"parallel":"موثوقية النظام المتوازي"},
"bootqcc":{"survival":"احتمال عدم ظهور إشارة خلال الأفق"},
"unittransformdist":{"survival":"بقاء القانون الأساسي، ويساوي CDF المحول"},
"fuzzyregkit/models/gbm":{"before":"مربع الخطأ قبل التحديث","after":"مربع الخطأ بعد التحديث"},
"fuzzyregkit/models/diamond":{"obs_a":"الطرف الأيسر للمثلث المشاهد","pred_a":"الطرف الأيسر للمثلث المتوقع"},
"fuzzyregkit/models/beta":{"a":"معامل شكل Beta الأول","b":"معامل شكل Beta الثاني"},
"fuzzyregkit/models/robust_m":{"quadratic":"نصف مربع المتبقي"},
"fuzzyregkit/models/svr":{"weighted":"الخسارة بعد ضرب معامل C"},
"fuzzyregkit/data":{"a":"الطرف الأيسر للحامل","b":"الطرف الأيمن للحامل"},
"bootqcc/phase-one":{"lower":"مستوى الكمية السفلى","upper":"مستوى الكمية العليا"},
"bootqcc/phase-two":{"signal":"احتمال إشارة حتى الأفق g"},
"fast-face-tracking/swift-mo":{"signal":"مؤشر تجاوز العتبة"},
"sismic-v1/completeness":{"b":"ميل Gutenberg–Richter الموجب"},
"else/dle1":{"before":"مساهمة الخرج قبل الدمج","after":"مساهمة الخرج بعد الدمج"},
"fuzzyregkit/models/theilsen":{"slope":"وسيط الميول الزوجية"},
"fuzzyregkit/models/local":{"prediction":"تنبؤ الخط المحلي"},
"fuzzyregkit/models/gp":{"mean":"المتوسط البعدي للدالة الكامنة"},
"xgd":{"variance":"تباين التقديرات بقاسم عدد التكرارات"}
}
def label(slug,name):return OVERRIDE.get(slug,{}).get(name,LABELS.get(name,name))
def num(v):return f"{v:.9g}"
def mathspan(latex,display=False,original=None):
    return '<span class="site-math-'+("display" if display else "inline")+'" dir="ltr" data-latex="'+E(latex,quote=True)+'" data-math-original="'+E(original or latex,quote=True)+'">'+E(original or latex)+'</span>'
def para(s):return "<p>"+E(s)+"</p>"
def heading(n,s):return "<h"+str(n)+">"+E(s)+"</h"+str(n)+">"
def plainnum(v):
    s=num(v)
    if "e" in s.lower():
        x,p=s.lower().split("e");return x+r"\times10^{"+str(int(p))+"}"
    return s
# Substitute actual values into the expression AST, selecting the active conditional branch.
# Display exact arithmetic structure (not executable code) alongside the computed result.
FUN={"sqrt":math.sqrt,"exp":math.exp,"log":math.log,"ceil":math.ceil,"floor":math.floor,"acos":math.acos,"atan2":math.atan2,"abs":abs,"max":max,"min":min,"pi":math.pi}
def eval_node(n,values):
    return eval(compile(ast.Expression(body=n),"<teaching expression>","eval"),{"__builtins__":{},**FUN},values)
class Substitute(ast.NodeTransformer):
    def __init__(self,values):self.values=values
    def visit_Name(self,node):
        if node.id in self.values:
            return ast.copy_location(ast.Constant(self.values[node.id]),node)
        return node
    def visit_IfExp(self,node):
        return self.visit(node.body if eval_node(node.test,self.values) else node.orelse)
def number_tex(v):return plainnum(v)
def substituted(expr,values,slug):
    tree=ast.parse(expr,mode="eval")
    tree=ast.fix_missing_locations(Substitute(values).visit(tree))
    # The renderer handles signed constants as unary operators. Retain parentheses around negative bases.
    expr=ast.unparse(tree)
    return tex(expr,slug)
def notation(slug,n):return mathspan(ident(n,slug),False,n)
def formula(slug,n,expr,values,result):
    # Use a two-line numerical substitution, which is readable on mobile as well.
    original=ident(n,slug)+"="+tex(expr,slug)
    sub=substituted(expr,values,slug)
    s=mathspan(original,True)
    # If the condition has a constant result, do not present a misleading tautological algebraic proof.
    if isinstance(ast.parse(expr,mode="eval").body,ast.IfExp):
        cond=ast.parse(expr,mode="eval").body
        yes=eval_node(cond.test,values)
        selected=cond.test
        test=substituted(ast.unparse(selected),values,slug)
        s+=para("نفحص الشرط العددي التالي، ثم نختار فرع المعادلة الموافق. نتيجة الشرط: "+("صحيح" if yes else "غير صحيح")+".")
        s+=mathspan(test,True)
    return s+mathspan(ident(n,slug)+r"="+sub+r"\;\approx\;"+number_tex(result),True)
THEORY={
"fuzzyregkit":[r"\mu_A(x)=\begin{cases}\frac{x-(c-l)}{l},&c-l\le x\le c\\\frac{c+r-x}{r},&c<x\le c+r\\0,&\text{otherwise}\end{cases}",r"\begin{aligned}\alpha&=\frac{x-c+l}{l}\\\alpha l&=x-c+l\\L_\alpha&=c-l(1-\alpha)\end{aligned}",r"\begin{aligned}\alpha&=\frac{c+r-x}{r}\\\alpha r&=c+r-x\\U_\alpha&=c+r(1-\alpha)\end{aligned}"],
"deepstatguard":[r"\Pr(K=0\mid p)=(1-p)^n",r"\begin{aligned}(1-U)^n&=\delta\\1-U&=\delta^{1/n}\\U&=1-\delta^{1/n}\end{aligned}",r"\begin{aligned}1-\delta^{1/n}&\leq\tau\\\delta^{1/n}&\geq 1-\tau\\n&\geq\frac{\ln\delta}{\ln(1-\tau)}\end{aligned}",r"n_{\min}=\left\lceil\frac{\ln\left(\frac{0.05}{2m}\right)}{\ln(1-\tau)}\right\rceil"],
"shapenovelty":[r"Q_i^*(u)=\frac{Q_i(u)-\mu_i}{\sigma_i},\qquad 0<u<1",r"\int_0^1Q_i^*(u)^2\,\mathrm du=1",r"\begin{aligned}d^2&=\int_0^1[Q_1^*(u)-Q_2^*(u)]^2\,\mathrm du\\&=1+1-2\int_0^1Q_1^*(u)Q_2^*(u)\,\mathrm du\\&=2(1-\rho)\end{aligned}"],
"bootqcc":[r"\Pr(R>g)=(1-p)^g",r"\Pr(R=r)=(1-p)^{r-1}p,\qquad r=1,2,\ldots",r"\mathbb E[R]=\sum_{g=0}^{\infty}\Pr(R>g)=\sum_{g=0}^{\infty}(1-p)^g=\frac1p"],
"unittrans":[r"\begin{aligned}y&=\frac1{1+x}\\y(1+x)&=1\\x&=\frac1y-1\end{aligned}",r"\frac{\mathrm dy}{\mathrm dx}=-\frac1{(1+x)^2}"],
"unittransformdist":[r"\begin{aligned}G(y)&=\Pr\left(\frac1{1+X}\le y\right)\\&=\Pr\left(X\ge\frac1y-1\right)\\&=1-F_X\left(\frac1y-1\right)\end{aligned}",r"g(y)=f_X\left(\frac1y-1\right)\left|\frac{\mathrm d}{\mathrm dy}\left(\frac1y-1\right)\right|=\frac{f_X(1/y-1)}{y^2}"],
"kme":[r"\begin{aligned}R&=\Pr(X>Y)\\&=\int\Pr(Y<x\mid X=x)f_X(x)\,\mathrm dx\\&=\int F_Y(x)f_X(x)\,\mathrm dx\end{aligned}",r"\widehat R=\frac1n\sum_{i=1}^n I_i,\qquad \operatorname{Var}(\widehat R)=\frac{R(1-R)}n"],
"tpl-grl-ss-model":[r"\Pr(Y_1<x,\ldots,Y_k<x\mid X=x)=F_Y(x)^k",r"R_k=\mathbb E[F_Y(X)^k]=\int F_Y(x)^k f_X(x)\,\mathrm dx"],
"stresssystems":[r"R_{\mathrm{series}}=r_1r_2r_3",r"R_{\mathrm{parallel}}=1-(1-r_1)(1-r_2)(1-r_3)",r"\begin{aligned}R_{2:3}={}&r_1r_2(1-r_3)\\&+r_1(1-r_2)r_3\\&+(1-r_1)r_2r_3+r_1r_2r_3\end{aligned}"],
"bayesian-estimation-for-topp-leone-distribution":[r"\pi(\theta\mid x)=\frac{L(\theta;x)\pi(\theta)}{\int L(t;x)\pi(t)\,\mathrm dt}",r"\begin{aligned}\mathbb E[(\theta-d)^2\mid x]&=\mathbb E[(\theta-m+m-d)^2\mid x]\\&=\operatorname{Var}(\theta\mid x)+(m-d)^2\end{aligned}",r"d^*=m=\mathbb E[\theta\mid x]"],
"xgd":[r"e_b=\widehat\theta_b-\theta,\qquad \operatorname{Bias}=\frac1B\sum_{b=1}^Be_b",r"\mathrm{MSE}=\frac1B\sum_{b=1}^Be_b^2,\qquad \mathrm{RMSE}=\sqrt{\mathrm{MSE}}",r"\mathrm{MSE}=\frac1B\sum_{b=1}^B(\widehat\theta_b-\overline{\widehat\theta})^2+(\overline{\widehat\theta}-\theta)^2"],
"neural-distribution-transformation":[r"U=F_X(X)\sim\operatorname{Uniform}(0,1)",r"Y=F_Y^{-1}(U)=F_Y^{-1}(F_X(X))",r"T(x)=e^{\mu+\sigma x},\qquad T'(x)=\sigma e^{\mu+\sigma x}>0"],
"bkwg":[r"K(u)=1-(1-u^a)^b",r"H(x)=I_{K(F(x))}(c,d)",r"h(x)=\frac{K(F(x))^{c-1}[1-K(F(x))]^{d-1}}{B(c,d)}K'(F(x))f(x)"],
"fuzzyregkit/models/ridge":[r"J(\beta)=\sum_{i=1}^n(y_i-x_i\beta)^2+\lambda\beta^2",r"\begin{aligned}J(\beta)&=y^{\mathsf T}y-2\beta X^{\mathsf T}y\\&\quad+\beta^2(X^{\mathsf T}X+\lambda)\end{aligned}",r"\frac{\mathrm d J}{\mathrm d\beta}=-2X^{\mathsf T}y+2\beta(X^{\mathsf T}X+\lambda)=0",r"\widehat\beta_\lambda=\frac{X^{\mathsf T}y}{X^{\mathsf T}X+\lambda}",r"\widehat{\boldsymbol\beta}_\lambda=(X^{\mathsf T}X+\lambda I)^{-1}X^{\mathsf T}y"],
"fuzzyregkit/models/lasso":[r"J(\beta)=\frac12(\beta-z)^2+\lambda w|\beta|",r"\frac{\mathrm dJ}{\mathrm d\beta}=\begin{cases}\beta-z+\lambda w,&\beta>0\\\beta-z-\lambda w,&\beta<0\end{cases}",r"\widehat\beta=\begin{cases}z-\lambda w,&z>\lambda w\\0,&|z|\leq\lambda w\\z+\lambda w,&z<-\lambda w\end{cases}"],
"fuzzyregkit/models/quantile":[r"u=y-q_\tau(x)",r"\rho_\tau(u)=\begin{cases}\tau u,&u\geq0\\(1-\tau)|u|,&u<0\end{cases}",r"\widehat q_\tau=\arg\min_q\sum_{i=1}^n\rho_\tau(y_i-q(x_i))"],
"fuzzyregkit/models/wls":[r"J(\mu)=w(y_1-\mu)^2+(y_2-\mu)^2",r"\frac{\mathrm dJ}{\mathrm d\mu}=-2w(y_1-\mu)-2(y_2-\mu)=0",r"\widehat\mu=\frac{wy_1+y_2}{w+1}"],
"fuzzyregkit/models/tanaka":[r"y\in[c-(1-h)s,c+(1-h)s]",r"|y-c|\leq(1-h)s",r"s_{\min}=\frac{|y-c|}{1-h},\qquad h<1"],
}
THEORY_NOTES={
"fuzzyregkit":["نبدأ بدالة الانتماء لمثلث غير منحل (الانتشاران موجبان).","نحل معادلة الجانب الأيسر بالنسبة إلى x.","نكرر الحل في الجانب الأيمن؛ عند انتشار صفري نستخدم الحد الموافق مباشرة."],
"deepstatguard":["في n محاولة مستقلة، احتمال عدم ظهور أي خطأ هو حاصل ضرب احتمالات عدم الخطأ.","نساوي هذا الاحتمال بمستوى الذيل ثم نعزل U.","نفرض أن الحد الأعلى لا يتجاوز التسامح. القسمة على لوغاريتم سالب تعكس اتجاه المتباينة.","حجم العينة عدد صحيح، لذلك نأخذ السقف. الصيغة لحالة صفر أخطاء ومؤشرات محددة مسبقًا."],
"shapenovelty":["نوحّد الموقع والمقياس عندما يوجد متوسط وتباين موجب منتهٍ.","لكل دالة موحدة معيار تربيعي واحد.","نوسع مربع الفرق؛ الجداء الداخلي هو ارتباط دالتي الكميات."],
"bootqcc":["عدم الإشارة خلال g مجموعات مستقلة.","الإشارة الأولى في r تحتاج r−1 إخفاقًا ثم إشارة.","نستخدم مجموع متسلسلة هندسية للحصول على التوقع."],
"unittrans":["نعزل x جبريًا دون تبديل ترتيب المتباينة هنا.","نشتق التحويل؛ السالب يعني تناقصه."],
"unittransformdist":["نحوّل حدث Y≤y إلى حدث على X؛ الاتجاه ينعكس لأن التحويل متناقص.","نشتق دالة التوزيع أو نستعمل الجاكوبي المطلق."],
"kme":["نشرط على قيمة المتانة ونستخدم استقلال الحمل.","كل مؤشر نجاح Bernoulli؛ تباين متوسط المؤشرات يعطي دقة مونت كارلو."],
"tpl-grl-ss-model":["عند تثبيت المتانة نستعمل استقلال الأحمال الشرطي.","ثم نأخذ التوقع على المتانة العشوائية؛ لا نرفع متوسط الحمل الواحد للأس مباشرة."],
"stresssystems":["شرط التسلسل: نجاح الجميع.","شرط التوازي: متمم فشل الجميع.","نجاح اثنين على الأقل: ثلاث حالات لنجاح اثنين بالضبط وحالة نجاح الجميع."],
"bayesian-estimation-for-topp-leone-distribution":["نطبّع حاصل ضرب الإمكان والقبلي إذا كان التكامل منتهيًا وموجبًا.","نكتب m للمتوسط البعدي؛ الحد المتقاطع توقعه صفر.","المقدّر للخسارة التربيعية هو المتوسط إذا كانت العزوم اللازمة منتهية."],
"xgd":["نعرّف الخطأ الموقع لكل تكرار.","التربيع يمنع إلغاء الأخطاء الموجبة والسالبة.","بتوسيع المربع حول متوسط التقديرات تختفي الحدود المتقاطعة، فنحصل على هوية التحيز والتباين."],
"neural-distribution-transformation":["تحويل الاحتمال لمتغير مستمر ذي CDF مناسب.","نأخذ معكوس CDF المستهدف (معكوسًا معمّمًا عند الحاجة).","في المثال الطبيعي إلى اللوغاريتمي الطبيعي نحصل على تحويل ومشتقة معلومتين."],
"bkwg":["نكتب تحويل Kumaraswamy للعدد u.","نركبه مع CDF الأساس وCDF Beta المنتظم المعمم.","نشتق بالقاعدة المتسلسلة؛ B(c,d) دالة Beta، وK' مشتق المولد."],
"fuzzyregkit/models/ridge":["نعرف الهدف لمتنبئ واحد متمركز، مع عقوبة على الميل فقط.","نوسع مربع الخطأ ونجمع الحدود المتضمنة β.","نشتق الهدف ونساوي المشتقة صفرًا؛ المشتقة الثانية موجبة عندما XᵀX+λ>0.","نعزل المعامل؛ هذه صيغة المختبر لمتنبئ واحد.","لعدة متنبئات نستبدل المقام بمصفوفة ونحل النظام الخطي."],
"fuzzyregkit/models/lasso":["نعرف هدف متنبئ واحد معياري متعامد.","المشتقة تختلف حسب إشارة β؛ عند الصفر نستخدم دون التدرج.","نحل كل فرع ونختار القيمة التي تحقق شرط الإشارة."],
"fuzzyregkit/models/quantile":["نعرّف المتبقي: المشاهدة ناقص التنبؤ.","الخسارة مختلفة حسب الإشارة وتظل غير سالبة.","نصغر مجموع الخسائر عبر العينة؛ الصيغة التعليمية لا تشمل قيود الحزمة الأخرى."],
"fuzzyregkit/models/wls":["نكتب مجموع مربعات موزونًا لمعامل ثابت.","نشتق ونساوي صفرًا.","نعزل المتوسط الموزون؛ المقام موجب."],
"fuzzyregkit/models/tanaka":["نكتب مجال المقطع المطلوب.","نحوّل احتواء y إلى متباينة واحدة.","نقسم على 1−h الموجب للحصول على الانتشار الأدنى."],
}
# Choose useful sensitivity contrasts; select only a valid alternative that actually changes a result.
PREFERRED={"deepstatguard":"family","bootqcc":"p","fuzzyregkit":"alpha","fuzzysample":"spread","shapenovelty":"rho","stresssystems":"r1","nuclear-mass-peel-cqr":"correction","unittrans":"x","unittransformdist":"y","deepdistg":"reps","xgd":"e3","model-pruning":"remaining","seqgrow":"p2","fuzzyregkit/models/ridge":"lam","fuzzyregkit/models/lasso":"lam","fuzzyregkit/models/gp":"noise","fuzzyregkit/models/quantile":"y","fuzzyregkit/models/robust_m":"u","fuzzyregkit/models/kernel":"h","fuzzyregkit/models/knn":"k","fuzzyregkit/models/tanaka":"h","fuzzyregkit/models/pcr":"rho","fuzzyregkit/models/svr":"epsilon","fuzzyregkit/models/logistic":"eta","fuzzyregkit/models/timeseries":"phi","fuzzyregkit/models/wls":"w","fuzzyregkit/metrics":"pred_l"}
def alternative(slug,d,fn,v,out):
    ordered=sorted(d["inputs"],key=lambda x:0 if x["name"]==PREFERRED.get(slug) else 1)
    for i in ordered:
        n=i["name"];lo=i["min"];hi=i["max"];old=v[n]
        for new in (hi,lo,lo+(hi-lo)/2):
            if new==old:continue
            vv={**v,n:new}
            try:
                yy=fn(**vv)
                if all(math.isfinite(z) for z in yy.values()) and any(abs(yy[k]-out[k])>1e-9 for k in out):
                    return n,new,yy
            except (ValueError,ZeroDivisionError,OverflowError):continue
    raise ValueError(("no meaningful contrast",slug))
def symbol_table(slug,d,c):
    rows=[]
    for i in d["inputs"]:
        n=i["name"]
        rows.append("<tr><th scope='row'>"+notation(slug,n)+"</th><td>"+E(c["symbols"][n])+"</td><td dir='ltr'>"+E(num(i["value"]))+"</td></tr>")
    return '<div class="tablewrap zero-table"><table><thead><tr><th scope="col">الرمز</th><th scope="col">معناه في هذا المثال</th><th scope="col">القيمة الابتدائية</th></tr></thead><tbody>'+"".join(rows)+"</tbody></table></div>"
def steps_html(slug,d,v,out):
    steps=[];values=dict(v)
    for n,expr in d["steps"]:
        steps.append('<li><div class="zero-step"><h4>'+E(label(slug,n))+'</h4>'+formula(slug,n,expr,values,out[n])+'</div></li>')
        values[n]=out[n]
    return '<ol class="zero-steps">'+"".join(steps)+"</ol>"
def comparison(slug,d,fn,v,out,c):
    n,new,yy=alternative(slug,d,fn,v,out)
    rows=[]
    for k in out:
        rows.append("<tr><th scope='row'>"+E(label(slug,k))+"</th><td dir='ltr'>"+E(num(out[k]))+"</td><td dir='ltr'>"+E(num(yy[k]))+"</td></tr>")
    return para("نثبت جميع المدخلات الأخرى ونغير "+c["symbols"][n]+" فقط. قارن النتيجتين قبل أن تستخدم المختبر التفاعلي.")+mathspan(ident(n,slug)+"="+plainnum(v[n])+r"\quad\longrightarrow\quad "+ident(n,slug)+"="+plainnum(new),True)+'<div class="tablewrap zero-table"><table><thead><tr><th scope="col">المخرج</th><th scope="col">الحالة الأصلية</th><th scope="col">بعد تغيير المدخل</th></tr></thead><tbody>'+"".join(rows)+"</tbody></table></div>"
def theory(slug):
    if slug not in THEORY:return ""
    return heading(3,"الاشتقاق الرياضي بالتسلسل")+''.join(para(note)+mathspan(eq,True) for note,eq in zip(THEORY_NOTES[slug],THEORY[slug]))
def box(id,title,body):
    return '<section class="zero-lesson academy-panel" id="'+id+'"><p class="zero-eyebrow">دليل الفهم من الصفر</p><h2>'+E(title)+'</h2>'+body+'</section>'
def button(url,text):return '<a class="academy-button" href="'+E(url,quote=True)+'">'+E(text)+'</a>'
def road(slug,technical=False):
    base="/ar/projects/"+slug+"/"
    if technical:
        links=[("#zero-intuition","المشكلة والفكرة"),("#zero-worked","المثال المحلول"),("#tutorial-lab","المختبر التفاعلي")]
    else:links=[(base,"الفكرة من الصفر"),(base+"method/#zero-method","الاشتقاق والرموز"),(base+"example/#zero-worked","الحساب اليدوي"),(base+"example/#tutorial-lab","المختبر التفاعلي")]
    return '<nav class="zero-road" aria-label="خطوات الفهم">'+"".join('<a href="'+E(url,quote=True)+'"><span dir="ltr">'+str(i+1)+'</span>'+E(name)+'</a>' for i,(url,name) in enumerate(links))+'</nav>'
def intro(slug,c,d,technical=False):
    return box("zero-intuition","ابدأ هنا: ما المشكلة؟",road(slug,technical)+heading(3,"مثال من الحياة أو من البحث")+para(c["problem"])+heading(3,"المفهوم قبل المعادلة")+para(c["concept"])+ ("" if technical else '<div class="academy-buttons">'+button("/ar/projects/"+slug+"/method/#zero-method","افهم الرياضيات خطوة بخطوة")+button("/ar/projects/"+slug+"/example/#zero-worked","انتقل إلى المثال المحلول")+'</div>'))
def method(slug,c,d):
    b=heading(3,"ماذا تعني الرموز؟")+para("هذه الرموز والقيم تخص المثال العددي في هذا الدرس. معلمات النموذج الكامل موجودة في التوثيق الأصلي.")+symbol_table(slug,d,c)+heading(3,"كيف ننتقل من المشكلة إلى الحل؟")
    if "/" in slug:
        b+='<ol class="zero-method-steps">'+''.join("<li>"+E(label(slug,n))+" — "+mathspan(ident(n,slug)+"="+tex(expr,slug),True)+"</li>" for n,expr in d["steps"])+"</ol>"
    else:
        b+=para(c["method"])
    b+=theory(slug)
    if "/" not in slug:b+=heading(3,"ما الذي يجب أن ننتبه إليه؟")+para(c["interpret"])
    if "/" not in slug:b+='<p>'+button("/ar/projects/"+slug+"/example/#zero-worked","الآن نطبق الحساب بالأرقام")+'</p>'
    return box("zero-method","فهم النموذج والرياضيات",b)
def worked(slug,c,d,fn,v,out,technical=False):
    b=(para("سنستخدم القيم الابتدائية الموضحة في جدول الرموز أعلاه.") if technical else heading(3,"المعطيات قبل الحل")+para(c["problem"])+symbol_table(slug,d,c))+heading(3,"الحل: عوّض رقمًا بعد رقم")+para("نستخدم في كل خطوة ناتج الخطوة السابقة. الأرقام تعليمية وليست نتائج جديدة من تنفيذ الحزمة البحثية.")+steps_html(slug,d,v,out)+heading(3,"كيف نفسّر هذه الأرقام؟")+para(c["interpret"])+heading(3,"تجربة ثانية: ماذا لو غيّرنا مدخلًا واحدًا؟")+comparison(slug,d,fn,v,out,c)+heading(3,"جرّب بنفسك")+para(c["experiment"])+'<p>'+button("#tutorial-lab","افتح المختبر وغيّر المدخلات")+'</p>'
    return box("zero-worked","مثال عددي محلول من البداية إلى النهاية",b)
def read(path):return BeautifulSoup(path.read_text(encoding="utf-8"),"html.parser")
def inject(path,markup):
    s=read(path)
    for t in s.select("#zero-intuition,#zero-method,#zero-worked"):t.decompose()
    main=s.main
    anchor=main.select_one("#academy-navigation")
    new=BeautifulSoup(markup,"html.parser")
    word_count=len(re.findall(r"\S+",new.get_text(" ",strip=True)))
    if anchor:anchor.insert_after(new)
    else:main.insert(0,new)
    if not s.select_one('link[href="/assets/from-zero.css"]'):
        s.head.append(s.new_tag("link",rel="stylesheet",href="/assets/from-zero.css"))
    path.write_text(str(s),encoding="utf-8")
    return word_count
counts=collections.Counter()
for slug,d in labs.items():
    c=content[slug]
    fn=runpy.run_path("assets/tutorial-labs/"+slug.replace("/","--")+".py")["calculate"]
    v={i["name"]:i["value"] for i in d["inputs"]};out=fn(**v)
    assert all(math.isfinite(x) for x in out.values())
    base=Path("ar/projects")/slug
    if "/" not in slug:
        counts["words"]+=inject(base/"index.html",intro(slug,c,d))
        counts["words"]+=inject(base/"method/index.html",method(slug,c,d))
        counts["words"]+=inject(base/"example/index.html",worked(slug,c,d,fn,v,out))
        counts["overview"]+=1;counts["method"]+=1;counts["example"]+=1
    else:
        counts["words"]+=inject(base/"index.html",intro(slug,c,d,True)+method(slug,c,d)+worked(slug,c,d,fn,v,out,True))
        counts["technical"]+=1
    counts["worked_cases"]+=1;counts["contrast_cases"]+=1;counts["calculation_steps"]+=len(d["steps"])
assert counts["overview"]==44 and counts["method"]==44 and counts["example"]==44 and counts["technical"]==50
# Validate new navigation anchors and complete symbol tables.
for path in Path("ar/projects").rglob("index.html"):
    s=read(path)
    sections=s.select(".zero-lesson")
    assert sections,path
    for a in s.select(".zero-lesson a[href]"):
        href=a["href"];url,sep,frag=href.partition("#")
        dest=Path(url.lstrip("/")+"index.html") if url else path
        assert dest.exists(),(path,href)
        if frag:assert read(dest).find(id=frag),(path,href)
    ids=[t["id"] for t in s.select("[id]")]
    assert len(ids)==len(set(ids)),(path,"duplicate IDs")
report={"language":"ar","projects":44,"technical_chapters":50,"pages":182,"counts":dict(counts),"explicit_symbolic_derivations":len(THEORY),"scope":"New authored Arabic explanations, worked numerical examples and contrasting scenarios. Not new empirical findings or independent verification of complete packages."}
(ROOT/"from-zero-report.json").write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
print(json.dumps(report,ensure_ascii=False))
