(()=>{"use strict";
const lang=document.documentElement.lang||"en";
const storeKey="mya-academy-v1";
let memory={read:{},solved:{}};
const root=document.documentElement;
function load(){try{const x=JSON.parse(localStorage.getItem(storeKey)||"{}");return {read:x.read&&typeof x.read==="object"?x.read:{},solved:x.solved&&typeof x.solved==="object"?x.solved:{}}}catch{return memory}}
function save(s){memory=s;try{localStorage.setItem(storeKey,JSON.stringify(s))}catch{}}
const all=(s,ctx=document)=>Array.from(ctx.querySelectorAll(s));
fetch("/assets/academy-manifest.json",{credentials:"same-origin"}).then(r=>{if(!r.ok)throw Error("manifest "+r.status);return r.json()}).then(data=>{
const labels=data.labels[lang]||data.labels.en;const routeList=Object.values(data.routes).flat();const routeSet=new Set(routeList);
let state=load();
const readCount=slug=>(slug==="all"?routeList:(data.routes[slug]||[])).filter(r=>state.read[r]===true).length;
function sync(){
  for(const el of all("[data-academy-progress]")){
    const n=readCount(el.dataset.academyProgress),total=Number(el.dataset.total);
    const count=el.querySelector("[data-academy-count]"),p=el.querySelector("progress");
    if(count)count.textContent=n+" / "+total;if(p)p.value=n;
  }
  for(const el of all("[data-academy-complete]")){
    const done=state.read[el.dataset.academyComplete]===true;
    el.setAttribute("aria-pressed",String(done));el.textContent=done?labels.undo:labels.done;
  }
  for(const el of all("[data-academy-lesson-link]")){
    const tick=el.querySelector(".academy-tick");if(tick)tick.textContent=state.read[el.dataset.academyLessonLink]===true?"✓":"";
  }
  for(const el of all("[data-academy-solved]"))el.textContent=state.solved[el.dataset.academySolved]===true?labels.saved:labels.unsolved;
}
for(const btn of all("[data-academy-complete]"))btn.addEventListener("click",()=>{
  const key=btn.dataset.academyComplete;if(!routeSet.has(key))return;
  state=load();state.read[key]=!state.read[key];save(state);sync();
});
for(const form of all("[data-academy-quiz]")){
  const status=form.querySelector(".academy-feedback"),solution=form.querySelector(".academy-solution");
  form.addEventListener("submit",e=>{
    e.preventDefault();const selected=form.querySelector('input[name="academy-answer"]:checked');
    if(!selected){status.textContent=labels.choose;return}
    const correct=Number(selected.value)===Number(form.dataset.correct);
    status.textContent=correct?labels.correct:labels.wrong;
    if(solution)solution.open=true;
    if(correct){state=load();state.solved[form.dataset.academyQuiz]=true;save(state);sync()}
  });
  form.addEventListener("reset",()=>{status.textContent="";if(solution)solution.open=false});
}
for(const el of all("[data-academy-reset]"))el.addEventListener("click",()=>{if(confirm(labels.resetConfirm)){state={read:{},solved:{}};save(state);sync()}});
const input=document.getElementById("academy-search"),category=document.getElementById("academy-category");
if(input&&category){
  const cards=all("[data-academy-card]"),count=document.getElementById("academy-filter-count"),empty=document.getElementById("academy-empty");
  const normalize=s=>s.normalize("NFKC").toLocaleLowerCase().replace(/[يى]/g,"ی").replace(/ك/g,"ک").trim();
  const filter=()=>{let n=0;const q=normalize(input.value);for(const card of cards){const show=(!category.value||card.dataset.category===category.value)&&(!q||normalize(card.textContent).includes(q));card.hidden=!show;if(show)n++}if(count)count.textContent=n+" / "+cards.length;if(empty)empty.hidden=n!==0};
  input.addEventListener("input",filter);category.addEventListener("change",filter);filter();
}
window.addEventListener("storage",e=>{if(e.key===storeKey){state=load();sync()}});
sync();
}).catch(()=>{/* Static navigation, questions and expandable solutions remain available. */});
})();
/* Project-specific Arabic foundation lessons; original static lessons remain available. */
(()=>{if(document.documentElement.lang!=="ar"||!document.querySelector("main[data-academy-course][data-academy-page]"))return;const s=document.createElement("script");s.src="/assets/project-foundations-ar.js";s.defer=true;document.head.append(s)})();

