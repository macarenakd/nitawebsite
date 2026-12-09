import re
src=open('/home/claude/nita/v19/index.html').read()
t=src
def rep(old,new,count=1):
    global t
    assert old in t, old[:80]
    t=t.replace(old,new,count)

# ---------- CSS ----------
CSS=r'''
/* ===== v20: banner estrella ===== */
.star{position:relative;overflow:hidden;background:var(--crema);padding:clamp(20px,4vw,56px) max(5vw,16px) clamp(40px,6vw,80px)}
.star::before{content:"";position:absolute;right:-10%;top:-20%;width:min(820px,90vw);aspect-ratio:1;border-radius:50%;background:radial-gradient(circle,#F5B3DD 0 45%,#f8d3e8 62%,transparent 70%);opacity:.75;pointer-events:none}
.star-g{position:relative;max-width:1240px;margin:0 auto;display:grid;gap:clamp(22px,4vw,56px);align-items:center}
.star-copy{display:grid;gap:16px;align-content:center;justify-items:start}
.st-kick{display:inline-flex;align-items:center;gap:8px;font:20px/1 VT323,monospace;letter-spacing:.06em;color:var(--rojo);border:1.5px solid var(--rojo);border-radius:99px;padding:6px 14px 4px;transform:rotate(-2deg);background:#fff8}
.st-name{margin:0;font-family:var(--banner);font-size:clamp(64px,9vw,138px);line-height:.82;color:var(--rojo);text-shadow:0 5px 0 var(--rosa)}
.st-line{margin:0;font-family:var(--titulo);font-size:clamp(18px,1.8vw,22px);max-width:26ch}
.st-desc{margin:0;max-width:44ch;opacity:.8}
.st-price{display:flex;align-items:baseline;gap:12px;flex-wrap:wrap}
.st-price b{font:800 clamp(34px,4vw,50px)/1 "DM Sans",sans-serif}
.st-price s{opacity:.55;font-size:18px}
.st-off{background:var(--rojo);color:#fff;font:700 14px "DM Sans";padding:5px 10px;border-radius:99px}
.st-trans{margin:0;font-size:14px}
.st-cta{display:flex;gap:10px;flex-wrap:wrap}
.st-pick{display:flex;gap:10px;flex-wrap:wrap;margin-top:6px}
.st-pick button{display:flex;align-items:center;gap:8px;min-height:48px;padding:4px 14px 4px 4px;border-radius:99px;border:1.5px solid var(--ink);background:#fff;font-family:var(--titulo);font-size:14px;transition:background .2s,color .2s}
.st-pick button img{width:38px;height:38px;border-radius:50%;object-fit:cover}
.st-pick button[aria-pressed=true]{background:var(--ink);color:var(--crema)}
.st-photo{position:relative;justify-self:center;width:min(420px,100%,calc((100svh - 250px)*.75))}
.st-frame{position:relative;aspect-ratio:3/4;border-radius:999px 999px 18px 18px;overflow:hidden;border:3px solid var(--ink);box-shadow:12px 12px 0 var(--rojo);background:#1b1416;cursor:pointer}
.st-frame img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transition:opacity .9s ease,transform 6s ease}
.st-frame img.ph-d{opacity:0}
.star.dia .st-frame img.ph-d{opacity:1}
.star.dia .st-frame img.ph-n{opacity:0}
.st-frame:hover img{transform:scale(1.04)}
.st-seal{position:absolute;right:-14px;top:12%;width:112px;height:112px;border-radius:50%;background:var(--rojo);color:#fff;display:grid;place-items:center;text-align:center;font:400 22px/.9 var(--banner);transform:rotate(12deg);box-shadow:0 6px 0 #8c0d12;animation:sealspin 14s linear infinite;z-index:2}
@keyframes sealspin{50%{transform:rotate(-8deg) scale(1.05)}}
.st-mode{position:absolute;left:50%;bottom:-22px;transform:translateX(-50%);z-index:2;display:flex;background:#fff;border:1.5px solid var(--ink);border-radius:99px;padding:3px}
.st-mode button{min-height:38px;padding:0 16px;border:0;border-radius:99px;background:none;font:16px VT323,monospace;letter-spacing:.04em}
.st-mode button[aria-pressed=true]{background:var(--ink);color:var(--crema)}
@media(min-width:900px){.star-g{grid-template-columns:minmax(0,1.05fr) minmax(0,.95fr)}}
@media(max-width:899px){.st-photo{order:-1;width:min(340px,82vw)}.st-seal{width:88px;height:88px;font-size:18px;right:-8px}}
@media(prefers-reduced-motion:reduce){.st-seal{animation:none}}
.card .art,.card h3{cursor:pointer}
.card h3:hover{color:var(--rojo)}
.card .vbtn{margin-top:8px;min-height:40px;border-radius:99px;border:0;background:none;text-decoration:underline;font-family:var(--titulo);font-size:14px}
/* ===== v20: página de producto ===== */
.pp{position:fixed;inset:0;z-index:70;background:var(--crema);overflow-y:auto;overscroll-behavior:contain;transform:translateY(100%);visibility:hidden;transition:transform .55s cubic-bezier(.2,.8,.2,1),visibility .55s}
.pp.open{transform:none;visibility:visible}
.pp-bar{position:sticky;top:0;z-index:3;display:flex;align-items:center;gap:12px;padding:12px max(5vw,16px);background:color-mix(in srgb,var(--crema) 92%,transparent);backdrop-filter:blur(10px);border-bottom:1.5px solid var(--ink)}
.pp-bar .back{display:inline-flex;align-items:center;gap:8px;min-height:44px;padding:0 16px;border:1.5px solid var(--ink);border-radius:99px;background:#fff;font-family:var(--titulo);font-size:14px}
.pp-bar .crumb{font-size:13px;opacity:.7;margin-right:auto;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.pp-bar .cartbtn{position:relative}
.pp-in{max-width:1240px;margin:0 auto;padding:clamp(20px,4vw,48px) max(5vw,16px) 80px;display:grid;gap:clamp(24px,4vw,56px)}
@media(min-width:900px){.pp-in{grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr);align-items:start}.pp-gal{position:sticky;top:90px}}
.pp-gal{display:grid;gap:12px}
.pp-main{position:relative;aspect-ratio:3/4;border-radius:18px;overflow:hidden;border:2px solid var(--ink);background:#1b1416}
.pp-main img{width:100%;height:100%;object-fit:cover;transition:opacity .35s}
.pp-main .lbl{position:absolute;left:12px;top:12px;font:18px VT323,monospace;background:var(--crema);border:1.5px solid var(--ink);border-radius:99px;padding:2px 12px}
.pp-main .nav{position:absolute;top:50%;transform:translateY(-50%);width:46px;height:46px;border-radius:50%;border:1.5px solid var(--ink);background:#fffd;font-size:20px;display:grid;place-items:center}
.pp-main .prev{left:10px}.pp-main .next{right:10px}
.pp-th{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}
.pp-th button{padding:0;border:2px solid transparent;border-radius:12px;overflow:hidden;background:none;aspect-ratio:3/4;position:relative}
.pp-th button[aria-current=true]{border-color:var(--rojo)}
.pp-th img{width:100%;height:100%;object-fit:cover}
.pp-th span{position:absolute;left:6px;bottom:6px;font:15px VT323,monospace;background:var(--crema);border-radius:99px;padding:0 8px}
.pp-info{display:grid;gap:16px}
.pp-info .badge{position:static;justify-self:start}
.pp-name{margin:0;font-family:var(--banner);font-size:clamp(52px,6.4vw,96px);line-height:.84;color:var(--ink)}
.pp-line{margin:0;font-family:var(--titulo);font-size:20px;color:var(--rojo)}
.pp-price{display:flex;align-items:baseline;gap:12px;flex-wrap:wrap}
.pp-price b{font:800 clamp(34px,4vw,46px)/1 "DM Sans",sans-serif}
.pp-price s{opacity:.55}
.pp-buy{display:flex;gap:10px;flex-wrap:wrap;align-items:center}
.qty2{display:inline-flex;align-items:center;border:1.5px solid var(--ink);border-radius:99px;background:#fff}
.qty2 button{width:44px;height:44px;border:0;background:none;font-size:20px}
.qty2 span{min-width:26px;text-align:center;font-weight:800}
.pp-sec{border-top:1.5px solid var(--ink);padding-top:14px}
.pp-sec h3{font-size:20px;margin:0 0 10px}
.pp-spec{margin:0;display:grid}
.pp-spec div{display:grid;grid-template-columns:minmax(0,10em) minmax(0,1fr);gap:12px;padding:9px 0;border-bottom:1px dashed #1b141633;font-size:15px}
.pp-spec dt{opacity:.6}
.pp-spec dd{margin:0}
.pp-rel{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
.pp-rel button{border:0;background:none;padding:0;text-align:left;display:grid;gap:6px;font-family:var(--titulo);font-size:14px}
.pp-rel img{width:100%;aspect-ratio:3/4;object-fit:cover;border-radius:12px;border:1.5px solid var(--ink)}
/* ===== v20: cupones en carrito ===== */
.cup{display:grid;gap:8px;margin-top:14px;padding:12px;border:1.5px dashed var(--rojo);border-radius:12px;background:#fff6fa}
.cup .row{display:flex;gap:8px}
.cup input{flex:1;min-height:42px;border:1.5px solid var(--ink);border-radius:99px;padding:0 14px;font:16px "DM Sans";text-transform:uppercase;background:#fff}
.cup button{min-height:42px;padding:0 16px;border-radius:99px;border:0;background:var(--ink);color:var(--crema);font-family:var(--titulo);font-size:14px}
.cup .msg{font-size:13px;margin:0}
.cup .ok2{color:#167a2f}.cup .bad2{color:var(--rojo)}
.cup .applied{display:flex;justify-content:space-between;align-items:center;gap:8px;font-weight:800}
.cup .applied button{background:none;color:var(--ink);text-decoration:underline;padding:0;min-height:32px;font-family:"DM Sans";font-weight:400}
.sumr{display:flex;justify-content:space-between;margin-top:8px;font-size:15px}
.sumr.disc{color:#167a2f;font-weight:700}
.prize .applied-note{font-size:14px;margin:0}
.pp-bar .back,.st-mode button{white-space:nowrap}
@media(max-width:600px){.pp-bar .crumb{display:none}.pp-bar .back{margin-right:auto}.pp-spec div{grid-template-columns:minmax(0,7em) minmax(0,1fr)}}
'''
rep('</style>\n<script>document.documentElement.classList.add("js")</script>', CSS+'</style>\n<script>document.documentElement.classList.add("js")</script>')

