t=open('/home/claude/nita/v21/index.html').read()
def rep(old,new,count=1):
    global t
    assert old in t, old[:90]
    t=t.replace(old,new,count)
def cut(a_mark,b_mark,new=""):
    global t
    a=t.index(a_mark);b=t.index(b_mark)
    t=t[:a]+new+t[b:]
# quitar el riel (HTML, CSS, JS)
cut('  <div class="rail" id="rail">','  <button class="switch" id="sw"')
cut('/* ===== v21: riel de lámparas en el banner ===== */','.st-off{background')
cut('/* ===== v21: riel de lámparas (arrastrar, inercia, balanceo y dar vuelta) ===== */','/* ===== v20: página de cada producto (#/producto/id) ===== */')

HTML='''  <div class="v3" id="v3">
    <div class="v3-stage" id="v3Stage" tabindex="0" aria-label="Vista 360° de la lámpara: arrastrá para girarla">
      <img class="v3-fb" id="v3Fb" src="img/amante-noche.webp" alt="">
      <span class="v3-hint" id="v3Hint" aria-hidden="true">↻ arrastrá para girar 360°</span>
    </div>
    <div class="v3-info">
      <div class="v3-name"><b id="v3Name">Amante Roja</b><span id="v3Price"></span></div>
      <div class="v3-bar">
        <button class="v3-btn" id="v3Prev" aria-label="Lámpara anterior">‹</button>
        <div class="v3-dots" id="v3Dots" role="group" aria-label="Elegir lámpara"></div>
        <button class="v3-btn" id="v3Next" aria-label="Lámpara siguiente">›</button>
      </div>
      <div class="v3-acts"><button class="v3-chip" id="v3Light" aria-pressed="true"><i></i>prendida</button><button class="v3-chip" id="v3See">ver fotos y detalles</button><button class="v3-chip red" id="v3Add">agregar</button></div>
      <p class="v3-note" id="v3Note">Vista 3D aproximada mientras cargamos los modelos originales.</p>
    </div>
  </div>
'''
rep('  <button class="switch" id="sw"',HTML+'  <button class="switch" id="sw"')
CSS=r'''
/* ===== v22: vista 360° de las lámparas en el banner ===== */
.desk .fiaca,.desk>.win,.desk .restore{display:none!important}
.desk .switch{z-index:6!important}
.v3{position:absolute;z-index:4;left:42%;right:max(3vw,12px);top:5%;bottom:4%;display:grid;grid-template-rows:minmax(0,1fr) auto}
.v3-stage{position:relative;min-height:0;cursor:grab;touch-action:pan-y;outline:none;border-radius:24px}
.v3-stage:active{cursor:grabbing}
.v3-stage:focus-visible{outline:3px solid var(--rojo);outline-offset:4px}
.v3-stage canvas{position:absolute;inset:0;width:100%!important;height:100%!important;display:block}
.v3-fb{position:absolute;left:50%;top:50%;height:86%;aspect-ratio:3/4;transform:translate(-50%,-50%);object-fit:cover;border-radius:999px 999px 18px 18px;border:2.5px solid var(--ink);box-shadow:0 20px 50px -20px #1b141699;transition:opacity .4s}
.v3.ready .v3-fb{opacity:0;pointer-events:none}
.v3-hint{position:absolute;left:50%;bottom:6px;transform:translateX(-50%);font:16px VT323,monospace;background:#fffc;border:1.5px solid var(--ink);border-radius:99px;padding:3px 12px 1px;white-space:nowrap;transition:opacity .5s;pointer-events:none}
.v3.used .v3-hint{opacity:0}
.v3-info{display:grid;gap:10px;justify-items:center;text-align:center;padding-top:8px}
.v3-name{display:flex;align-items:baseline;gap:12px;flex-wrap:wrap;justify-content:center}
.v3-name b{font:400 clamp(32px,3.4vw,48px)/.9 var(--banner);color:#fff;text-shadow:0 3px 0 var(--rojo)}
.v3-name span{font:800 20px "DM Sans";background:var(--crema);border:1.5px solid var(--ink);border-radius:99px;padding:2px 12px}
.v3-name s{opacity:.5;font-weight:400;font-size:15px;margin-right:6px}
.v3-bar{display:flex;align-items:center;gap:10px}
.v3-btn{width:44px;height:44px;border-radius:50%;border:1.5px solid var(--ink);background:#fffd;font-size:22px;line-height:1;display:grid;place-items:center}
.v3-dots{display:flex;gap:6px}
.v3-dots button{width:34px;height:34px;border-radius:50%;padding:0;border:2px solid transparent;overflow:hidden;background:#fff;transition:transform .2s,border-color .2s}
.v3-dots button img{width:100%;height:100%;object-fit:cover}
.v3-dots button[aria-current=true]{border-color:var(--rojo);transform:scale(1.18)}
.v3-acts{display:flex;gap:8px;flex-wrap:wrap;justify-content:center}
.v3-chip{display:inline-flex;align-items:center;gap:8px;min-height:40px;padding:0 16px;border-radius:99px;border:1.5px solid var(--ink);background:#fffd;font-family:var(--titulo);font-size:14px}
.v3-chip.red{background:var(--rojo);color:#fff;border-color:var(--rojo)}
.v3-chip i{width:12px;height:12px;border-radius:50%;background:#999;transition:background .3s,box-shadow .3s}
.v3-chip[aria-pressed=true] i{background:#ffd66b;box-shadow:0 0 10px 3px #ffd66b}
.v3-note{margin:0;font-size:12px;color:#fff;opacity:.85;text-shadow:0 1px 4px #0006}
.desk.off .v3-btn,.desk.off .v3-chip:not(.red),.desk.off .v3-hint{background:#1b1416;color:#fff;border-color:#fff6}
@media(max-width:860px){.v3{left:0;right:0;top:auto;bottom:92px;height:560px;padding:0 12px}}
@media(max-width:600px){.desk{min-height:860px!important}.v3{height:540px;bottom:84px}.v3-dots button{width:30px;height:30px}.v3-chip{padding:0 12px;font-size:13px}}
'''
rep('.st-off{background',CSS+'.st-off{background')
# exponer lo que necesita el módulo 3D
rep('renderRoute();\n','''renderRoute();
window.NITA={P,LINE,go:id=>goProduct(id),add:(id,el)=>{cart[id]=(cart[id]||0)+1;drawCart();if(el)flyTo(el);say("El principio de una obsesión.")},ars};
/* si el 3D no carga (sin WebGL o sin internet), el banner muestra las fotos con los mismos botones */
setTimeout(()=>{const v=document.getElementById("v3");if(!v||v.classList.contains("ready"))return;const O=["amante","fiaca","aura","rigatoni","esc","ajo","ruido"];let i=0;
 const dots=document.getElementById("v3Dots");dots.innerHTML=O.map((id,k)=>`<button aria-label="${P.find(x=>x.id===id).n}" aria-current="${k===0}"><img src="img/${id}-detalle.webp" alt=""></button>`).join("");
 document.getElementById("v3Hint").textContent="tocá las flechas para ver más";document.getElementById("v3Note").textContent="";document.getElementById("v3Light").hidden=true;
 const sh=k=>{i=(k+O.length)%O.length;const p=P.find(x=>x.id===O[i]);document.getElementById("v3Fb").src=`img/${O[i]}-noche.webp`;document.getElementById("v3Name").textContent=p.n.replace("Lámpara ","");document.getElementById("v3Price").innerHTML=(p.was?`<s>${ars(p.was)}</s>`:"")+ars(p.p);[...dots.children].forEach((b,j)=>b.setAttribute("aria-current",j===i))};
 dots.addEventListener("click",e=>{const b=e.target.closest("button");if(b)sh([...dots.children].indexOf(b))});
 document.getElementById("v3Prev").addEventListener("click",()=>sh(i-1));document.getElementById("v3Next").addEventListener("click",()=>sh(i+1));
 document.getElementById("v3See").addEventListener("click",()=>goProduct(O[i]));document.getElementById("v3Add").addEventListener("click",e=>NITA.add(O[i],e.currentTarget));sh(0)},6000);
''')
MOD=open('/home/claude/nita/build/v22_module.js').read()
IMPORTMAP='''<script type="importmap">{"imports":{"three":"https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.js","three/addons/":"https://cdn.jsdelivr.net/npm/three@0.160.0/examples/jsm/"}}</script>
<script type="module">
'''+MOD+'''
</script>
</body>'''
rep('</body>',IMPORTMAP)
open('/home/claude/nita/v22/index.html','w').write(t)
print('ok',len(t))
