{
const d=document,root=d.documentElement,W=window;
root.classList.add('js');
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
const EASE='cubic-bezier(.2,.8,.2,1)';
const EN=(d.querySelector('.hd')||{}).dataset?.lang==='en';
const T=EN?{close:'Close',prev:'Previous card',next:'Next card',more:'Learn More',dlg:'Details'}:{close:'閉じる',prev:'前のカード',next:'次のカード',more:'詳細を見る',dlg:'詳細'};
const ICON={x:'<svg viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M1.5 1.5l11 11M12.5 1.5l-11 11"/></svg>',
  l:'<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12.5 4l-6 6 6 6"/></svg>',
  r:'<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M7.5 4l6 6-6 6"/></svg>'};


/* opening cover: the logo becomes a window that opens up to reveal the page */
/* shown inside another site's frame (e.g. the Silver Fox portfolio cube): skip the opening cover.
   Scrolling inside the cube is driven by the "Silver Fox sample auto-scroll" Code Snippet. */
let FRAMED=false;try{FRAMED=W.self!==W.top}catch(e){FRAMED=true}
if(FRAMED){root.classList.add('framed');const ic=d.getElementById('intro');if(ic)ic.remove()}
const intro=d.getElementById('intro');
if(intro){
  const done=()=>{intro.remove();root.classList.remove('intro-on')};
  if(reduce){done()}else{
    root.classList.add('intro-on');
    const im=intro.querySelector('img');
    const go=()=>{
      if(!intro.isConnected)return;
      const w=im.getBoundingClientRect().width||240;
      const url='url("'+im.currentSrc+'")';
      intro.style.setProperty('--logo',url);intro.style.setProperty('--w',w+'px');
      intro.classList.add('open');
      intro.addEventListener('animationend',e=>{if(e.animationName==='intro-open')done()});
      setTimeout(done,2600);
    };
    const start=()=>setTimeout(go,850);
    if(im.complete)start();else{im.addEventListener('load',start);im.addEventListener('error',done)}
    intro.addEventListener('click',done);
  }
}

/* fixed header: measure real height so content is never hidden under it */
const hd=d.querySelector('.hd');
const setH=()=>root.style.setProperty('--hh',hd.offsetHeight+'px');
const hdObs=new ResizeObserver(setH);hdObs.observe(hd);setH();

/* keep the current page visible in the scrollable menu row */
const sn=d.querySelector('.subnav [aria-current=page]');if(sn){const n=sn.parentElement;n.scrollLeft=Math.max(0,sn.offsetLeft-n.clientWidth/2+sn.offsetWidth/2)}
/* mobile menu + call panel */
const menuBtn=d.querySelector('.menu-btn'),sheet=d.querySelector('.sheet'),pop=d.querySelector('.callpop');
const closeMenus=()=>{sheet&&sheet.classList.remove('open');menuBtn&&menuBtn.setAttribute('aria-expanded','false');
  pop&&pop.classList.remove('open');d.querySelectorAll('[data-call]').forEach(b=>b.setAttribute('aria-expanded','false'))};
menuBtn&&menuBtn.addEventListener('click',e=>{e.stopPropagation();const o=!sheet.classList.contains('open');closeMenus();
  if(o){sheet.classList.add('open');menuBtn.setAttribute('aria-expanded','true')}});
d.querySelectorAll('[data-call]').forEach(b=>b.addEventListener('click',e=>{e.preventDefault();e.stopPropagation();const o=!pop.classList.contains('open');closeMenus();
  if(o){pop.classList.add('open');b.setAttribute('aria-expanded','true');pop.querySelector('a').focus({preventScroll:true})}}));
d.addEventListener('click',e=>{if(!e.target.closest('.sheet,.callpop'))closeMenus()});
sheet&&sheet.addEventListener('click',e=>{if(e.target.closest('a'))closeMenus()});

/* hero carousel (native scroll-snap) */
const ht=d.querySelector('.hero-track');
if(ht){
  const n=ht.children.length,dots=[...d.querySelectorAll('.dots button')];let cur=0,timer=null;
  const go=i=>{i=(i+n)%n;ht.scrollTo({left:i*ht.clientWidth,behavior:reduce?'auto':'smooth'})};
  ht.addEventListener('scroll',()=>{const i=Math.round(ht.scrollLeft/ht.clientWidth);if(i!==cur){cur=i;dots.forEach((b,j)=>b.setAttribute('aria-current',j===i))}},{passive:true});
  dots.forEach((b,j)=>b.addEventListener('click',()=>{go(j);stop()}));
  d.querySelector('.h-arrow.p')?.addEventListener('click',()=>{go(cur-1);stop()});
  d.querySelector('.h-arrow.n')?.addEventListener('click',()=>{go(cur+1);stop()});
  const start=()=>{if(reduce||timer)return;timer=setInterval(()=>{if(!d.hidden&&!root.classList.contains('lbopen'))go(cur+1)},6500)};
  const stop=()=>{clearInterval(timer);timer=null};
  const hero=d.querySelector('.hero');
  hero.addEventListener('pointerenter',stop);hero.addEventListener('pointerleave',start);hero.addEventListener('touchstart',stop,{passive:true});
  start();
}

d.querySelectorAll('.grid').forEach(g=>[...g.children].forEach((c,i)=>c.style.setProperty('--i',i)));
/* pause endless animations while they are off screen (saves battery, keeps scrolling smooth) */
const offObs=new IntersectionObserver(es=>es.forEach(e=>e.target.classList.toggle('off',!e.isIntersecting)));
d.querySelectorAll('.ph-jitter').forEach(el=>offObs.observe(el));
d.querySelectorAll('.card[data-group=pkg]').forEach(c=>{const g=c.parentElement;if(!g.dataset.off){g.dataset.off=1;offObs.observe(g)}});
/* phones: doctor cards fly off to the upper right / upper left as they scroll under the header */
(()=>{const cards=[...d.querySelectorAll('.grid.g-p > .card, .grid > .card[data-group=topics], .grid.g-stack > .card')];if(!cards.length||reduce)return;
  const mq=matchMedia('(max-width:700px)');let tick=false;
  const run=()=>{tick=false;const on=mq.matches,top=hd.offsetHeight;
    cards.forEach((c,i)=>{if(!on){c.style.translate=c.style.rotate=c.style.opacity='';return}
      const r=c.getBoundingClientRect();let p=(top+8-r.top)/(r.height*.85);p=Math.max(0,Math.min(1,p));
      if(p<=0){if(c.style.opacity){c.style.translate=c.style.rotate=c.style.opacity=''}return}
      const s=i%2?-1:1,e=p*p;c.style.translate=(s*e*75)+'vw '+(-e*90)+'px';c.style.rotate=(s*e*16)+'deg';c.style.opacity=String(1-e*.95)})};
  const req=()=>{if(!tick){tick=true;requestAnimationFrame(run)}};
  addEventListener('scroll',req,{passive:true});addEventListener('resize',req);req()})();
/* scroll reveal (transform/opacity only: no layout shift) */
const rvObs=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');rvObs.unobserve(e.target)}}),{threshold:.08,rootMargin:'0px 0px -4% 0px'});
/* cards in a grid animate as one sequence when the grid scrolls into view (start positions may be off screen) */
const gridObs=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.querySelectorAll(':scope>.rv').forEach(c=>c.classList.add('in'));gridObs.unobserve(e.target)}}),{threshold:.12});
d.querySelectorAll('.grid').forEach(g=>{if(g.querySelector(':scope>.rv'))gridObs.observe(g)});
d.querySelectorAll('.rv').forEach(el=>{if(!el.parentElement.classList.contains('grid'))rvObs.observe(el)});

