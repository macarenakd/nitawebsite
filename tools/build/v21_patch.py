import re
t=open('/home/claude/nita/v20/index.html').read()
def rep(old,new,count=1):
    global t
    assert old in t, old[:90]
    t=t.replace(old,new,count)
# 1) sacar el banner agregado en v20
a=t.index('<section class="star" id="inicio"');b=t.index('<header class="desk" id="escena">')
t=t[:a]+t[b:]
rep('<header class="desk" id="escena">','<header class="desk" id="inicio">')
rep('<h2 id="h1" class="h1x">Objetos con problemas de protagonismo.</h2>','<h1 id="h1">Objetos con problemas de protagonismo.</h1>')
rep('const desk=document.getElementById("escena")','const desk=document.getElementById("inicio")')
a=t.index('/* ===== v20: banner con producto estrella ===== */');b=t.index('/* ===== v20: página de cada producto')
t=t[:a]+t[b:]
a=t.index('/* ===== v20: banner estrella ===== */');b=t.index('/* ===== v20: página de producto ===== */')
t=t[:a]+'.st-off{background:var(--rojo);color:#fff;font:700 14px "DM Sans";padding:5px 10px;border-radius:99px}\n'+t[b:]
t=t.replace('const pctOff=','const pctOff0=')  # por si quedó
if 'const pctOff=' not in t and 'pctOff(' in t:
    rep('/* ===== v20: página de cada producto','const pctOff=p=>p.was?Math.round((1-p.p/p.was)*100):0;\n/* ===== v20: página de cada producto')

