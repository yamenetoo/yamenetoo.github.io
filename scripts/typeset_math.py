#!/usr/bin/env python3
"""Typeset the authored scientific displays and lab expressions with LaTeX.
Preserve executable code, original formula text in data attributes, and live values.
Render static MathML using KaTeX at build time; no external runtime CDN.
"""
from pathlib import Path
from bs4 import BeautifulSoup, NavigableString
import json, ast, re, subprocess, collections, os
ROOT=Path("translations/academy")
equations=json.loads((ROOT/"latex-equations.json").read_text(encoding="utf-8"))
def norm(s):return " ".join(s.split())
eqnorm={norm(k):v for k,v in equations.items()}
labs={d["slug"]:d for f in ("labs-projects.json","labs-chapters.json") for d in json.loads((ROOT/f).read_text(encoding="utf-8"))}
GREEK={"alpha":r"\alpha","beta":r"\beta","gamma":r"\gamma","delta":r"\delta","epsilon":r"\varepsilon","eta":r"\eta","lam":r"\lambda","lambda":r"\lambda","mu":r"\mu","nu":r"\nu","rho":r"\rho","sigma":r"\sigma","theta":r"\theta","tau":r"\tau","phi":r"\phi","pi":r"\pi"}
SPECIAL={
"deepstatguard":{"n":"n","family":"m","tolerance":r"\tau","delta":r"\delta","upper":"U","required_n":"n_{\\min}","within":"I_{\\mathrm{within}}"},
"fuzzyregkit":{"center":"c","left":"l","right":"r","lower":"L_\\alpha","upper":"U_\\alpha","width":"w_\\alpha"},
"fuzzyregkit/models/ridge":{"lam":r"\lambda","xtx":r"X^{\mathsf T}X","xty":r"X^{\mathsf T}y","ols":r"\widehat\beta_{\mathrm{OLS}}","ridge":r"\widehat\beta_\lambda","shrinkage":"s_\\lambda"},
"fuzzyregkit/models/logistic":{"eta":r"\eta","mu":r"\mu"},
"fuzzyregkit/models/lasso":{"z":"z","lam":r"\lambda","beta":r"\widehat\beta","threshold":"t"},
"fuzzyregkit/models/quantile":{"tau":r"\tau","loss":r"\rho_\tau(u)","absolute":"|u|"},
"fuzzyregkit/models/robust_m":{"delta":r"\delta","huber":r"\rho_\delta(u)"},
"shapenovelty":{"rho":r"\rho","squared_distance":"d^2","distance":"d"},
"bootqcc":{"arl":r"\mathrm{ARL}","survival":"S(g)","alarm":"P(R\\leq g)","groups":"g"},
"stresssystems":{"series":r"R_{\mathrm{series}}","parallel":r"R_{\mathrm{parallel}}","two_of_three":"R_{2:3}"},
"sup-score-growth":{"b":"B","exceed":"B_{\\mathrm{exceed}}","p":"p_{\\mathrm{MC}}"},
"unittrans":{"inverse":r"x_{\mathrm{inverse}}","abs_derivative":r"|T'(x)|"},
"unittransformdist":{"inverse":"x","baseline_pdf":"f_X(x)","transformed_pdf":"g_Y(y)","rate":r"\lambda"},
"nuclear-mass-peel-cqr":{"correction":"s","lower":"q_{\\mathrm{low}}","width":"w","lo":"L","hi":"U","new_width":"w_{\\mathrm{adj}}","covered":"I_{\\mathrm{covered}}"},
"xgamma":{"ll1":r"\ell_1","ll2":r"\ell_2","aic1":r"\mathrm{AIC}_1","aic2":r"\mathrm{AIC}_2","bic1":r"\mathrm{BIC}_1","bic2":r"\mathrm{BIC}_2"},
}
def ident(n,key):
    if n in SPECIAL.get(key,{}):return SPECIAL[key][n]
    if n in GREEK:return GREEK[n]
    if n=="lambda":return r"\lambda"
    if n in ("tp","fp","fn","tn","f1","rmse","mse","mcse","arl","aic","bic","iou","sd"):return r"\mathrm{"+n.upper().replace("F1","F")+"}"+("_1" if n=="f1" else "")
    m=re.fullmatch(r"([a-z]+)([0-9]+)",n)
    if m:return ident(m[1],key)+"_{"+m[2]+"}"
    if "_" in n:
        base,*subs=n.split("_")
        return ident(base,key)+r"_{\mathrm{"+r"\,".join(subs)+"}}"
    if len(n)==1:return n
    return r"\mathrm{"+n+"}"
