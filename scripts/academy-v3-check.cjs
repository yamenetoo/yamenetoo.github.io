// Run from the repository root: node scripts/academy-v3-check.cjs
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const book = fs.readFileSync('ar/academy/v3/index.html','utf8');
const home = fs.readFileSync('ar/academy/index.html','utf8');
const pilot = fs.readFileSync('ar/academy/v3/xgamma/index.html','utf8');
const quality = fs.readFileSync('ar/academy/v3/quality/index.html','utf8');
const routes = JSON.parse(fs.readFileSync('assets/academy-manifest.json','utf8')).routes;
const ids = [...book.matchAll(/<section class="academy-panel zero-lesson v3-chapter" id="([^"]+)"/g)].map(m=>m[1]);
let count=0;
function verify(name,condition){assert.ok(condition,name);count++;console.log('PASS',name);}
verify('44 unique project chapters',ids.length===44 && new Set(ids).size===44 && Object.keys(routes).every(k=>ids.includes(k)));
verify('44 mathematical expressions',(book.match(/<math\b/g)||[]).length===44);
verify('44 explained answers',(book.match(/<summary>الحل والتفسير<\/summary>/g)||[]).length===44);
verify('static book',!book.includes('<script'));
for(const [slug,rs] of Object.entries(routes)){
  for(const route of rs.slice(0,3)){
    verify('core link '+route,book.includes('href="/ar'+route+'"') && fs.existsSync('ar'+route+'index.html'));
  }
}
for(const link of ['/ar/academy/v3/','/ar/academy/v3/xgamma/','/ar/academy/v3/quality/']){
 verify('home link '+link,home.includes('href="'+link+'"') && fs.existsSync(link.slice(1)+'index.html'));
}
verify('five pilot questions',(pilot.match(/<fieldset>/g)||[]).length===5);
verify('scope disclosed',quality.includes('182')&&quality.includes('50'));
new vm.Script(pilot.match(/<script>([\s\S]*?)<\/script>/)[1]);
const x=require('../assets/xgamma-v3-reference.js');
for(const t of [.3,1,2,4]){
 const N=40000,dx=45/t/N;let z=0,m=0,m2=0;
 for(let i=0;i<N;i++){const v=(i+.5)*dx,w=x.pdf(v,t)*dx;z+=w;m+=v*w;m2+=v*v*w;}
 verify('density integral '+t,Math.abs(z-1)<1e-6);
 verify('moments '+t,Math.abs(m-x.mean(t))<1e-5&&Math.abs(m2-m*m-x.variance(t))<1e-4);
 verify('CDF derivative '+t,Math.abs((x.cdf(1+1e-5,t)-x.cdf(1-1e-5,t))/2e-5-x.pdf(1,t))<1e-7);
 verify('hazard '+t,Math.abs(x.pdf(1,t)/x.survival(1,t)-x.hazard(1,t))<1e-12);
 verify('MoM '+t,Math.abs(x.mom(x.mean(t))-t)<1e-10);
}
let seed=42;const rng=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
const data=x.sample(2,50000,rng),avg=data.reduce((a,b)=>a+b,0)/data.length;
verify('seeded simulation',Math.abs(avg-x.mean(2))<.025);
verify('support',x.pdf(-1,2)===0&&x.cdf(-1,2)===0&&x.survival(-1,2)===1);
console.log('Completed',count,'checks. Structural and numerical checks are not external academic peer review.');
