{
const $=(s,c=document)=>c.querySelector(s), $$=(s,c=document)=>[...c.querySelectorAll(s)];
const clamp=(v,a=0,b=1)=>Math.min(b,Math.max(a,v));
const pad=n=>String(n).padStart(2,'0');
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;

/* ---------- gate (arch hero) ---------- */
const gate=$('.gate');
let G=null;
function layoutGate(){
  if(!gate)return;
  const st=$('.stick',gate), w=st.clientWidth, h=st.clientHeight, mob=w<760;
  const yb=h*(mob?.72:.74), H=h*(mob?.5:.64);
  const aw=mob?Math.min(w*.72,H*.86):Math.min(w*.33,H*.78);
  const rx=aw/2, ry=Math.min(aw*.66,H*.6), yt=yb-(H-ry);
  const x0=(w-aw)/2, x1=x0+aw;
  const svg=$('.mask',gate);
  svg.setAttribute('viewBox',`0 0 ${w} ${h}`);
  $('path',svg).setAttribute('d',`M${-3*w} ${-3*h}H${4*w}V${4*h}H${-3*w}Z M${x0} ${yb}L${x0} ${yt}A${rx} ${ry} 0 0 1 ${x1} ${yt}L${x1} ${yb}Z`);
  const ox=w/2, oy=(yt+yb)/2;
  const sEnd=Math.max(w*1.15/aw, oy/(oy-yt), (h-oy)/(yb-oy))*1.12;
  svg.style.transformOrigin=`${ox}px ${oy}px`;
  const mark=$('.mark',gate); mark.style.top=(yt+ (yb-yt)*.08)+'px';
  G={st,svg,sEnd,mark,photo:$('.photo',gate),lead:$('.lead',gate),cap:$('.cap',gate),shade:$('.shade',gate)};
  tickGate();
}
const io2=t=>t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2;
let gateT=0;
function tickGate(){
  if(!G)return;
  const r=gate.getBoundingClientRect(), span=gate.offsetHeight-innerHeight;
  const p=reduce?1:clamp(-r.top/Math.max(1,span));
  const t=clamp(p/.78); gateT=t; const e=io2(t);
  const s=Math.pow(G.sEnd,e);
  G.svg.style.transform=`scale(${s})`;
  G.photo.style.transform=`scale(${1.28-.28*e})`;
  G.mark.style.opacity=clamp(1-t*2.4);
  G.mark.style.transform=`translate(-50%,-50%) translateY(${-t*70}px) scale(${1-t*.12})`;
  G.lead.style.opacity=clamp(1-t*4);
  G.lead.style.transform=`translateY(${t*30}px)`;
  const c=clamp((t-.78)/.22);
  G.cap.style.opacity=c; G.cap.style.transform=`translateY(${(1-c)*16}px)`;
  G.shade.style.opacity=c;
  G.cap.style.pointerEvents=c>.5?'auto':'none';
}

/* ---------- chrome ---------- */
const chrome=$('.chrome'), wa=$('.wa');
function tickChrome(){
  const y=36; let dark=false, dk=false;
  for(const s of $$('[data-dark]')){const r=s.getBoundingClientRect();if(r.top<=y&&r.bottom>=y){dark=dk=true;break}}
  if(gate&&!gate.querySelector('.mark.plain')){const r=gate.getBoundingClientRect();if(r.top<=0&&r.bottom>y&&gateT>.3)dark=true}
  const pastGate=gate?gate.getBoundingClientRect().bottom<y:scrollY>40;
  chrome.classList.toggle('on-dark',dark);
  chrome.classList.toggle('dk',dk&&!document.body.classList.contains('menu-open'));
  chrome.classList.toggle('solid',!dark&&pastGate);
  if(wa)wa.classList.toggle('show',scrollY>innerHeight*.9);
}

/* ---------- services sticky list ---------- */
const svc=$('.svc');
let svcIdx=-1;
function setSvc(i){
  if(i===svcIdx)return; svcIdx=i;
  $$('.svc li').forEach((li,k)=>li.classList.toggle('on',k===i));
  $$('.svc figure img').forEach((im,k)=>im.classList.toggle('on',k===i));
  const cap=$('.svc figcaption'); if(cap)cap.textContent=$$('.svc li .t')[i].textContent;
}
function tickSvc(){
  if(!svc)return;
  const n=$$('.svc li').length, r=svc.getBoundingClientRect(), span=svc.offsetHeight-innerHeight;
  const p=clamp(-r.top/Math.max(1,span));
  setSvc(Math.min(n-1,Math.floor(p*n)));
}
if(svc){
  setSvc(0);
  $$('.svc li button').forEach((b,i)=>b.addEventListener('click',()=>{
    const n=$$('.svc li').length, span=svc.offsetHeight-innerHeight;
    const top=svc.getBoundingClientRect().top+scrollY+span*((i+.5)/n);
    scrollTo({top,behavior:reduce?'auto':'smooth'});
  }));
}

/* ---------- loop ---------- */
let raf=0;
function frame(){raf=0;tickGate();tickChrome();tickSvc()}
addEventListener('scroll',()=>{if(!raf)raf=requestAnimationFrame(frame)},{passive:true});
addEventListener('resize',()=>{layoutGate();frame()});
layoutGate();frame();

/* ---------- menu ---------- */
const mb=$('.menu-btn');
if(mb){
  const set=o=>{document.body.classList.toggle('menu-open',o);mb.setAttribute('aria-expanded',o);mb.textContent=o?'Close':'Menu';document.body.style.overflow=o?'hidden':''};
  mb.addEventListener('click',()=>set(!document.body.classList.contains('menu-open')));
  $$('.sheet a').forEach(a=>a.addEventListener('click',()=>set(false)));
  addEventListener('keydown',e=>{if(e.key==='Escape'&&document.body.classList.contains('menu-open'))set(false)});
}

/* ---------- reveal ---------- */
const ob=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');ob.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px'});
$$('.rv').forEach(el=>ob.observe(el));

