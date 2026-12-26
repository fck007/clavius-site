
(()=>{
const S=(()=>{
// Pure package-ready analytic scene evaluator. No DOM, brand, I/O or dependencies.
const fail=(v,c)=>{if(!v)throw Error('EXPERIENCE_'+c)};
const exact=(o,keys)=>o&&typeof o==='object'&&!Array.isArray(o)&&Object.keys(o).sort().join()===keys.split(' ').sort().join();
const finite=(v,a,b)=>Number.isFinite(v)&&v>=a&&v<=b;
const catalog=Object.freeze([
 {id:'point-field',version:'0.1.0',state:'LAB_ONLY'},
 {id:'shared-shape-morph',version:'0.1.0',state:'LAB_ONLY'},
 {id:'pointer-disturbance',version:'0.1.0',state:'LAB_ONLY'},
 {id:'radial-cell-mask',version:'0.1.0',state:'HOLD'},
 {id:'fluid-pressure',version:'0.1.0',state:'HOLD'},
 {id:'bitangent-field',version:'0.1.0',state:'HOLD'},
 {id:'video-scrub-native',version:'0.1.0',state:'LAB_ONLY'}
].map(Object.freeze));
const freeze=o=>{if(o&&typeof o==='object'){Object.values(o).forEach(freeze);Object.freeze(o)}return o};
function compileRecipe(input,profile,{stress=false}={}){
 fail(exact(input,'schema id seed duration timebase sharedObjectId shapes density components')&&input.schema==='experience.scene/1'&&/^[a-z0-9-]{1,64}$/.test(input.id)&&/^[a-z0-9-]{1,64}$/.test(input.sharedObjectId),'RECIPE');
 fail(Number.isInteger(input.seed)&&finite(input.seed,1,2147483646),'SEED');
 fail(exact(input.duration,'numerator denominator')&&exact(input.timebase,'fpsNumerator fpsDenominator'),'TIME');
 const {numerator:n,denominator:d}=input.duration,{fpsNumerator:fn,fpsDenominator:fd}=input.timebase;
 fail([n,d,fn,fd].every(x=>Number.isSafeInteger(x)&&x>0&&x<=60000)&&finite(n/d,1,5)&&finite(fn/fd,24,60)&&Number.isInteger(n*fn/(d*fd)),'TIME');
 fail(Array.isArray(input.shapes)&&input.shapes.join()==='sphere,torus,network,layers','SHAPES');
 fail([1800,4200,16384,65536,262144].includes(input.density)&&(input.density!==262144||stress===true),'DENSITY');
 fail(Array.isArray(input.components)&&input.components.join()==='point-field,shared-shape-morph,pointer-disturbance','COMPONENT');
 fail(exact(profile,'schema id palette')&&profile.schema==='experience.lab-profile/1'&&/^[a-z0-9-]{1,64}$/.test(profile.id)&&exact(profile.palette,'background primary secondary accent')&&Object.values(profile.palette).every(c=>/^#[0-9a-f]{6}$/i.test(c)),'PROFILE');
 const recipe=freeze(JSON.parse(JSON.stringify(input))),p=freeze(JSON.parse(JSON.stringify(profile)));
 return freeze({recipe,profile:p,frameCount:n*fn/(d*fd),scope:'LAB_ONLY',publicationAuthorized:false});
}
function stateAt(ir,progress,input={}){
 fail(finite(progress,0,1)&&Object.keys(input).every(k=>['x','y','strength','reduced'].includes(k)),'INPUT');
 const {x=.5,y=.5,strength=0,reduced=false}=input;
 fail([x,y,strength].every(v=>finite(v,0,1))&&typeof reduced==='boolean','INPUT');
 const phase=reduced?Math.round(progress*3):progress*3;
 return {phase,x,y,strength:reduced?0:strength};
}
function frameState(ir,index){
 fail(Number.isInteger(index)&&index>=0&&index<ir.frameCount,'FRAME');
 return stateAt(ir,index/ir.frameCount);
}
function makeField(ir,density=ir.recipe.density){
 fail([1800,4200,ir.recipe.density].includes(density),'FIELD_TIER');
 let seed=ir.recipe.seed;const random=()=>((seed=seed*16807%2147483647)/2147483647);
 const targets=Array.from({length:4},()=>new Float32Array(density*3)),tone=new Float32Array(density);
 for(let i=0;i<density;i++){
  const y=1-2*(i+.5)/density,a=i*Math.PI*(3-Math.sqrt(5)),r=Math.sqrt(1-y*y),q=random(),v=random(),z=random(),phi=random()*2*Math.PI,c=i%8,k=c*Math.PI/4,rr=.12*Math.sqrt(random()),layer=i%4;
  const points=[[r*Math.cos(a),y,r*Math.sin(a)],[(.68+.2*Math.cos(phi))*Math.cos(a),(.68+.2*Math.cos(phi))*Math.sin(a),.2*Math.sin(phi)],[.78*Math.cos(k)+rr*Math.cos(a),.78*Math.sin(k)+rr*Math.sin(a),(z-.5)*.3],[(q-.5)*1.5,(v-.5)*1.4,(layer-1.5)*.24]];
  for(let j=0;j<4;j++)targets[j].set(points[j],i*3);tone[i]=random();
 }
 return {density,targets,tone};
}
function project(field,i,s,w,h){
 const a=Math.min(2,Math.floor(s.phase)),v=s.phase-a,t=v*v*(3-2*v),j=i*3,from=field.targets[a],to=field.targets[a+1];
 const x=from[j]+(to[j]-from[j])*t,y=from[j+1]+(to[j+1]-from[j+1])*t,z=from[j+2]+(to[j+2]-from[j+2])*t;
 const ang=.22+s.phase*.15,xx=x*Math.cos(ang)+z*Math.sin(ang),zz=-x*Math.sin(ang)+z*Math.cos(ang),R=Math.min(w,h)*.39,sc=3.8/(3.8-zz);
 let px=w/2+xx*R*sc,py=h/2+y*R*sc;const dx=px-s.x*w,dy=py-s.y*h,d=Math.hypot(dx,dy),radius=Math.max(30,R*.6),push=Math.max(0,1-d/radius)**2*radius*.6*s.strength;
 return [px+dx/(d+1)*push,py+dy/(d+1)*push];
}

return {catalog,compileRecipe,stateAt,frameState,makeField,project};
})();
const E=(()=>{
const {stateAt}=S;
// Versioned look/timing extension; reuses ENGINE-01 field data and LIBRARY-01 transition math.


const check=(v,c)=>{if(!v)throw Error('EXPERIENCE_EFFECTS_'+c)};
const finite=(v,a,b)=>Number.isFinite(v)&&v>=a&&v<=b;
const keys=(o,s)=>o&&typeof o==='object'&&!Array.isArray(o)&&Object.keys(o).sort().join()===s.split(' ').sort().join();
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const smooth=t=>t*t*(3-2*t);
const effectsCatalog=Object.freeze([
 ['depth-point-style','IMPLEMENTED_LAB'],['camera-orbit','IMPLEMENTED_LAB'],['camera-dolly','IMPLEMENTED_LAB'],['parallax','IMPLEMENTED_LAB'],['analytic-curl','IMPLEMENTED_LAB'],['directional-light','IMPLEMENTED_LAB'],['title-reveal','IMPLEMENTED_LAB'],['chapter-hold','IMPLEMENTED_LAB'],['radial-cell-reveal','IMPLEMENTED_LAB'],['bitangent-field','HOLD'],['fluid-pressure','HOLD']
].map(([id,state])=>Object.freeze({id,state,version:'0.1.0',scope:'LAB_ONLY',commercialApproved:false})));
function compileEffects(ir,raw){
 check(ir?.scope==='LAB_ONLY'&&ir.publicationAuthorized===false,'BASE');
 check(keys(raw,'schema id fps chapterFrames holdFrames look camera turbulence chapters')&&raw.schema==='experience.effects/1'&&/^[a-z0-9-]{1,64}$/.test(raw.id),'SCHEMA');
 check(raw.fps===30&&Number.isInteger(raw.chapterFrames)&&finite(raw.chapterFrames,60,120)&&Number.isInteger(raw.holdFrames)&&finite(raw.holdFrames,15,45)&&raw.holdFrames<raw.chapterFrames-30,'TIMING');
 const l=raw.look,c=raw.camera,t=raw.turbulence;
 check(keys(l,'sizeMin sizeMax alphaMin alphaMax signalFraction light revealCell')&&finite(l.sizeMin,.7,2.2)&&finite(l.sizeMax,l.sizeMin,2.2)&&finite(l.alphaMin,.2,.9)&&finite(l.alphaMax,l.alphaMin,.9)&&finite(l.signalFraction,0,.03)&&finite(l.light,0,.6)&&Number.isInteger(l.revealCell)&&finite(l.revealCell,8,32),'LOOK');
 check(keys(c,'yawStart yawEnd pitchStart pitchEnd zoomStart zoomEnd parallax')&&[c.yawStart,c.yawEnd].every(v=>finite(v,-1,1))&&[c.pitchStart,c.pitchEnd].every(v=>finite(v,-.35,.35))&&[c.zoomStart,c.zoomEnd].every(v=>finite(v,.75,1.2))&&finite(c.parallax,0,.15),'CAMERA');
 check(keys(t,'amplitude frequency')&&finite(t.amplitude,0,.08)&&finite(t.frequency,1,5),'CURL');
 check(Array.isArray(raw.chapters)&&raw.chapters.length===4&&raw.chapters.every((x,i)=>keys(x,'id title subtitle')&&x.id===['sphere','torus','network','layers'][i]&&typeof x.title==='string'&&x.title.length>0&&x.title.length<=45&&typeof x.subtitle==='string'&&x.subtitle.length<=90&&!/[\x00-\x1f<>]/.test(x.title+x.subtitle)),'CHAPTERS');
 const recipe=Object.freeze({...raw,look:Object.freeze({...l}),camera:Object.freeze({...c}),turbulence:Object.freeze({...t}),chapters:Object.freeze(raw.chapters.map(x=>Object.freeze({...x})))});
 return Object.freeze({ir,recipe,frameCount:raw.chapterFrames*4,scope:'LAB_ONLY',publicationAuthorized:false});
}
function effectState(c,p,{reduced=false}={}){
 check(finite(p,0,1)&&typeof reduced==='boolean','PROGRESS');
 const r=c.recipe,n=c.frameCount,frame=p*n,chapter=Math.min(3,Math.floor(frame/r.chapterFrames)),local=Math.min(r.chapterFrames,frame-chapter*r.chapterFrames);
 const move=chapter===3?0:smooth(clamp((local-r.holdFrames)/(r.chapterFrames-r.holdFrames)));
 const phase=chapter+move,global=smooth(p);
 const lerp=(a,b)=>a+(b-a)*global;
 const titleAlpha=reduced?1:smooth(clamp(local/12))*(chapter===3?1:1-smooth(clamp((local-(r.chapterFrames-12))/12)));
 return {chapter,local,phase:reduced?chapter:phase,field:stateAt(c.ir,(reduced?chapter:phase)/3,{reduced}),camera:{yaw:reduced?r.camera.yawStart:lerp(r.camera.yawStart,r.camera.yawEnd),pitch:reduced?r.camera.pitchStart:lerp(r.camera.pitchStart,r.camera.pitchEnd),zoom:reduced?1:lerp(r.camera.zoomStart,r.camera.zoomEnd),parallax:reduced?0:r.camera.parallax},curl:reduced?0:r.turbulence.amplitude,clock:reduced?0:p,titleAlpha,titleOffset:reduced?0:12*(1-titleAlpha),reveal:reduced?1:smooth(clamp(frame/18)),look:r.look};
}
function effectFrame(c,i){check(Number.isInteger(i)&&i>=0&&i<c.frameCount,'FRAME');return effectState(c,i/c.frameCount)}
// Analytic divergence-free XY field: d(psi)/dy,-d(psi)/dx, not upstream bitangent or full fluid.
function analyticCurl(x,y,z,t,f){return [Math.sin(f*x+t)*Math.cos(f*y-t)*Math.cos(z),-Math.cos(f*x+t)*Math.sin(f*y-t)*Math.cos(z)]}
function projectEffect(field,i,s,w,h,frequency){
 const a=Math.min(2,Math.floor(s.phase)),v=s.phase-a,t=smooth(v),j=i*3,from=field.targets[a],to=field.targets[a+1];
 let x=from[j]+(to[j]-from[j])*t,y=from[j+1]+(to[j+1]-from[j+1])*t,z=from[j+2]+(to[j+2]-from[j+2])*t;
 const curl=analyticCurl(x,y,z,s.clock*2*Math.PI,frequency);x+=curl[0]*s.curl;y+=curl[1]*s.curl;
 const {yaw,pitch,zoom,parallax}=s.camera,xx=x*Math.cos(yaw)+z*Math.sin(yaw),zz=-x*Math.sin(yaw)+z*Math.cos(yaw),yy=y*Math.cos(pitch)-zz*Math.sin(pitch),depth=y*Math.sin(pitch)+zz*Math.cos(pitch);
 const R=Math.min(w,h)*.35*zoom,sc=3.8/(3.8-depth),d=clamp((depth+1.3)/2.6),l=s.look;
 return {x:w/2+(xx+depth*parallax)*R*sc,y:h*.43+yy*R*sc,size:l.sizeMin+(l.sizeMax-l.sizeMin)*d,alpha:clamp((l.alphaMin+(l.alphaMax-l.alphaMin)*d)*(1-l.light*(1-d)),0,1),signal:field.tone[i]>=1-l.signalFraction&&l.signalFraction>0};
}
function revealCell(x,y,w,h,s){return s.reveal===1||cellThreshold(x,y,w,h,s.look.revealCell,{x:.5,y:.5})<=s.reveal}

return {effectsCatalog,compileEffects,effectState,effectFrame,analyticCurl,projectEffect,revealCell};
})();
const {compileRecipe,makeField}=S,{compileEffects,analyticCurl}=E;
const [scene,profile,effects] = [{"schema": "experience.scene/1", "id": "signature-web-01", "seed": 251, "duration": {"numerator": 3, "denominator": 1}, "timebase": {"fpsNumerator": 30, "fpsDenominator": 1}, "sharedObjectId": "field-01", "shapes": ["sphere", "torus", "network", "layers"], "density": 16384, "components": ["point-field", "shared-shape-morph", "pointer-disturbance"]},{"schema": "experience.lab-profile/1", "id": "clavius-precision-candidate", "palette": {"background": "#111416", "primary": "#F6F7F5", "secondary": "#8BA4A0", "accent": "#157A72"}},{"schema": "experience.effects/1", "id": "signature-web-effects", "fps": 30, "chapterFrames": 90, "holdFrames": 30, "look": {"sizeMin": 0.7, "sizeMax": 2.2, "alphaMin": 0.2, "alphaMax": 0.9, "signalFraction": 0.015, "light": 0.35, "revealCell": 16}, "camera": {"yawStart": 0.05, "yawEnd": 0.65, "pitchStart": -0.1, "pitchEnd": 0.18, "zoomStart": 0.9, "zoomEnd": 1.08, "parallax": 0.08}, "turbulence": {"amplitude": 0.025, "frequency": 3}, "chapters": [{"id": "sphere", "title": "Tecnologia para opera\u00e7\u00f5es reais.", "subtitle": "Software, automa\u00e7\u00e3o e intelig\u00eancia aplicada."}, {"id": "torus", "title": "O essencial ganha forma.", "subtitle": "Software. Automa\u00e7\u00e3o. Intelig\u00eancia."}, {"id": "network", "title": "Uma dire\u00e7\u00e3o. Diferentes aplica\u00e7\u00f5es.", "subtitle": "Conhe\u00e7a o prop\u00f3sito de cada iniciativa."}, {"id": "layers", "title": "Da realidade ao registro.", "subtitle": "Evidra e LaudoRural."}]}];
const ir=compileRecipe(scene,profile), compiled=compileEffects(ir,effects);
if(compiled.scope!=='LAB_ONLY'||compiled.publicationAuthorized!==false)throw Error('PUBLICATION_POLICY');

/* Clavius institucional, Signature Web 02 (proposta).
 * Um campo de pontos em quatro estados: esfera, anel, oito núcleos, camadas.
 * O estado segue a posição de rolagem nativa (sem scroll hijack, totalmente reversível).
 * O laço de desenho só roda enquanto algo está se movendo; parado, não consome CPU.
 * Sem JS: o conteúdo e os links continuam completos; o campo simplesmente não aparece.
 */
(() => {
  'use strict';
  const doc = document.documentElement;
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const reduce = matchMedia('(prefers-reduced-motion: reduce)');
  const mobileMQ = matchMedia('(max-width: 900px)');

  const ano = $('#ano'); if (ano) ano.textContent = String(new Date().getFullYear());

  /* ---------- Cabeçalho e menu ---------- */
  const top = $('#top'), btn = $('.menu-btn'), nav = $('#nav');
  const setMenu = open => {
    btn.setAttribute('aria-expanded', String(open));
    nav.classList.toggle('open', open);
    top.classList.toggle('menu', open);
    btn.querySelector('.menu-label').textContent = open ? 'Fechar' : 'Menu';
  };
  btn.addEventListener('click', () => setMenu(btn.getAttribute('aria-expanded') !== 'true'));
  nav.addEventListener('click', e => {
    const link = e.target.closest('a');
    if (!link) return;
    if (mobileMQ.matches && nav.classList.contains('open')) {
      const destination = $(link.getAttribute('href'));
      const heading = destination?.querySelector('h1,h2');
      if (heading) {
        heading.setAttribute('tabindex', '-1');
        requestAnimationFrame(() => heading.focus({preventScroll:true}));
      }
    }
    setMenu(false);
  });
  addEventListener('keydown', e => { if (e.key === 'Escape' && nav.classList.contains('open')) { setMenu(false); btn.focus(); } });
  mobileMQ.addEventListener('change', () => setMenu(false));

  /* ---------- Revelação dos capítulos (uma vez) ---------- */
  const chapters = $$('.ch');
  const hero = $('.ch-hero');
  const io = new IntersectionObserver(es => es.forEach(e => {
    if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
  }), { rootMargin: '0px 0px -18% 0px' });
  chapters.forEach(c => {
    if (c !== hero) io.observe(c);
    c.addEventListener('focusin', () => c.classList.add('in'));
  });

  /* Seção atual no menu */
  const navLinks = $$('.nav a');
  const sections = navLinks.map(a => $(a.getAttribute('href')));
  const markCurrent = () => {
    const y = innerHeight * 0.45; let cur = -1;
    sections.forEach((s, i) => { if (s && s.getBoundingClientRect().top <= y) cur = i; });
    navLinks.forEach((a, i) => i === cur ? a.setAttribute('aria-current', 'true') : a.removeAttribute('aria-current'));
  };

  /* ---------- Campo ---------- */
  const cvs = $('#field');
  const ctx = cvs.getContext && cvs.getContext('2d', { alpha: true });
  if (!ctx) { io.disconnect(); return; }

  const TAU = Math.PI * 2;
  const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
  const easeIO = t => t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
  const easeOut = t => 1 - Math.pow(1 - t, 4);

  // The canonical Growth Experience Engine owns all four shape targets and their deterministic seed.
  // This adapter only controls presentation, reveal, stagger and highlight; it is not a new geometry engine.
  let N = 0, S = [], scat, dly, node;
  function build(n) {
    const field = makeField(ir, n <= 1800 ? 1800 : 4200);
    N = Math.min(n, field.density);
    S = field.targets.map(() => new Float32Array(N * 3));
    let seed = 20231922;
    const random = () => ((seed = (seed * 1664525 + 1013904223) >>> 0) / 4294967296);
    scat = new Float32Array(N * 3);
    dly = new Float32Array(N);
    node = new Uint8Array(N);
    for (let i = 0; i < N; i++) {
      const k = i * 3, theta = random() * TAU, z = random() * 2 - 1;
      const d = 1.8 + random() * 1.6, xy = Math.sqrt(1 - z * z);
      scat[k] = d * xy * Math.cos(theta);
      scat[k + 1] = d * z * .7;
      scat[k + 2] = d * xy * Math.sin(theta);
      dly[i] = random();
      // Even sampling across the whole engine field. A prefix would cut off part of the sphere.
      const src = Math.floor(i * field.density / N);
      node[i] = src % 8;
      present(field.targets, src * 3, k, node[i]);
    }
  }

  // Presentation only: orient and scale the engine targets for this camera. No new geometry.
  function present(T, from, to, c) {
    for (let j = 0; j < 3; j++) S[0][to + j] = T[0][from + j];
    // torus: radius 1.02, slimmer tube, tipped away from the viewer
    let x = T[1][from], y = T[1][from + 1], z = T[1][from + 2];
    const r = Math.hypot(x, y), rr = (1.02 + (r - .68) * .625) / r;
    x *= rr; y *= rr; z *= .625;
    S[1].set([x, y * .868 + z * .497, -y * .497 + z * .868], to);
    // network: wider ring, first nucleus at the top to follow the list order
    const a = c * TAU / 8, ox = T[2][from] - .78 * Math.cos(a), oy = T[2][from + 1] - .78 * Math.sin(a);
    const nx = 1.02 * Math.cos(a - TAU / 4) + ox * 1.5, ny = 1.02 * Math.sin(a - TAU / 4) + oy * 1.5, nz = T[2][from + 2] * .6;
    S[2].set([nx, ny * .868 + nz * .497, -ny * .497 + nz * .868], to);
    // layers: the engine stacks them in depth; stand the stack upright so the four sheets read
    const lx = T[3][from] * 1.133, ly = T[3][from + 2] * 1.917, lz = T[3][from + 1] * .75;
    S[3].set([lx, ly * .993 - lz * .12, ly * .12 + lz * .993], to);
  }

  let W = 0, H = 0, DPR = 1, cx = 0, cy = 0, R = 0, dotScale = 1;
  function resize() {
    DPR = Math.min(2, devicePixelRatio || 1);
    W = innerWidth; H = innerHeight;
    cvs.width = Math.round(W * DPR); cvs.height = Math.round(H * DPR);
    const mob = mobileMQ.matches;
    const want = mob ? 1500 : (W < 1200 ? 2200 : 2800);
    if (want !== N) build(want);
    if (mob) { R = Math.min(W * .3, H * .17, 150); cx = W * .5; cy = 60 + R * 1.3 + 12; dotScale = .95; }
    else { cx = W * (W < 1200 ? .73 : .7); cy = H * .53; R = Math.min(W * .165, H * .3); dotScale = 1; }
    kick();
  }

  /* ---------- Estado alvo a partir da rolagem ---------- */
  const story = chapters.map(c => c);
  function target() {
    const vh = innerHeight; let p = 0;
    for (let i = 1; i < story.length; i++) {
      const t = story[i].getBoundingClientRect().top;
      p += clamp((vh * .78 - t) / (vh * .55));
    }
    return p; // 0 → 3
  }

  let pS = 0, pT = 0, rot = .5, rotT = .5, intro = reduce.matches ? 1 : 0, introStart = 0;
  const hl = new Float32Array(8), hlT = new Float32Array(8);
  let running = false, raf = null, last = 0, visible = true, contextAvailable = true;

  const frameMs = [];
  let totalDraws = 0;
  const buckets = 6;
  const bx = new Float32Array(4000), by = new Float32Array(4000), bz = new Uint8Array(4000), bs = new Float32Array(4000), bh = new Uint8Array(4000);

  function frame(now) {
    raf = null;
    if (!canDraw()) { running = false; return; }
    const dt = Math.min(.05, (now - last) / 1000 || .016); last = now;
    let moving = false;
    if (reduce.matches) intro = 1;
    if (intro < 1) { if (!introStart) introStart = now; intro = clamp((now - introStart) / 2200); moving = intro < 1; }
    if (reduce.matches) { pS = Math.round(pT); rot = rotT; }
    else {
      const k = 1 - Math.exp(-dt * 4.2);
      pS += (pT - pS) * k; rot += (rotT - rot) * (1 - Math.exp(-dt * 6));
      if (Math.abs(pT - pS) > .0015 || Math.abs(rotT - rot) > .0015) moving = true; else { pS = pT; rot = rotT; }
    }
    if (reduce.matches) hl.set(hlT);
    else for (let i = 0; i < 8; i++) { hl[i] += (hlT[i] - hl[i]) * (1 - Math.exp(-dt * 9)); if (Math.abs(hlT[i] - hl[i]) > .002) moving = true; else hl[i] = hlT[i]; }
    draw();
    if (moving && canDraw()) raf = requestAnimationFrame(frame); else running = false;
  }
  function canDraw() { return visible && contextAvailable && !document.hidden && !ctx.isContextLost?.(); }
  function suspend() {
    if (raf !== null) cancelAnimationFrame(raf);
    raf = null;
    running = false;
  }
  function kick() {
    if (!running && canDraw()) {
      running = true;
      last = performance.now();
      raf = requestAnimationFrame(frame);
    }
  }

  function draw() {
    const started=performance.now();
    ctx.setTransform(1, 0, 0, 1, 0, 0);
    ctx.clearRect(0, 0, cvs.width, cvs.height);
    const p = clamp(pS, 0, 3), si = Math.min(2, Math.floor(p)), f = p - si;
    const A = S[si], B = S[si + 1];
    const ry = rot, cyr = Math.cos(ry), syr = Math.sin(ry), tilt = .32, ct = Math.cos(tilt), st = Math.sin(tilt);
    const D = 3.4, sc = R * DPR, ox = cx * DPR, oy = cy * DPR;
    const nearNodes = clamp(1 - Math.abs(p - 2) * 2.2);
    const iE = easeOut(intro);
    for (let i = 0; i < N; i++) {
      const k = i * 3;
      let e = reduce.matches ? Math.round(f) : easeIO(clamp((f - dly[i] * .38) / .62));
      let x = A[k] + (B[k] - A[k]) * e, y = A[k + 1] + (B[k + 1] - A[k + 1]) * e, z = A[k + 2] + (B[k + 2] - A[k + 2]) * e;
      const w = reduce.matches ? 0 : Math.sin(Math.PI * e) * compiled.recipe.turbulence.amplitude;
      if(w){const turbulence=analyticCurl(x,y,z,p*2.4,compiled.recipe.turbulence.frequency);x+=turbulence[0]*w;y+=turbulence[1]*w;}
      if (iE < 1) {
        const ie = easeOut(clamp((intro - dly[i] * .35) / .65));
        x = scat[k] + (x - scat[k]) * ie; y = scat[k + 1] + (y - scat[k + 1]) * ie; z = scat[k + 2] + (z - scat[k + 2]) * ie;
      }
      // rotação Y (rolagem) e inclinação fixa de câmera
      const x1 = x * cyr + z * syr, z1 = -x * syr + z * cyr;
      const y2 = y * ct - z1 * st, z2 = y * st + z1 * ct;
      const s = D / (D - z2);
      bx[i] = ox + x1 * sc * s; by[i] = oy + y2 * sc * s;
      const dn = clamp((z2 + 1.25) / 2.5);
      bz[i] = Math.min(buckets - 1, Math.floor(dn * buckets));
      const h = hl[node[i]] * nearNodes;
      bh[i] = h > .02 ? 1 : 0;
      bs[i] = (.9 + dn * 1.15 + h * .9) * DPR * dotScale;
    }
    const introA = iE;
    ctx.fillStyle = '#111416';
    for (let b = 0; b < buckets; b++) {
      ctx.globalAlpha = (.16 + .74 * (b / (buckets - 1))) * introA;
      for (let i = 0; i < N; i++) if (bz[i] === b && !bh[i]) { const r = bs[i]; ctx.fillRect(bx[i] - r / 2, by[i] - r / 2, r, r); }
    }
    // núcleo em destaque (sinal Verdigris, apenas em resposta ao usuário)
    ctx.fillStyle = '#157A72';
    for (let i = 0; i < N; i++) if (bh[i]) { ctx.globalAlpha = (.35 + .65 * hl[node[i]] * nearNodes) * introA; const r = bs[i]; ctx.fillRect(bx[i] - r / 2, by[i] - r / 2, r, r); }
    // datum: ponto de referência fixo, como no símbolo
    ctx.globalAlpha = introA;
    ctx.beginPath();
    ctx.arc(ox + .9 * sc, oy - .78 * sc, Math.max(4, .052 * sc), 0, TAU);
    ctx.fill();
    ctx.globalAlpha = 1;
    frameMs.push(performance.now()-started);
    if(frameMs.length>240)frameMs.shift();
    totalDraws++;
  }

  /* ---------- Interação: destacar núcleo ao apontar para a aplicação ---------- */
  $$('.eco li').forEach(li => {
    const n = +li.dataset.node;
    const on = () => { hlT.fill(0); hlT[n] = 1; $$('.eco li').forEach(x => x.classList.toggle('hl', x === li)); kick(); };
    const off = () => { hlT[n] = 0; li.classList.remove('hl'); kick(); };
    li.addEventListener('pointerenter', on); li.addEventListener('pointerleave', off);
    li.addEventListener('focusin', on); li.addEventListener('focusout', off);
  });

  /* ---------- Rolagem ---------- */
  const solid = $('.solid');
  let ticking = false;
  function onScroll() {
    if (ticking) return; ticking = true;
    requestAnimationFrame(() => {
      ticking = false;
      top.classList.toggle('scrolled', scrollY > 8);
      markCurrent();
      pT = target();
      rotT = .5 + scrollY / Math.max(1, innerHeight) * .22;
      const away = solid.getBoundingClientRect().top < innerHeight * .35;
      cvs.classList.toggle('away', away);
      visible = !away;
      if (canDraw()) kick(); else suspend();
    });
  }
  addEventListener('scroll', onScroll, { passive: true });
  addEventListener('resize', () => { resize(); onScroll(); });
  document.addEventListener('visibilitychange', () => { if (document.hidden) suspend(); else onScroll(); });
  reduce.addEventListener('change', () => { if (reduce.matches) intro = 1; kick(); });
  addEventListener('pagehide', suspend);
  addEventListener('pageshow', onScroll);
  cvs.addEventListener('contextlost', () => { contextAvailable = false; suspend(); setMenu(false); doc.classList.remove('js'); cvs.classList.remove('on'); });
  cvs.addEventListener('contextrestored', () => { contextAvailable = true; resize(); doc.classList.add('js'); cvs.classList.add('on'); onScroll(); });

  resize();
  // Enhance only after geometry, observer, canvas and event wiring have succeeded.
  doc.classList.add('js');
  pT = pS = target(); rotT = rot = .5 + scrollY / Math.max(1, innerHeight) * .22;
  onScroll();
  requestAnimationFrame(() => { cvs.classList.add('on'); hero.classList.add('in'); });

  /* Gancho de inspeção para QA local; não altera comportamento. */
  window.claviusField = { info: () => ({ points: N, state: pS, running, reduced: reduce.matches, scope: compiled.scope, geometrySource: 'growth-experience-core', physicalDispatchAuthorized: false, publicationAuthorized: false,drawCount:totalDraws,jsDrawP95Ms:frameMs.length?[...frameMs].sort((a,b)=>a-b)[Math.ceil(frameMs.length*.95)-1]:null }) };
})();
})();