/* ---------- card lightbox ---------- */
const lb=d.createElement('div');
lb.className='lb';lb.setAttribute('role','dialog');lb.setAttribute('aria-modal','true');lb.setAttribute('aria-label',T.dlg);
lb.innerHTML='<div class="lb-bg"></div><div class="lb-track"></div><button class="lb-nav p" type="button" aria-label="'+T.prev+'">'+ICON.l+'</button><button class="lb-nav n" type="button" aria-label="'+T.next+'">'+ICON.r+'</button>';
d.body.appendChild(lb);
const track=lb.querySelector('.lb-track'),bg=lb.querySelector('.lb-bg'),prevB=lb.querySelector('.lb-nav.p'),nextB=lb.querySelector('.lb-nav.n');
let cards=[],idx=0,isOpen=false,busy=false;

const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
function slideHTML(c,i,n){
  const det=c.querySelector('.det'),ds=det.dataset,img=ds.img;
  const title=c.querySelector('h3').textContent,ey=(c.querySelector('.ey')||{}).textContent||'';
  const xBtn='<button class="x" type="button" aria-label="'+T.close+'"><span>'+ICON.x+'</span></button>';
  const icon=!img&&c.querySelector('.ic');
  const fig=icon?'<figure class="icfig" aria-hidden="false"><span class="bigic">'+icon.innerHTML+'</span>'+xBtn+'</figure>':img?'<figure class="'+(ds.fig||'')+'"><img src="'+esc(img)+'" alt="'+esc(ds.alt||title)+'" width="'+(ds.w||1200)+'" height="'+(ds.h||800)+'" decoding="async">'+xBtn+'</figure>':xBtn;
  const act=ds.href?'<div class="acts"><a class="btn btn-p" href="'+esc(ds.href)+'"'+(/^https?:/.test(ds.href)?' target="_blank" rel="noopener"':'')+'>'+esc(ds.label||T.more)+'</a></div>':'';
  return '<div class="lb-slide"><div class="panel'+(img||icon?'':' nophoto')+'"><i class="grab" aria-hidden="true"></i>'+fig+
    '<div class="pb"><p class="ey"><span>'+esc(ey)+'</span><span>'+(i+1)+' / '+n+'</span></p><h2>'+esc(title)+'</h2>'+det.innerHTML+act+'</div></div></div>';
}
const slides=()=>track.children;
const panelAt=i=>slides()[i]&&slides()[i].querySelector('.panel');
function setIdx(i){idx=i;[...slides()].forEach((s,j)=>{s.inert=j!==i});prevB.disabled=i<=0;nextB.disabled=i>=cards.length-1}
let settleT=null,lastTouch=0,settled=-1;
function goTo(i){if(i<0||i>=cards.length)return;track.scrollTo({left:i*track.clientWidth,behavior:reduce?'auto':'smooth'})}
/* touch: our own short glide that a new flick can interrupt at any moment (iPhone ignores scroll changes
   made during a built-in smooth scroll, which made the 2nd and 3rd quick flicks feel stuck) */
