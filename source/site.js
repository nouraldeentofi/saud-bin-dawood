/* Saud Bin Dawood — behaviour */
(()=>{
const d=document, RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
try{const pref=localStorage.getItem('lang'), isEn=d.documentElement.lang==='en';
  if(pref && !d.referrer.includes(location.host)){ if(pref==='en'&&!isEn) location.replace('en/'); else if(pref==='ar'&&isEn) location.replace('../'); }}catch(e){}

/* hero shutters open after load */
const hw=d.querySelector('.hwin'); requestAnimationFrame(()=>setTimeout(()=>hw&&hw.classList.add('opened'),RM?0:200));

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
