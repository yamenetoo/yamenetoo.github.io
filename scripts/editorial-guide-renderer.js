// Static renderer for editorial Arabic research guides. No runtime translation.
// Used by the site editor to combine authored tutorials with the original project documentation.
function buildGuide({row,slug,html,readme,lesson,sourcePath,chapterLabels}) {
 const escape=s=>String(s??"").replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;");
 const decode=s=>s.replace(/&amp;/g,"&").replace(/&lt;/g,"<").replace(/&gt;/g,">").replace(/&quot;/g,'"').replace(/&#x27;|&#39;/g,"'");
 const p=s=>'<p>'+escape(s)+'</p>';
 const source=row.u;
 const links=row.sub||[];
 const href=x=>x.startsWith("/ar/")?x:x.startsWith("/")?"/ar"+x:x;
 const docs=(readme||"").replace(/\r\n/g,"\n");
 const blocks=[...docs.matchAll(/^(?:[ \t]*)(?:\x60{3}|~{3})([a-zA-Z0-9_+-]*)[^\n]*\n([\s\S]*?)\n[ \t]*(?:\x60{3}|~{3})[ \t]*$/gm)].map(m=>({lang:m[1],code:m[2].trim()})).filter(x=>x.code&&x.code.length<6500&&!/^(mermaid|json|yaml|diff|xml|html|css)$/i.test(x.lang)&&!/(password|access_token|secret_key)\s*[:=]\s*["'][^"'$<{]+["']/i.test(x.code));
 const realCode=blocks.filter(x=>/^(python|py|r|bash|sh|shell|powershell|ps1|cpp|c\+\+|console)$/i.test(x.lang)).slice(0,3);
 const chosen=realCode.length?realCode:blocks.filter(x=>x.code.length<2500&&/^(git |pip |python |Rscript |library\(|import |from |cd |install\.packages)/m.test(x.code)).slice(0,2);
 // Preserve actual source code verbatim. Source excerpts are supplementary and explicitly labelled.
 const code=chosen.length?chosen.map((x,i)=>'<h3>مقتطف '+(i+1)+' من التوثيق الأصلي</h3><pre dir="ltr"><code>'+escape(x.code)+'</code></pre>').join(""):p("لم يتضمن ملف التوثيق المتاح مثال تشغيل نصيًا مناسبًا للاقتباس الآلي. راجع ملفات المصدر والأمثلة في المستودع، ولا تستخدم أسماء دوال غير موثقة.");
 const strip=s=>decode(s.replace(/<[^>]*>/g," ").replace(/\s+/g," ").trim());
 const preserved=[...html.matchAll(/<div class="tablewrap">[\s\S]*?<\/div>/g)].map(x=>x[0]);
 const original=html.match(/<section class="study lesson" id="beginner-guide">([\s\S]*?)<\/section>/)?.[1]||"";
 const originalParas=[...original.matchAll(/<p>([\s\S]*?)<\/p>/g)].map(x=>strip(x[1]));
 const [title,context,inputs,mechanism,outputs,formula,steps,answer,interpret,exercise,solution]=lesson;
 const sections=[["problem","01 · المشكلة والمفاهيم"],["pipeline","02 · المدخلات وسير العمل"],["example","03 · مثال محلول بالتفصيل"],["interpretation","04 · تفسير المخرجات والتحقق"],["code","05 · التطبيق والكود الموثق"],["exercise","06 · تمرين للتأكد من الفهم"],["inside","07 · جميع الأدلة الفرعية"],["sources","08 · مصادر المشروع"]];
 const section=(id,title,body)=>'<section id="'+id+'" class="reader-section"><h2>'+escape(title)+'</h2>'+body+'</section>';
 const flow='<div class="reader-pipeline">'+[["المدخلات",inputs],["المعالجة",mechanism],["المخرجات",outputs]].map(([a,b])=>'<article><small>'+escape(a)+'</small>'+p(b)+'</article>').join("")+'</div>';
 const example='<div class="formula" dir="ltr">'+escape(formula)+'</div><ol class="reader-steps">'+steps.split("؛").map(s=>'<li>'+escape(s.trim())+'</li>').join("")+'</ol><div class="reader-answer">النتيجة<strong>'+escape(answer)+'</strong></div>';
 const chapter=links.map(([u,t])=>'<a href="'+escape(href(u))+'">'+escape(chapterLabels?.[u.replace(/^\/ar/,"")]||t)+'</a>').join("");
 const toc='<nav class="reader-sidebar" aria-label="فصول دليل المشروع"><strong>فصول الدليل</strong>'+sections.map(([id,t])=>'<a href="#'+id+'">'+escape(t)+'</a>').join("")+'</nav>';
 const sourceLinks='<p><a href="'+escape(source)+'">المستودع الأصلي ↗</a></p>'+(sourcePath?'<p class="code-source"><a href="'+escape(sourcePath)+'">README / documentation ↗</a></p>':"");
 const main='<main class="guide project-reader"><nav class="crumbs" aria-label="مسار التنقل"><a href="/ar/#repos">فهرس المشروعات</a><span dir="ltr">'+escape(row.n)+'</span></nav><div class="branch-hero projecthead" style="--cover:url(\'/assets/images/'+(/statistics/i.test(row.cat||row.t||"")?"mathematics":"technology")+'.webp\')"><p class="eyebrow">MYA RESEARCH / دليل تعليمي</p><h1>'+escape(row.n)+'</h1><p class="research-subtitle">'+escape(title)+'</p><div class="reader-actions"><a class="action" href="#problem">ابدأ التعلم</a><a class="action" href="#example">مثال محلول</a><a class="action" href="#code">الكود الموثق</a><a class="action" href="'+escape(source)+'">GitHub ↗</a></div></div><div class="reader-layout">'+toc+'<div class="reader-main">'+section("problem",sections[0][1],p(context)+(originalParas[0]?p(originalParas[0]):""))+section("pipeline",sections[1][1],flow+(originalParas[1]?p(originalParas[1]):""))+section("example",sections[2][1],p("الأرقام في هذا المثال تعليمية، وليست نتائج تجربة منشورة للمشروع.")+example)+section("interpretation",sections[3][1],p(interpret)+(originalParas[3]?p(originalParas[3]):"")+(preserved.length?'<h3>الجداول الأصلية الموجودة في الدليل</h3>'+preserved.join(""):""))+section("code",sections[4][1],p("هذه المقتطفات من التوثيق الأصلي، وليست أمثلة نفذناها في هذه الصفحة. شغّلها في بيئة المشروع واتبع متطلبات التثبيت والتوثيق. قد تحتاج إلى بيانات أو اعتماديات إضافية.")+sourceLinks+code)+section("exercise",sections[5][1],p(exercise)+'<details><summary>عرض الحل والتفسير</summary>'+p(solution)+'</details>')+section("inside",sections[6][1],'<div class="reader-chapters">'+chapter+'</div>')+section("sources",sections[7][1],sourceLinks+p("الدليل التعليمي يشرح المبدأ ويتميز عن نتائج المستودع الأصلية. لا تُعد أمثلة الشرح ادعاء بنتائج جديدة أو ضمانًا علميًا خارج الافتراضات."))+'</div></div></main>';
 return html.replace(/<main[\s\S]*?<\/main>/,()=>main).replace(/<p[^>]*class="locale-notice"[^>]*>[\s\S]*?<\/p>/,"").replace(/<title>[\s\S]*?<\/title>/,'<title>'+escape(row.n)+' — '+escape(title)+' | Mohamad Yamen Al-Mohamad</title>').replace("</head>",'<link rel="stylesheet" href="/assets/project-reader.css"></head>');
}
