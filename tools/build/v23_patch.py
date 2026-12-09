t=open('/home/claude/nita/v22/index.html').read()
def rep(old,new,count=1):
    global t
    assert old in t, old[:90]
    t=t.replace(old,new,count)
def cut(a_mark,b_mark,new=""):
    global t
    a=t.index(a_mark);b=t.index(b_mark,a)
    t=t[:a]+new+t[b:]
# fuera el 3D de navegador
cut('  <div class="v3" id="v3">','  <button class="switch" id="sw"')
cut('/* ===== v22: vista 360° de las lámparas en el banner ===== */','.st-off{background')
a=t.index('/* si el 3D no carga');b=t.index('},6000);',a)+len('},6000);');t=t[:a]+t[b:]
a=t.index('<script type="importmap">');b=t.index('</script>',t.index('<script type="module">'))+len('</script>');t=t[:a]+t[b:]

HTML='''  <div class="tt" id="tt">
    <figure class="tt-frame" id="ttFrame" tabindex="0" aria-label="Lámpara en 360°: arrastrá o usá las flechas del teclado para girarla">
      <img id="ttImg" alt="" draggable="false">
      <figcaption class="tt-cap"><span id="ttNo">N°01</span><span class="tt-deg" id="ttDeg">0°</span></figcaption>
      <div class="tt-scrub" aria-hidden="true"><i id="ttBar"></i></div>
      <span class="tt-hint" id="ttHint" aria-hidden="true">arrastrá · 360°</span>
    </figure>
    <div class="tt-meta">
      <div class="tt-title"><p class="tt-k">Render de estudio</p><p class="tt-name" id="ttName"></p><p class="tt-line" id="ttLine"></p></div>
      <div class="tt-buy"><span class="tt-price" id="ttPrice"></span><button class="tt-b" id="ttSee">ver ficha</button><button class="tt-b dark" id="ttAdd">agregar</button></div>
      <div class="tt-list" id="ttList" role="group" aria-label="Elegir lámpara"></div>
    </div>
  </div>
'''
rep('  <button class="switch" id="sw"',HTML+'  <button class="switch" id="sw"')
CSS=r'''
/* ===== v23: lámparas en 360° con renders de estudio ===== */
.desk .fiaca,.desk>.win,.desk .restore{display:none!important}
.desk .switch{z-index:9!important}
.tt{position:absolute;z-index:7;pointer-events:none;left:47%;right:max(4vw,16px);top:6%;bottom:5%;display:grid;grid-template-columns:minmax(0,1fr) minmax(170px,.42fr);gap:clamp(16px,2vw,28px);align-items:end}
.tt-frame,.tt-meta{pointer-events:auto}
.tt-frame{position:relative;margin:0;height:100%;max-height:640px;aspect-ratio:3/4;justify-self:end;border-radius:999px 999px 6px 6px;overflow:hidden;background:#E3B9BD;box-shadow:0 1px 0 #fff6 inset,0 40px 80px -40px #65102599;cursor:grab;touch-action:pan-y;outline:none;user-select:none;-webkit-user-select:none}
.tt-frame:active{cursor:grabbing}
.tt-frame:focus-visible{outline:2px solid var(--ink);outline-offset:4px}
.tt-frame img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;pointer-events:none}
.tt-cap{position:absolute;left:0;right:0;bottom:22px;display:flex;justify-content:space-between;padding:0 18px;font:500 11px/1 "Roboto Mono",monospace;letter-spacing:.14em;text-transform:uppercase;color:#1b1416b3}
.tt-scrub{position:absolute;left:18px;right:18px;bottom:12px;height:1px;background:#1b141633}
.tt-scrub i{position:absolute;top:-1px;left:0;height:3px;width:12%;background:#1b1416;transition:left .08s linear}
.tt-hint{position:absolute;left:50%;top:18%;transform:translateX(-50%);font:500 11px/1 "Roboto Mono",monospace;letter-spacing:.16em;text-transform:uppercase;color:#1b1416;background:#fdf0d8cc;padding:8px 12px;border-radius:99px;transition:opacity .6s;pointer-events:none}
.tt.used .tt-hint{opacity:0}
.tt-meta{display:grid;gap:22px;align-content:end;padding-bottom:6px;color:var(--ink)}
.tt-k{margin:0 0 10px;font:500 11px/1 "Roboto Mono",monospace;letter-spacing:.16em;text-transform:uppercase;opacity:.7}
.tt-name{margin:0;font:400 clamp(40px,4.4vw,64px)/.86 var(--banner);color:var(--ink)}
.tt-line{margin:10px 0 0;font:400 14px/1.45 "Roboto Mono",monospace;opacity:.8;max-width:24ch}
.tt-buy{display:grid;gap:8px;justify-items:start}
.tt-price{font:800 26px/1 "DM Sans",sans-serif}
.tt-price s{font-weight:400;font-size:14px;opacity:.5;margin-right:8px}
.tt-b{min-height:42px;padding:0 20px;border-radius:99px;border:1px solid var(--ink);background:transparent;font:500 12px "Roboto Mono",monospace;letter-spacing:.1em;text-transform:uppercase;color:var(--ink);transition:background .25s,color .25s}
.tt-b:hover{background:var(--ink);color:var(--crema)}
.tt-b.dark{background:var(--ink);color:var(--crema)}
.tt-b.dark:hover{background:var(--rojo);border-color:var(--rojo)}
.tt-list{display:grid;border-top:1px solid #1b141633}
.tt-list button{display:flex;justify-content:space-between;align-items:center;min-height:40px;padding:0;border:0;border-bottom:1px solid #1b141633;background:none;font:500 12px "Roboto Mono",monospace;letter-spacing:.08em;text-transform:uppercase;color:var(--ink);opacity:.55;transition:opacity .2s}
.tt-list button:hover,.tt-list button[aria-current=true]{opacity:1}
.tt-list button[aria-current=true]::after{content:"●";font-size:9px;color:var(--rojo)}
.desk.off .tt-meta,.desk.off .tt-name,.desk.off .tt-list button,.desk.off .tt-b{color:var(--crema)}
.desk.off .tt-b{border-color:#fdf0d888}.desk.off .tt-b.dark{background:var(--crema);color:var(--ink)}
.desk.off .tt-list,.desk.off .tt-list button{border-color:#fdf0d833}
.desk.off .tt-frame img{filter:brightness(.72) saturate(1.05)}
@media(max-width:980px){.tt{left:0;right:0;top:auto;bottom:96px;height:min(640px,92vw*1.3);grid-template-columns:1fr;padding:0 max(5vw,16px);align-items:start}.tt-frame{justify-self:center;height:auto;width:min(380px,82vw)}.tt-meta{gap:14px;justify-items:center;text-align:center}.tt-buy{justify-items:center;grid-auto-flow:column;align-items:center}.tt-line{margin-inline:auto}.tt-list{grid-auto-flow:column;border:0;gap:14px;justify-content:center}.tt-list button{border:0;min-height:36px}}
@media(max-width:980px){.desk{min-height:1180px!important}.tt{height:auto;bottom:110px}}
@media(max-width:600px){.desk{min-height:1120px!important}.tt-name{font-size:44px}}
'''
rep('.st-off{background',CSS+'.st-off{background')
JS=r'''
/* ===== v23: giro 360° con renders (secuencia de imágenes) ===== */
{
const TT={aura:{n:24,no:"N°01"},ajo:{n:24,no:"N°02"}};   /* sumar acá cada lámpara cuando esté renderizada */
const ids=Object.keys(TT);let cur=ids[0],f=0,frames={},auto=true,timer=null,drag=false,x0=0,f0=0;
const tt=document.getElementById("tt"),fr=document.getElementById("ttFrame"),img=document.getElementById("ttImg");
const src=(id,i)=>`img/360/${id}_${String(i).padStart(3,"0")}.webp`;
const load=id=>{if(frames[id])return;frames[id]=[];for(let i=0;i<TT[id].n;i++){const im=new Image();im.decoding="async";im.src=src(id,i);frames[id].push(im)}};
const paint=()=>{const n=TT[cur].n;f=((f%n)+n)%n;img.src=frames[cur][f].src;const deg=Math.round(f/n*360);document.getElementById("ttDeg").textContent=deg+"°";document.getElementById("ttBar").style.left=(f/n*88)+"%"};
const info=()=>{const p=P.find(x=>x.id===cur);document.getElementById("ttName").textContent=p.n.replace("Lámpara ","");document.getElementById("ttLine").textContent=LINE[cur]||"";
 document.getElementById("ttPrice").innerHTML=(p.was?`<s>${ars(p.was)}</s>`:"")+ars(p.p);document.getElementById("ttNo").textContent=TT[cur].no;img.alt=`${p.n}, render de estudio encendida`;
 document.querySelectorAll("#ttList button").forEach(b=>b.setAttribute("aria-current",b.dataset.id===cur))};
document.getElementById("ttList").innerHTML=ids.map(id=>`<button data-id="${id}"><span>${P.find(x=>x.id===id).n.replace("Lámpara ","")}</span></button>`).join("");
document.getElementById("ttList").addEventListener("click",e=>{const b=e.target.closest("[data-id]");if(!b||b.dataset.id===cur)return;cur=b.dataset.id;load(cur);fr.animate([{opacity:.2},{opacity:1}],{duration:450,easing:"ease-out"});f=0;info();paint()});
const stopAuto=()=>{if(!auto)return;auto=false;tt.classList.add("used");clearInterval(timer)};
fr.addEventListener("pointerdown",e=>{stopAuto();drag=true;x0=e.clientX;f0=f;fr.setPointerCapture(e.pointerId)});
fr.addEventListener("pointermove",e=>{if(!drag)return;f=f0-Math.round((e.clientX-x0)/(fr.clientWidth/TT[cur].n/1.4));paint()});
fr.addEventListener("pointerup",()=>drag=false);fr.addEventListener("pointercancel",()=>drag=false);
fr.addEventListener("keydown",e=>{if(e.key==="ArrowRight"){e.preventDefault();stopAuto();f++;paint()}else if(e.key==="ArrowLeft"){e.preventDefault();stopAuto();f--;paint()}else if(e.key==="Enter"){goProduct(cur)}});
fr.addEventListener("dblclick",()=>goProduct(cur));
document.getElementById("ttSee").addEventListener("click",()=>goProduct(cur));
document.getElementById("ttAdd").addEventListener("click",e=>{cart[cur]=(cart[cur]||0)+1;drawCart();flyTo(e.currentTarget);say("El principio de una obsesión.")});
ids.forEach(load);info();paint();
if(!matchMedia("(prefers-reduced-motion: reduce)").matches){let vis=true;new IntersectionObserver(es=>vis=es[0].isIntersecting).observe(fr);timer=setInterval(()=>{if(auto&&vis&&!document.hidden){f++;paint()}},140)}
}
'''
rep('/* ===== v20: página de cada producto (#/producto/id) ===== */',JS+'/* ===== v20: página de cada producto (#/producto/id) ===== */')
# en la página de producto: sumar los renders a la galería cuando existan
rep('const GAL=id=>[["De noche",`img/${id}-noche.webp`],["De día",`img/${id}.webp`],["Detalle",`img/${id}-detalle.webp`]];',
    'const RENDERS={aura:1,ajo:1};\nconst GAL=id=>[...(RENDERS[id]?[["Render",`img/render/${id}-on.webp`],["Apagada",`img/render/${id}-off.webp`]]:[]),["De noche",`img/${id}-noche.webp`],["De día",`img/${id}.webp`],["Detalle",`img/${id}-detalle.webp`]];')
rep('.pp-th{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}','.pp-th{display:grid;grid-template-columns:repeat(auto-fill,minmax(70px,1fr));gap:8px}')
open('/home/claude/nita/v23/index.html','w').write(t)
print('ok',len(t))
