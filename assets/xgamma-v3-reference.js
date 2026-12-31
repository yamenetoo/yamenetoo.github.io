// XGamma — standalone JavaScript reference (rate theta)
const xgamma = (function(){
 const check=t=>{if(!(Number.isFinite(t)&&t>0))throw new RangeError("theta > 0 required")};
 const pdf=(x,t)=>{check(t);return x<0?0:t*t/(1+t)*(1+t*x*x/2)*Math.exp(-t*x)};
 const survival=(x,t)=>{check(t);return x<0?1:Math.exp(-t*x)*(1+(t*x+(t*x)**2/2)/(1+t))};
 const cdf=(x,t)=>Math.max(0,Math.min(1,1-survival(x,t)));
 const mean=t=>{check(t);return (t+3)/(t*(t+1))};
 const variance=t=>{check(t);return (t*t+8*t+3)/(t*t*(1+t)**2)};
 const hazard=(x,t)=>{check(t);return x<0?0:t*t*(1+t*x*x/2)/(1+t+t*x+(t*x)**2/2)};
 const loglik=(xs,t)=>{check(t);if(xs.some(x=>!Number.isFinite(x)||x<0))throw new RangeError("nonnegative data required");return xs.reduce((s,x)=>s+2*Math.log(t)-Math.log1p(t)+Math.log1p(t*x*x/2)-t*x,0)};
 const mom=m=>{if(!(m>0))throw new RangeError("positive mean required");return 6/(Math.sqrt((m-1)**2+12*m)+(m-1))};
 const sample=(t,n,rng=Math.random)=>{check(t);return Array.from({length:n},()=>{const k=rng()<t/(1+t)?1:3;let x=0;for(let i=0;i<k;i++)x-=Math.log(1-rng())/t;return x})};
 return {pdf,survival,cdf,mean,variance,hazard,loglik,mom,sample};
})();
if (typeof module !== "undefined") module.exports = xgamma;
