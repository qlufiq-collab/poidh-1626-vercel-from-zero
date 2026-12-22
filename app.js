(function(){
'use strict';
var reduce=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
var els=[].slice.call(document.querySelectorAll('.reveal'));
if(reduce||!('IntersectionObserver' in window)){els.forEach(function(e){e.classList.add('in')});}
else{var io=new IntersectionObserver(function(en){en.forEach(function(x){if(x.isIntersecting){x.target.classList.add('in');io.unobserve(x.target);}})},{threshold:.08});els.forEach(function(e){io.observe(e)});}
[].slice.call(document.querySelectorAll('[data-count]')).forEach(function(n){
 var end=parseFloat(n.getAttribute('data-count')),dec=parseInt(n.getAttribute('data-dec')||'0',10);
 function fmt(v){return dec?v.toFixed(dec):Math.round(v).toLocaleString('en-US');}
 if(reduce){n.textContent=fmt(end);return;}
 var t0=null;function step(t){if(t0===null)t0=t;var p=Math.min((t-t0)/900,1);n.textContent=fmt(end*(1-Math.pow(1-p,3)));if(p<1)requestAnimationFrame(step);}
 requestAnimationFrame(step);});
var bar=document.querySelector('.filters');
if(bar){bar.addEventListener('click',function(ev){var b=ev.target.closest('button');if(!b)return;
 [].forEach.call(bar.querySelectorAll('button'),function(x){x.setAttribute('aria-pressed',x===b?'true':'false')});
 var f=b.getAttribute('data-f');
 [].forEach.call(document.querySelectorAll('ol.steps li'),function(li){li.hidden=(f!=='all'&&!li.classList.contains(f));});});}
})();