# ---------- HERO ----------
HERO='''<section class="star" id="inicio" aria-labelledby="stName">
  <div class="star-g">
    <div class="star-copy">
      <span class="st-kick">★ Producto estrella</span>
      <h1 class="st-name" id="stName">Amante Roja</h1>
      <p class="st-line" id="stLine"></p>
      <p class="st-desc" id="stDesc"></p>
      <div class="st-price" id="stPrice"></div>
      <p class="st-trans" id="stTrans"></p>
      <div class="st-cta"><button class="pill red mag" id="stAdd">La quiero</button><button class="pill mag" id="stView" style="background:var(--ink)">Ver detalles y fotos</button></div>
      <div class="st-pick" id="stPick" role="group" aria-label="Elegí otra estrella"></div>
    </div>
    <div class="st-photo">
      <div class="st-frame" id="stFrame" role="button" tabindex="0" aria-label="Ver la página del producto"><img class="ph-n" id="stNight" alt=""><img class="ph-d" id="stDay" alt=""></div>
      <div class="st-seal" aria-hidden="true">Ni tan<br>caro</div>
      <div class="st-mode" role="group" aria-label="Ver la foto"><button id="stN" aria-pressed="true">de noche</button><button id="stD" aria-pressed="false">de día</button></div>
    </div>
  </div>
</section>

'''
rep('<header class="desk" id="inicio">', HERO+'<header class="desk" id="escena">')
# el titular del escritorio deja de ser h1 (hay uno solo por página)
rep('<h1 id="h1">Objetos con problemas de protagonismo.</h1>','<h2 id="h1" class="h1x">Objetos con problemas de protagonismo.</h2>')
rep('<p class="small" style="margin-top:22px">Las ilustraciones ocupan el lugar de tus fotos de producto.</p>','')

