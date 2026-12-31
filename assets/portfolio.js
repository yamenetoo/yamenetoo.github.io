(() => {
  const head=document.querySelector('header.top'), root=document.documentElement;
  if(!head)return;
  const nav=head.querySelector('nav:not(.site-languages)');
  const siteLanguage=document.documentElement.lang||'en';
  const labels={en:['Theme','Close ×','☰ Menu','Copied','Text selected. Use Copy.','▶ Play motion','Ⅱ Pause motion'],ar:['المظهر','إغلاق ×','☰ القائمة','تم النسخ','تم تحديد النص. استخدم النسخ.','▶ تشغيل الحركة','Ⅱ إيقاف الحركة'],fa:['پوسته','بستن ×','☰ منو','کپی شد','متن انتخاب شد. آن را کپی کنید.','▶ پخش حرکت','Ⅱ توقف حرکت'],ru:['Тема','Закрыть ×','☰ Меню','Скопировано','Текст выделен. Скопируйте его.','▶ Включить движение','Ⅱ Пауза']};
  const words=labels[siteLanguage]||labels.en;
  if(/^\/(?:(?:ar|fa|ru)\/)?projects\/fuzzyregkit\/models\/[^/]+\//.test(location.pathname)){
    const modelLesson=document.createElement('script');modelLesson.src='/assets/fuzzy-model-lessons.js';modelLesson.defer=true;document.head.append(modelLesson);
  }
  if(!document.querySelector('.site-languages')){
    const css=document.createElement('link');css.rel='stylesheet';css.href='/assets/languages.css';document.head.append(css);
    const bar=document.createElement('nav');bar.className='site-languages';bar.dir='ltr';bar.setAttribute('aria-label','Translated website overviews');
    for(const [lang,name] of Object.entries({en:'English',ar:'العربية',fa:'فارسی',ru:'Русский'})){
      const a=document.createElement('a');a.lang=lang;a.hreflang=lang;a.href=lang==='en'?'/':'/'+lang+'/#repos';a.textContent=name;bar.append(a);
    }
    const note=document.createElement('p');note.className='locale-notice';note.textContent='Translated research overviews are available; this detailed guide is in English.';
    head.append(bar);
    head.after(note);
  }

  const languageBar=document.querySelector('.site-languages');
  if(languageBar&&languageBar.parentElement!==head)head.append(languageBar);
  // Make overflowing code, formulas and tables keyboard accessible.
  const regionLabels={en:['Scrollable code','Scrollable table','Scrollable formula','Scrollable content'],ar:['كود قابل للتمرير','جدول قابل للتمرير','معادلة قابلة للتمرير','محتوى قابل للتمرير'],fa:['کد قابل پیمایش','جدول قابل پیمایش','فرمول قابل پیمایش','محتوای قابل پیمایش'],ru:['Прокручиваемый код','Прокручиваемая таблица','Прокручиваемая формула','Прокручиваемое содержимое']};
  const names=regionLabels[siteLanguage]||regionLabels.en;
  const scrollCandidates='pre,.tablewrap,.formula,.tutorial-formula,.reader-sidebar,.original-doc,.table-responsive,.tutorial-table,.tutorial-code,.sample,.reader-section [style*="overflow"],.lesson [style*="overflow"]';
  const managed=new WeakSet(),watched=new WeakSet();
  function prepareScroll(el){
    const s=getComputedStyle(el);
    const scrollable=(/auto|scroll/.test(s.overflowX)&&el.scrollWidth>el.clientWidth+1)||(/auto|scroll/.test(s.overflowY)&&el.scrollHeight>el.clientHeight+1);
    if(scrollable&&!el.hasAttribute('tabindex')){
      el.tabIndex=0;el.dataset.keyboardScroll='true';
      if(!el.hasAttribute('aria-label')&&!el.hasAttribute('aria-labelledby')&&!el.matches('nav')){
        if(!el.hasAttribute('role')){el.setAttribute('role','region');el.dataset.scrollRole='true'}
        el.setAttribute('aria-label',names[el.matches('pre,.sample')?0:el.matches('.tablewrap,.table-responsive,.tutorial-table')?1:el.matches('.formula,.tutorial-formula')?2:3]);el.dataset.scrollLabel='true';
      }
      managed.add(el);
    }else if(!scrollable&&managed.has(el)&&el!==document.activeElement){
      el.removeAttribute('tabindex');if(el.dataset.scrollLabel){el.removeAttribute('aria-label');delete el.dataset.scrollLabel}if(el.dataset.scrollRole){el.removeAttribute('role');delete el.dataset.scrollRole}delete el.dataset.keyboardScroll;managed.delete(el);
    }
  }
  const scrollObserver=new ResizeObserver(entries=>entries.forEach(e=>prepareScroll(e.target)));
  function refreshScroll(){document.querySelectorAll(scrollCandidates).forEach(el=>{prepareScroll(el);if(!watched.has(el)){scrollObserver.observe(el);watched.add(el)}})}
  refreshScroll();document.fonts?.ready.then(refreshScroll);window.addEventListener('load',refreshScroll,{once:true});document.addEventListener('toggle',refreshScroll,true);
  root.addEventListener('focusout',e=>{if(managed.has(e.target))requestAnimationFrame(()=>prepareScroll(e.target))});
  if(!nav)return;
  // Keep a direct, localized Home link visible even when the mobile menu is closed.
  if(!head.querySelector('.site-home-link')){
    const homeLabels={en:'Home',ar:'الرئيسية',fa:'خانه',ru:'Главная'};
    const home=document.createElement('a');
    home.className='theme site-home-link';
    home.href=['ar','fa','ru'].includes(siteLanguage)?'/'+siteLanguage+'/':'/';
    home.textContent=homeLabels[siteLanguage]||homeLabels.en;
    home.style.textDecoration='none';
    if(location.pathname===home.getAttribute('href'))home.setAttribute('aria-current','page');
    head.insertBefore(home,nav);
  }
  const get=k=>{try{return localStorage.getItem(k)}catch{return null}};
  const save=(k,v)=>{try{localStorage.setItem(k,v)}catch{}};
  const theme=document.querySelector('#themeBtn')||document.createElement('button');
  theme.className='theme';theme.id='themeBtn';theme.textContent=words[0];
  theme.setAttribute('aria-label','Switch colour theme');
  head.append(theme);
  root.dataset.theme=get('theme')==='light'?'light':'dark';
  theme.onclick=()=>{root.dataset.theme=root.dataset.theme==='light'?'dark':'light';save('theme',root.dataset.theme)};
  nav.id='sections';
  const button=document.createElement('button');
  button.className='theme menu';
  button.setAttribute('aria-controls',nav.id);
  head.insertBefore(button,nav);
  const mobile=matchMedia('(max-width:1000px)');
  function set(open){
    button.textContent=open?words[1]:words[2];
    button.setAttribute('aria-expanded',String(open));
    nav.hidden=mobile.matches&&!open;
    measure();
  }
  button.onclick=()=>set(nav.hidden);
  nav.addEventListener('click',()=>set(false));
  mobile.addEventListener('change',()=>set(false));
  document.addEventListener('keydown',e=>{
    if(e.key==='Escape'&&mobile.matches&&!nav.hidden){set(false);button.focus()}
  });
  head.addEventListener('focusout',e=>{if(e.relatedTarget&&!head.contains(e.relatedTarget))set(false)});
  set(false);
  function measure(){root.style.setProperty('--offset',(head.offsetHeight+14)+'px')}
  new ResizeObserver(measure).observe(head);
  document.querySelectorAll('.copy').forEach(b=>{
    b.hidden=false;
    const block=b.parentElement, status=block.querySelector('[role=status]'),pre=block.querySelector('pre');
    b.onclick=async()=>{
      try{await navigator.clipboard.writeText(pre.textContent);status.textContent=words[3]}
      catch{
        block.querySelector('details').open=true;
        const range=document.createRange();range.selectNodeContents(pre);
        const sel=window.getSelection();sel.removeAllRanges();sel.addRange(range);
        status.textContent=words[4];
      }
    };
  });
  const slides=[...document.querySelectorAll('.slide')];
  if(slides.length){
    const arrows=document.querySelector('.arrows');
    if(!arrows)return;
    arrows.hidden=false;
    let current=0;
    function show(i){
      current=(i+slides.length)%slides.length;
      slides.forEach((s,j)=>s.hidden=j!==current);
      arrows.querySelector('span').textContent=(current+1)+' / '+slides.length;
    }
    arrows.querySelectorAll('button').forEach((b,j)=>b.onclick=()=>show(current+(j?1:-1)));
    show(0);
  }
  const hero=document.querySelector('.hero,.branch-hero');
  if(!hero)return;
  const canvas=document.createElement('canvas'), ctx=canvas.getContext('2d');
  if(!ctx)return;
  canvas.setAttribute('aria-hidden','true');
  const toggle=document.createElement('button');
  toggle.className='motion';
  hero.prepend(canvas);hero.append(toggle);
  const reduced=matchMedia('(prefers-reduced-motion: reduce)');
  let stopped=reduced.matches||get('motion')==='off'||(matchMedia('(max-width:740px)').matches&&get('motion')!=='on'), visible=false;
  let width,height,raf=0,clock=0,last=0;
  const tau=Math.PI*2;
  function paint(){
    const t=clock/1000, narrow=width<740;
    ctx.clearRect(0,0,width,height);
    const scale=narrow?width*1.25:width*.62;
    const left=width-scale,mid=height*(narrow?.38:.5);
    const amp=Math.min(height*.32,scale*.32);
    const rows=narrow?12:27;
    function y(x,z){
      const u=(x-.55-.092*Math.sin(t*.43+z*2.7))/.162;
      return mid+amp*(1.12*z-.17-1.08*Math.exp(-u*u*.5)+.09*Math.sin(x*11+t*.52+z*4));
    }
    for(let i=0;i<rows;i++){
      const z=i/(rows-1),gold=i===Math.floor(rows*.42);
      ctx.beginPath();
      const samples=narrow?64:110;
      for(let j=0;j<=samples;j++){
        const x=j/samples;ctx.lineTo(left+x*scale,y(x,z));
      }
      ctx.strokeStyle=gold?'#ffd27a':('rgba(75,255,194,'+(.14+.36*Math.sin(z*3.14))+')');
      ctx.lineWidth=gold?2:1;ctx.stroke();
      if(i%3===0||gold){
        const x=(t*(.045+.006*(i%4))+i*.38196)%1;
        const px=left+x*scale,py=y(x,z);
        ctx.fillStyle=gold?'#ffe1a3':'#90ffda';
        ctx.beginPath();ctx.arc(px,py,gold?4:2.3,0,tau);ctx.fill();
        ctx.globalAlpha=.16;ctx.beginPath();ctx.arc(px,py,gold?11:6,0,tau);ctx.fill();ctx.globalAlpha=1;
      }
    }
    for(let i=0;i<55;i++){
      const x=((i*.618+t*.004)%1)*width;
      const py=((i*.323+t*.008)%1)*height;
      ctx.fillStyle=i%4?'#71efc688':'#ffd485aa';
      ctx.beginPath();ctx.arc(x,py,1+.55*Math.sin(i+t),0,tau);ctx.fill();
    }
  }
  function tick(now){
    if(now-last>=33){clock+=Math.min(now-last,80);last=now;paint()}
    raf=requestAnimationFrame(tick);
  }
  function sync(){
    cancelAnimationFrame(raf);
    toggle.textContent=stopped?words[5]:words[6];
    if(visible&&!document.hidden&&!stopped){last=performance.now();raf=requestAnimationFrame(tick)}
  }
  new ResizeObserver(()=>{
    width=hero.clientWidth;height=hero.clientHeight;
    const ratio=Math.min(devicePixelRatio,width<740?1:1.5);
    canvas.width=width*ratio;canvas.height=height*ratio;ctx.scale(ratio,ratio);paint();
  }).observe(hero);
  new IntersectionObserver(([entry])=>{visible=entry.isIntersecting;sync()}).observe(hero);
  toggle.onclick=()=>{stopped=!stopped;save('motion',stopped?'off':'on');sync()};
  document.addEventListener('visibilitychange',sync);
  reduced.addEventListener('change',()=>{stopped=reduced.matches||get('motion')==='off';sync()});
  sync();
})();
