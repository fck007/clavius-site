(()=>{
const top=document.getElementById('top'),btn=document.querySelector('.menu-btn'),nav=document.getElementById('nav');
const set=o=>{btn.setAttribute('aria-expanded',String(o));nav.classList.toggle('open',o);top.classList.toggle('menu',o);btn.querySelector('.menu-label').textContent=o?'Fechar':'Menu';};
btn.addEventListener('click',()=>set(btn.getAttribute('aria-expanded')!=='true'));
nav.addEventListener('click',e=>{if(e.target.closest('a'))set(false);});
addEventListener('keydown',e=>{if(e.key==='Escape'&&nav.classList.contains('open')){set(false);btn.focus();}});
matchMedia('(max-width: 900px)').addEventListener('change',()=>set(false));
const s=()=>top.classList.toggle('scrolled',scrollY>8);addEventListener('scroll',s,{passive:true});s();
const y=document.getElementById('ano');if(y)y.textContent=new Date().getFullYear();
// Menu is enhanced only after handlers are registered; without JS navigation remains visible.
document.documentElement.classList.add('js');
})();

(()=>{
const still=matchMedia('(prefers-reduced-motion: reduce)');
const DUR=7000;
const stages=[...document.querySelectorAll('.stage')].map(el=>{
  const q=s=>[...el.querySelectorAll(s)];
  const st={el,i:0,views:q('.view'),tabs:q('[role=tab]'),fl:q('.fl'),nav:q('[data-nav]'),win:el.querySelector('.win'),scaler:el.querySelector('.scaler'),cur:el.querySelector('.cursor'),left:DUR,timer:0,t0:0,seen:false,user:false,hover:false,timers:[]};
  st.tabs.forEach((b,n)=>b.addEventListener('click',()=>{show(st,n);}));
  const pause=el.querySelector('.pause');
  pause.addEventListener('click',()=>{st.user=!st.user;pause.textContent=st.user?'Continuar':'Pausar';run(st);});
  return st;
});
function later(st,fn,ms){st.timers.push(setTimeout(fn,ms));}
function fit(st){
  const W=st.el.querySelector('.deck').clientWidth; if(!W)return;
  const m=W<640; st.el.classList.toggle('m',m);
  const w=m?390:1160,h=m?700:680,s=Math.min(W/w,m?1.15:1);
  st.win.style.transform=`translateX(${(W-w*s)/2}px) scale(${s})`; st.scaler.style.height=h*s+'px';
}
function place(st,target){
  let x=0,y=0,n=target; while(n&&n!==st.win){x+=n.offsetLeft;y+=n.offsetTop;n=n.offsetParent;}
  st.cur.style.transform=`translate(${x+target.offsetWidth*.62}px,${y+target.offsetHeight*.55}px)`;
}
function show(st,n){
  st.timers.forEach(clearTimeout);st.timers=[];
  st.i=n;
  st.views.forEach((v,k)=>{v.classList.remove('on');});
  void st.el.offsetWidth; // reinicia as animações da vista
  const v=st.views[n];v.classList.add('on');
  st.tabs.forEach((b,k)=>{b.setAttribute('aria-selected','false');});void st.el.offsetWidth;st.tabs[n].setAttribute('aria-selected','true');
  st.nav.forEach(x=>x.classList.toggle('on',x.dataset.nav===v.dataset.on));
  st.fl.forEach(f=>f.classList.remove('on'));
  const target=v.querySelector('[data-cur]');
  st.cur.style.opacity=target?1:0;
  if(still.matches){st.fl[n].classList.add('on');}
  else{
    if(target){later(st,()=>place(st,target),1700);later(st,()=>{target.classList.remove('press');void target.offsetWidth;target.classList.add('press');},2900);}
    later(st,()=>st.fl[n].classList.add('on'),target?3200:1800);
    v.querySelectorAll('[data-n]').forEach(e=>count(e));
  }
  st.left=DUR;run(st,true);
}
function count(e){
  const txt=e.dataset.n,dec=txt.includes(',')?2:0,end=parseFloat(txt.replace(',','.'));let t0;
  const step=t=>{t0??=t;const p=Math.min(1,(t-t0)/1100),v=end*(1-Math.pow(1-p,3));e.textContent=p<1?v.toFixed(dec).replace('.',','):txt;if(p<1)requestAnimationFrame(step);};
  requestAnimationFrame(step);
}
function run(st,fresh){
  clearTimeout(st.timer);
  if(!fresh&&st.t0){st.left=Math.max(500,st.left-(performance.now()-st.t0));}
  st.t0=0;
  const stop=st.user||!st.seen||still.matches;
  st.el.classList.toggle('paused',stop);
  if(stop)return;
  st.t0=performance.now();
  st.timer=setTimeout(()=>show(st,(st.i+1)%st.views.length),st.left);
}
const io=new IntersectionObserver(es=>es.forEach(e=>{
  const st=stages.find(s=>s.el.querySelector('.deck')===e.target);
  if(e.isIntersecting&&!st.seen){st.seen=true;fit(st);show(st,0);}
  else if(!e.isIntersecting&&st.seen){st.seen=false;clearTimeout(st.timer);st.timers.forEach(clearTimeout);}
}),{threshold:.3});
const rv=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');rv.unobserve(e.target);}}),{threshold:.2});
stages.forEach(s=>io.observe(s.el.querySelector('.deck')));
document.querySelectorAll('.rv').forEach(e=>{rv.observe(e);e.addEventListener('focusin',()=>e.classList.add('in'));});
document.documentElement.classList.add('pv-reveal-ready');
let raf=0;
function scroll(){raf=0;stages.forEach(st=>{const r=st.el.getBoundingClientRect();if(!r.height||r.top>innerHeight||r.bottom<0)return;
  const d=st.el.querySelector('.deck').getBoundingClientRect();
  const tilt=still.matches?0:Math.max(0,Math.min(1,(d.top-innerHeight*.18)/(innerHeight*.7)));
  st.el.style.setProperty('--tilt',tilt.toFixed(3));
  st.el.style.setProperty('--par',still.matches?0:Math.max(-1,Math.min(1,(innerHeight/2-d.top-d.height/2)/innerHeight)).toFixed(3));});}
const ask=()=>{raf||=requestAnimationFrame(scroll);};
addEventListener('scroll',ask,{passive:true});
addEventListener('resize',()=>{stages.forEach(fit);ask();});
addEventListener('hashchange',()=>requestAnimationFrame(()=>{stages.forEach(fit);ask();}));
stages.forEach(fit);ask();
})();


(()=>{
const EMAIL="contato@clavius.tec.br";
const dlg=document.getElementById('ask'),$=id=>document.getElementById(id),pg=document.querySelector('.pv');
if(!dlg)return;
const text=()=>[$('a-msg').value,'',$('a-nome').value,$('a-emp').value].join('\n').trim();
document.addEventListener('click',e=>{const b=e.target.closest('[data-ask]');if(!b)return;
  const app=pg.dataset.name;dlg.dataset.subject=app+': '+b.dataset.ask;$('ask-t').textContent=dlg.dataset.subject;
  $('a-msg').value='Olá! Quero falar sobre '+b.dataset.ask+' do '+app+'.';$('a-note').textContent='Ou escreva para '+EMAIL;dlg.showModal();});
$('a-send').addEventListener('click',()=>{location.href='mailto:'+EMAIL+'?subject='+encodeURIComponent(dlg.dataset.subject)+'&body='+encodeURIComponent(text());});
$('a-copy').addEventListener('click',async()=>{try{await navigator.clipboard.writeText(text());$('a-note').textContent='Mensagem copiada. Envie para '+EMAIL;}catch{$('a-msg').select();$('a-note').textContent='Selecione o texto e copie.';}});
})();