# ---------- PRODUCT PAGE HTML (antes del drawer) ----------
PP='''<div class="pp" id="pp" role="dialog" aria-modal="true" aria-labelledby="ppName" hidden>
  <div class="pp-bar"><button class="back" id="ppBack">← Volver a la tienda</button><span class="crumb" id="ppCrumb"></span><button class="cartbtn" id="ppCart" aria-label="Abrir carrito"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"><path d="M5 8h14l-1 13H6Z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/></svg><b id="ppCartN"></b></button></div>
  <div class="pp-in" id="ppIn"></div>
</div>
'''
rep('<aside class="drawer win" id="drawer"', PP+'<aside class="drawer win" id="drawer"')
open('/tmp/t_stage1.html','w').write(t)
print("stage1 ok")
t=t.replace('.desk h1','.desk #h1').replace('.desk.off h1','.desk.off #h1')

# ---------- datos de producto ----------
rep('const LINE={','''const INFO={
 fiaca:{tipo:"Lámpara de mesa",luz:"Cálida y acogedora",forma:"Base escultural con forma creativa y pantalla rosada",ideal:"Habitaciones, escritorios y mesas de luz",desc:"Dale un toque divertido y original a tu espacio con esta lámpara de mesa de diseño retro. Su base de forma creativa y pantalla rosada dan una luz cálida y acogedora, perfecta para habitaciones, escritorios y mesas de luz."},
 aura:{tipo:"Lámpara de mesa",luz:"Cálida",forma:"Pantalla esculpida en forma orgánica",ideal:"Dormitorios, livings y escritorios",cuidado:"Material resistente y fácil de limpiar",desc:"Iluminá tus espacios con estilo gracias a esta lámpara de mesa de diseño moderno. Su pantalla esculpida en forma orgánica aporta un toque elegante y contemporáneo, perfecta para dormitorios, livings o escritorios."},
 rigatoni:{tipo:"Lámpara de mesa",luz:"Cálida",forma:"Diseño acanalado, color vibrante y base robusta",ideal:"Dormitorios, livings y escritorios",desc:"Un toque moderno y retro para cualquier espacio. Con luz cálida y base robusta, es perfecta para dormitorios, livings o escritorios. Su diseño acanalado y su color vibrante crean un ambiente acogedor y elegante."},
 esc:{tipo:"Lámpara de mesa",luz:"Cálida y suave",forma:"Tecla Esc de teclado, en versión gigante",ideal:"Oficinas, escritorios y habitaciones modernas",desc:"Iluminá tu espacio con esta lámpara en forma de tecla Esc. Perfecta para oficinas, escritorios y habitaciones modernas, da una luz cálida y suave que crea un ambiente relajado y divertido. Ideal para amantes de la tecnología y el diseño pop."},
 ajo:{tipo:"Lámpara de mesa",luz:"Cálida y acogedora",forma:"Diseño escultural",ideal:"Livings, dormitorios y oficinas",desc:"Un toque artístico y moderno para cualquier espacio. Su diseño escultural da una luz cálida y acogedora, ideal para livings, dormitorios u oficinas. Para quienes decoran con estilo y personalidad."},
 ruido:{tipo:"Lámpara de mesa",luz:"Cálida, ambiental",forma:"Diseño ondulado",ideal:"Livings, dormitorios y oficinas",desc:"Iluminá tu espacio con esta lámpara de mesa de diseño ondulado y luz cálida ambiental. Suma un toque moderno y colorido a cualquier habitación."},
 amante:{tipo:"Lámpara de pie",luz:"Neón cálida",forma:"Estructura delgada y minimalista: entra en cualquier rincón",ideal:"Livings, dormitorios y oficinas",incluye:"Cable de alimentación de diseño a juego",desc:"Amante… porque no es para cualquiera. Transformá cualquier ambiente con esta lámpara de pie de diseño minimalista y luz neón cálida. Su estructura delgada permite ubicarla en cualquier rincón sin recargar el ambiente. Incluye cable de alimentación de diseño a juego."}
};
const GAL=id=>[["De noche",`img/${id}-noche.webp`],["De día",`img/${id}.webp`],["Detalle",`img/${id}-detalle.webp`]];
const LINE={''')

