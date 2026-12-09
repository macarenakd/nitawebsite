/* ===== v22: lámparas en 360° (three.js) =====
   Cada lámpara se arma con una forma 3D aproximada. Cuando estén los archivos STL originales,
   se cargan solos: poné la ruta en STL[id] (por ejemplo "modelos/fiaca.stl") y la web usa el modelo real. */
import * as THREE from "three";
import { OrbitControls } from "three/addons/controls/OrbitControls.js";
import { STLLoader } from "three/addons/loaders/STLLoader.js";

const STL = { /* fiaca:"modelos/fiaca.stl", amante:"modelos/amante.stl", ... */ };
const STL_COLOR = { fiaca:"#f7b8cb", amante:"#c8161d", aura:"#f4efe6", rigatoni:"#ff9a52", esc:"#f6f1e8", ajo:"#f1e9f7", ruido:"#ffd84a" };

const N = window.NITA; if (!N) throw new Error("NITA no disponible");
const box = document.getElementById("v3"), stage = document.getElementById("v3Stage"), desk = document.getElementById("inicio");
const ORDER = ["amante","fiaca","aura","rigatoni","esc","ajo","ruido"];
const GLOW = { fiaca:"#ff4f9a", amante:"#ff3a52", aura:"#ffd9a8", rigatoni:"#ff8a2a", esc:"#ffe1a8", ajo:"#f1d6ff", ruido:"#ffd23c" };
const fast = matchMedia("(prefers-reduced-motion: reduce)").matches;

/* ---------- escena ---------- */
const renderer = new THREE.WebGLRenderer({ antialias:true, alpha:true, powerPreference:"high-performance" });
renderer.setPixelRatio(Math.min(2, devicePixelRatio));
renderer.outputColorSpace = THREE.SRGBColorSpace;
renderer.toneMapping = THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure = 1.05;
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
stage.prepend(renderer.domElement);
renderer.domElement.setAttribute("aria-hidden","true");

const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(30, 1, .05, 50);
const controls = new OrbitControls(camera, renderer.domElement);
controls.enableDamping = true; controls.dampingFactor = .08; controls.enablePan = false;
controls.minPolarAngle = .35; controls.maxPolarAngle = 1.48;
controls.minDistance = 2; controls.maxDistance = 8;
controls.autoRotate = !fast; controls.autoRotateSpeed = 1.6;
let idleT = null;
controls.addEventListener("start", () => { controls.autoRotate = false; box.classList.add("used"); clearTimeout(idleT); });
controls.addEventListener("end", () => { clearTimeout(idleT); if (!fast) idleT = setTimeout(() => controls.autoRotate = true, 4000); });

const hemi = new THREE.HemisphereLight("#fff4ea", "#b57a9a", 1.2); scene.add(hemi);
const key = new THREE.DirectionalLight("#ffffff", 1.4); key.position.set(2.5, 4, 3); key.castShadow = true;
key.shadow.mapSize.set(1024,1024); key.shadow.camera.left=-2; key.shadow.camera.right=2; key.shadow.camera.top=2.5; key.shadow.camera.bottom=-1; key.shadow.radius=6; key.shadow.bias=-.0005;
scene.add(key);
const lampLight = new THREE.PointLight("#ffd9a8", 3, 6, 1.6); lampLight.castShadow = false; scene.add(lampLight);

