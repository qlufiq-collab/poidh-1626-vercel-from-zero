"""Shared helpers for the three poidh agent-report sites (static, strict CSP, no inline style/script)."""
import html
import json

E = html.escape

BASE_CSS = r"""
:root{--bg:%(bg)s;--bg2:%(bg2)s;--panel:%(panel)s;--line:%(line)s;--text:%(text)s;--muted:%(muted)s;
--accent:%(accent)s;--accent2:%(accent2)s;--good:%(good)s;--bad:%(bad)s;--code:%(code)s;
--radius:14px;--max:880px}
*{box-sizing:border-box}
html{scroll-behavior:smooth;-webkit-text-size-adjust:100%%}
body{margin:0;background:radial-gradient(1200px 600px at 80%% -10%%,var(--bg2),transparent 60%%),var(--bg);
color:var(--text);font:16px/1.65 system-ui,-apple-system,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;
overflow-wrap:anywhere}
a{color:var(--accent2);text-underline-offset:3px}
a:hover{color:var(--accent)}
:focus-visible{outline:3px solid var(--accent);outline-offset:3px;border-radius:6px}
.skip{position:absolute;left:-999px;top:8px;background:var(--accent);color:#000;padding:8px 12px;border-radius:8px;z-index:9}
.skip:focus{left:8px}
header.top{max-width:var(--max);margin:0 auto;padding:22px 20px 0;display:flex;gap:14px;align-items:center;justify-content:space-between;flex-wrap:wrap}
.brand{font-weight:700;letter-spacing:.02em;color:var(--text);text-decoration:none}
.brand span{color:var(--accent)}
nav.links{display:flex;gap:6px 16px;flex-wrap:wrap;font-size:.92rem}
main{max-width:var(--max);margin:0 auto;padding:10px 20px 70px}
.hero{padding:26px 0 8px}
.hero h1{font-size:clamp(1.9rem,6vw,3.1rem);line-height:1.12;margin:.2em 0 .3em;letter-spacing:-.02em}
.hero p.lead{font-size:1.12rem;color:var(--muted);margin:0 0 16px;max-width:62ch}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin:14px 0 6px;padding:0;list-style:none}
.chips li{border:1px solid var(--line);background:var(--panel);border-radius:999px;padding:4px 12px;font-size:.86rem;color:var(--muted)}
.art{margin:22px 0 6px;border-radius:var(--radius);overflow:hidden;border:1px solid var(--line);background:var(--panel)}
.art img{display:block;width:100%%;height:auto}
section{margin:46px 0 0}
section>h2{font-size:clamp(1.35rem,3.6vw,1.8rem);margin:0 0 .5em;letter-spacing:-.01em}
section>h2 .n{color:var(--accent);margin-right:.4em;font-variant-numeric:tabular-nums}
h3{margin:1.4em 0 .3em;font-size:1.08rem}
p{margin:.6em 0}
.grid{display:grid;gap:14px;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));margin:16px 0}
.card{background:var(--panel);border:1px solid var(--line);border-radius:var(--radius);padding:16px 18px}
.card h3{margin:.1em 0 .35em}
.stat{font-size:2.3rem;font-weight:800;line-height:1.1;letter-spacing:-.02em;font-variant-numeric:tabular-nums;color:var(--accent)}
.stat small{font-size:.95rem;font-weight:600;color:var(--muted);margin-left:.25em}
.k{color:var(--muted);font-size:.9rem}
.ok{color:var(--good)} .no{color:var(--bad)}
.badge{display:inline-block;border-radius:999px;font-size:.74rem;font-weight:700;padding:2px 9px;letter-spacing:.04em;border:1px solid currentColor}
code,pre{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:.86rem}
code{background:var(--code);border-radius:6px;padding:1px 6px}
pre{background:var(--code);border:1px solid var(--line);border-radius:10px;padding:12px 14px;overflow-x:auto;margin:.6em 0;white-space:pre-wrap}
.callout{border-left:4px solid var(--accent);background:var(--panel);border-radius:0 var(--radius) var(--radius) 0;padding:12px 18px;margin:18px 0}
.callout.bad{border-color:var(--bad)} .callout.good{border-color:var(--good)}
ol.steps{list-style:none;margin:16px 0;padding:0;display:grid;gap:10px}
ol.steps li{background:var(--panel);border:1px solid var(--line);border-left-width:5px;border-radius:12px;padding:12px 14px}
ol.steps li.good{border-left-color:var(--good)} ol.steps li.bad{border-left-color:var(--bad)} ol.steps li.mid{border-left-color:var(--accent)}
ol.steps .meta{display:flex;flex-wrap:wrap;gap:4px 12px;font-size:.8rem;color:var(--muted);margin-bottom:4px}
ol.steps .what{font-weight:600}
ol.steps .res{margin-top:4px;color:var(--text)}
ol.steps .cmd{margin-top:6px;display:block;overflow-x:auto;white-space:pre-wrap}
.filters{display:flex;gap:8px;flex-wrap:wrap;margin:10px 0}
.filters button{background:var(--panel);color:var(--text);border:1px solid var(--line);border-radius:999px;padding:6px 14px;font:inherit;font-size:.88rem;cursor:pointer}
.filters button[aria-pressed="true"]{background:var(--accent);color:#06101f;border-color:var(--accent);font-weight:700}
table{width:100%%;border-collapse:collapse;margin:12px 0;font-size:.92rem}
th,td{text-align:left;padding:8px 10px;border-bottom:1px solid var(--line);vertical-align:top}
th{color:var(--muted);font-weight:600;font-size:.82rem;text-transform:uppercase;letter-spacing:.05em}
.tablewrap{overflow-x:auto;border:1px solid var(--line);border-radius:12px;background:var(--panel)}
.tablewrap table{margin:0;min-width:520px}
@media (max-width:620px){.tablewrap table{min-width:0}.tablewrap th,.tablewrap td{display:block;width:100%%}.tablewrap th{border-bottom:0;padding-bottom:0}}
footer{max-width:var(--max);margin:0 auto;padding:30px 20px 60px;color:var(--muted);font-size:.9rem;border-top:1px solid var(--line)}
.reveal{opacity:0;transform:translateY(14px);transition:opacity .6s ease,transform .6s ease}
.reveal.in{opacity:1;transform:none}
.js-off .reveal,.no-js .reveal{opacity:1;transform:none}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important;scroll-behavior:auto!important}
.reveal{opacity:1;transform:none}}
@media (max-width:420px){body{font-size:15.5px}.stat{font-size:2rem}main{padding:6px 14px 60px}header.top{padding:16px 14px 0}}
%(extra)s
"""

APP_JS = r"""(function(){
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
"""

def css(palette, extra=""):
    p = dict(palette); p["extra"] = extra
    return BASE_CSS % p


def page(*, title, desc, canonical, og_url, body, lang="en", nav=None, brand="agent report", site_name=None, footer=""):
    nav = nav or []
    nav_html = "".join('<a href="%s">%s</a>' % (E(h), E(t)) for t, h in nav)
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; img-src 'self'; style-src 'self'; script-src 'self'; connect-src 'self'; base-uri 'none'; form-action 'none'">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{E(canonical)}">
<link rel="icon" type="image/png" href="favicon.png">
<meta property="og:type" content="website">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{E(canonical)}">
<meta property="og:image" content="{E(og_url)}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{E(title)}">
<meta name="twitter:description" content="{E(desc)}">
<meta name="twitter:image" content="{E(og_url)}">
<link rel="stylesheet" href="style.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><a class="brand" href="./">{E(site_name or title)}</a><nav class="links" aria-label="Sections">{nav_html}</nav></header>
<main id="main">
{body}
</main>
<footer>{footer}</footer>
<script src="app.js" defer></script>
</body>
</html>
"""
