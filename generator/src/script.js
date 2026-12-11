(()=>{const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const TEL='+19042263688',EMAIL='maustin@docksdecksandmore.com';
// intro
const it=$('.intro');if(it){if(RM||sessionStorage.getItem('ddm-intro')){it.remove()}else{sessionStorage.setItem('ddm-intro','1');it.hidden=false;const end=()=>{if(!it.isConnected)return;it.classList.add('out');setTimeout(()=>it.remove(),500);removeEventListener('keydown',end)};it.addEventListener('click',end);addEventListener('keydown',end);setTimeout(end,2200)}}
// menu
const bg=$('.burger'),mn=$('#mnav');if(bg)bg.addEventListener('click',()=>{const o=bg.getAttribute('aria-expanded')!=='true';bg.setAttribute('aria-expanded',o);mn.hidden=!o;bg.setAttribute('aria-label',o?'Close menu':'Open menu')});
// live hours badge (America/New_York): Mon-Fri 7-18
$$('[data-live]').forEach(el=>{const p=new Intl.DateTimeFormat('en-US',{timeZone:'America/New_York',weekday:'short',hour:'numeric',hour12:false,minute:'numeric'}).formatToParts(new Date());const g=t=>p.find(x=>x.type===t).value;const d=g('weekday'),h=+g('hour')%24+(+g('minute'))/60;const wk=!['Sat','Sun'].includes(d);const open=wk&&h>=7&&h<18;el.textContent=open?'Open now · until 6 PM':(wk&&h<7?'Opens today at 7 AM':'Closed · opens '+(d==='Fri'||d==='Sat'?'Monday':'tomorrow')+' 7 AM');el.classList.toggle('closed',!open)});
// photo frame: buttons outside any transform; act on pointer release with capture
$$('[data-frame]').forEach(fr=>{const sl=$$('.fs',fr),dots=$$('.f-dots b',fr);if(sl.length<2)return;let i=0,t,busy=false,manualUntil=0;
 const show=j=>{sl[i].classList.remove('on');i=j;sl[i].classList.add('on');dots.forEach((d,k)=>d.classList.toggle('on',k===i))};show(0);
 const go=d=>{if(busy)return;const j=(i+d+sl.length)%sl.length;const im=$('img',sl[j]);im.loading='eager';if(RM){show(j);return}busy=true;fr.classList.remove('lay');void fr.offsetWidth;fr.classList.add('lay');setTimeout(()=>show(j),430);setTimeout(()=>{busy=false;fr.classList.remove('lay')},1150)};
 const auto=()=>{clearInterval(t);if(!RM)t=setInterval(()=>{if(!document.hidden&&!fr.matches(':hover')&&!fr.querySelector(':focus-visible')&&Date.now()>manualUntil&&vis)go(1)},5200)};
 let vis=true;new IntersectionObserver(e=>vis=e[0].isIntersecting).observe(fr);
 $$('[data-fnav]',fr).forEach(b=>{let armed=false,pt=false;const act=()=>{manualUntil=Date.now()+8000;busy=false;go(+b.dataset.fnav);auto()};
  b.addEventListener('pointerdown',e=>{if(e.button!==0)return;armed=true;pt=true;b.classList.add('pressed');try{b.setPointerCapture(e.pointerId)}catch(_){}});
  b.addEventListener('pointerup',e=>{b.classList.remove('pressed');if(!armed)return;armed=false;const r=b.getBoundingClientRect();if(e.clientX>=r.left-14&&e.clientX<=r.right+14&&e.clientY>=r.top-14&&e.clientY<=r.bottom+14)act()});
  b.addEventListener('pointercancel',()=>{armed=false;b.classList.remove('pressed')});
  b.addEventListener('click',e=>{if(pt&&e.detail!==0){pt=false;return}act()})});
 setTimeout(()=>sl.forEach(s=>$('img',s).loading='eager'),1500);auto()});
// walk tabs
const wt=$$('.w-tabs [role=tab]');if(wt.length){const segs=$$('.w-seg');let cur=0,user=false,tm;
 const sel=(k,f)=>{cur=k;wt.forEach((b,j)=>{b.setAttribute('aria-selected',j===k);b.tabIndex=j===k?0:-1});$$('.w-panel').forEach((p,j)=>p.hidden=j!==k);segs.forEach(s=>s.classList.toggle('on',+s.dataset.seg===k));const im=$('#wp'+k+' img');if(im)im.loading='eager';if(f)wt[k].focus()};
 wt.forEach((b,j)=>{b.addEventListener('click',()=>{user=true;sel(j)});b.addEventListener('keydown',e=>{let k=null;if(e.key==='ArrowRight')k=(cur+1)%wt.length;if(e.key==='ArrowLeft')k=(cur-1+wt.length)%wt.length;if(e.key==='Home')k=0;if(e.key==='End')k=wt.length-1;if(k!==null){e.preventDefault();user=true;sel(k,true)}})});
 segs.forEach(s=>s.addEventListener('click',()=>{user=true;sel(+s.dataset.seg)}));sel(0);
 if(!RM)tm=setInterval(()=>{if(!user&&!document.hidden)sel((cur+1)%wt.length)},4200)}
// PT tool
const pb=$$('.pt-tabs [role=tab]');if(pb.length){const tag=$('.pt-tag');const set=(b,f)=>{pb.forEach(x=>{x.setAttribute('aria-selected',x===b);x.tabIndex=x===b?0:-1});$('.pt-v b',tag).textContent=b.dataset.v;$('.pt-d',tag).textContent=b.dataset.d;if(f)b.focus();if(!RM){tag.animate([{transform:'rotate(-2deg) scale(.96)'},{transform:'rotate(-2deg) scale(1)'}],{duration:260})}};
 pb.forEach((b,j)=>{b.addEventListener('click',()=>set(b));b.addEventListener('keydown',e=>{const d=e.key==='ArrowDown'||e.key==='ArrowRight'?1:e.key==='ArrowUp'||e.key==='ArrowLeft'?-1:0;if(d){e.preventDefault();set(pb[(j+d+pb.length)%pb.length],true)}})})}
// quote form
$$('[data-quote]').forEach(f=>{let via='mail';$$('button[type=submit]',f).forEach(b=>b.addEventListener('click',()=>via=b.dataset.via));
 f.addEventListener('submit',e=>{e.preventDefault();const v=n=>(f.elements[n].value||'').trim();const note=$('.qf-note',f);if(!v('name')||!v('phone')){note.textContent='Please add your name and phone so we can reach you.';(v('name')?f.elements.phone:f.elements.name).focus();return}
  const body=`Quote request\nName: ${v('name')}\nPhone: ${v('phone')}\nProject: ${v('project')}\nProperty city: ${v('city')}\nDetails: ${v('msg')}`;
  const url=via==='sms'?`sms:${TEL}?&body=${encodeURIComponent(body)}`:`mailto:${EMAIL}?subject=${encodeURIComponent('Quote request: '+v('project'))}&body=${encodeURIComponent(body)}`;
  f._last=url;note.textContent=via==='sms'?'Opening your messages app…':'Opening your email app…';location.href=url})});
// gallery filter + lightbox
const chips=$$('.g-chips button');chips.forEach(c=>c.addEventListener('click',()=>{chips.forEach(x=>x.setAttribute('aria-pressed',x===c));$$('.gal .g-i').forEach(g=>g.hidden=!(c.dataset.gf==='all'||g.dataset.gc===c.dataset.gf))}));
const dlg=$('.tlb');if(dlg){let list=[],k=0;const im=$('img',dlg);const open=j=>{k=j;const s=list[k];im.src=s.currentSrc.replace('-800.','-1600.')||s.src;im.alt=s.alt};
 $$('.gal .g-i').forEach(b=>b.addEventListener('click',()=>{list=$$('.gal .g-i:not([hidden]) img');open(list.indexOf($('img',b)));dlg.showModal()}));
 $('.tlb-x',dlg).onclick=()=>dlg.close();$('.tlb-p',dlg).onclick=()=>open((k-1+list.length)%list.length);$('.tlb-n',dlg).onclick=()=>open((k+1)%list.length);
 dlg.addEventListener('keydown',e=>{if(e.key==='ArrowRight')open((k+1)%list.length);if(e.key==='ArrowLeft')open((k-1+list.length)%list.length)});dlg.addEventListener('click',e=>{if(e.target===dlg)dlg.close()})}
// reveals + counters
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.15});
$$('.tide').forEach(t=>RM?t.classList.add('in'):io.observe(t));
if(!RM)$$('.svc-c,.rv,.st,.w-stage,.tg,.fq,.rel-c,.g-i,.qf').forEach((el,j)=>{const r=el.getBoundingClientRect();if(r.top>innerHeight){el.classList.add('reveal');el.style.transitionDelay=(j%4)*70+'ms';io.observe(el)}});
// scroll: meter, sun drift, steps
const D=document.documentElement,rail=$('.st-rail'),stp=$$('.steps .st');let tk=false;
const onS=()=>{tk=false;const sp=scrollY/Math.max(1,D.scrollHeight-innerHeight);D.style.setProperty('--sp',sp.toFixed(4));D.style.setProperty('--hs',Math.min(1,scrollY/innerHeight).toFixed(3));
 if(rail){const r=rail.getBoundingClientRect();const q=Math.max(0,Math.min(1,(innerHeight*.85-r.top)/(innerHeight*.6)));rail.style.setProperty('--q',q.toFixed(3));stp.forEach((s,j)=>{if(q>=(j+.5)/stp.length)s.classList.add('on')})}};
