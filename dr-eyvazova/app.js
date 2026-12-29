const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const PHONE=CFG.phone,R=document.body.dataset.r||'';
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
/* ---- language ---- */
let LG=CFG.dl||'az';try{LG=localStorage.getItem(CFG.id+'-lang')||LG}catch(e){}
const L=(a,r)=>LG==='ru'&&r?r:a,onLang=[];
function setLang(l){LG=l;try{localStorage.setItem(CFG.id+'-lang',l)}catch(e){}document.documentElement.lang=l;document.documentElement.classList.remove('lw');
 $$('[data-ru]').forEach(e=>{if(e.dataset.az===undefined)e.dataset.az=e.innerHTML;e.innerHTML=l==='ru'?e.dataset.ru:e.dataset.az});
 $$('[data-ruph]').forEach(e=>{if(e.dataset.azph===undefined)e.dataset.azph=e.placeholder;e.placeholder=l==='ru'?e.dataset.ruph:e.dataset.azph});
 $$('.lang').forEach(b=>{b.textContent=l==='ru'?'AZ':'RU';b.setAttribute('aria-label',l==='ru'?'Azərbaycan dili':'Русский язык')});onLang.forEach(f=>f())}
/* ---- storage: in the finished site this is the clinic server ---- */
const DEF={posts:[],hide:[],prices:{},ann:{on:false,az:CFG.ann||'',ru:''},hrs:structuredClone(CFG.hrs),reqs:[]};
const DB={get(){try{return{...structuredClone(DEF),...JSON.parse(localStorage.getItem(CFG.id+'-db')||'{}')}}catch(e){return structuredClone(DEF)}},set(p){const d={...this.get(),...p};try{localStorage.setItem(CFG.id+'-db',JSON.stringify(d))}catch(e){toast(L('Yaddaş doludur','Память заполнена'))}return d}};
const wa=t=>'https://wa.me/'+PHONE+'?text='+encodeURIComponent(t),openWa=t=>window.open(wa(t),'_blank','noopener');
function toast(t){let e=$('.to');if(!e){e=document.createElement('div');e.className='to';e.setAttribute('role','status');document.body.append(e)}e.textContent=t;e.classList.add('on');clearTimeout(e._);e._=setTimeout(()=>e.classList.remove('on'),2400)}
const press=(box,b)=>$$('button,g',box).forEach(x=>x.setAttribute('aria-pressed',x===b));
const MA=['yan','fev','mar','apr','may','iyn','iyl','avq','sen','okt','noy','dek'],MR=['янв','фев','мар','апр','мая','июн','июл','авг','сен','окт','ноя','дек'],DA=['Baz','B.e','Ç.a','Çər','C.a','Cüm','Şən'],DR=['Вс','Пн','Вт','Ср','Чт','Пт','Сб'];
const dt=d=>d.getDate()+' '+L(MA,MR)[d.getMonth()],iso=d=>d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0'),fromIso=s=>{const[a,b,c]=s.split('-').map(Number);return new Date(a,b-1,c)};
const ART=window.ART||{};
const paintArt=()=>$$('[data-art]').forEach(e=>{const[n,a]=e.dataset.art.split(':');e.innerHTML=ART[n]?ART[n](...(a?[+a]:[])):''});
/* ---- posts ---- */
const allPosts=()=>{const d=DB.get();return[...d.posts.map(p=>({...p,own:1,u:R+'bloq/yazi/?id='+encodeURIComponent(p.id)})),...(window.POSTS||[]).map(p=>({...p,u:R+'bloq/'+p.id+'/'}))].filter(p=>!d.hide.includes(p.id))};
const pt=(p,k)=>LG==='ru'&&p[k+'_ru']?p[k+'_ru']:p[k];
const card=p=>`<a class="art" href="${esc(p.u)}"><div class="cv">${p.img?`<img src="${esc(p.img)}" alt="">`:(ART[p.art]||ART.note||(()=>''))()}</div><div class="mt"><b>${esc(pt(p,'cat'))}</b><span>${p.min||1} ${L('dəqiqə','мин.')}</span></div><h3>${esc(pt(p,'t'))}</h3></a>`;
/* ---- common boot ---- */
document.addEventListener('DOMContentLoaded',()=>{
 const F=document.createElement('div');F.className='md';F.setAttribute('role','dialog');F.innerHTML='<div class="in"><div class="x"><a target="_blank" rel="noopener"></a><button type="button" aria-label="Bağla">✕</button></div></div>';document.body.append(F);let last;
 const close=()=>{F.classList.remove('on');$('iframe',F)?.remove();last&&last.focus()};F.onclick=e=>{if(e.target===F||e.target.tagName==='BUTTON')close()};addEventListener('keydown',e=>e.key==='Escape'&&F.classList.contains('on')&&close());
 $$('.vid').forEach(b=>b.onclick=()=>{last=b;const i=document.createElement('iframe');i.src='https://www.instagram.com/reel/'+b.dataset.v+'/embed/';i.title=$('h3',b).textContent;i.allow='autoplay; encrypted-media; picture-in-picture';i.allowFullscreen=true;const a=$('a',F);a.href='https://www.instagram.com/reel/'+b.dataset.v+'/';a.textContent=L('Instagram-da aç','Открыть в Instagram');$('.in',F).append(i);F.classList.add('on');$('button',F).focus()});
 $$('.lang').forEach(b=>b.onclick=()=>setLang(LG==='ru'?'az':'ru'));
 const ui=()=>{const d=DB.get(),a=$('.ann');if(a){a.hidden=!d.ann.on;a.textContent=LG==='ru'&&d.ann.ru?d.ann.ru:d.ann.az}
  const n=new Date(),h=n.getHours(),op=!d.hrs.off.includes(n.getDay())&&h>=d.hrs.from&&h<d.hrs.to;$$('.op').forEach(e=>{e.classList.toggle('no',!op);e.textContent=op?L('İndi açıqdır','Сейчас открыто'):L('İndi bağlıdır, onlayn yazıla bilərsiniz','Сейчас закрыто, запишитесь онлайн')});$$('.hrx').forEach(e=>e.textContent=d.hrs.from+':00–'+d.hrs.to+':00');
  const nw=$('#news');if(nw)nw.innerHTML=allPosts().slice(0,3).map(card).join('')};
 onLang.push(ui);paintArt();ui();
 window.TOOLS&&TOOLS();
 window.PAGE&&window.PAGE();
 if(LG==='ru')setLang('ru');else{document.documentElement.lang='az';document.documentElement.classList.remove('lw');$$('.lang').forEach(b=>b.textContent='RU')}
});
