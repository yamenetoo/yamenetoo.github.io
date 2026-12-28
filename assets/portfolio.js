(() => {
  const head=document.querySelector('header.top');
  const nav=document.querySelector('#sections');
  const root=document.documentElement;
  try {const t=localStorage.getItem('theme');if(t)root.dataset.theme=t} catch {}
  if(nav){
    const button=document.createElement('button');
    button.className='theme menu';
    button.setAttribute('aria-controls',nav.id);
    head.append(button);
    const mobile=matchMedia('(max-width:1000px)');
    function set(open){
      button.textContent=open?'Close ×':'☰ Menu';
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
    set(false);
  }
  function measure(){root.style.setProperty('--offset',(head.offsetHeight+14)+'px')}
  new ResizeObserver(measure).observe(head);
  measure();
})();
