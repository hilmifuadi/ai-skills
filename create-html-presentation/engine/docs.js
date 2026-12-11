{
const CFG=JSON.parse(document.getElementById('hk-cfg').textContent),T=CFG.T,IDX=JSON.parse(document.getElementById('hk-idx').textContent);
const $=s=>document.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const store={get(k,d){try{const v=localStorage.getItem('hk.'+CFG.id+'.'+k);return v==null?d:v}catch(e){return d}},set(k,v){try{localStorage.setItem('hk.'+CFG.id+'.'+k,v)}catch(e){}}};
const pages=$$('article.page'),byId=Object.fromEntries(pages.map(p=>[p.id,p]));
let cur=null,spy=null;

function toast(t){const z=$('#toast');z.textContent=t;z.classList.add('on');clearTimeout(toast.t);toast.t=setTimeout(()=>z.classList.remove('on'),1400)}

// routing: #page or #page--section
function parse(h){h=decodeURIComponent((h||'').replace(/^#/,''));if(!h)return{p:'home',s:null};
  const k=h.indexOf('--'),p=k>0?h.slice(0,k):h;if(byId[p])return{p,s:k>0?h:null};
  const el=document.getElementById(h);if(el){const a=el.closest('article.page');if(a)return{p:a.id,s:h}}return{p:'home',s:null}}
function route(){const {p,s}=parse(location.hash);const page=byId[p]||byId.home;
  if(cur!==page){pages.forEach(x=>x.hidden=x!==page);cur=page;buildToc();sideState()}
  document.title=(page.id==='home'?'':page.dataset.title+' | ')+CFG.title;
  document.body.classList.remove('nav');$('.menu').setAttribute('aria-expanded',false);
  if(s){const el=document.getElementById(s);if(el)requestAnimationFrame(()=>el.scrollIntoView({block:'start'}))}else scrollTo(0,0)}
addEventListener('hashchange',route);

function sideState(){$$('.side .nl').forEach(a=>a.classList.toggle('on',a.dataset.p===cur.id));
  $$('.side .subs').forEach(u=>u.innerHTML='');
  const a=$(`.side .nl[data-p="${CSS.escape(cur.id)}"]`);
  if(a){const u=a.parentElement.querySelector('.subs');if(u)u.innerHTML=$$('h2.sec',cur).map(h=>`<li><a href="#${h.id}" data-h="${h.id}">${label(h)}</a></li>`).join('');
    const r=a.getBoundingClientRect(),side=$('.side');if(r.top<70||r.bottom>innerHeight-20)a.scrollIntoView({block:'center'})}}
function label(h){const c=h.cloneNode(true);c.querySelectorAll('.hl').forEach(x=>x.remove());return c.innerHTML}
function buildToc(){const hs=$$('h2.sec,h3.sec',cur);$('#toc').innerHTML=hs.map(h=>`<a href="#${h.id}" data-h="${h.id}" class="${h.tagName.toLowerCase()}">${label(h)}</a>`).join('');
  if(spy)spy.disconnect();if(!hs.length)return;
  const vis=new Map();spy=new IntersectionObserver(es=>{es.forEach(e=>vis.set(e.target.id,e.isIntersecting));
    let on=null;for(const h of hs){if(vis.get(h.id)){on=h.id;break}}
    if(!on){for(const h of hs){if(h.getBoundingClientRect().top<120)on=h.id}}
    $$('#toc a,.side .subs a').forEach(a=>a.classList.toggle('on',a.dataset.h===on))},{rootMargin:'-70px 0px -65% 0px'});
  hs.forEach(h=>spy.observe(h))}

// heading links copy the address
document.addEventListener('click',e=>{const a=e.target.closest('a.hl');if(!a)return;e.preventDefault();history.pushState(null,'',a.getAttribute('href'));route();
  copy(location.href).then(ok=>toast(ok?T.copied:location.href))});
function copy(text){return new Promise(res=>{if(navigator.clipboard&&window.isSecureContext){navigator.clipboard.writeText(text).then(()=>res(true),()=>res(fallback()))}else res(fallback());
  function fallback(){const t=document.createElement('textarea');t.value=text;t.style.cssText='position:fixed;opacity:0';document.body.append(t);t.select();let ok=false;try{ok=document.execCommand('copy')}catch(e){}t.remove();return ok}})}
$$('pre.cd').forEach(p=>{const b=document.createElement('button');b.type='button';b.className='cpb';b.textContent=T.copy;
  b.onclick=()=>copy(p.querySelector('code').textContent).then(ok=>{b.textContent=ok?T.copied:T.press_ctrl_c;b.classList.toggle('ok',ok);setTimeout(()=>{b.textContent=T.copy;b.classList.remove('ok')},1800)});p.append(b)});

// theme, print, menu
$('#theme').onclick=()=>{const d=document.documentElement,n=d.dataset.theme==='night'?'paper':'night';d.dataset.theme=n;store.set('theme',n)};
$('#print').onclick=()=>print();
$('.menu').onclick=()=>{const on=document.body.classList.toggle('nav');$('.menu').setAttribute('aria-expanded',on)};
$('.scrim').onclick=()=>document.body.classList.remove('nav');
$('.totop').onclick=e=>{e.preventDefault();scrollTo({top:0,behavior:'smooth'})};

// filterable tables
$$('.dtab').forEach(box=>{const q=box.querySelector('input'),rows=$$('tbody tr',box),cnt=box.querySelector('.cnt');
  const upd=()=>{const w=q.value.trim().toLowerCase();let n=0;rows.forEach(r=>{const ok=!w||r.textContent.toLowerCase().includes(w);r.hidden=!ok;if(ok)n++});cnt.textContent=T.rows_of.replace('{n}',n).replace('{t}',rows.length)};
  q.addEventListener('input',upd);upd()});

// search
const pal=$('.pal'),q=$('#q'),res=$('#res');let hits=[],sel=0,lastFocus=null;
const norm=s=>s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'');
const DOCS=IDX.map(d=>({...d,nt:norm(d.t),np:norm(d.p),ng:norm(d.g),nx:norm(d.x)}));
function openPal(){lastFocus=document.activeElement;pal.hidden=false;q.value='';search();q.focus()}
function closePal(){pal.hidden=true;if(lastFocus&&lastFocus.focus)lastFocus.focus()}
function escH(s){return s.replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]))}
function hl(text,terms){let h=escH(text);terms.forEach(t=>{if(!t)return;const re=new RegExp('('+t.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')+')','ig');h=h.replace(re,'<mark>$1</mark>')});return h}
function snippet(d,terms){const x=d.x;if(!x)return'';const nx=d.nx;let at=-1;for(const t of terms){const k=nx.indexOf(t);if(k>=0&&(at<0||k<at))at=k}
  if(at<0)return x.slice(0,150);const s=Math.max(0,at-50);return(s?'…':'')+x.slice(s,s+170)+(s+170<x.length?'…':'')}
function search(){const terms=norm(q.value.trim()).split(/\s+/).filter(Boolean);
  if(!terms.length){hits=DOCS.filter(d=>d.h===d.h.split('--')[0]).slice(0,10)}
  else{hits=DOCS.map(d=>{let sc=0;for(const t of terms){let s=0;if(d.nt.includes(t))s+=d.nt.startsWith(t)?14:10;if(d.np.includes(t))s+=4;if(d.ng.includes(t))s+=2;
      const k=d.nx.indexOf(t);if(k>=0)s+=1+Math.min(3,(d.nx.split(t).length-1)*.5);if(!s)return null;sc+=s}return{d,sc}}).filter(Boolean).sort((a,b)=>b.sc-a.sc).slice(0,24).map(x=>x.d)}
  sel=0;render(terms)}
function render(terms){if(!hits.length){res.innerHTML=`<li class="empty">${escH(T.docs_noresult)} <b>${escH(q.value)}</b></li>`;return}
  res.innerHTML=hits.map((d,i)=>`<li role="option"><a href="#${d.h}" class="${i===sel?'on':''}" data-i="${i}"><span class="rp">${escH(d.g?d.g+' / '+d.p:d.p)}</span><span class="rt">${hl(d.t,terms)}</span><span class="rx">${hl(snippet(d,terms),terms)}</span></a></li>`).join('')}
function move(k){if(!hits.length)return;sel=(sel+k+hits.length)%hits.length;$$('#res a').forEach((a,i)=>a.classList.toggle('on',i===sel));const a=$$('#res a')[sel];if(a)a.scrollIntoView({block:'nearest'})}
q.addEventListener('input',search);
q.addEventListener('keydown',e=>{if(e.key==='ArrowDown'){e.preventDefault();move(1)}else if(e.key==='ArrowUp'){e.preventDefault();move(-1)}
  else if(e.key==='Enter'){const d=hits[sel];if(d){pal.hidden=true;location.hash=d.h;if(parse(location.hash).s===d.h)route()}}else if(e.key==='Escape'){e.preventDefault();closePal()}});
res.addEventListener('click',e=>{if(e.target.closest('a'))pal.hidden=true});
pal.addEventListener('click',e=>{if(e.target===pal)closePal()});
$$('[data-search]').forEach(b=>b.onclick=openPal);
addEventListener('keydown',e=>{const k=e.key;
  if((e.ctrlKey||e.metaKey)&&k.toLowerCase()==='k'){e.preventDefault();pal.hidden?openPal():closePal();return}
  if(e.target instanceof Element&&e.target.matches('input,textarea,select'))return;
  if(k==='/'&&pal.hidden){e.preventDefault();openPal()}
  else if(k==='Escape')document.body.classList.remove('nav')});
addEventListener('beforeprint',()=>pages.forEach(p=>p.dataset.was=p.hidden));
route();
}
