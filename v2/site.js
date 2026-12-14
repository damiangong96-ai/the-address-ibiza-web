{
const $=(s,c=document)=>c.querySelector(s), $$=(s,c=document)=>[...c.querySelectorAll(s)];
const cl=(v,a=0,b=1)=>Math.min(b,Math.max(a,v));
const lerp=(a,b,t)=>a+(b-a)*t;
const ease=t=>1-Math.pow(1-t,3);
const pad=n=>String(n).padStart(2,'0');
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const mob=()=>innerWidth<=800;
/* progress of a tall sticky section: 0 when its top hits viewport top, 1 when its bottom hits viewport bottom */
const sp=el=>{const r=el.getBoundingClientRect();return cl(-r.top/Math.max(1,el.offsetHeight-innerHeight))};
/* progress of an element passing through the viewport: 0 entering at bottom, 1 leaving at top */
const vp=el=>{const r=el.getBoundingClientRect();return cl((innerHeight-r.top)/(innerHeight+r.height))};

/* menu */
const mb=$('.mbtn');
const setMenu=o=>{document.body.classList.toggle('menu-open',o);mb.setAttribute('aria-expanded',o);$('.mbtn span').textContent=o?'Close':'Menu';document.body.style.overflow=o?'hidden':''};
mb.addEventListener('click',()=>setMenu(!document.body.classList.contains('menu-open')));
$$('.menu a').forEach(a=>a.addEventListener('click',()=>setMenu(false)));
addEventListener('keydown',e=>{if(e.key==='Escape'&&document.body.classList.contains('menu-open'))setMenu(false)});

/* hero card cycler */
const hc=$('.hcard');
if(hc){const ims=$$('img',hc), names=$$('p span',hc);let i=0;
  const show=()=>{ims.forEach((m,k)=>m.classList.toggle('on',k===i));names.forEach(n=>n.style.transform=`translateY(${-100*i}%)`)};
  show(); if(!RM)setInterval(()=>{i=(i+1)%ims.length;show()},3600);}

/* reveal */
const ob=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');ob.unobserve(e.target)}}),{rootMargin:'0px 0px -10% 0px'});
$$('.rv').forEach(e=>ob.observe(e));

/* fill text: split words */
$$('.fill').forEach(el=>{
  const walk=n=>{[...n.childNodes].forEach(c=>{if(c.nodeType===3){const f=document.createDocumentFragment();c.textContent.split(/(\s+)/).forEach(t=>{if(!t)return;if(/^\s+$/.test(t))f.append(t);else{const s=document.createElement('span');s.className='w';s.textContent=t;f.append(s)}});c.replaceWith(f)}else if(c.nodeType===1&&!c.classList.contains('scr'))walk(c)})};
  walk(el);
});

/* day journey sizing */
const day=$('.day'), track=$('.track');
function sizeDay(){if(!day)return;if(mob()||RM){day.style.height='';return}day.style.height=(track.scrollWidth-innerWidth+innerHeight)+'px'}
/* arc geometry */
const arcPath=$('.arc .prog'), arcBase=$('.arc .base'), arcDot=$('.arc circle');let arcLen=0;
function sizeArc(){if(!arcPath)return;const w=innerWidth,h=innerHeight*.16;const d=`M ${w*.03} ${h*.86} Q ${w*.5} ${-h*.5} ${w*.97} ${h*.86}`;arcPath.setAttribute('d',d);arcBase.setAttribute('d',d);$('.arc svg').setAttribute('viewBox',`0 0 ${w} ${h}`);arcLen=arcPath.getTotalLength();arcPath.style.strokeDasharray=arcLen;
  $$('.arc text').forEach((t,i,a)=>{const p=arcPath.getPointAtLength(arcLen*(.04+.92*i/(a.length-1)));t.setAttribute('x',p.x);t.setAttribute('y',p.y-12);t.setAttribute('text-anchor','middle')})}

/* map */
const set=$('.set'), map=$('.map'), isl=$('.map .isl');
const PINS=window.PINS||[];
function mapTo(i){
  if(!map)return;
  if(i<0){map.style.transform='none';return}
  const W=isl.offsetWidth,H=isl.offsetHeight,p=PINS[i];
  const s=mob()?1.7:2.1, dx=(p.x/100-.5)*W, dy=(p.y/100-.5)*H;
  const tx=(mob()?innerWidth*.5:innerWidth*.34)-innerWidth/2-dx*s, ty=(mob()?innerHeight*.34:innerHeight*.5)-innerHeight/2-dy*s;
  map.style.transform=`translate(${tx}px,${ty}px) scale(${s})`;
}
let mapIdx=-2;
function setMap(i){
  if(i===mapIdx)return; mapIdx=i;
  set.classList.toggle('go',i>=0); mapTo(i);
  $$('.mpin').forEach((m,k)=>m.classList.toggle('on',k===i));
  if(i<0)return;
  const c=$('.mcard'), p=PINS[i];
  $$('.mcard .im img').forEach((m,k)=>m.classList.toggle('on',k===i));
  c.classList.add('fade');
  setTimeout(()=>{$('.mcard .k').textContent=p.k;$('.mcard .z').textContent=p.zone;$('.mcard h3').textContent=p.name;$('.mcard p').textContent=p.d;$('.mcard .ft b').textContent=p.price;$('.mcard .ft a').href=p.href;$('.mcard .n').textContent=['I','II','III','IV','V'][i];$('#coords').textContent=p.c;c.classList.remove('fade')},300);
}

/* privileges */
let privIdx=-1;
function setPriv(i){
  if(i===privIdx)return; privIdx=i;
  const lis=$$('.plist li'), ul=$('.plist ul');
  lis.forEach((l,k)=>l.classList.toggle('on',k===i));
  if(!mob()){const lh=lis[0].offsetHeight;ul.style.transform=`translateY(${-(i+.5)*lh}px)`}
  const d=$('.pdesc');d.style.opacity=0;setTimeout(()=>{d.textContent=lis[i].dataset.d;d.style.opacity=1},250);
  $$('.stack figure').forEach((f,k)=>{const on=k===i||k===i-1;f.classList.toggle('on',on);
    f.style.transform=k===i?'rotate(0deg) translateY(0)':k<i?`rotate(${k%2?4:-5}deg) translateY(-30px) scale(.94)`:`rotate(${k%2?6:-6}deg) translateY(60px)`;f.style.zIndex=k===i?3:1});
}

function hdrTone(){
  const hd=$('.hdr'); if(!hd)return; const y=44; let lt=false;
  for(const s of $$('[data-lt],.day')){const r=s.getBoundingClientRect();if(r.top<=y&&r.bottom>y){lt=s.classList.contains('day')?($('.day').dataset.tone==='l'):true;break}}
  hd.classList.toggle('lt',lt);
}
function frame(){
  raf=0;
  const H=innerHeight;
  hdrTone();
  /* whatsapp */
  const wa=$('.wa'); if(wa)wa.classList.toggle('show',scrollY>H*.9);
  if(RM)return;
  /* fill */
  $$('.fill').forEach(el=>{const ws=$$('.w',el),p=cl((vp(el)-.15)/.35);const n=Math.round(p*ws.length);ws.forEach((w,k)=>w.classList.toggle('on',k<n))});
  /* parallax */
  $$('[data-par]').forEach(el=>{const p=vp(el.parentElement)-.5;el.style.transform=`translateY(${p*parseFloat(el.dataset.par)}px)`});
  /* grow */
  const g=$('.grow'); if(g){const p=cl(vp(g)*1.6-.15);$('.grow .b').style.transform=`scale(${lerp(.78,1,ease(p))})`;$('.grow .a').style.transform=`translateY(${lerp(120,-40,p)}px)`;$('.grow .c').style.transform=`translateY(${lerp(200,-60,p)}px)`}
  /* philosophy lines */
  const ph=$('.philo h2'); if(ph){const p=cl((vp(ph)-.2)/.45);const ls=$$('.ln',ph);ls.forEach((l,k)=>{const lp=cl(p*ls.length-k);l.style.setProperty('--f',(lp*100)+'%')})}
  /* heirloom */
  $$('.heir>img,.bleed>img').forEach(im=>{const p=vp(im.parentElement);im.style.transform=`scale(${lerp(1.18,1,p)})`});
  /* portfolio deck */
  const pf=$('.pf'); if(pf&&!mob()){const p=sp(pf), cs=$$('.tcard'), n=cs.length;
    const dw=$('.deck').offsetWidth, cw=cs[0].offsetWidth, gap=dw*.035;
    cs.forEach((c,k)=>{const o=k-(n-1)/2;
      const spread=ease(cl((p-.08)/.45)), flip=ease(cl((p-.38)/.4));
      const x=lerp(o*cw*.42,o*(cw+gap),spread)-cw/2, y=lerp(Math.abs(o)*18,0,spread), rz=lerp(o*9,0,spread);
      c.style.transform=`translateX(${x}px) translateY(${y}px) rotate(${rz}deg) rotateY(${lerp(180,0,flip)}deg)`;})}
  /* threshold */
  const th=$('.thr'); if(th){const p=sp(th);
    $('.thr .stick>img').style.transform=`scale(${lerp(1.15,1,p)})`;
    const t=$('.thr .ttl');t.style.opacity=1-cl((p-.18)/.2);t.style.transform=`translateY(${-cl((p-.18)/.2)*60}px)`;
    const o=$('.orbits');o.style.opacity=cl((p-.3)/.25);o.style.transform=`rotate(${p*30}deg)`;
    const iv=$('.invite'),q=ease(cl((p-.35)/.4));iv.style.opacity=q;iv.style.transform=`translate(-50%,${lerp(-40,-50,q)}%) scale(${lerp(.6,1,q)})`;}
  /* day */
  if(day&&!mob()){const p=sp(day), max=track.scrollWidth-innerWidth;track.style.transform=`translateX(${-p*max}px)`;
    const mid=innerWidth/2;let bg=null,tone='l';$$('.pan').forEach(pn=>{const r=pn.getBoundingClientRect();if(r.left<=mid&&r.right>=mid){bg=pn.dataset.bg;tone=pn.dataset.tone||'l'}
      const lp=cl((innerWidth-r.left)/(innerWidth+r.width));
      $$('.col>div',pn).forEach((c,k)=>c.style.transform=`translateY(${(k?1:-1)*lerp(-120,120,lp)}px)`);
      const ci=$('.circ',pn);if(ci)ci.style.setProperty('--r',lerp(16,78,ease(cl((lp-.2)/.5)))+'%');});
    const st=$('.day .stick');if(bg)st.style.backgroundColor=bg;
    $('.arc').style.color=tone==='d'?'#f4efe6':'#1b1916';day.dataset.tone=tone;
    if(arcLen){arcPath.style.strokeDashoffset=arcLen*(1-p);const pt=arcPath.getPointAtLength(arcLen*p);arcDot.setAttribute('cx',pt.x);arcDot.setAttribute('cy',pt.y);
      const ts=$$('.arc text'),k=Math.min(ts.length-1,Math.floor(p*ts.length));ts.forEach((t,j)=>t.classList.toggle('on',j===k))}}
  /* privileges */
  const pv=$('.priv'); if(pv&&!mob()){const n=$$('.plist li').length;setPriv(Math.min(n-1,Math.floor(sp(pv)*n)))}
  /* map */
  if(set){const p=sp(set), n=PINS.length;setMap(p<.12?-1:Math.min(n-1,Math.floor((p-.12)/.88*n)))}
  /* collage */
  $$('.coll figure').forEach((f,k)=>{const p=vp(f.parentElement)-.5;f.style.transform=`translateY(${p*(k?-80:60)}px)`});
  /* private viewing reveal */
  hdrTone();
  const pvw=$('.pv'); if(pvw){const p=ease(sp(pvw));const f=$('.pv .stick>figure');f.style.setProperty('--i',lerp(18,0,p)+'%');f.style.setProperty('--j',lerp(30,0,p)+'%')}
}
let raf=0;
addEventListener('scroll',()=>{if(!raf)raf=requestAnimationFrame(frame)},{passive:true});
addEventListener('resize',()=>{sizeDay();sizeArc();mapIdx=-2;frame()});
addEventListener('load',()=>{sizeDay();sizeArc();frame()});
sizeDay();sizeArc();
if(mob()&&$('.plist'))setPriv(0);
frame();

/* lightbox */
const mas=$('.mas');
if(mas){const imgs=$$('img',mas).map(i=>i.src),lb=$('.lb'),li=$('#lbImg'),cn=$('#lbCnt');let cur=0;
  const show=i=>{cur=(i+imgs.length)%imgs.length;li.src=imgs[cur];cn.textContent=pad(cur+1)+' / '+pad(imgs.length)};
  const open=i=>{show(i);lb.classList.add('open');document.body.style.overflow='hidden';$('.x',lb).focus()};
  const close=()=>{lb.classList.remove('open');document.body.style.overflow=''};
  $$('button',mas).forEach((b,i)=>b.addEventListener('click',()=>open(i)));
  $('.x',lb).onclick=close;$('.pv2',lb).onclick=()=>show(cur-1);$('.nx',lb).onclick=()=>show(cur+1);
  lb.addEventListener('click',e=>{if(e.target===lb)close()});
  addEventListener('keydown',e=>{if(!lb.classList.contains('open'))return;if(e.key==='Escape')close();if(e.key==='ArrowRight')show(cur+1);if(e.key==='ArrowLeft')show(cur-1)});}

/* form */
const form=$('form.f');
if(form)form.addEventListener('submit',e=>{e.preventDefault();const d=new FormData(form),m=$('.msg',form);
  if(!d.get('name')||!/^\S+@\S+\.\S+$/.test(d.get('email')||'')){m.textContent='Please enter your name and a valid email address.';return}
  if(!$('#f-ok').checked){m.textContent='Please accept the privacy policy to send your enquiry.';return}
  const body=`Name: ${d.get('name')}\nEmail: ${d.get('email')}\nPhone: ${d.get('phone')||'-'}\nInterested in: ${d.get('interest')}\n\n${d.get('message')||''}`;
  location.href='mailto:mafe@theaddressibiza.com?subject='+encodeURIComponent('Website enquiry · '+d.get('interest'))+'&body='+encodeURIComponent(body);
  m.textContent='Your email app will open with the enquiry ready to send to mafe@theaddressibiza.com.';});
}
{
const nf=document.querySelector('.nf');
if(nf)nf.addEventListener('submit',e=>{e.preventDefault();const em=nf.querySelector('#n-email').value.trim(),m=nf.querySelector('.nmsg');
  if(!/^\S+@\S+\.\S+$/.test(em)){m.textContent='Please enter a valid email address.';return}
  if(!nf.querySelector('#n-ok').checked){m.textContent='Please accept the privacy policy to subscribe.';return}
  location.href='mailto:mafe@theaddressibiza.com?subject='+encodeURIComponent('Off-market list · subscription')+'&body='+encodeURIComponent('Please add me to the off-market list: '+em);
  m.textContent='Your email app will open to confirm the subscription.';});
}
