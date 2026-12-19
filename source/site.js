/* Saud Bin Dawood — behaviour */
(()=>{
const d=document, RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
try{const pref=localStorage.getItem('lang'), isEn=d.documentElement.lang==='en';
  if(pref && !d.referrer.includes(location.host)){ if(pref==='en'&&!isEn) location.replace('en/'); else if(pref==='ar'&&isEn) location.replace('../'); }}catch(e){}

/* hero shutters open after load */
const hw=d.querySelector('.hwin'); requestAnimationFrame(()=>setTimeout(()=>hw&&hw.classList.add('opened'),RM?0:200));

/* dust motes drifting in the light */
const dc=d.querySelector('.dust');
if(dc&&!RM){const ctx=dc.getContext('2d'),dpr=Math.min(2,devicePixelRatio||1);let W,H,P=[];
  const size=()=>{W=dc.clientWidth;H=dc.clientHeight;dc.width=W*dpr;dc.height=H*dpr;ctx.setTransform(dpr,0,0,dpr,0,0);P=Array.from({length:Math.round(W*H/16000)},()=>({x:Math.random()*W,y:Math.random()*H,r:Math.random()*1.6+.4,vx:(Math.random()-.5)*.12,vy:-Math.random()*.12-.02,a:Math.random()*.5+.2,p:Math.random()*6.28}));};
  size();addEventListener('resize',size);
  const loop=t=>{if(!dc.classList.contains('paused')){ctx.clearRect(0,0,W,H);for(const q of P){q.x+=q.vx+Math.sin(t/2400+q.p)*.06;q.y+=q.vy;if(q.y<-4){q.y=H+4;q.x=Math.random()*W;}if(q.x<-4)q.x=W+4;if(q.x>W+4)q.x=-4;
      ctx.globalAlpha=q.a*(.6+.4*Math.sin(t/900+q.p));ctx.fillStyle='#fff2d6';ctx.beginPath();ctx.arc(q.x,q.y,q.r,0,6.283);ctx.fill();}}requestAnimationFrame(loop);};requestAnimationFrame(loop);}

/* nav highlight */
const links=[...d.querySelectorAll('.mast-nav a')];
const secs=links.map(a=>d.querySelector(a.getAttribute('href'))).filter(Boolean);
if('IntersectionObserver' in window){const io=new IntersectionObserver(es=>{es.forEach(e=>{if(e.isIntersecting)links.forEach(a=>a.classList.toggle('on',a.getAttribute('href')==='#'+e.target.id));});},{rootMargin:'-45% 0px -50% 0px'});secs.forEach(s=>io.observe(s));}

/* shutter menu */
const btn=d.querySelector('.lattice'), sh=d.getElementById('shutters'), close=sh.querySelector('.sh-close');
let open=false;
const set=v=>{open=v;btn.setAttribute('aria-expanded',v);
  if(v){sh.hidden=false;d.documentElement.style.overflow='hidden';requestAnimationFrame(()=>requestAnimationFrame(()=>sh.classList.add('open')));setTimeout(()=>sh.querySelector('a').focus({preventScroll:true}),380);}
  else{sh.classList.remove('open');d.documentElement.style.overflow='';setTimeout(()=>{if(!open)sh.hidden=true;},RM?0:600);btn.focus({preventScroll:true});}};
btn.addEventListener('click',()=>set(!open));close.addEventListener('click',()=>set(false));
sh.addEventListener('click',e=>{if(e.target===sh||e.target.classList.contains('leaf'))set(false);});
sh.querySelectorAll('a[href^="#"]').forEach(a=>a.addEventListener('click',()=>set(false)));
addEventListener('keydown',e=>{if(e.key==='Escape'&&open)set(false);});

/* the bell rings once when its section appears, and whenever tapped */
const bell=d.querySelector('.bell');
if(bell){const ring=()=>{bell.classList.remove('ring');void bell.offsetWidth;bell.classList.add('ring');};
  bell.addEventListener('click',ring);
  if('IntersectionObserver' in window&&!RM){const io=new IntersectionObserver(([e])=>{if(e.isIntersecting){setTimeout(ring,500);io.disconnect();}},{threshold:.6});io.observe(bell);}}

/* swipe-row dots for the wall of windows on phones */
const wall=d.querySelector('.wall');
if(wall){const items=[...wall.children], dots=d.createElement('div');dots.className='dots';
  items.forEach((it,i)=>{const b=d.createElement('button');b.type='button';b.setAttribute('aria-label',(d.documentElement.lang==='ar'?'النافذة ':'Window ')+(i+1));
    b.addEventListener('click',()=>it.scrollIntoView({behavior:RM?'auto':'smooth',block:'nearest',inline:'center'}));dots.appendChild(b);});
  wall.after(dots);
  const mark=()=>{const r=wall.getBoundingClientRect(),c=r.left+r.width/2;let best=0,bd=1e9;items.forEach((it,i)=>{const q=it.getBoundingClientRect(),dd=Math.abs(q.left+q.width/2-c);if(dd<bd){bd=dd;best=i;}});
    [...dots.children].forEach((b,i)=>b.setAttribute('aria-current',i===best));};
  wall.addEventListener('scroll',()=>requestAnimationFrame(mark),{passive:true});mark();
  /* windows inside a swipe row open as soon as the row is seen */
}
})();