# tarjetas: abrir la página del producto
rep('''grid.innerHTML=L.map((p,i)=>`<article class="card rv" style="transition-delay:${i*70}ms"><div class="art">''','''grid.innerHTML=L.map((p,i)=>`<article class="card rv" style="transition-delay:${i*70}ms"><div class="art" data-open="${p.id}" role="link" tabindex="0" aria-label="Ver ${p.n}">''')
rep('''<div class="cinfo"><div><h3>${p.n}</h3>''','''<div class="cinfo"><div><h3 data-open="${p.id}">${p.n}</h3>''')
rep('''<button class="addb" data-id="${p.id}">agregar al carrito</button></article>`).join("");watch()};''','''<button class="addb" data-id="${p.id}">agregar al carrito</button><button class="vbtn" data-open="${p.id}">ver fotos y detalles</button></article>`).join("");watch()};''')
rep('''grid.addEventListener("click",e=>{const b=e.target.closest("[data-id]");if(!b)return;''','''grid.addEventListener("keydown",e=>{const o=e.target.closest(".art[data-open]");if(o&&(e.key==="Enter"||e.key===" ")){e.preventDefault();goProduct(o.dataset.open)}});
grid.addEventListener("click",e=>{const o=e.target.closest("[data-open]");if(o){goProduct(o.dataset.open);return}const b=e.target.closest("[data-id]");if(!b)return;''')

# ---------- carrito persistente + cupones ----------
rep('const cart={};const FREE=100000;','''const cart={};const FREE=100000;
try{const s=JSON.parse(localStorage.getItem("nitaCart")||"{}");for(const k in s)if(P.some(p=>p.id===k)&&s[k]>0)cart[k]=s[k]}catch(_){}
const saveCart=()=>{try{localStorage.setItem("nitaCart",JSON.stringify(cart))}catch(_){}};
/* Cupones de la tragamonedas.
   Cada premio genera un código único: PREFIJO-DDDRRRFF (DDD = día en que se ganó, RRR = azar, FF = firma).
   La web solo acepta códigos con firma válida, sin vencer (7 días) y que no se hayan usado en este navegador.
   Para validarlos de verdad del lado de NITA (que nadie los invente o los reuse en otro dispositivo) hace falta
   un sistema de pedidos: ver notas de publicación. */
const COUPONS={AMANTE15:{pct:15,label:"15% OFF en toda la compra"},PRENDE5:{pct:5,label:"5% OFF extra"},ENVIOGRATIS:{ship:true,label:"Envío gratis sin mínimo"}};
const CSALT="nita·ni-tan-caro·2026";const CDAYS=7;const D0=Date.UTC(2026,0,1);
const today=()=>Math.floor((Date.now()-D0)/864e5);
const b36=(n,l)=>n.toString(36).toUpperCase().padStart(l,"0").slice(-l);
const csig=s=>{let h=2166136261;for(const c of s+CSALT){h^=c.charCodeAt(0);h=Math.imul(h,16777619)>>>0}return b36(h%1296,2)};
const makeCode=prefix=>{const body=b36(today(),3)+b36(Math.floor(Math.random()*46656),3);return `${prefix}-${body}${csig(prefix+body)}`};
const usedCodes=()=>{try{return JSON.parse(localStorage.getItem("nitaUsados")||"[]")}catch(_){return []}};
const checkCode=raw=>{const c=String(raw||"").trim().toUpperCase().replace(/\\s+/g,"");const m=c.match(/^([A-Z0-9]+)-([0-9A-Z]{6})([0-9A-Z]{2})$/);
 if(!m||!COUPONS[m[1]])return {ok:false,why:"Ese código no existe. El buen gusto sí, igual."};
 if(csig(m[1]+m[2])!==m[3])return {ok:false,why:"Ese código no es válido."};
 const age=today()-parseInt(m[2].slice(0,3),36);if(age<0||age>CDAYS)return {ok:false,why:"Ese código venció. Los premios también tienen fecha de vencimiento."};
 if(usedCodes().includes(c))return {ok:false,why:"Ese código ya se usó en una compra."};
 return {ok:true,code:c,...COUPONS[m[1]]}};
let coupon=null;try{const s=localStorage.getItem("nitaCupon");if(s){const r=checkCode(s);if(r.ok)coupon=r}}catch(_){}
const setCoupon=c=>{coupon=c;try{c?localStorage.setItem("nitaCupon",c.code):localStorage.removeItem("nitaCupon")}catch(_){}};
const totals=()=>{const sub=Object.entries(cart).reduce((s,[id,q])=>s+P.find(x=>x.id===id).p*q,0);const disc=coupon&&coupon.pct?Math.round(sub*coupon.pct/100):0;const tot=sub-disc;const shipFree=(coupon&&coupon.ship)||sub>=FREE;return {sub,disc,tot,shipFree}};''')
# cartText con total y cupón
rep('''const cartText=()=>{const L=Object.entries(cart).map(([id,q])=>{const p=P.find(x=>x.id===id);return `${q} x ${p.n} (AR${ars(p.p*q)})`});const t=Object.entries(cart).reduce((s,[id,q])=>s+P.find(x=>x.id===id).p*q,0);return {L,t}};''',
'''const cartText=()=>{const L=Object.entries(cart).map(([id,q])=>{const p=P.find(x=>x.id===id);return `${q} x ${p.n} (AR${ars(p.p*q)})`});const t=totals().sub;return {L,t}};''')
# drawCart: reemplazar el cuerpo del resumen
old_tail='''`<div class="tot"><span>Total</span><span>AR${ars(t)}</span></div><p class="small" style="margin:10px 0 0">Estamos a un mensaje de mejorar tu casa.</p><p class="small" style="margin:4px 0 0">Pagando por transferencia: <b>AR${ars(Math.round(t*.9))}</b> (10% off).</p>`;
 checkout.href=`https://wa.me/${WA}?text=${encodeURIComponent("Hola NITA. Quiero comprar:\\n"+L.join("\\n")+`\\nTotal: AR${ars(t)}`)}`};'''