# 2) el riel de lámparas reemplaza a la ilustración del banner
RAIL_HTML='''  <div class="rail" id="rail">
    <div class="rail-bar" aria-hidden="true"></div>
    <div class="rail-track" id="railTrack" tabindex="0" role="listbox" aria-label="Riel de lámparas: arrastrá para recorrerlo, tocá una para darla vuelta" aria-roledescription="carrusel"></div>
    <div class="rail-ui"><button class="rail-btn" id="railPrev" aria-label="Lámpara anterior">‹</button><p class="rail-hint" id="railHint">arrastrá el riel · tocá una lámpara</p><button class="rail-btn" id="railNext" aria-label="Lámpara siguiente">›</button></div>
  </div>
'''
rep('  <button class="switch" id="sw"',RAIL_HTML+'  <button class="switch" id="sw"')
CSS=r'''
/* ===== v21: riel de lámparas en el banner ===== */
.desk .fiaca,.desk>.win,.desk .restore{display:none!important}
.rail{position:absolute;z-index:4;left:43%;right:0;top:9%;bottom:7%;user-select:none;-webkit-user-select:none}
.rail-track{-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 9%,#000 94%,transparent);mask-image:linear-gradient(90deg,transparent 0,#000 9%,#000 94%,transparent)}
.desk .switch{z-index:6!important}
.rail-bar{position:absolute;left:-4%;right:-2%;top:0;height:10px;border-radius:99px;background:linear-gradient(#fff,#d9c2b8);box-shadow:0 3px 0 #1b141622,inset 0 -2px 0 #0002}
.rail-bar::before,.rail-bar::after{content:"";position:absolute;top:-30px;width:8px;height:34px;background:#d9c2b8;border-radius:4px}
.rail-bar::before{left:10%}.rail-bar::after{right:12%}
.rail-track{position:absolute;inset:0 0 54px;perspective:1200px;cursor:grab;touch-action:pan-y;outline:none;overflow:visible}
.rail-track:active{cursor:grabbing}
.rail-track:focus-visible{outline:3px solid var(--rojo);outline-offset:4px;border-radius:12px}
.rc{position:absolute;left:0;top:0;width:var(--cw);transform-origin:50% 0;will-change:transform}
.rc .hook{display:block;width:30px;height:40px;margin:0 auto -2px}
.rc .flip{position:relative;width:100%;aspect-ratio:3/4;transform-style:preserve-3d;transition:transform .8s cubic-bezier(.3,1.3,.5,1)}
.rc.turned .flip{transform:rotateY(180deg)}
.rc .face{position:absolute;inset:0;border-radius:999px 999px 14px 14px;overflow:hidden;border:2.5px solid var(--ink);backface-visibility:hidden;-webkit-backface-visibility:hidden;background:#1b1416;box-shadow:0 18px 40px -18px #1b141688}
.rc .face img{width:100%;height:100%;object-fit:cover;pointer-events:none;-webkit-user-drag:none}
.rc .front::after{content:"";position:absolute;inset:0;background:radial-gradient(60% 45% at 50% 45%,var(--amb),transparent 70%);mix-blend-mode:soft-light;opacity:0;transition:opacity .5s}
.rc:hover .front::after,.rc.center .front::after{opacity:.7}
.desk.off .rc .face{box-shadow:0 0 50px -6px var(--amb),0 18px 40px -18px #000}
.rc .back{transform:rotateY(180deg)}
.rc .back img{position:absolute;inset:0;filter:brightness(.55) saturate(1.1)}
.rc .back .bi{position:absolute;inset:auto 0 0;padding:16px 14px 14px;display:grid;gap:6px;color:#fff;text-align:left;background:linear-gradient(transparent,#1b1416ee 30%)}
.rc .back b{font:400 clamp(26px,2.4vw,34px)/.9 var(--banner)}
.rc .back i{font:normal 13px/1.3 var(--titulo);opacity:.9}
.rc .back .bp{font:800 18px "DM Sans"}
.rc .back .bb{display:flex;gap:6px}
.rc .back .bb button{flex:1;min-height:38px;border-radius:99px;border:0;font-family:var(--titulo);font-size:13px;background:var(--crema);color:var(--ink)}
.rc .back .bb button.add{background:var(--rojo);color:#fff}
.rc .tag{position:absolute;right:-6px;top:52px;z-index:2;transform-origin:50% 0;transform:rotate(8deg);background:var(--crema);border:1.5px solid var(--ink);border-radius:6px 6px 10px 10px;padding:12px 8px 6px;font:15px/1 VT323,monospace;text-align:center;min-width:62px;box-shadow:2px 3px 0 #1b141633;transition:opacity .3s}
.rc .tag::before{content:"";position:absolute;left:50%;top:4px;width:6px;height:6px;margin-left:-3px;border-radius:50%;background:var(--ink)}
.rc .tag s{display:block;opacity:.5;font-size:13px}
.rc .tag em{display:block;font-style:normal;color:var(--rojo);font-size:17px}
.rc.turned .tag{opacity:0}
.rc .nm{display:block;text-align:center;margin-top:8px;font-family:var(--titulo);font-size:14px;color:var(--ink);text-shadow:0 1px 0 #fff8;transition:opacity .3s}
.desk.off .rc .nm{color:#fff;text-shadow:none}
.rail-ui{position:absolute;left:0;right:0;bottom:0;display:flex;align-items:center;justify-content:center;gap:12px}
.rail-btn{width:44px;height:44px;border-radius:50%;border:1.5px solid var(--ink);background:#fffc;font-size:22px;line-height:1;display:grid;place-items:center}
.rail-hint{margin:0;font:17px VT323,monospace;letter-spacing:.04em;background:#fffc;border:1.5px solid var(--ink);border-radius:99px;padding:6px 14px 4px}
.desk.off .rail-hint,.desk.off .rail-btn{background:#1b1416;color:#fff;border-color:#fff6}
@media(max-width:860px){.rail{left:0;right:0;top:auto;bottom:110px;height:430px}.rail-track{-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 6%,#000 94%,transparent);mask-image:linear-gradient(90deg,transparent 0,#000 6%,#000 94%,transparent)}}
@media(max-width:600px){.rail{bottom:96px;height:400px}.desk{min-height:760px!important}.rail-hint{font-size:15px}}
@media(prefers-reduced-motion:reduce){.rc .flip{transition:none}}
'''
rep('.st-off{background',CSS+'.st-off{background')
JS=r'''
/* ===== v21: riel de lámparas (arrastrar, inercia, balanceo y dar vuelta) ===== */
{
const rail=document.getElementById("rail"),track=document.getElementById("railTrack"),hint=document.getElementById("railHint");
const R=[...P].sort((a,b)=>a.o-b.o);
track.innerHTML=R.map((p,i)=>`<div class="rc" role="option" aria-selected="false" data-i="${i}" data-id="${p.id}" style="--amb:${p.c}">
 <svg class="hook" viewBox="0 0 30 40" aria-hidden="true"><path d="M15 38V14a6 6 0 1 1 6-6" fill="none" stroke="#1b1416" stroke-width="3" stroke-linecap="round"/></svg>
 <div class="flip"><div class="face front"><img src="img/${p.id}-noche.webp" alt="${esc(p.n)} encendida" draggable="false"></div>
 <div class="face back"><img src="img/${p.id}.webp" alt="" draggable="false"><div class="bi"><b>${esc(p.n.replace("Lámpara ",""))}</b><i>${esc(LINE[p.id]||"")}</i><span class="bp">AR${ars(p.p)}</span><div class="bb"><button class="see" data-see="${p.id}">ver</button><button class="add" data-add2="${p.id}">agregar</button></div></div></div></div>
 <span class="tag">${p.was?`<s>${ars(p.was)}</s>`:""}<em>${ars(p.p)}</em></span>
 <span class="nm">${esc(p.n.replace("Lámpara ",""))}</span></div>`).join("");
const cards=[...track.children].map(el=>({el,a:0,v:0}));
const N=cards.length;let W=0,H=0,GAP=0,CW=0,sx=0,vel=0,drag=false,lastX=0,downX=0,downT=0,moved=0,target=null,center=0,lastT=performance.now(),seen=false;
const size=()=>{W=track.clientWidth;H=track.clientHeight;CW=Math.max(120,Math.min(230,(H-90)*.72,W*.42));GAP=CW*1.12;track.style.setProperty("--cw",CW+"px")};
const L=()=>GAP*N;
const wrap=x=>{const l=L();return ((x%l)+l)%l};
const frame=now=>{const dt=Math.min(40,now-lastT)/16.67;lastT=now;
 if(!drag){if(target!==null){const d=target-sx;sx+=d*.14*dt;vel=d*.14;if(Math.abs(d)<.5){sx=target;target=null;vel=0}}else if(Math.abs(vel)>.05){sx+=vel*dt;vel*=Math.pow(.93,dt)}else if(vel!==0){vel=0;snap()}}
 const c=W/2;let best=1e9,bi=0;
 cards.forEach((k,i)=>{let x=wrap(i*GAP+sx+c-CW/2+GAP*2)-GAP*2;const mid=x+CW/2,d=(mid-c)/GAP;if(Math.abs(d)<best){best=Math.abs(d);bi=i}
  const ad=Math.abs(d);const force=-vel*.012;k.v+=(-.06*k.a-.12*k.v+force)*dt;k.a+=k.v*dt;const ang=Math.max(-14,Math.min(14,k.a*57));
  const s=1-Math.min(ad,2.5)*.11,ry=Math.max(-38,Math.min(38,-d*16)),z=-ad*70,o=ad>2.6?Math.max(0,1-(ad-2.6)*1.6):1;
  k.el.style.transform=`translate3d(${x}px,0,${z}px) rotateY(${ry}deg) rotateZ(${ang}deg) scale(${s})`;k.el.style.opacity=o;k.el.style.zIndex=String(100-Math.round(ad*10));k.el.style.pointerEvents=o<.3?"none":""});
 if(bi!==center){cards[center].el.classList.remove("center");cards[center].el.setAttribute("aria-selected","false");center=bi;cards[bi].el.classList.add("center");cards[bi].el.setAttribute("aria-selected","true")}
 requestAnimationFrame(frame)};
const snap=()=>{const c=W/2;const k=cards[center];const x=wrap(center*GAP+sx+c-CW/2+GAP*2)-GAP*2;target=sx+(c-CW/2-x)};
const go=step=>{const c=W/2;const i=(center+step+N)%N;let x=wrap(i*GAP+sx+c-CW/2+GAP*2)-GAP*2;target=sx+(c-CW/2-x);cards.forEach(k=>k.v+=step*.02)};
track.addEventListener("pointerdown",e=>{if(e.target.closest("button"))return;drag=true;target=null;lastX=downX=e.clientX;downT=performance.now();moved=0;vel=0;track.setPointerCapture(e.pointerId)});
track.addEventListener("pointermove",e=>{if(!drag)return;const dx=e.clientX-lastX;lastX=e.clientX;moved+=Math.abs(dx);sx+=dx;vel=dx});
const up=e=>{if(!drag)return;drag=false;if(moved<6&&performance.now()-downT<500){const el=document.elementsFromPoint(e.clientX,e.clientY).find(n=>n.classList&&n.classList.contains("rc"));if(el)turn(+el.dataset.i);vel=0}
 if(!seen&&moved>30){seen=true;hint.textContent="tocá una lámpara para darla vuelta"}};
track.addEventListener("pointerup",up);track.addEventListener("pointercancel",()=>{drag=false});
track.addEventListener("wheel",e=>{if(Math.abs(e.deltaX)>Math.abs(e.deltaY)){e.preventDefault();sx-=e.deltaX;vel=-e.deltaX*.3;target=null}},{passive:false});
const turn=i=>{const k=cards[i];if(i!==center){go(((i-center)+N+Math.floor(N/2))%N-Math.floor(N/2));}const on=!k.el.classList.contains("turned");cards.forEach(c=>c.el.classList.remove("turned"));k.el.classList.toggle("turned",on);k.v+=.08;tone(on?880:520,.08,"triangle",.04);if(on&&!seen){seen=true;hint.textContent="arrastrá el riel para ver más"}};
track.addEventListener("click",e=>{const s=e.target.closest("[data-see]");if(s){goProduct(s.dataset.see);return}const a=e.target.closest("[data-add2]");if(a){const id=a.dataset.add2;cart[id]=(cart[id]||0)+1;drawCart();flyTo(a);say("El principio de una obsesión.")}});
track.addEventListener("keydown",e=>{if(e.key==="ArrowRight"){e.preventDefault();go(1)}else if(e.key==="ArrowLeft"){e.preventDefault();go(-1)}else if(e.key==="Enter"||e.key===" "){e.preventDefault();turn(center)}});
document.getElementById("railPrev").addEventListener("click",()=>go(-1));document.getElementById("railNext").addEventListener("click",()=>go(1));
new ResizeObserver(()=>{size();snap()}).observe(track);size();
sx=W/2-CW/2-0*GAP;requestAnimationFrame(frame);
}
'''
rep('/* ===== v20: página de cada producto (#/producto/id) ===== */',JS+'/* ===== v20: página de cada producto (#/producto/id) ===== */')
open('/home/claude/nita/v21/index.html','w').write(t)
print("ok",len(t))