addEventListener('scroll',()=>{if(!tk){tk=true;requestAnimationFrame(onS)}},{passive:true});onS();
// marsh grass canvases
$$('canvas.grass').forEach(cv=>{const cx=cv.getContext('2d');let W,H,bl=[],run=false,t0=0;const DPR=Math.min(2,devicePixelRatio||1);
 const size=()=>{W=cv.clientWidth;H=cv.clientHeight;cv.width=W*DPR;cv.height=H*DPR;cx.setTransform(DPR,0,0,DPR,0,0);const n=Math.min(420,Math.round(W/3.2));bl=[];for(let k=0;k<n;k++){const z=Math.random();bl.push({x:Math.random()*W,h:H*(.3+z*.7),w:1+z*2.4,z,ph:Math.random()*6.28,c:z})}bl.sort((a,b)=>a.z-b.z);ff=[];for(let k=0;k<Math.round(W/60);k++)ff.push({x:Math.random()*W,y:H*(.2+Math.random()*.6),p:Math.random()*6.28})};
 let ff=[];
 const draw=t=>{cx.clearRect(0,0,W,H);for(const b of bl){const sw=Math.sin(t/1400+b.ph+b.x/180)*(6+b.z*14);cx.strokeStyle=b.z>.8?`rgba(214,160,74,${.7})`:`rgba(${Math.round(40+b.z*50)},${Math.round(22+b.z*24)},${Math.round(48+b.z*20)},${.75+b.z*.25})`;cx.lineWidth=b.w;cx.beginPath();cx.moveTo(b.x,H);cx.quadraticCurveTo(b.x+sw*.3,H-b.h*.55,b.x+sw,H-b.h);cx.stroke()}
  for(const f of ff){const a=(Math.sin(t/600+f.p)+1)/2;cx.fillStyle=`rgba(255,225,140,${a*.9})`;cx.beginPath();cx.arc(f.x+Math.sin(t/2000+f.p)*20,f.y+Math.cos(t/1700+f.p)*10,1.6+a*1.4,0,7);cx.fill()}};
 const loop=t=>{if(!run)return;draw(t);requestAnimationFrame(loop)};
 size();draw(0);addEventListener('resize',()=>{size();draw(performance.now())});
 if(!RM)new IntersectionObserver(e=>{const v=e[0].isIntersecting;if(v&&!run){run=true;requestAnimationFrame(loop)}else if(!v)run=false}).observe(cv)});
// easter egg: type "sunset"
let buf='';addEventListener('keydown',e=>{if(e.target.closest('input,textarea,select'))return;buf=(buf+e.key.toLowerCase()).slice(-6);if(buf==='sunset'){const d=document.createElement('div');d.className='egg';d.innerHTML='<b>Golden hour.</b>';document.body.appendChild(d);setTimeout(()=>d.remove(),3600)}});
})();
