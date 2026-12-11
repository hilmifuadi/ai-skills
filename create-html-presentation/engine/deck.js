{
const CFG=JSON.parse(document.getElementById('hk-cfg').textContent),T=CFG.T;
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const slides=$$('.slide'),stage=$('#stage'),cam=$('#cam'),vid=$('#vid');
const store={get(k,d){try{const v=localStorage.getItem('hk.'+CFG.id+'.'+k);return v==null?d:JSON.parse(v)}catch(e){return d}},set(k,v){try{localStorage.setItem('hk.'+CFG.id+'.'+k,JSON.stringify(v))}catch(e){}}};
let cur=0,zk=store.get('zoom',1);
const W=1600,H=900;
function fit(){const s=Math.min(innerWidth/W,innerHeight/H)*.97*zk;stage.style.transform=`translate(-50%,-50%) scale(${s})`;keepCam();inkFit()}
function go(i){i=Math.max(0,Math.min(slides.length-1,i));
  slides.forEach((s,k)=>{s.classList.toggle('on',k===i);s.setAttribute('aria-hidden',k!==i);s.inert=k!==i});
  const s=slides[i];cur=i;
  document.documentElement.style.setProperty('--acc',s.dataset.acc);
  $('#count').textContent=`${i+1} / ${slides.length}`;$('#prog').style.width=`${(i+1)/slides.length*100}%`;
  const sn=s.querySelector('.sn');$('#ntext').innerHTML=sn?sn.innerHTML:'';$('#nnext').textContent=slides[i+1]?slides[i+1].dataset.title:T.done;
  if(location.hash!=='#slide-'+(i+1))try{history.replaceState(null,'','#slide-'+(i+1))}catch(e){}
  document.title=s.dataset.title+' | '+CFG.title;
  $$('.thumb').forEach((t,k)=>t.classList.toggle('cur',k===i));
  redraw()}
const next=()=>go(cur+1),prev=()=>go(cur-1);

// overview grouped by part and section
{let h='',sec=null;slides.forEach((s,i)=>{if(s.dataset.sec!==sec){if(sec!==null)h+='</div>';sec=s.dataset.sec;h+=`<h5></h5><div class="grid">`}
  h+=`<button class="thumb" type="button" data-i="${i}" style="--c:${s.dataset.acc}"><small>${i+1}</small><b></b></button>`});
 $('#grid').innerHTML=h+'</div>';
 let k=0,last=null;slides.forEach(s=>{if(s.dataset.sec!==last){last=s.dataset.sec;$$('#grid h5')[k++].textContent=s.dataset.secname}})}
$$('.thumb').forEach(t=>{const i=+t.dataset.i;t.querySelector('b').textContent=slides[i].dataset.title;t.onclick=()=>{go(i);ov(null)}});
function ov(id){['#ovgrid','#ovhelp','#ovcam'].forEach(o=>$(o).classList.toggle('on',o===id&&!$(o).classList.contains('on')));
  $('#bgrid').setAttribute('aria-pressed',$('#ovgrid').classList.contains('on'));
  const f=$('#ovgrid.on .thumb.cur');if(f){f.focus();f.scrollIntoView({block:'center'})}}
const anyOv=()=>!!document.querySelector('.ov.on');

// notes + timer
let timerOn=false,t0=0,acc0=0,tick;
function toggleTimer(force){timerOn=force??!timerOn;clearInterval(tick);if(timerOn){t0=Date.now();tick=setInterval(draw,500)}else acc0+=Date.now()-t0;draw()}
function draw(){const ms=acc0+(timerOn?Date.now()-t0:0),s=Math.floor(ms/1000);$('#timer').textContent=`${String(Math.floor(s/60)).padStart(2,'0')}:${String(s%60).padStart(2,'0')}`}
$('#timer').onclick=()=>toggleTimer();
function notes(){const on=$('#notes').classList.toggle('on');$('#bnotes').setAttribute('aria-pressed',on)}

// camera
let stream=null;
function msg(h){$('#msgt').innerHTML=h;$('#msg').classList.add('on');clearTimeout(msg.t);msg.t=setTimeout(()=>$('#msg').classList.remove('on'),14000)}
$('#msgx').onclick=()=>$('#msg').classList.remove('on');
const embedded=(()=>{try{return window.top!==window.self}catch(e){return true}})();
async function camStart(){
  if(!window.isSecureContext||!navigator.mediaDevices||!navigator.mediaDevices.getUserMedia){camHelp();return}
  try{stream=await navigator.mediaDevices.getUserMedia({video:{facingMode:'user',width:{ideal:720},height:{ideal:720}},audio:false});
    vid.srcObject=stream;cam.classList.add('live');store.set('cam',true)}
  catch(e){const n=e&&e.name;
    if((n==='NotAllowedError'||n==='SecurityError')&&embedded)msg(T.cam_embed);
    else if(n==='NotAllowedError'||n==='SecurityError')msg(T.cam_denied);
    else if(n==='NotFoundError'||n==='OverconstrainedError')msg(T.cam_none);
    else if(n==='NotReadableError')msg(T.cam_busy);
    else msg(T.cam_fail)}}
// On plain http the browser only allows the camera through a flag; a page may not open chrome:// itself, so the address is copied.
const insecure=!window.isSecureContext,isEdge=/\bEdg\//.test(navigator.userAgent),isFx=/Firefox\//.test(navigator.userAgent);
function camHelp(){
  if(isFx){msg(T.cam_ff);return}
  const b=isEdge?'Edge':'Chrome';$$('.chr').forEach(x=>x.textContent=isEdge?'Restart':'Relaunch');$$('.chb').forEach(x=>x.textContent=b);
  $('#chflag').value=(isEdge?'edge':'chrome')+'://flags/#unsafely-treat-insecure-origin-as-secure';$('#chorg').value=location.origin;
  if(!$('#ovcam').classList.contains('on'))ov('#ovcam');$('#chx').focus()}
function copyText(inp,btn){inp.focus();inp.select();let ok=false;
  try{ok=document.execCommand('copy')}catch(e){}  // navigator.clipboard does not exist on plain http
  if(!ok&&navigator.clipboard){navigator.clipboard.writeText(inp.value).then(()=>done(true),()=>done(false));return}
  done(ok);
  function done(v){btn.textContent=v?T.copied:T.press_ctrl_c;btn.classList.toggle('ok',v);clearTimeout(btn.t);btn.t=setTimeout(()=>{btn.textContent=T.copy;btn.classList.remove('ok')},2200)}}
$$('#ovcam [data-cp]').forEach(b=>b.onclick=()=>copyText($('#'+b.dataset.cp),b));
$('#chx').onclick=()=>ov(null);
if(insecure&&!isFx&&location.protocol!=='file:')$('#camgo').textContent=T.cam_how;
function camStop(){if(stream)stream.getTracks().forEach(t=>t.stop());stream=null;vid.srcObject=null;cam.classList.remove('live')}
function camShow(on){cam.classList.toggle('hidden',!on);$('#bcam').setAttribute('aria-pressed',on);store.set('camShow',on);if(!on)camStop();else if(store.get('cam',false)&&!stream)camStart()}
$('#camgo').onclick=e=>{e.stopPropagation();camStart()};
$('#camx').onclick=()=>camShow(false);
let pos=store.get('pos',null),sz=store.get('sz',220);
function setSz(v){sz=Math.max(120,Math.min(460,Math.round(v)));cam.style.setProperty('--sz',sz+'px');$('#grip').setAttribute('aria-valuenow',sz);store.set('sz',sz);keepCam()}
function place(x,y){const m=16;x=Math.max(m,Math.min(innerWidth-sz-m,x));y=Math.max(m,Math.min(innerHeight-sz-m,y));cam.style.left=x+'px';cam.style.top=y+'px';pos={x,y}}
function keepCam(){if(!pos)pos={x:innerWidth-sz-40,y:innerHeight-sz-96};place(pos.x,pos.y)}
$('#face').addEventListener('pointerdown',e=>{if(e.target.closest('button'))return;const r=cam.getBoundingClientRect(),dx=e.clientX-r.left,dy=e.clientY-r.top;cam.classList.add('drag');
  const mv=ev=>place(ev.clientX-dx,ev.clientY-dy),up=()=>{cam.classList.remove('drag');store.set('pos',pos);removeEventListener('pointermove',mv);removeEventListener('pointerup',up)};
  addEventListener('pointermove',mv);addEventListener('pointerup',up)});
$('#grip').addEventListener('pointerdown',e=>{e.preventDefault();const s0=sz,x0=e.clientX,y0=e.clientY;
  const mv=ev=>setSz(s0+Math.max(ev.clientX-x0,ev.clientY-y0)),up=()=>{removeEventListener('pointermove',mv);removeEventListener('pointerup',up)};
  addEventListener('pointermove',mv);addEventListener('pointerup',up)});
$('#grip').addEventListener('keydown',e=>{if(e.key==='ArrowUp'||e.key==='ArrowRight'){setSz(sz+20);e.preventDefault();e.stopPropagation()}if(e.key==='ArrowDown'||e.key==='ArrowLeft'){setSz(sz-20);e.preventDefault();e.stopPropagation()}});
cam.addEventListener('wheel',e=>{if(e.ctrlKey)return;e.preventDefault();setSz(sz-Math.sign(e.deltaY)*14)},{passive:false});
cam.addEventListener('dblclick',()=>{const left=pos.x<innerWidth/2;place(left?innerWidth-sz-40:40,pos.y);store.set('pos',pos)});

// laser
function laser(on){on=on??!document.body.classList.contains('laser');if(on)pen(false);document.body.classList.toggle('laser',on);$('#blaser').setAttribute('aria-pressed',on)}
addEventListener('pointermove',e=>{const l=$('#laser');l.style.left=e.clientX+'px';l.style.top=e.clientY+'px';if(e.clientY>innerHeight-150)wake()});

// pen: smooth strokes kept per slide, in slide coordinates (they follow zoom and scrolling)
const ink=$('#ink'),live=$('#inklive'),ictx=ink.getContext('2d'),lctx=live.getContext('2d');
const COLS=()=>['#E5483A',getComputedStyle(document.documentElement).getPropertyValue('--ink').trim()||'#151821',getComputedStyle(document.documentElement).getPropertyValue('--acc').trim()||'#0E9C88','#F2A900'];
let penOn=false,pcol=store.get('pcol',0),hi=false,dpr=1,curS=null,lastP=null,rafQ=0;
const strokes={},hist={};
const isDemo=()=>document.body.classList.contains('demo');
const vkey=()=>isDemo()?'demo':'s'+cur;
const list=()=>strokes[vkey()]||(strokes[vkey()]=[]);
const hlist=()=>hist[vkey()]||(hist[vkey()]=[]);
function xf(){if(isDemo())return{k:1,x:0,y:0};const r=stage.getBoundingClientRect();return{k:r.width/W,x:r.left,y:r.top}}
const curBd=()=>isDemo()?null:slides[cur].querySelector('.bd.scroll');
function bdBox(bd,t){const r=bd.getBoundingClientRect();return{x:(r.left-t.x)/t.k,y:(r.top-t.y)/t.k,w:r.width/t.k,h:r.height/t.k}}
function inkFit(){dpr=Math.min(devicePixelRatio||1,2.5);[ink,live].forEach(c=>{c.width=Math.round(innerWidth*dpr);c.height=Math.round(innerHeight*dpr)});redraw()}
function trace(c,s){const q=s.p;c.strokeStyle=s.c;c.lineWidth=s.w;c.globalAlpha=s.a;c.lineCap='round';c.lineJoin='round';c.beginPath();c.moveTo(q[0][0],q[0][1]);
  if(q.length<3){const z=q[q.length-1];c.lineTo(z[0]+.01,z[1]+.01)}
  else{for(let i=1;i<q.length-1;i++){c.quadraticCurveTo(q[i][0],q[i][1],(q[i][0]+q[i+1][0])/2,(q[i][1]+q[i+1][1])/2)}const z=q[q.length-1];c.lineTo(z[0],z[1])}
  c.stroke();c.globalAlpha=1}
function clr(c){c.setTransform(1,0,0,1,0,0);c.clearRect(0,0,c.canvas.width,c.canvas.height)}
function paint(c,t,s){c.setTransform(dpr*t.k,0,0,dpr*t.k,dpr*t.x,dpr*t.y);
  if(s.sc!=null){const bd=curBd();if(!bd)return;const b=bdBox(bd,t);c.save();c.beginPath();c.rect(b.x,b.y,b.w,b.h);c.clip();c.translate(0,s.sc-bd.scrollTop);trace(c,s);c.restore()}
  else trace(c,s)}
function redraw(){clr(ictx);const t=xf();list().forEach(s=>paint(ictx,t,s))}
function liveDraw(){rafQ=0;clr(lctx);if(!curS)return;paint(lctx,curS.t,curS)}
const toV=(t,e)=>[(e.clientX-t.x)/t.k,(e.clientY-t.y)/t.k];
live.addEventListener('pointerdown',e=>{if(e.pointerType==='mouse'&&e.button!==0)return;e.preventDefault();live.setPointerCapture(e.pointerId);
  const t=xf(),u=isDemo()?1:1.15,q=toV(t,e);curS={c:COLS()[pcol],w:(hi?24:5)*u,a:hi?.38:1,p:[q],t};
  const bd=curBd();if(bd){const b=bdBox(bd,t);if(q[0]>=b.x&&q[0]<=b.x+b.w&&q[1]>=b.y&&q[1]<=b.y+b.h)curS.sc=bd.scrollTop}
  lastP=q;liveDraw()});
live.addEventListener('pointermove',e=>{if(!curS)return;const evs=e.getCoalescedEvents?e.getCoalescedEvents():[];
  for(const ev of(evs.length?evs:[e])){const r=toV(curS.t,ev),s=[lastP[0]+(r[0]-lastP[0])*.55,lastP[1]+(r[1]-lastP[1])*.55];
    if(Math.hypot(s[0]-lastP[0],s[1]-lastP[1])<.6/curS.t.k)continue;curS.p.push(s);lastP=s}
  if(!rafQ)rafQ=requestAnimationFrame(liveDraw)});
function endStroke(e){if(!curS)return;const r=toV(curS.t,e);curS.p.push(r);delete curS.t;list().push(curS);hlist().push('add');curS=null;clr(lctx);redraw()}
live.addEventListener('pointerup',endStroke);live.addEventListener('pointercancel',endStroke);
live.addEventListener('wheel',e=>{const bd=curBd();if(bd&&!e.ctrlKey){bd.scrollTop+=e.deltaY;e.preventDefault()}},{passive:false});
function undo(){const h=hlist().pop();if(h==null){toast(T.no_strokes);return}if(h==='add')list().pop();else strokes[vkey()]=h;redraw()}
function clearInk(){if(!list().length){toast(T.no_strokes);return}hlist().push(list().slice());strokes[vkey()]=[];redraw();toast(T.cleared)}
function penCursor(){const c=COLS()[pcol],svg=hi
  ?`<svg xmlns="http://www.w3.org/2000/svg" width="32" height="32" viewBox="0 0 32 32"><path d="M5 27l1-6 4 4z" fill="${c}"/><path d="M6 21L21 6l5 5-15 15z" fill="#fff" stroke="#151821" stroke-width="2" stroke-linejoin="round"/><path d="M6 21l4 4" stroke="#151821" stroke-width="2"/></svg>`
  :`<svg xmlns="http://www.w3.org/2000/svg" width="32" height="32" viewBox="0 0 32 32"><path d="M4 28l2-7L22 5l5 5L11 26z" fill="#fff" stroke="#151821" stroke-width="2" stroke-linejoin="round"/><path d="M4 28l2-7 5 5z" fill="${c}" stroke="#151821" stroke-width="2" stroke-linejoin="round"/><path d="M19 8l5 5" stroke="#151821" stroke-width="2"/></svg>`;
  live.style.cursor=`url("data:image/svg+xml,${encodeURIComponent(svg)}") ${hi?5:4} ${hi?27:28}, crosshair`}
function penUI(){$$('#pen .sw').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.c===pcol));$('#phi').setAttribute('aria-pressed',hi);penCursor()}
function pen(on){on=on??!penOn;penOn=on;document.body.classList.toggle('pen',on);$('#bpen').setAttribute('aria-pressed',on);$('#dpen').setAttribute('aria-pressed',on);
  if(on){laser(false);penUI();if(document.activeElement&&document.activeElement.tagName==='IFRAME')document.activeElement.blur();try{window.focus()}catch(e){}}else{curS=null;clr(lctx)}}