new_tail='''cupHTML()+`<div class="sumr"><span>Subtotal</span><span>AR${ars(T.sub)}</span></div>${T.disc?`<div class="sumr disc"><span>Descuento ${coupon.pct}% (${coupon.code})</span><span>−AR${ars(T.disc)}</span></div>`:""}<div class="sumr"><span>Envío</span><span>${T.shipFree?"Gratis en AMBA":"A coordinar"}</span></div><div class="tot"><span>Total</span><span>AR${ars(T.tot)}</span></div><p class="small" style="margin:10px 0 0">Estamos a un mensaje de mejorar tu casa.</p><p class="small" style="margin:4px 0 0">Pagando por transferencia: <b>AR${ars(Math.round(T.tot*.9))}</b> (10% off adicional).</p>`;
 bindCup();
 checkout.href=`https://wa.me/${WA}?text=${encodeURIComponent("Hola NITA. Quiero comprar:\\n"+L.join("\\n")+`\\nSubtotal: AR${ars(T.sub)}`+(coupon?`\\nCupón: ${coupon.code} (${coupon.label})`:"")+(T.disc?`\\nDescuento: -AR${ars(T.disc)}`:"")+`\\nEnvío: ${T.shipFree?"gratis en AMBA":"a coordinar"}`+`\\nTotal: AR${ars(T.tot)}`+`\\nPor transferencia: AR${ars(Math.round(T.tot*.9))}`)}`};
const cupHTML=()=>coupon?`<div class="cup"><div class="applied"><span>🎟 ${coupon.code} · ${coupon.label}</span><button id="cupRm">quitar</button></div><p class="msg ok2">Aplicado. ${coupon.pct?"Ya está descontado del total.":"El envío en AMBA no te cuesta nada."}</p></div>`:`<div class="cup"><label for="cupIn" class="msg"><b>¿Tenés un código de descuento?</b></label><div class="row"><input id="cupIn" placeholder="Ej.: PRENDE5-…" autocomplete="off" spellcheck="false"><button id="cupGo">Aplicar</button></div><p class="msg" id="cupMsg" aria-live="polite"></p></div>`;
const bindCup=()=>{const rm=document.getElementById("cupRm");if(rm)rm.addEventListener("click",()=>{setCoupon(null);drawCart();say("Cupón quitado.")});
 const go=document.getElementById("cupGo"),inp=document.getElementById("cupIn");if(!go)return;
 const apply=()=>{const r=checkCode(inp.value);if(!r.ok){const m=document.getElementById("cupMsg");m.textContent=r.why;m.className="msg bad2";return}setCoupon(r);drawCart();say("Descuento aplicado. El universo financia tus caprichos.")};
 go.addEventListener("click",apply);inp.addEventListener("keydown",e=>{if(e.key==="Enter")apply()})};'''