/* ---------- utilidades de modelado ---------- */
const std = (color, o={}) => new THREE.MeshStandardMaterial({ color, roughness:.55, metalness:0, ...o });
const glowMat = (color, glow) => new THREE.MeshStandardMaterial({ color, emissive:new THREE.Color(glow), emissiveIntensity:1, roughness:.6, side:THREE.DoubleSide });
const lathe = (pts, seg=128) => new THREE.LatheGeometry(pts.map(([r,y]) => new THREE.Vector2(r,y)), seg);
/* estrías: desplaza cada vértice según el ángulo (n estrías, giro por altura) */
const ribs = (geo, n, amp, twist=0, extra) => {
  const p = geo.attributes.position, v = new THREE.Vector3();
  for (let i = 0; i < p.count; i++) {
    v.fromBufferAttribute(p, i);
    const r = Math.hypot(v.x, v.z); if (r < 1e-4) continue;
    const a = Math.atan2(v.z, v.x);
    let k = 1 + amp * Math.sin(a * n + twist * v.y);
    if (extra) k *= extra(a, v.y);
    p.setXYZ(i, v.x / r * r * k, v.y, v.z / r * r * k);
  }
  geo.computeVertexNormals(); return geo;
};
const smooth = (pts, steps=6) => { /* suaviza un perfil con Catmull-Rom */
  const c = new THREE.SplineCurve(pts.map(([r,y]) => new THREE.Vector2(r,y)));
  return c.getPoints(pts.length * steps).map(v => [Math.max(0, v.x), v.y]);
};
const mesh = (geo, mat, cast=true) => { const m = new THREE.Mesh(geo, mat); m.castShadow = cast; m.receiveShadow = true; return m; };