let glide=0,target=0;
function glideTo(i){
  i=Math.max(0,Math.min(cards.length-1,i));target=i;cancelAnimationFrame(glide);glide=0;
  const from=track.scrollLeft,to=i*track.clientWidth;if(reduce||from===to){track.scrollLeft=to;return}
  const t0=performance.now(),D=300;
  const step=now=>{const p=Math.min(1,(now-t0)/D);track.scrollLeft=from+(to-from)*(1-Math.pow(1-p,3));glide=p<1?requestAnimationFrame(step):0};
  glide=requestAnimationFrame(step)}
/* while a swipe is moving, only track the index; making slides inert or moving focus mid-gesture
   cancels the next swipe on iPhone, so that waits until the scroll has settled */
track.addEventListener('scroll',()=>{if(!isOpen)return;
  clearTimeout(settleT);
  settleT=setTimeout(()=>{if(!isOpen)return;const i=Math.round(track.scrollLeft/track.clientWidth);
    if(typeof t!=='undefined'&&t)return;  // a finger is still down: leave everything reachable
    const moved=i!==settled;settled=i;setIdx(i);
    if(moved&&Date.now()-lastTouch>1500){const x=panelAt(i)&&panelAt(i).querySelector('.x');x&&x.focus({preventScroll:true})}},140);
  const i=Math.round(track.scrollLeft/track.clientWidth);if(i!==idx){idx=i;prevB.disabled=i<=0;nextB.disabled=i>=cards.length-1}
},{passive:true});