def par(s):return r"\left("+s+r"\right)"
def tex(expr,key):
    def walk(n,prec=0):
        if isinstance(n,ast.Constant) and isinstance(n.value,(int,float)):return str(n.value)
        if isinstance(n,ast.Name):return ident(n.id,key)
        if isinstance(n,ast.UnaryOp):
            a=("+" if isinstance(n.op,ast.UAdd) else "-")+walk(n.operand,3)
            return par(a) if prec>3 else a
        if isinstance(n,ast.BinOp):
            if isinstance(n.op,ast.Div):return r"\frac{"+walk(n.left)+"}{"+walk(n.right)+"}"
            if isinstance(n.op,ast.Pow):return "{"+walk(n.left,5)+"}^{"+walk(n.right)+"}"
            p=2 if isinstance(n.op,ast.Mult) else 1
            op=r"\cdot " if isinstance(n.op,ast.Mult) else "+" if isinstance(n.op,ast.Add) else "-"
            val=walk(n.left,p)+op+walk(n.right,p+int(isinstance(n.op,ast.Sub)))
            return par(val) if prec>p else val
        if isinstance(n,ast.Call):
            f=n.func.id;a=[walk(x) for x in n.args]
            if f=="sqrt":return r"\sqrt{"+a[0]+"}"
            if f=="abs":return r"\left|"+a[0]+r"\right|"
            if f=="ceil":return r"\left\lceil "+a[0]+r"\right\rceil"
            if f=="floor":return r"\left\lfloor "+a[0]+r"\right\rfloor"
            names={"log":r"\ln","exp":r"\exp","min":r"\min","max":r"\max","acos":r"\arccos","atan2":r"\operatorname{atan2}"}
            return names[f]+par(",\\,".join(a))
        if isinstance(n,ast.Compare):
            ops={ast.Lt:"<",ast.LtE:r"\leq ",ast.Gt:">",ast.GtE:r"\geq ",ast.Eq:"=",ast.NotEq:r"\ne "}
            return walk(n.left)+"".join(ops[type(o)]+walk(x) for o,x in zip(n.ops,n.comparators))
        if isinstance(n,ast.BoolOp):return (r"\land " if isinstance(n.op,ast.And) else r"\lor ").join(walk(x) for x in n.values)
        if isinstance(n,ast.IfExp):
            return r"\begin{cases}"+walk(n.body)+",&"+walk(n.test)+r"\\ "+walk(n.orelse)+r",&\text{otherwise}\end{cases}"
        raise ValueError(ast.dump(n))
    return walk(ast.parse(expr,mode="eval").body)
# Common inline mathematical symbols only; never rewrite source code, URLs, or chart data.
unicode_map={
"α":r"\alpha","β":r"\beta","γ":r"\gamma","δ":r"\delta","ε":r"\varepsilon","η":r"\eta","θ":r"\theta","λ":r"\lambda","μ":r"\mu","ρ":r"\rho","σ":r"\sigma","τ":r"\tau","φ":r"\phi","π":r"\pi","β̂":r"\widehat\beta","θ̂":r"\widehat\theta","p̂":r"\widehat p","ŷ":r"\widehat y","Ŷᵢ":r"\widehat Y_i","Yᵢ":"Y_i","Eᵢ":"E_i","XᵀX":r"X^{\mathsf T}X","Xᵀy":r"X^{\mathsf T}y","JJᵀ":r"JJ^{\mathsf T}","GᵀG/n":r"\frac{G^{\mathsf T}G}{n}","Lα":r"L_\alpha","Uα":r"U_\alpha","β₀":r"\beta_0","β₁":r"\beta_1","β₂":r"\beta_2","p_t":"p_t","α_t":r"\alpha_t","U ≤ τ":r"U\leq\tau","L > τ":r"L>\tau","L ≤ τ < U":r"L\leq\tau<U"}
pattern=re.compile(r"(?<![\w])("+"|".join(re.escape(k) for k in sorted(unicode_map,key=len,reverse=True))+r")(?![\w])")
pages=[];tex_keys=set();counts=collections.Counter();unknown=collections.Counter()
def placeholder(soup,latex,original,display=False):
    latex=latex.replace(r"\\[",r"\\{}[")
    span=soup.new_tag("span",attrs={"class":"site-math-display" if display else "site-math-inline","dir":"ltr","data-latex":latex,"data-math-original":original})
    span.string=original
    tex_keys.add((latex,display))
    return span
def mark(t,soup,latex,display=False):
    original=t.get_text(" ",strip=True)
    t.replace_with(placeholder(soup,latex,original,display))
def install(s):
    if not s.select_one('link[href="/assets/latex-math.css"]'):
        s.head.append(s.new_tag("link",rel="stylesheet",href="/assets/latex-math.css"))
