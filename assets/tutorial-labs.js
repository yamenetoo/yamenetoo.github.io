(()=>{"use strict";
const lab=document.querySelector("[data-lab-key]");if(!lab)return;
const calc=globalThis.TUTORIAL_CALCULATIONS?.[lab.dataset.labKey];if(!calc)return;
const inputs=[...lab.querySelectorAll("[data-lab-input]")],results=[...lab.querySelectorAll("[data-lab-result]")];
const svg=lab.querySelector("#tdlab-plot"),caption=lab.querySelector("#tdlab-plot-caption"),tbody=lab.querySelector("#tdlab-sweep-table tbody"),xselect=lab.querySelector("#tdlab-plot-input"),yselect=lab.querySelector("#tdlab-plot-output");
const status=lab.querySelector("#tdlab-status"),NS="http://www.w3.org/2000/svg";
const fmt=n=>Math.abs(n)<1e-12?"0":Number(n.toPrecision(6)).toString();
const values=()=>Object.fromEntries(inputs.map(e=>[e.dataset.labInput,Number(e.value)]));
function make(tag,attrs,text){const e=document.createElementNS(NS,tag);for(const [k,v] of Object.entries(attrs))e.setAttribute(k,String(v));if(text!==undefined)e.textContent=text;return e}
function draw(v){
 const x=xselect.value,y=yselect.value,input=inputs.find(e=>e.dataset.labInput===x);
 const lo=Number(input.min),hi=Number(input.max),step=Number(input.step);
 const count=Math.max(1,Math.round((hi-lo)/step)),stride=Math.max(1,Math.ceil(count/80)),pts=[];
 for(let j=0;j<=count;j+=stride){const z=Number((lo+j*step).toPrecision(12)),out=calc({...v,[x]:z});pts.push([z,out&&Number.isFinite(out[y])?out[y]:null]);}
 if(pts[pts.length-1][0]<hi-1e-10){const o=calc({...v,[x]:hi});pts.push([hi,o&&Number.isFinite(o[y])?o[y]:null])}
 const valid=pts.filter(p=>p[1]!==null);
 svg.replaceChildren();tbody.replaceChildren();
 if(!valid.length){caption.textContent=lab.dataset.empty;return}
 let ymin=Math.min(...valid.map(p=>p[1])),ymax=Math.max(...valid.map(p=>p[1]));
 const minVal=ymin,maxVal=ymax;
 if(ymax===ymin){const pad=Math.max(.01,Math.abs(ymin)*.1);ymin-=pad;ymax+=pad}else{const pad=(ymax-ymin)*.07;ymin-=pad;ymax+=pad}
 const X=z=>72+(z-lo)/(hi-lo)*490,Y=z=>228-(z-ymin)/(ymax-ymin)*194;
 svg.append(make("title",{},x+" → "+y));
 for(let i=0;i<=4;i++){const yy=ymin+(ymax-ymin)*i/4;svg.append(make("line",{x1:72,x2:562,y1:Y(yy),y2:Y(yy),class:"lab-gridline"}),make("text",{x:66,y:Y(yy)+4,"text-anchor":"end",class:"lab-axis-text"},fmt(yy)))}
 for(let i=0;i<=4;i++){const xx=lo+(hi-lo)*i/4;svg.append(make("text",{x:X(xx),y:248,"text-anchor":"middle",class:"lab-axis-text"},fmt(xx)))}
 svg.append(make("path",{d:"M72 34 V228 H562",fill:"none",class:"lab-axis"}),make("text",{x:320,y:272,"text-anchor":"middle",class:"lab-axis-text"},x),make("text",{x:72,y:20,class:"lab-axis-text"},y));
 let path="",open=false;
 for(const [xx,yy] of pts){if(yy===null){open=false;continue}path+=(open?"L":"M")+X(xx).toFixed(2)+" "+Y(yy).toFixed(2)+" ";open=true}
 svg.append(make("path",{d:path,fill:"none",class:"lab-curve"}));
 const cur=calc(v);if(cur&&Number.isFinite(cur[y]))svg.append(make("circle",{cx:X(v[x]),cy:Y(cur[y]),r:5,class:"lab-current-point"}));
 caption.textContent=x+" → "+y+" | "+fmt(minVal)+" … "+fmt(maxVal);
 // Provide all sampled numerical values as an accessible alternative to the graphic.
 for(const [xx,yy] of pts){const tr=document.createElement("tr");for(const val of [fmt(xx),yy===null?"—":fmt(yy)]){const td=document.createElement("td");td.dir="ltr";td.textContent=val;tr.append(td)}tbody.append(tr)}
}
function update(){const v=values();for(const e of inputs){const out=lab.querySelector('[data-lab-input-value="'+e.dataset.labInput+'"]');out.textContent=fmt(Number(e.value))}
 const result=calc(v);status.textContent=result?"":lab.dataset.invalid;
 for(const e of results)e.textContent=result&&Number.isFinite(result[e.dataset.labResult])?fmt(result[e.dataset.labResult]):"—";
 draw(v);
}
for(const e of inputs)e.addEventListener("input",update);
xselect.addEventListener("change",update);yselect.addEventListener("change",update);
lab.querySelector("#tdlab-reset").addEventListener("click",()=>{for(const e of inputs)e.value=e.defaultValue;update()});
update();lab.dataset.ready="true";
})();