function rectTransform(a,b){return 'translate('+(a.left-b.left)+'px,'+(a.top-b.top)+'px) scale('+(a.width/b.width)+','+(a.height/b.height)+')'}
function visible(r){return r.bottom>0&&r.top<innerHeight&&r.width>0}

function open(card){
  if(busy||isOpen)return;
  if(typeof md!=='undefined')md=null;
  const g=card.dataset.group;cards=g?[...d.querySelectorAll('.card[data-group="'+g+'"]')]:[card];
  const i=Math.max(0,cards.indexOf(card));
  track.innerHTML=cards.map((c,j)=>slideHTML(c,j,cards.length)).join('');
  root.classList.add('lbopen');root.style.overflow='hidden';
  lb.classList.add('open');isOpen=true;
  track.style.scrollSnapType='none';track.scrollLeft=i*track.clientWidth;track.style.scrollSnapType='';
  setIdx(i);settled=i;target=i;
  const p=panelAt(i),a=card.getBoundingClientRect(),b=p.getBoundingClientRect();
  if(!reduce){busy=true;
    const an=p.animate([{transform:rectTransform(a,b),transformOrigin:'0 0',opacity:.4},{transform:'none',transformOrigin:'0 0',opacity:1}],{duration:440,easing:EASE});
    an.onfinish=()=>{busy=false}}
  const x=p.querySelector('.x');x&&x.focus({preventScroll:true});
}
function close(fromY){
  if(!isOpen||busy)return;
  const p=panelAt(idx),card=cards[idx];busy=true;
  const done=()=>{lb.classList.remove('open');track.innerHTML='';root.style.overflow='';root.classList.remove('lbopen');bg.style.opacity='';
    isOpen=false;busy=false;card&&card.focus({preventScroll:true})};
  bg.style.opacity='0';
  if(reduce||!p){done();return}
  const r=card.getBoundingClientRect(),b=p.getBoundingClientRect();
  let frames;
  if(fromY!=null)frames=[{transform:'translateY('+fromY+'px)',opacity:1},{transform:'translateY('+(innerHeight*.8)+'px)',opacity:0}];
  else if(visible(r)){p.style.transform='none';frames=[{transform:'none',transformOrigin:'0 0',opacity:1},{transform:rectTransform(r,b),transformOrigin:'0 0',opacity:.25}]}
  else frames=[{transform:'none',opacity:1},{transform:'scale(.94)',opacity:0}];
  p.animate(frames,{duration:fromY!=null?280:380,easing:EASE,fill:'forwards'}).onfinish=done;
}

d.addEventListener('click',e=>{
  const c=e.target.closest('.card');
  if(c&&c.querySelector('.det')&&!e.target.closest('a')){e.preventDefault();open(c)}
});
d.addEventListener('keydown',e=>{
  if(!isOpen){
    const c=e.target.closest&&e.target.closest('.card');
    if(c&&(e.key==='Enter'||e.key===' ')&&c.querySelector('.det')){e.preventDefault();open(c)}
    if(e.key==='Escape')closeMenus();
    return}
  if(e.key==='Escape'){e.preventDefault();close()}
  else if(e.key==='ArrowRight'){e.preventDefault();goTo(idx+1)}
  else if(e.key==='ArrowLeft'){e.preventDefault();goTo(idx-1)}
});
d.addEventListener('focusin',e=>{if(isOpen&&!lb.contains(e.target)&&!hd.contains(e.target)){const x=panelAt(idx)?.querySelector('.x');x&&x.focus({preventScroll:true})}});
track.addEventListener('click',e=>{
  if(e.target.closest('.x')){close();return}
  if(!e.target.closest('.panel'))close();     /* click/tap outside the card */
});
prevB.addEventListener('click',()=>goTo(idx-1));
nextB.addEventListener('click',()=>goTo(idx+1));
addEventListener('resize',()=>{if(isOpen){track.style.scrollSnapType='none';track.scrollLeft=idx*track.clientWidth;track.style.scrollSnapType=''}});