/* ---------- lámparas (formas aproximadas) ---------- */
const BUILD = {
  fiaca(){ const g = new THREE.Group(), pink = std("#f6b3c8",{roughness:.85});
    const body = mesh(new THREE.SphereGeometry(.2, 48, 32), pink); body.scale.set(1.15,.62,1.15); body.position.y=.16; g.add(body);
    for (let i=0;i<4;i++){ const a=i*Math.PI/2+.5, leg=mesh(new THREE.CapsuleGeometry(.07,.2,8,24),pink);
      leg.rotation.z=Math.PI/2; leg.rotation.y=-a; leg.position.set(Math.cos(a)*.22,.07,Math.sin(a)*.22); g.add(leg); }
    const neck = mesh(new THREE.CylinderGeometry(.05,.07,.2,32), pink); neck.position.y=.33; g.add(neck);
    const shade = mesh(lathe([[.33,.38],[.32,.39],[.19,.72],[.18,.73]],96), glowMat("#ff5a9e","#ff2f7d")); g.add(shade);
    return { g, shade, light:[0,.5,0], h:.75 }; },
  amante(){ const g = new THREE.Group(), red = std("#c8161d",{roughness:.35});
    const base = mesh(new THREE.CylinderGeometry(.11,.12,.06,48), red); base.position.y=.03; g.add(base);
    const cap0 = mesh(new THREE.CylinderGeometry(.05,.06,.08,32), red); cap0.position.y=.1; g.add(cap0);
    const tube = mesh(new THREE.CylinderGeometry(.032,.032,1.55,32), glowMat("#fff4f6","#ffd0dc")); tube.position.y=.92; g.add(tube);
    const tip = mesh(lathe(smooth([[.05,1.68],[.07,1.74],[.06,1.84],[.03,1.94],[0,1.99]]),64), red); g.add(tip);
    const cord = mesh(new THREE.TorusGeometry(.18,.008,8,64,Math.PI*1.2), red); cord.rotation.x=Math.PI/2; cord.position.set(.14,.01,0); g.add(cord);
    return { g, shade:tube, light:[0,.95,0], h:2 }; },
  aura(){ const g = new THREE.Group();
    const base = mesh(ribs(lathe([[0,0],[.15,0],[.15,.26],[.12,.28],[0,.28]],96),28,.03), std("#2a2523",{roughness:.4})); g.add(base);
    const prof = smooth([[.08,.27],[.26,.34],[.4,.48],[.42,.6],[.36,.74],[.22,.84],[.1,.88]]);
    const shade = mesh(ribs(lathe(prof,160),3,.16,7,(a,y)=>1+.018*Math.sin(a*70+y*30)), glowMat("#fbf6ee","#ffe3bd")); g.add(shade);
    return { g, shade, light:[0,.56,0], h:.9 }; },
  rigatoni(){ const g = new THREE.Group();
    const base = mesh(lathe([[0,0],[.3,0],[.31,.03],[.31,.22],[.28,.24],[0,.24]],96), std("#f0743a",{roughness:.5})); g.add(base);
    const prof = smooth([[.27,.24],[.3,.32],[.31,.6],[.29,.86],[.2,.97],[.06,1]]);
    const shade = mesh(ribs(lathe(prof,160),40,.03), glowMat("#ffb36b","#ff8a2a")); g.add(shade);
    return { g, shade, light:[0,.62,0], h:1 }; },
  esc(){ const g = new THREE.Group();
    const geo = new THREE.CylinderGeometry(.33,.45,.5,4,8); geo.rotateY(Math.PI/4); geo.translate(0,.27,0);
    const key = mesh(geo, glowMat("#fffaf0","#ffe3b0")); g.add(key);
    const foot = mesh(new THREE.BoxGeometry(.66,.04,.66), std("#f4efe6")); foot.position.y=.02; g.add(foot);
    const cv = document.createElement("canvas"); cv.width=256; cv.height=256; const x=cv.getContext("2d");
    x.fillStyle="#fffaf0"; x.fillRect(0,0,256,256); x.fillStyle="#1b1416"; x.font="800 120px DM Sans, Arial, sans-serif"; x.textAlign="center"; x.textBaseline="middle"; x.fillText("Esc",128,132);
    const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace;
    const top = mesh(new THREE.PlaneGeometry(.44,.44), new THREE.MeshStandardMaterial({ map:tex, emissive:"#ffe9c4", emissiveMap:tex, emissiveIntensity:.6 }), false);
    top.rotation.x=-Math.PI/2; top.position.y=.528; g.add(top);
    return { g, shade:key, light:[0,.3,0], h:.55 }; },
  ajo(){ const g = new THREE.Group();
    const base = mesh(ribs(lathe([[0,0],[.13,0],[.12,.2],[.1,.22],[0,.22]],96),16,.08), std("#b9a6e8",{roughness:.5})); g.add(base);
    const prof = smooth([[.08,.21],[.28,.27],[.36,.37],[.3,.49],[.2,.53],[.3,.58],[.35,.69],[.28,.8],[.1,.85]]);
    const shade = mesh(ribs(lathe(prof,160),22,.045), glowMat("#fbf4ff","#f3dcff")); g.add(shade);
    return { g, shade, light:[0,.5,0], h:.86 }; },
  ruido(){ const g = new THREE.Group();
    const geo = new THREE.BoxGeometry(.95,.5,.4,120,20,60), p = geo.attributes.position, v = new THREE.Vector3();
    for (let i=0;i<p.count;i++){ v.fromBufferAttribute(p,i);
      const wave = Math.sin(v.x*38 + Math.sin(v.y*9)*2.2)*.022, wz = Math.sin(v.z*40 + Math.sin(v.y*9)*2.2)*.02;
      const round = (u,m) => Math.sign(u) * (m - (m - Math.abs(u)) ) ;
      if (Math.abs(Math.abs(v.z)-.2)<1e-3) v.z += Math.sign(v.z)*wave;
      if (Math.abs(Math.abs(v.x)-.475)<1e-3) v.x += Math.sign(v.x)*wz;
      v.x *= 1 - .08*Math.pow(v.z/.2,8); v.z *= 1 - .1*Math.pow(v.x/.475,8);
      p.setXYZ(i,v.x,v.y,v.z); }
    geo.computeVertexNormals(); geo.translate(0,.33,0);
    const shade = mesh(geo, glowMat("#ffe066","#ffc800")); g.add(shade);
    const base = mesh(new THREE.BoxGeometry(1.0,.08,.45), std("#f4ead8")); base.position.y=.04; g.add(base);
    return { g, shade, light:[0,.33,0], h:.6 }; }
};