/* V3.4: links from every original specialized route to its localized extension. */
(()=>{const main=document.querySelector("main[data-academy-course][data-academy-page]");if(!main)return;const route=main.dataset.academyPage,parts=route.split("/").filter(Boolean);if(parts.length<3||parts[0]!=="projects"||(parts.length===3&&["method","example"].includes(parts[2])))return;const lang=document.documentElement.lang;const labels={ar:"الشرح التخصصي الموسع V3.4",en:"V3.4 expanded specialized lesson",fa:"درس تخصصی تکمیلی V3.4",ru:"Расширенный урок V3.4"};if(!labels[lang])return;const a=document.createElement("a");a.className="academy-button secondary";a.href=(lang==="en"?"":"/"+lang)+"/academy/v3/specialized/#"+parts.slice(1).join("--");a.textContent=labels[lang];const box=main.querySelector(".academy-strip .academy-buttons")||main.querySelector(".academy-buttons");if(box)box.append(a);else main.prepend(a)})();

/* V3.5 — static Arabic figures; same-origin localized atlas fallback for other methodology pages. */
(()=>{const main=document.querySelector("main[data-academy-course][data-academy-page]");if(!main||!main.dataset.academyPage.endsWith("/method/")||document.getElementById("v35-visual-method"))return;const slug=main.dataset.academyCourse,lang=document.documentElement.lang;const names={ar:"تفسير المنهجية بصريًا",en:"Visual methodology",fa:"روش‌شناسی تصویری",ru:"Визуальная методология"};const more={ar:"شرح الرسم وحدود الاستنتاج",en:"Full figure and limitations",fa:"توضیح شکل و محدودیت‌ها",ru:"Рисунок и ограничения"};if(!names[lang]||!/^[a-z0-9-]+$/.test(slug))return;const base=(lang==="en"?"":"/"+lang)+"/academy/v3/visual/";const section=document.createElement("section");section.id="v35-visual-method";section.className="academy-panel";const h=document.createElement("h2");h.textContent=names[lang];const p=document.createElement("p"),a=document.createElement("a");a.href=base+"#"+slug;a.textContent=more[lang];p.append(a);section.append(h,p);const after=main.querySelector(".academy-strip");if(after)after.after(section);else main.prepend(section);fetch(base).then(r=>{if(!r.ok)throw Error("Atlas unavailable");return r.text()}).then(html=>{const doc=new DOMParser().parseFromString(html,"text/html"),f=doc.getElementById(slug)?.querySelector("figure.v35-figure");if(f)section.insertBefore(document.importNode(f,true),p)}).catch(()=>{});})();

/* V3.6 — proof audit navigation for the Arabic project lessons. */
(()=>{const main=document.querySelector("main[data-academy-course][data-academy-page]");if(!main||document.documentElement.lang!=="ar")return;const parts=main.dataset.academyPage.split("/").filter(Boolean);if(parts[0]!=="projects"||!parts[1])return;const specialized=parts.length>2&&!["method","example"].includes(parts[2]);const slug=specialized?parts.slice(1).join("--"):parts[1];const a=document.createElement("a");a.className="academy-button secondary";a.href="/ar/academy/v3/proofs/"+(specialized?"specialized/":"")+"#"+slug;a.textContent="البرهان والافتراضات — V3.6";const box=main.querySelector(".academy-strip .academy-buttons");if(box)box.append(a);else main.prepend(a)})();