/* ---------- filters ---------- */
$$('.chip[data-f]').forEach(c=>c.addEventListener('click',()=>{
  $$('.chip[data-f]').forEach(x=>x.setAttribute('aria-pressed',x===c));
  const f=c.dataset.f;
  $$('.grid .card').forEach(k=>k.classList.toggle('hide',f!=='all'&&k.dataset.op!==f));
}));

/* ---------- gallery + lightbox ---------- */
const gal=$('.gal');
if(gal){
  const imgs=$$('button img',gal).map(i=>i.src), lb=$('.lb'), li=$('#lbImg'), cnt=$('#lbCnt'); let cur=0;
  const show=i=>{cur=(i+imgs.length)%imgs.length;li.src=imgs[cur];cnt.textContent=pad(cur+1)+' / '+pad(imgs.length)};
  const open=i=>{show(i);lb.classList.add('open');document.body.style.overflow='hidden';$('.x',lb).focus()};
  const close=()=>{lb.classList.remove('open');document.body.style.overflow=''};
  $$('button',gal).forEach((b,i)=>b.addEventListener('click',()=>open(i)));
  $('.x',lb).onclick=close;$('.pv',lb).onclick=()=>show(cur-1);$('.nx',lb).onclick=()=>show(cur+1);
  lb.addEventListener('click',e=>{if(e.target===lb)close()});
  addEventListener('keydown',e=>{if(!lb.classList.contains('open'))return;if(e.key==='Escape')close();if(e.key==='ArrowRight')show(cur+1);if(e.key==='ArrowLeft')show(cur-1)});
  const more=$('#galMore');
  if(more)more.addEventListener('click',()=>{gal.classList.add('all');more.parentElement.remove()});
}

/* ---------- form (mailto until a form backend is connected) ---------- */
const form=$('form.f');
if(form)form.addEventListener('submit',e=>{
  e.preventDefault();
  const d=new FormData(form), m=$('.msg',form);
  if(!d.get('name')||!/^\S+@\S+\.\S+$/.test(d.get('email')||'')){m.textContent='Please enter your name and a valid email address.';return}
  if(!$('#f-ok').checked){m.textContent='Please accept the privacy policy to send your enquiry.';return}
  const body=`Name: ${d.get('name')}\nEmail: ${d.get('email')}\nPhone: ${d.get('phone')||'-'}\nInterested in: ${d.get('interest')}\n\n${d.get('message')||''}`;
  location.href='mailto:mafe@theaddressibiza.com?subject='+encodeURIComponent('Website enquiry · '+d.get('interest'))+'&body='+encodeURIComponent(body);
  m.textContent='Your email app will open with the enquiry ready to send to mafe@theaddressibiza.com.';
});
}