/* ---------- la base decorativa: mesa ratona ondulada con libros y florero ---------- */
const decor = new THREE.Group(); scene.add(decor);
{ const top = mesh(ribs(new THREE.CylinderGeometry(.82,.78,.09,160,1),12,.035), std("#FDF0D8",{roughness:.7})); top.position.y=-.045; decor.add(top);
  const leg = mesh(ribs(lathe(smooth([[.16,-.6],[.24,-.5],[.14,-.3],[.2,-.12],[.26,-.09]]),96),14,.06), std("#F5B3DD",{roughness:.6})); decor.add(leg);
  const books = new THREE.Group(); [["#C8161D",.34,.06],["#F5B3DD",.31,.05],["#ffd84a",.36,.045]].reduce((y,[c,w,h])=>{const b=mesh(new THREE.BoxGeometry(w,h,.24),std(c,{roughness:.8}));b.position.y=y+h/2;b.rotation.y=(Math.random()-.5)*.3;books.add(b);return y+h},0);
  books.position.set(-.5,0,.22); books.rotation.y=.4; decor.add(books);
  const vase = mesh(ribs(lathe(smooth([[0,0],[.07,0],[.09,.06],[.06,.14],[.08,.2],[.05,.26],[0,.26]]),64),10,.08), std("#4fae6a",{roughness:.4})); vase.position.set(.52,0,-.18); decor.add(vase);
  const shadow = new THREE.Mesh(new THREE.CircleGeometry(1.1,64), new THREE.MeshBasicMaterial({ transparent:true, opacity:.18, color:"#1b1416", depthWrite:false }));
  shadow.rotation.x=-Math.PI/2; shadow.position.y=-.62; decor.add(shadow); }

/* ---------- estado ---------- */
const holder = new THREE.Group(); decor.add(holder);
const cache = {}; let cur = null, idx = 0, lit = true, anim = null;
const loader = new STLLoader();
const loadSTL = id => new Promise((res, rej) => loader.load(STL[id], geo => {
  geo.computeVertexNormals(); geo.rotateX(-Math.PI/2); geo.computeBoundingBox();
  const b = geo.boundingBox, s = new THREE.Vector3(); b.getSize(s); const c = new THREE.Vector3(); b.getCenter(c);
  geo.translate(-c.x, -b.min.y, -c.z); const k = (id==="amante"?2:.85)/s.y; geo.scale(k,k,k);
  const m = mesh(geo, glowMat(STL_COLOR[id]||"#ffffff", GLOW[id])); m.material.emissiveIntensity=.35;
  const g = new THREE.Group(); g.add(m); res({ g, shade:m, light:[0,(id==="amante"?1:.45),0], h:id==="amante"?2:.85, real:true }); }, undefined, rej));
const get = async id => cache[id] || (cache[id] = STL[id] ? await loadSTL(id).catch(() => BUILD[id]()) : BUILD[id]());

const frame = m => { const h = m.h, s = h > 1.5 ? .62 : 1; holder.scale.setScalar(s);
  const target = new THREE.Vector3(0, Math.min(.6, h*s*.45), 0); controls.target.copy(target);
  const dist = 3.7 * Math.max(1, 1.15 / Math.max(.3, camera.aspect)); const dir = camera.position.clone().sub(controls.target).normalize();
  if (dir.lengthSq() < .5 || !isFinite(dir.x)) dir.set(.35,.32,1).normalize();
  camera.position.copy(target).addScaledVector(dir, dist); controls.update(); };

const applyLight = () => { const off = desk.classList.contains("off"); if (!cur) return;
  const glow = new THREE.Color(GLOW[ORDER[idx]]);
  cur.shade.material.emissive = glow; cur.shade.material.emissiveIntensity = lit ? (off ? 1.5 : (cur.real ? .25 : .32)) : 0;
  lampLight.color = glow; lampLight.intensity = lit ? (off ? 5 : 2.2) : 0;
  hemi.intensity = off ? .25 : 1.2; key.intensity = off ? .15 : 1.4;
  const b = document.getElementById("v3Light"); b.setAttribute("aria-pressed", lit); b.lastChild.textContent = lit ? "prendida" : "apagada"; };