for p in sorted(Path(".").glob("**/projects/**/index.html")):
    if p.parts[0] not in ("projects","ar","fa","ru"):continue
    s=BeautifulSoup(p.read_text(encoding="utf-8"),"html.parser")
    main=s.main
    if not main:continue
    # Existing already-typeset markup can be regenerated deterministically.
    for t in main.select("[data-latex][data-math-original]"):
        original=t["data-math-original"]
        t.clear();t.string=original
        tex_keys.add((t["data-latex"],"site-math-display" in t.get("class",[])))
    for t in main.select(".formula,[role=math]"):
        if t.select_one("[data-latex]") or t.has_attr("data-latex") or "site-text-reference" in t.get("class",[]):continue
        raw=t.get_text(" ",strip=True);lt=eqnorm.get(norm(raw))
        if lt is None:unknown[raw]+=1;continue
        if lt=="TEXT":
            t["class"]=[c for c in t.get("class",[]) if c not in ("formula","academy-formula")]+["site-text-reference"]
            t.attrs.pop("role",None);counts["nonmath_blocks"]+=1;continue
        t.clear();t.append(placeholder(s,lt,raw,True));t.attrs.pop("role",None)
        counts["display_blocks"]+=1
    for pre in main.select("pre"):
        raw=pre.get_text().strip();lt=equations.get(raw) or eqnorm.get(norm(raw))
        if not lt or lt=="TEXT":continue
        div=s.new_tag("div",attrs={"class":"formula latex-formula","dir":"ltr"})
        div.append(placeholder(s,lt,raw,True));pre.replace_with(div)
        counts["math_pre_blocks"]+=1
    for section in main.select("#tutorial-lab,#tutorial-derivation"):
        key=main.get("data-academy-page","").removeprefix("/projects/").rstrip("/")
        key=key.removesuffix("/method").removesuffix("/example")
        d=labs[key];step_map=dict(d["steps"]);inputs={i["name"] for i in d["inputs"]}
        for row in section.select(".lab-table tbody tr"):
            th=row.find("th");td=row.find("td")
            if not th:continue
            name=th.get_text(strip=True)
            if th.select_one("[data-latex]"):continue
            if name not in step_map and name not in inputs:continue
            orig=th.find("code")
            if orig:mark(orig,s,ident(name,key));counts["lab_symbols"]+=1
            if name in step_map:
                form=td.find("code") if td else None
                if form:
                    mark(form,s,tex(step_map[name],key));counts["lab_expressions"]+=1
        for label in section.select(".lab-input code"):
            name=label.get_text(strip=True)
            if name in inputs:mark(label,s,ident(name,key));counts["lab_symbols"]+=1
        # Preserve original program snippets, input IDs, numeric output elements and chart logic.
    # Typeset standalone mathematical symbols in explanatory paragraphs and table conditions.
    # Deliberately do not guess arbitrary inline algebra from natural-language sentences.
    for el in main.select("p,li,th,td"):
        if el.find_parent(["pre","code","svg","script","style","math"]) or el.find_parent(attrs={"data-latex":True}):continue
        for node in list(el.find_all(string=True,recursive=False)):
            if not isinstance(node,NavigableString):continue
            raw=str(node)
            if not pattern.search(raw):continue
            pos=0
            for m in pattern.finditer(raw):
                if m.start()>pos:node.insert_before(raw[pos:m.start()])
                node.insert_before(placeholder(s,unicode_map[m[0]],m[0]))
                counts["inline_symbols"]+=1
                pos=m.end()
            if pos<len(raw):node.insert_before(raw[pos:])
            node.extract()
    install(s)
    pages.append((p,s))
assert len(pages)==728,len(pages)
if unknown:
    print("UNMAPPED DISPLAY EQUATIONS:",json.dumps(unknown,ensure_ascii=False))
    raise SystemExit(1)
# One KaTeX compilation for each unique formula, cached across the four languages.
keys=sorted(tex_keys)
node=r"""const fs=require('fs');const katex=require(process.env.KATEX_MODULE);const list=JSON.parse(fs.readFileSync(0,'utf8'));const result=list.map(([latex,display])=>{try{return katex.renderToString(latex,{output:'mathml',displayMode:display,throwOnError:true,strict:'error',trust:false})}catch(e){console.error('LaTeX compile failed: '+latex+'\n'+e.message);process.exit(1)}});process.stdout.write(JSON.stringify(result));"""
res=subprocess.run(["node","-e",node],input=json.dumps(keys),text=True,capture_output=True)
if res.returncode:print(res.stderr);raise SystemExit(res.returncode)
rendered=dict(zip(keys,json.loads(res.stdout)))
for p,s in pages:
    for t in s.select("main [data-latex][data-math-original]"):
        display="site-math-display" in t.get("class",[])
        html=rendered[(t["data-latex"],display)]
        t.clear()
        # KaTeX output is trusted static generated markup. MathML is native and accessible.
        t.append(BeautifulSoup(html,"html.parser"))
        assert t.find("math") is not None,(p,t["data-latex"])
        counts["rendered_instances"]+=1
    p.write_text(str(s),encoding="utf-8")
report={"pages":len(pages),"unique_latex_expressions":len(keys),"counts":dict(counts),"unmapped_display_equations":len(unknown),"renderer":"KaTeX static MathML; original executable code and live calculations preserved","inline_scope":"Common standalone notation; mixed natural-language algebra not automatically rewritten."}
(ROOT/"latex-render-report.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
print(json.dumps(report,ensure_ascii=False))