function setCol(i){pcol=i;store.set('pcol',i);if(!penOn)pen(true);penUI()}
function setHi(v){hi=v??!hi;if(!penOn)pen(true);penUI()}
$$('#pen .sw').forEach(b=>b.onclick=()=>setCol(+b.dataset.c));
$('#phi').onclick=()=>setHi();$('#pundo').onclick=undo;$('#pclear').onclick=clearInk;$('#poff').onclick=()=>pen(false);
function toast(t){const z=$('#zt');z.textContent=t;z.classList.add('on');clearTimeout(toast.t);toast.t=setTimeout(()=>z.classList.remove('on'),1100)}

// live demo: framed inside the deck when the deck is served by the app itself (or the presenter opts in), otherwise a launcher
const isHttp=/^https?:$/.test(location.protocol),durl=$('#durl');
function cleanBase(v){try{const u=new URL(v);return u.origin+u.pathname.replace(/\/$/,'')}catch(e){return ''}}
function base(){return cleanBase(store.get('demoBase','')||CFG.demo||'')||(isHttp?location.origin:'')}
function originOf(u){try{return new URL(u).origin}catch(e){return ''}}
const served=()=>isHttp&&originOf(base())===location.origin;
const framedOk=()=>served()||store.get('frame:'+originOf(base()),false);
let dpath=CFG.demoPath||'/';
function dUrl(){const b=base();return b?b+dpath:''}
function syncDemo(force){const u=dUrl(),f=$('#dframe'),fr=!!u&&framedOk();document.body.classList.toggle('framed',fr);durl.value=dpath;$('#dbase').value=base();
  ['#dopen','#dnew'].forEach(s=>{const a=$(s);if(u)a.href=u;else a.removeAttribute('href')});
  $('#durl2').textContent=u?u.replace(/^https?:\/\//i,''):T.demo_2s;
  if(fr&&(force||f.dataset.u!==u)){f.src=u;f.dataset.u=u}}
function setPath(v){v=(v||'/').trim();if(/^https?:\/\//i.test(v)){try{const x=new URL(v);if(x.origin!==originOf(base()))store.set('demoBase',x.origin);v=x.pathname+x.search+x.hash}catch(e){}}if(!v.startsWith('/'))v='/'+v;dpath=v}
durl.addEventListener('keydown',e=>{if(e.key==='Enter'){setPath(durl.value);durl.blur();syncDemo(true)}e.stopPropagation()});
$('#dbase').addEventListener('keydown',e=>{e.stopPropagation();if(e.key==='Enter')$('#dbaseok').click()});
$('#dbaseok').onclick=()=>{const v=cleanBase($('#dbase').value.trim());store.set('demoBase',v);syncDemo(true);toast(v||'-')};
$('#dtry').onclick=()=>{const o=originOf(base());if(!o){$('#dbase').focus();return}store.set('frame:'+o,true);syncDemo(true)};
function demo(on,path){on=on??!isDemo();if(on&&path)setPath(path);document.body.classList.toggle('demo',on);$('#bdemo').setAttribute('aria-pressed',on);
  if(on){ov(null);syncDemo(!!path)}curS=null;clr(lctx);redraw()}
$('#dback').onclick=()=>demo(false);$('#dpen').onclick=()=>pen();$('#dreload').onclick=()=>syncDemo(true);
$$('[data-demo]').forEach(b=>b.addEventListener('click',e=>{e.stopPropagation();demo(true,b.dataset.demo)}));
let pipW=null;
async function pipFace(){
  if(pipW){pipW.close();return}
  if(!('documentPictureInPicture' in window)){msg(T.pip_need);return}
  if(!stream){await camStart();if(!stream)return}
  try{pipW=await documentPictureInPicture.requestWindow({width:Math.max(200,sz+20),height:Math.max(200,sz+20)})}
  catch(e){msg(T.pip_fail);return}
  const acc=getComputedStyle(document.documentElement).getPropertyValue('--acc').trim()||'#0E9C88';
  const d=pipW.document,st=d.createElement('style'),r=d.createElement('div'),v=d.createElement('video');d.title=T.camera;
  st.textContent=`html,body{margin:0;height:100%;background:#151821;overflow:hidden}.r{position:fixed;left:50%;top:50%;width:calc(min(100vw,100vh) - 14px);aspect-ratio:1;transform:translate(-50%,-50%);border-radius:50%;padding:7px;box-sizing:border-box;background:conic-gradient(${acc},#FFB627,#FF6B4A,#7C5CFF,${acc})}video{display:block;width:100%;height:100%;box-sizing:border-box;border:6px solid #fff;border-radius:50%;object-fit:cover;transform:scaleX(-1);background:#EDE6DA}`;
  r.className='r';v.autoplay=v.muted=v.playsInline=true;v.srcObject=stream;r.append(v);d.head.append(st);d.body.append(r);v.play().catch(()=>{});
  cam.classList.add('popped');['#dface','#dpip'].forEach(s=>$(s).setAttribute('aria-pressed',true));
  pipW.addEventListener('pagehide',()=>{pipW=null;cam.classList.remove('popped');['#dface','#dpip'].forEach(s=>$(s).setAttribute('aria-pressed',false))})}
$('#dface').onclick=pipFace;$('#dpip').onclick=pipFace;
if(!CFG.demoOn){$('#bdemo').hidden=true;$$('.kd').forEach(x=>x.remove())}
if(served()&&CFG.home!==false){$('#bhome').hidden=false;$('#bhomesep').hidden=false;$('#bhome').href=CFG.home||(base()+'/')}

async function fs(){try{if(document.fullscreenElement)await document.exitFullscreen();else await document.documentElement.requestFullscreen()}catch(e){msg(T.fs_fail)}}
let idleT;function wake(){document.body.classList.remove('idle');clearTimeout(idleT);idleT=setTimeout(()=>{if(!$('#bar').matches(':hover'))document.body.classList.add('idle')},2600)}

// searchable tables
$$('.dtab').forEach(box=>{const q=box.querySelector('input'),rows=[...box.querySelectorAll('tbody tr')],cnt=box.querySelector('.cnt');
  const upd=()=>{const w=q.value.trim().toLowerCase();let n=0;rows.forEach(r=>{const ok=!w||r.textContent.toLowerCase().includes(w);r.hidden=!ok;if(ok)n++});cnt.textContent=T.rows_of.replace('{n}',n).replace('{t}',rows.length)};
  q.addEventListener('input',upd);q.addEventListener('keydown',e=>e.stopPropagation());upd()});

// wiring
$('#bprev').onclick=()=>isDemo()?demo(false):prev();$('#bnext').onclick=()=>isDemo()?demo(false):next();$('#bpen').onclick=()=>pen();$('#bdemo').onclick=()=>demo();$('#bgrid').onclick=()=>ov('#ovgrid');$('#bhelp').onclick=()=>ov('#ovhelp');
$('#bnotes').onclick=notes;$('#bcam').onclick=()=>camShow(cam.classList.contains('hidden'));$('#blaser').onclick=()=>laser();$('#bfs').onclick=fs;
$$('.ov').forEach(o=>o.addEventListener('click',e=>{if(e.target===o)ov(null)}));
addEventListener('keydown',e=>{const tg=e.target instanceof Element?e.target:document.body;if(tg.matches('input,textarea,select'))return;const k=e.key;if(k==='Tab')wake();
  if(e.ctrlKey||e.metaKey){if(k==='z'||k==='Z'){e.preventDefault();undo();return}if(k==='-'){e.preventDefault();zoom(zk-.05)}else if(k==='='||k==='+'){e.preventDefault();zoom(zk+.05)}else if(k==='0'){e.preventDefault();zoom(1)}return}
  if(k==='Escape'){ov(null);$('#notes').classList.remove('on');$('#bnotes').setAttribute('aria-pressed',false);laser(false);pen(false);return}
  if(anyOv()&&k!=='o'&&k!=='O'&&k!=='?')return;
  if(tg.closest('button,a,summary')&&(k===' '||k==='Enter'))return;
  const kl=k.toLowerCase(),bd=curBd();
  if(kl==='p'){pen();return}if(kl==='z'){undo();return}if(kl==='x'){clearInk();return}if(kl==='h'){setHi();return}if('1234'.includes(k)&&k.length===1){setCol(+k-1);return}if(kl==='d'&&CFG.demoOn){demo();return}
  if(isDemo()&&!['c','n','f','[',']','?','l'].includes(kl))return;
  if(bd&&(k==='ArrowDown'||k==='ArrowUp')){e.preventDefault();bd.scrollBy({top:(k==='ArrowDown'?1:-1)*120,behavior:'smooth'});return}
  if(['ArrowRight','PageDown',' '].includes(k)){e.preventDefault();
    if(bd&&k===' '&&bd.scrollTop+bd.clientHeight<bd.scrollHeight-4){bd.scrollBy({top:bd.clientHeight*.8,behavior:'smooth'});return}next()}
  else if(['ArrowLeft','PageUp'].includes(k)){e.preventDefault();prev()}
  else if(k==='Home')go(0);else if(k==='End')go(slides.length-1);
  else if(kl==='o')ov('#ovgrid');else if(k==='?')ov('#ovhelp');
  else if(kl==='n')notes();else if(kl==='c')camShow(cam.classList.contains('hidden'));
  else if(kl==='l')laser();else if(kl==='f')fs();
  else if(k==='[')setSz(sz-20);else if(k===']')setSz(sz+20)});
let tx=null;stage.addEventListener('touchstart',e=>{tx=e.touches[0].clientX},{passive:true});
stage.addEventListener('touchend',e=>{if(tx==null)return;const dx=e.changedTouches[0].clientX-tx;tx=null;if(Math.abs(dx)>60)(dx<0?next:prev)()});
addEventListener('resize',()=>{fit();fitAll()});
addEventListener('wheel',e=>{if(!e.ctrlKey)return;e.preventDefault();zoom(zk-Math.sign(e.deltaY)*.05)},{passive:false});
function zoom(v){zk=Math.max(.5,Math.min(1,Math.round(v*100)/100));store.set('zoom',zk);fit();toast(T.slide_size.replace('{p}',Math.round(zk*100)))}
// Content taller than the slide: shrink a little if that is enough, otherwise let the slide body scroll.
function fitOne(s){const bd=s.querySelector('.bd');if(!bd)return;const inn=bd.firstElementChild;if(!inn)return;
  bd.classList.remove('scroll','end');s.classList.remove('long','has-more');inn.style.transform='';inn.style.width='';
  const Hb=bd.clientHeight,Wb=bd.clientWidth;if(!Hb||inn.scrollHeight<=Hb+1)return;
  const k=Hb/inn.scrollHeight;
  if(k>=.84){let kk=k;for(let n=0;n<5;n++){inn.style.width=(Wb/kk)+'px';const h=inn.scrollHeight,nk=Math.min(1,Hb/h);if(Math.abs(nk-kk)<.004)break;kk=Math.max(.84,nk)}
    if(Hb/inn.scrollHeight>=.84*.99){inn.style.transform=`scale(${Math.min(1,Hb/inn.scrollHeight)})`;return}inn.style.width=''}
  bd.classList.add('scroll');s.classList.add('long');scrollState(bd)}
function scrollState(bd){const s=bd.closest('.slide'),end=bd.scrollTop+bd.clientHeight>=bd.scrollHeight-6;bd.classList.toggle('end',end);s.classList.toggle('has-more',!end&&bd.scrollTop<8)}
$$('.bd').forEach(bd=>bd.addEventListener('scroll',()=>{scrollState(bd);if(bd.closest('.slide')===slides[cur])redraw()},{passive:true}));
function fitAll(){slides.forEach(fitOne)}
addEventListener('hashchange',()=>{const m=location.hash.match(/^#slide-(\d+)$/);if(m)go(+m[1]-1)});
setSz(sz);fit();fitAll();if(document.fonts&&document.fonts.ready)document.fonts.ready.then(fitAll);
$$('.bd img').forEach(im=>{if(!im.complete)im.addEventListener('load',()=>fitOne(im.closest('.slide')),{once:true})});
camShow(store.get('camShow',false));
const m0=location.hash.match(/^#slide-(\d+)$/);go(m0?+m0[1]-1:0);draw();wake();
}