rep(old_tail,new_tail)
rep('''const drawCart=()=>{const {L,t}=cartText();const n=Object.values(cart).reduce((a,b)=>a+b,0);cartn.textContent=n||"";''','''const drawCart=()=>{saveCart();const {L,t}=cartText();const T=totals();const n=Object.values(cart).reduce((a,b)=>a+b,0);cartn.textContent=n||"";const ppn=document.getElementById("ppCartN");if(ppn)ppn.textContent=n||"";''')
rep('''<div class="bar cbar"><i style="width:${Math.min(100,t/FREE*100)}%"></i></div>`+''','''<div class="bar cbar"><i style="width:${T.shipFree?100:Math.min(100,t/FREE*100)}%"></i></div>`+''')
rep('''${falta>0?`Te faltan''','''${coupon&&coupon.ship?`Tu cupón te regala el envío en AMBA.`:falta>0?`Te faltan''')
# al confirmar, el cupón queda usado
rep('cartbtn.addEventListener("click",()=>open(true));','''cartbtn.addEventListener("click",()=>open(true));
checkout.addEventListener("click",()=>{if(!coupon)return;try{const u=usedCodes();u.push(coupon.code);localStorage.setItem("nitaUsados",JSON.stringify(u.slice(-50)))}catch(_){}setTimeout(()=>{setCoupon(null);drawCart()},800)});''')
open('/tmp/t_stage2.html','w').write(t)
print("stage2 ok")
# ---------- tragamonedas: código real, aplicado solo; tiradas diarias ----------
rep('''let tries=3;try{const v=localStorage.getItem("nitaTries");if(v!==null)tries=+v}catch(_){}''','''const TKEY="nitaTiradas-"+new Date().toLocaleDateString("es-AR");let tries=3;try{const v=localStorage.getItem(TKEY);if(v!==null)tries=+v}catch(_){}''')
rep('''tries--;try{localStorage.setItem("nitaTries",tries)}catch(_){}''','''tries--;try{localStorage.setItem(TKEY,tries)}catch(_){}''')
rep('''if(tries<=0&&!prizeEl.classList.contains("show"))screen.innerHTML="Hasta acá llegó el azar por hoy."''','''if(tries<=0&&!prizeEl.classList.contains("show"))screen.innerHTML="Hasta acá llegó el azar por hoy. Volvé mañana."''')
old_prize='''  const msg=`Hola NITA. Gané en la tragamonedas: ${pz.p}. Mi código es ${pz.code}.`;
  prizeEl.innerHTML=`<span>Tu código:</span><code>${pz.code}</code><div style="display:flex;gap:8px;flex-wrap:wrap"><a class="pill red" href="https://wa.me/${WA}?text=${encodeURIComponent(msg)}">reclamar por WhatsApp</a><button class="ok" id="cpc">Copiar código</button></div>`;prizeEl.classList.add("show");
  document.getElementById("cpc").addEventListener("click",async e=>{try{await navigator.clipboard.writeText(pz.code);e.target.textContent="¡Copiado!"}catch(_){e.target.textContent=pz.code}})'''
new_prize='''  const code=makeCode(pz.code),won=checkCode(code);
  const better=!coupon||(won.pct||0)>(coupon.pct||0)||(!coupon.pct&&!coupon.ship);
  if(better)setCoupon(won);drawCart();
  prizeEl.innerHTML=`<span>Tu código (vale ${CDAYS} días, una compra):</span><code>${code}</code><p class="applied-note">${better?(won.ship?"Ya está aplicado en tu carrito: el envío en AMBA te sale gratis.":"Ya está aplicado en tu carrito: se descuenta antes de pagar."):"Guardalo: ya tenés un cupón mejor aplicado."}</p><div style="display:flex;gap:8px;flex-wrap:wrap"><button class="pill red" id="goCart">ver mi carrito</button><button class="ok" id="cpc">Copiar código</button></div>`;prizeEl.classList.add("show");
  document.getElementById("goCart").addEventListener("click",()=>open(true));
  document.getElementById("cpc").addEventListener("click",async e=>{try{await navigator.clipboard.writeText(code);e.target.textContent="¡Copiado!"}catch(_){e.target.textContent=code}})'''
rep(old_prize,new_prize)
rep('Tres tiradas por visita; si ganás, te llevás un código para reclamarlo por WhatsApp.','Tres tiradas por día. Si ganás, el descuento se aplica solo en tu carrito y se descuenta antes de pagar.')
rep('<p class="small" style="margin-top:12px">Premios de ejemplo: los cambiamos por los que quieras ofrecer.</p>','<p class="small" style="margin-top:12px">Cada código vale 7 días y una sola compra. Un cupón por pedido.</p>')