const info = () => { const id = ORDER[idx], p = N.P.find(x => x.id === id);
  document.getElementById("v3Name").textContent = p.n.replace("Lámpara ","");
  document.getElementById("v3Price").innerHTML = (p.was ? `<s>${N.ars(p.was)}</s>` : "") + N.ars(p.p);
  document.querySelectorAll("#v3Dots button").forEach((b,i) => b.setAttribute("aria-current", i===idx));
  document.getElementById("v3Fb").src = `img/${id}-noche.webp`;
  stage.setAttribute("aria-label", `${p.n} en 360°: arrastrá para girarla`);
  document.getElementById("v3Note").textContent = cur && cur.real ? "Modelo 3D real de NITA." : "Vista 3D aproximada mientras cargamos los modelos originales."; };

const show = async (i, dir=1) => { idx = (i + ORDER.length) % ORDER.length; const id = ORDER[idx]; const m = await get(id); if (ORDER[idx] !== id) return;
  const old = cur; cur = m; info();
  const t0 = performance.now(), D = fast ? 1 : 520;
  anim = now => { const k = Math.min(1, (now - t0) / D), e = k<.5 ? 2*k*k : 1 - Math.pow(-2*k+2,2)/2;
    if (old && k < .5) { old.g.position.x = -dir * e * 2.4; old.g.rotation.y = -dir * e * 1.5; }
    if (k >= .5) { if (old && old.g.parent) holder.remove(old.g); if (!m.g.parent) { holder.add(m.g); frame(m); applyLight(); }
      const f = (k - .5) * 2; m.g.position.x = dir * (1 - f) * 2.4; m.g.rotation.y = dir * (1 - f) * 1.5; }
    if (k >= 1) { m.g.position.x = 0; m.g.rotation.y = 0; anim = null; } };
  if (!old) { holder.add(m.g); frame(m); applyLight(); anim = null; }
  lampLight.position.set(...m.light); lampLight.position.multiplyScalar(holder.scale.x || 1); };

/* ---------- interfaz ---------- */
document.getElementById("v3Dots").innerHTML = ORDER.map((id,i) => { const p = N.P.find(x => x.id === id); return `<button aria-label="${p.n}" aria-current="${i===0}"><img src="img/${id}-detalle.webp" alt=""></button>`; }).join("");
document.getElementById("v3Dots").addEventListener("click", e => { const b = e.target.closest("button"); if (!b) return; const i = [...b.parentNode.children].indexOf(b); if (i !== idx) show(i, i > idx ? 1 : -1); });
document.getElementById("v3Prev").addEventListener("click", () => show(idx - 1, -1));
document.getElementById("v3Next").addEventListener("click", () => show(idx + 1, 1));
document.getElementById("v3Light").addEventListener("click", () => { lit = !lit; applyLight(); });
document.getElementById("v3See").addEventListener("click", () => N.go(ORDER[idx]));
document.getElementById("v3Add").addEventListener("click", e => N.add(ORDER[idx], e.currentTarget));
stage.addEventListener("keydown", e => { if (e.key === "ArrowRight") { e.preventDefault(); show(idx + 1, 1); } else if (e.key === "ArrowLeft") { e.preventDefault(); show(idx - 1, -1); } });
new MutationObserver(applyLight).observe(desk, { attributes:true, attributeFilter:["class"] });

const resize = () => { const w = stage.clientWidth, h = stage.clientHeight; if (!w || !h) return; renderer.setSize(w, h, false); camera.aspect = w / h; camera.updateProjectionMatrix(); if (cur) frame(cur); };
new ResizeObserver(resize).observe(stage); resize();
let visible = true; new IntersectionObserver(es => visible = es[0].isIntersecting).observe(stage);
renderer.setAnimationLoop(now => { if (!visible) return; if (anim) anim(now); if (cur) lampLight.position.set(cur.light[0], cur.light[1]*holder.scale.x, cur.light[2]); controls.update(); renderer.render(scene, camera); });

camera.position.set(.9, 1.1, 3.2);
await show(0);
box.classList.add("ready");