/* swipe down to close — only when the text is scrolled to its top, so reading never closes the card */
let t=null;
track.addEventListener('touchstart',e=>{
  const p=e.target.closest('.panel');if(!p||e.touches.length>1){t=null;return}
  const pb=p.querySelector('.pb');
  lastTouch=Date.now();
  [...slides()].forEach(s=>{s.inert=false});  // every card stays reachable while swiping
  const wasGliding=!!glide;cancelAnimationFrame(glide);glide=0;track.style.scrollSnapType='none';
  t={p,pb,x:e.touches[0].clientX,y:e.touches[0].clientY,t:Date.now(),mode:null,inBody:!!e.target.closest('.pb'),dy:0,dx:0,start:track.scrollLeft,
     base:wasGliding?target:Math.round(track.scrollLeft/track.clientWidth)};
},{passive:true});
track.addEventListener('touchmove',e=>{
  if(!t)return;
  const dx=e.touches[0].clientX-t.x,dy=e.touches[0].clientY-t.y;
  if(!t.mode){
    if(Math.abs(dx)<8&&Math.abs(dy)<8)return;
    if(Math.abs(dx)>Math.abs(dy)){t.mode='h'}
    else t.mode=(dy>0&&Math.abs(dy)>Math.abs(dx)*1.2&&(!t.inBody||t.pb.scrollTop<=0))?'drag':'none';
    if(t.mode==='drag')track.classList.add('lock');
  }
  if(t.mode==='h'){e.preventDefault();t.dx=dx;track.scrollLeft=t.start-dx;return}
  if(t.mode==='drag'){e.preventDefault();t.dy=Math.max(0,dy);
    t.p.style.transform='translateY('+t.dy+'px) scale('+(1-Math.min(t.dy,400)/2600)+')';bg.style.opacity=String(Math.max(.2,1-t.dy/500))}
},{passive:false});
const endT=()=>{
  if(!t)return;const s=t;t=null;lastTouch=Date.now();
  if(s.mode==='h'){
    const w=track.clientWidth,v=Math.abs(s.dx)/Math.max(1,Date.now()-s.t);
    const step=(Math.abs(s.dx)>w*.15||(v>.25&&Math.abs(s.dx)>16))?(s.dx<0?1:-1):0;
    glideTo(s.base+step);
    return}
  if(s.mode!=='drag'&&glide===0&&track.scrollLeft%track.clientWidth!==0){glideTo(Math.round(track.scrollLeft/track.clientWidth))}
  if(s.mode!=='drag'){return}
  track.classList.remove('lock');
  const v=s.dy/Math.max(1,Date.now()-s.t);
  if(s.dy>110||(v>.55&&s.dy>40)){s.p.style.transform='';close(s.dy)}
  else{s.p.animate([{transform:s.p.style.transform},{transform:'none'}],{duration:260,easing:EASE});s.p.style.transform='';bg.style.opacity=''}
};
track.addEventListener('touchend',endT);track.addEventListener('touchcancel',endT);

/* PC: trackpad sideways swipe anywhere on the card (one card per gesture) */
let wAcc=0,wLock=false,wTimer=null;
track.addEventListener('wheel',e=>{
  if(!isOpen||Math.abs(e.deltaX)<=Math.abs(e.deltaY))return;
  e.preventDefault();
  clearTimeout(wTimer);wTimer=setTimeout(()=>{wAcc=0;wLock=false},220);
  if(wLock)return;
  wAcc+=e.deltaX;
  if(Math.abs(wAcc)>40){wLock=true;goTo(idx+(wAcc>0?1:-1));wAcc=0}
},{passive:false});