# ---------- JS: estrella + página de producto (al final del script principal) ----------
JS=r'''
/* ===== v20: banner con producto estrella ===== */
const STARS=["amante","fiaca","esc"];let star="amante";
const stEl=document.querySelector(".star");
const pctOff=p=>p.was?Math.round((1-p.p/p.was)*100):0;
const drawStar=()=>{const p=P.find(x=>x.id===star),I=INFO[star];
 document.getElementById("stName").textContent=p.n.replace("Lámpara ","");
 document.getElementById("stLine").textContent=LINE[star]||"";
 document.getElementById("stDesc").textContent=`${I.tipo} · luz ${I.luz.toLowerCase()}. ${I.forma}.`;
 document.getElementById("stPrice").innerHTML=`<b>AR${ars(p.p)}</b>${p.was?`<s>AR${ars(p.was)}</s><span class="st-off">−${pctOff(p)}%</span>`:""}`;
 document.getElementById("stTrans").innerHTML=`Por transferencia: <b>AR${ars(Math.round(p.p*.9))}</b>${p.p>=FREE?" · envío gratis en AMBA":""}`;
 const n=document.getElementById("stNight"),d=document.getElementById("stDay");n.src=`img/${star}-noche.webp`;d.src=`img/${star}.webp`;n.alt=`${p.n} encendida, de noche`;d.alt=`${p.n} de día`;
 document.getElementById("stPick").innerHTML=STARS.map(id=>{const q=P.find(x=>x.id===id);return `<button data-star="${id}" aria-pressed="${id===star}"><img src="img/${id}-detalle.webp" alt="">${q.n.replace("Lámpara ","")}</button>`}).join("")};
document.getElementById("stPick").addEventListener("click",e=>{const b=e.target.closest("[data-star]");if(!b)return;star=b.dataset.star;drawStar()});
const stMode=day=>{stEl.classList.toggle("dia",day);document.getElementById("stD").setAttribute("aria-pressed",day);document.getElementById("stN").setAttribute("aria-pressed",!day)};
document.getElementById("stD").addEventListener("click",()=>stMode(true));document.getElementById("stN").addEventListener("click",()=>stMode(false));
document.getElementById("stAdd").addEventListener("click",e=>{cart[star]=(cart[star]||0)+1;drawCart();flyTo(e.currentTarget);say("El principio de una obsesión.")});
document.getElementById("stView").addEventListener("click",()=>goProduct(star));
const stFrame=document.getElementById("stFrame");stFrame.addEventListener("click",()=>goProduct(star));stFrame.addEventListener("keydown",e=>{if(e.key==="Enter"||e.key===" "){e.preventDefault();goProduct(star)}});
drawStar();

/* ===== v20: página de cada producto (#/producto/id) ===== */
const pp=document.getElementById("pp"),ppIn=document.getElementById("ppIn");let ppReturn=null,ppPushed=false;
const goProduct=id=>{if(!P.some(p=>p.id===id))return;ppReturn=document.activeElement;if(location.hash!=="#/producto/"+id){ppPushed=true;location.hash="/producto/"+id}else renderRoute()};
const closeProduct=()=>{if(ppPushed){ppPushed=false;history.back()}else{history.replaceState(null,"",location.pathname+location.search+"#tienda");renderRoute()}};
const specRows=I=>[["Tipo",I.tipo],["Luz",I.luz],["Diseño",I.forma],["Ideal para",I.ideal],["Incluye",I.incluye],["Cuidados",I.cuidado]].filter(r=>r[1]).map(([k,v])=>`<div><dt>${k}</dt><dd>${esc(v)}</dd></div>`).join("");
const showProduct=id=>{const p=P.find(x=>x.id===id),I=INFO[id],G=GAL(id);let gi=0,qty=1;
 const rel=P.filter(x=>x.id!==id).sort((a,b)=>Math.abs(a.p-p.p)-Math.abs(b.p-p.p)).slice(0,3);
 document.getElementById("ppCrumb").textContent=`Tienda / Lámparas / ${p.n}`;
 ppIn.innerHTML=`<div class="pp-gal"><div class="pp-main"><img id="ppImg" src="${G[0][1]}" alt="${esc(p.n)}: ${G[0][0].toLowerCase()}"><span class="lbl" id="ppLbl">${G[0][0]}</span><button class="nav prev" id="ppPrev" aria-label="Foto anterior">‹</button><button class="nav next" id="ppNext" aria-label="Foto siguiente">›</button></div>
  <div class="pp-th">${G.map((g,i)=>`<button data-g="${i}" aria-current="${i===0}" aria-label="Ver foto: ${g[0]}"><img src="${g[1]}" alt="" loading="lazy"><span>${g[0]}</span></button>`).join("")}</div></div>
 <div class="pp-info">${p.b?`<span class="badge">${p.b}</span>`:""}<h2 class="pp-name" id="ppName">${esc(p.n.replace("Lámpara ",""))}</h2><p class="pp-line">${esc(LINE[id]||"")}</p>
  <div class="pp-price"><b>AR${ars(p.p)}</b>${p.was?`<s>AR${ars(p.was)}</s><span class="st-off">−${pctOff(p)}%</span>`:""}</div>
  <p class="small" style="opacity:.85;margin:0">Por transferencia: <b>AR${ars(Math.round(p.p*.9))}</b> · ${p.p>=FREE?"Envío gratis en AMBA":"Envío gratis en AMBA desde AR$100.000"}${coupon&&coupon.pct?` · Tu cupón ${coupon.pct}% se aplica en el carrito`:""}</p>
  <div class="pp-buy"><span class="qty2"><button id="ppM" aria-label="Uno menos">−</button><span id="ppQ">1</span><button id="ppP" aria-label="Uno más">+</button></span><button class="pill red" id="ppAdd">agregar al carrito</button><a class="pill" style="background:var(--ink)" href="https://wa.me/${WA}?text=${encodeURIComponent("Hola NITA. Quiero consultar por la "+p.n+".")}">consultar</a></div>
  <div class="pp-sec"><h3>Descripción</h3><p style="margin:0">${esc(I.desc)}</p></div>
  <div class="pp-sec"><h3>Características</h3><dl class="pp-spec">${specRows(I)}<div><dt>Medidas</dt><dd><a href="https://wa.me/${WA}?text=${encodeURIComponent("Hola NITA. ¿Me pasan las medidas de la "+p.n+"?")}">Consultanos por WhatsApp</a></dd></div></dl></div>
  <div class="pp-sec"><h3>Envío, pago y cambios</h3><dl class="pp-spec"><div><dt>Envío</dt><dd>Buenos Aires: 24 a 48 hs hábiles. Resto del país: 3 a 5 días. Gratis en AMBA desde AR$100.000.</dd></div><div><dt>Retiro</dt><dd>Sin costo en nuestro depósito de Pilar.</dd></div><div><dt>Pago</dt><dd>Tarjetas y plataformas digitales. 10% off por transferencia.</dd></div><div><dt>Cambios</dt><dd>Si llega con alguna falla, tenés 10 días desde la entrega para avisarnos.</dd></div></dl></div>
  <div class="pp-sec"><h3>También te puede gustar</h3><div class="pp-rel">${rel.map(r=>`<button data-rel="${r.id}"><img src="img/${r.id}-noche.webp" alt="" loading="lazy">${esc(r.n.replace("Lámpara ",""))}<span style="font-family:'DM Sans';font-weight:800">AR${ars(r.p)}</span></button>`).join("")}</div></div>
 </div>`;
 const setG=i=>{gi=(i+G.length)%G.length;const im=document.getElementById("ppImg");im.style.opacity=0;setTimeout(()=>{im.src=G[gi][1];im.alt=`${p.n}: ${G[gi][0].toLowerCase()}`;im.style.opacity=1},150);document.getElementById("ppLbl").textContent=G[gi][0];ppIn.querySelectorAll(".pp-th button").forEach((b,j)=>b.setAttribute("aria-current",j===gi))};
 ppIn.querySelector(".pp-th").addEventListener("click",e=>{const b=e.target.closest("[data-g]");if(b)setG(+b.dataset.g)});
 document.getElementById("ppPrev").addEventListener("click",()=>setG(gi-1));document.getElementById("ppNext").addEventListener("click",()=>setG(gi+1));
 let sx=null;const main=ppIn.querySelector(".pp-main");main.addEventListener("pointerdown",e=>{sx=e.clientX});main.addEventListener("pointerup",e=>{if(sx!==null&&Math.abs(e.clientX-sx)>40)setG(gi+(e.clientX<sx?1:-1));sx=null});
 document.getElementById("ppM").addEventListener("click",()=>{qty=Math.max(1,qty-1);document.getElementById("ppQ").textContent=qty});
 document.getElementById("ppP").addEventListener("click",()=>{qty=Math.min(20,qty+1);document.getElementById("ppQ").textContent=qty});
 document.getElementById("ppAdd").addEventListener("click",e=>{cart[id]=(cart[id]||0)+qty;drawCart();flyTo(e.currentTarget);say(qty>1?`${qty} unidades. Esto ya es amor.`:"Objeto emocionalmente indispensable.")});
 ppIn.querySelectorAll("[data-rel]").forEach(b=>b.addEventListener("click",()=>goProduct(b.dataset.rel)));
 document.title=`${p.n} · NITA`;pp.scrollTop=0};
const renderRoute=()=>{const m=location.hash.match(/^#\/producto\/([a-z]+)$/);
 if(m&&P.some(p=>p.id===m[1])){showProduct(m[1]);pp.hidden=false;requestAnimationFrame(()=>pp.classList.add("open"));document.body.style.overflow="hidden";setTimeout(()=>document.getElementById("ppBack").focus(),60)}
 else if(!pp.hidden){pp.classList.remove("open");document.body.style.overflow="";document.title="NITA · Ni tan caro";setTimeout(()=>{if(!pp.classList.contains("open"))pp.hidden=true},560);if(ppReturn&&document.contains(ppReturn))ppReturn.focus({preventScroll:true})}};
addEventListener("hashchange",renderRoute);
document.getElementById("ppBack").addEventListener("click",closeProduct);
document.getElementById("ppCart").addEventListener("click",()=>open(true));
addEventListener("keydown",e=>{if(e.key==="Escape"&&!pp.hidden&&!drawer.classList.contains("open"))closeProduct()});
renderRoute();
'''
# insertar antes de "/* FAQ */" no sirve (goProduct se usa antes, pero sólo dentro de eventos): lo agrego tras drawCart();
rep('''addEventListener("keydown",e=>{if(e.key==="Escape")open(false)});
drawCart();''','''addEventListener("keydown",e=>{if(e.key==="Escape")open(false)});
drawCart();'''+JS)
# el drawer y la página: el carrito debe quedar encima de la página de producto
CSS2='.drawer{z-index:80!important}.scrim{z-index:75!important}\n'
rep('</style>\n<script>document.documentElement.classList.add("js")</script>',CSS2+'</style>\n<script>document.documentElement.classList.add("js")</script>')
# meta descripción
rep('<title>NITA · Ni tan caro</title>','<title>NITA · Ni tan caro</title>\n<meta name="description" content="NITA: lámparas y objetos de diseño con problemas de protagonismo. Envío gratis en AMBA desde $100.000 y 10% off por transferencia.">')
rep('if(!n){body.innerHTML=`<p class="px" style="font-size:26px">El carrito está vacío.</p><p>Tanto buen gusto y tan pocas decisiones.</p>`;','if(!n){body.innerHTML=`<p class="px" style="font-size:26px">El carrito está vacío.</p><p>Tanto buen gusto y tan pocas decisiones.</p>${coupon?`<div class="cup"><p class="msg ok2"><b>🎟 Tenés un cupón listo: ${coupon.code}</b><br>${coupon.label}. Se aplica solo cuando agregues algo.</p></div>`:""}`;')
rep('const desk=document.getElementById("inicio")','const desk=document.getElementById("escena")')
open('/home/claude/nita/v20/index.html','w').write(t)
print("v20 written",len(t))