/* PC: drag sideways with the mouse to move between cards */
let md=null;
track.addEventListener('pointerdown',e=>{
  if(e.pointerType!=='mouse'||e.button!==0||!isOpen)return;
  if(e.target.closest('a,button,input,textarea,select,code,.room-url'))return;
  md={x:e.clientX,y:e.clientY,start:track.scrollLeft,drag:false};
});
addEventListener('pointermove',e=>{
  if(!md)return;
  const dx=e.clientX-md.x;
  if(!md.drag){if(Math.abs(dx)<8||Math.abs(dx)<Math.abs(e.clientY-md.y))return;md.drag=true;track.style.scrollSnapType='none';track.classList.add('dragging')}
  track.scrollLeft=md.start-dx;
});
track.addEventListener('dragstart',e=>e.preventDefault());
addEventListener('pointercancel',()=>{if(md){md=null;track.classList.remove('dragging');track.style.scrollSnapType='';goTo(Math.round(track.scrollLeft/track.clientWidth))}});
addEventListener('pointerup',e=>{
  if(!md)return;const m=md;md=null;
  if(!m.drag)return;
  const dx=e.clientX-m.x;track.classList.remove('dragging');
  const i=Math.max(0,Math.min(cards.length-1,Math.round(m.start/track.clientWidth)+(Math.abs(dx)>60?(dx<0?1:-1):0)));
  track.scrollTo({left:i*track.clientWidth,behavior:reduce?'auto':'smooth'});
  setTimeout(()=>{track.style.scrollSnapType=''},450);
  /* swallow the click that ends a drag so it doesn't close the card */
  const stop=ev=>{ev.stopPropagation();ev.preventDefault()};track.addEventListener('click',stop,{capture:true,once:true});setTimeout(()=>track.removeEventListener('click',stop,{capture:true}),50);
});
/* copy a link (telemedicine room URLs); works on the page and inside an opened card */
d.addEventListener('click',e=>{const b=e.target.closest('[data-copy]');if(!b)return;e.preventDefault();e.stopPropagation();
  const u=b.dataset.copy,done=()=>{const o=b.textContent;b.textContent=b.dataset.done||'Copied';setTimeout(()=>{b.textContent=o},1600)};
  const fallback=()=>{const ta=d.createElement('textarea');ta.value=u;ta.setAttribute('readonly','');ta.style.cssText='position:fixed;opacity:0;top:0';d.body.appendChild(ta);ta.select();try{d.execCommand('copy');done()}catch(err){}ta.remove()};
  if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(u).then(done,fallback);else fallback()},true);
/* presentation mode: open any page with ?scroll to glide from top to bottom on its own (for demos and screen recordings).
   &lead=seconds to hold at the top (default 4), &dur=seconds for the whole scroll (default 45).
   A wheel, touch, key or click stops it. Without ?scroll nothing here runs. */
(()=>{let q;try{q=new URLSearchParams(location.search)}catch(e){return}
  if(!q.has('scroll'))return;
  const num=(k,def)=>{const v=parseFloat(q.get(k));return isFinite(v)&&v>=0?v:def};
  const lead=num('lead',4)*1000,dur=Math.max(1,num('dur',45))*1000;
  try{history.scrollRestoration='manual'}catch(e){}
  root.style.scrollBehavior='auto';
  let stopped=false,raf=0;
  const stop=()=>{stopped=true;cancelAnimationFrame(raf)};
  const arm=()=>['wheel','touchstart','keydown','mousedown'].forEach(ev=>W.addEventListener(ev,stop,{passive:true,once:true}));
  const to=y=>W.scrollTo({top:y,left:0,behavior:'instant'});
  const ease=p=>.5-Math.cos(Math.PI*p)/2;  // slow start, a little faster in the middle, slow finish
  const run=()=>{if(stopped)return;const t0=performance.now();
    const step=now=>{if(stopped)return;const p=Math.min(1,(now-t0)/dur);
      const max=Math.max(0,root.scrollHeight-innerHeight);  // measured every frame: lazy images can change the height
      to(Math.round(ease(p)*max));
      if(p<1)raf=requestAnimationFrame(step);else{to(max)}};
    raf=requestAnimationFrame(step)};
  const begin=()=>{to(0);arm();setTimeout(run,lead)};
  // wait for the opening cover (if it is showing) to finish, then hold at the top for `lead`
  const ready=()=>{const ic=d.getElementById('intro');if(ic&&ic.isConnected){setTimeout(ready,100);return}begin()};
  if(d.readyState==='complete')ready();else W.addEventListener('load',ready,{once:true});
})();
}
