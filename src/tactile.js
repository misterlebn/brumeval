/* ================= V00.23 : jouer au telephone =================
 Moitie gauche : le pouce marche, la ou il se pose. Un grand bouton qui s'adapte. Le reste derriere un « + ». */
document.head.insertAdjacentHTML('beforeend',`<style>
#zs,#tp,#tpl{display:none}
body.touch.parle #ta,body.touch.parle #tb,body.touch.parle #tp{visibility:hidden}
.touch #zs{display:block;position:absolute;left:0;top:84px;bottom:0;width:46%;pointer-events:auto;touch-action:none}
.touch #team,.touch #inv,.touch #rk,.touch #clock,.touch #balls,.touch #bsel,.touch #tr,.touch #tc,.touch #ts,.touch #tm{display:none!important}
body.touch #stick{pointer-events:none;left:20px;bottom:24px;top:auto;width:104px;height:104px;opacity:.26;background:none;transition:opacity .2s}body.touch #stick.on{opacity:.85;background:#10241f55}#stick b{width:44px;height:44px;margin:-22px}
body.touch #ta{right:18px;bottom:26px;width:78px;height:78px;font-size:15px;line-height:1.05;background:#10241fb8;box-shadow:inset 0 0 0 2px #f2efe244}body.touch #ta.lit{background:var(--saf);color:var(--ink)}body.touch #ta.dgr{background:#d8502c;color:#fff}
body.touch #tb{right:108px;bottom:26px;width:62px;height:62px;font-size:14px;font-weight:800;line-height:1;background:#10241fb8}#tb img{width:30px;height:30px;image-rendering:pixelated;display:block;margin:0 auto -1px}body.touch #tb[data-v="0"]{display:none}
.touch #tp{display:block;position:absolute;right:34px;bottom:116px;width:46px;height:46px;min-height:0;border-radius:50%;padding:0;font-size:26px;line-height:1;pointer-events:auto;background:#10241f99}#tp.on{background:var(--saf);color:var(--ink)}
.touch #tpl:not([hidden]){display:grid;gap:6px;position:absolute;right:14px;bottom:172px;pointer-events:auto;width:196px}#tpl button{display:flex;align-items:center;gap:9px;background:var(--pan);padding:6px 12px;min-height:46px;font-size:16px;text-align:left}#tpl img{width:28px;height:28px;image-rendering:pixelated}#tpl b{margin-left:auto;color:var(--saf)}
body.touch #goal{left:10px;top:10px;padding:6px 12px;max-width:calc(100vw - 150px);font-size:14px;line-height:1.25;pointer-events:auto}body.touch #goal small{display:none}body.touch #goal>span{display:block;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}body.touch #goal>b{display:none!important}
body.touch #goal.ouv>span{white-space:normal}body.touch #goal.ouv small{display:block}body.touch #goal.ouv>b:not(:empty){display:block!important}
body.touch #mw,body.touch #mini{width:66px}body.touch #mini{height:66px}body.touch #mw{right:10px;top:10px;pointer-events:auto}body.touch #mini{box-shadow:0 0 0 3px var(--pan)}
body.touch #bmenuo{right:86px!important;top:10px!important;width:46px;height:46px;min-height:0;padding:0;font-size:0;border-radius:50%}#bmenuo::before{display:none}.touch #bmenuo::before{display:block;content:"";width:20px;height:14px;margin:auto;border-block:3px solid currentColor;background:linear-gradient(currentColor 0 0) center/100% 3px no-repeat}
body.touch #feed{top:88px;right:10px}body.touch #feed div{font-size:13px;padding:4px 10px}body.touch #prompt{font-size:14px;padding:4px 10px;pointer-events:auto}body.touch #ret span{font-size:13px}body.touch #ban{font-size:36px}
.touch.int #tb{visibility:hidden}.touch #hud.bo #tp,.touch #hud.bo #tpl{display:none!important}body.touch #hud.bo #tb{display:block!important;width:70px;height:70px}
body.touch #mtabs{flex-wrap:nowrap;overflow-x:auto;touch-action:pan-x;scrollbar-width:none;padding:10px 10px 0;gap:2px}#mtabs::-webkit-scrollbar{display:none}body.touch #mtabs button{flex:none;font-size:17px;padding:8px 13px}
body.touch #mdr{position:fixed;right:12px;bottom:12px;z-index:3;gap:8px}body.touch #mdr button{box-shadow:0 3px 14px #0009;border-radius:24px!important;font-size:16px;padding:8px 18px}body.touch #mbody{padding:16px 12px 84px}
@media(max-height:480px) and (orientation:landscape){body.touch #goal{max-width:min(420px,calc(100vw - 260px))}body.touch #ta{bottom:18px;width:72px;height:72px}body.touch #tb{right:100px;bottom:18px}.touch #tp{right:31px;bottom:98px}.touch #tpl:not([hidden]){right:88px;bottom:88px;width:auto;grid-template-columns:1fr 1fr}.touch #zs{top:66px}}
</style>`);
if(!$('#zs')){$('#hud').insertAdjacentHTML('afterbegin','<div id="zs"></div>');$('#hud').insertAdjacentHTML('beforeend','<button id="tp" aria-label="Plus">+</button><div id="tpl" hidden></div>');$('#bmenuo').setAttribute('aria-label','Menu')}
{const z=$('#zs'),s=$('#stick'),n=s.firstElementChild;let id=null,x0=0,y0=0,t0=0,m=0;const M=46;
 const fin=()=>{id=null;G.joy=null;n.style.transform='';s.classList.remove('on');s.style.left=s.style.top=s.style.bottom=''};
 z.addEventListener('pointerdown',e=>{if(id!==null)return;e.preventDefault();AU.init();fermeP();if(QTE.on||DLG.on){act();return}id=e.pointerId;x0=e.clientX;y0=e.clientY;t0=performance.now();m=0;try{z.setPointerCapture(id)}catch(_){}});
 z.addEventListener('pointermove',e=>{if(e.pointerId!==id)return;let x=e.clientX-x0,y=e.clientY-y0,l=Math.hypot(x,y);m=Math.max(m,l);if(m<7)return;if(!s.classList.contains('on')){s.classList.add('on');s.style.left=x0-52+'px';s.style.top=y0-52+'px';s.style.bottom='auto'}
  /* le centre suit le pouce s'il va trop loin : pas besoin de le relever pour changer de sens */
  if(l>M*1.35){x0+=x*(1-M*1.35/l);y0+=y*(1-M*1.35/l);x=e.clientX-x0;y=e.clientY-y0;l=Math.hypot(x,y);s.style.left=x0-52+'px';s.style.top=y0-52+'px'}const k=Math.min(1,l/M)/(l||1);G.joy={x:x*k,y:y*k};n.style.transform=`translate(${x*k*30}px,${y*k*30}px)`});
 const up=e=>{if(e.pointerId!==id)return;const tape=m<9&&performance.now()-t0<350&&e.type==='pointerup';fin();if(tape){if(G.pe)G.pe.tape();else if(G.mode==='world')touche_(e)}};z.addEventListener('pointerup',up);z.addEventListener('pointercancel',up)}
/* le bouton principal dit ce qu'il va faire */
const VERB=[[/^Parler|^Discuter/,'Parler'],[/^Entrer/,'Entrer'],[/^Sortir/,'Sortir'],[/^Ramasser/,'Prendre'],[/^Cueillir|^Récolter/,'Cueillir'],[/^Lire/,'Lire'],[/^Pêcher/,'Pêcher'],[/^Acheter/,'Acheter'],[/^Se reposer|^Dormir/,'Repos'],[/^Grimper/,'Grimper'],[/^Surfer/,'Surfer'],[/^Briser/,'Briser']];
const menace=()=>G.wild.find(w=>w.st==='charge'&&!w.cap&&Math.hypot(w.x-G.p.x,w.z-G.p.z)<7);let taT='',tbT='';
const TACT=()=>document.body.classList.contains('touch');
const tickTc=tickL;tickL=function(dt){tickTc(dt);if(!TACT())return;document.body.classList.toggle('parle',!!DLG.on);if(DLG.on)fermeP();const a=$('#ta'),b=$('#tb');let t='Sauter',d=0;
 if(G.mode==='boss')t='Esquiver';else if(G.pe)t='Ferrer';else if(G.mode==='world'&&menace()&&!G.mt){t='Rouler';d=1}else if(near){const v=VERB.find(v=>v[0].test(near.t));t=v?v[1]:'Agir'}else if(G.mt)t=G.L.mounts.vol?(G.vol?'Atterrir':'Voler'):'Sauter';
 if(t!==taT){taT=t;a.textContent=t;a.classList.toggle('dgr',!!d)}
 const v=G.mode==='boss'?1:G.mode==='world'&&G.f.starter&&!WORLD.int&&(G.tg||G.mt)?1:0,h=!v?'':G.mode==='boss'?'Baume':G.mt?'Des-cendre':`<img src="${IT[G.L.sel==='grl'?'ball':G.L.sel]}" alt="">${bn(G.L.sel)}`;
 if(v+h!==tbT){tbT=v+h;b.dataset.v=v;b.innerHTML=h.replace('Des-cendre','Pied<br>à terre')}};
$('#ta').addEventListener('pointerdown',e=>{if(G.mode==='world'&&!G.mt&&!G.pe&&menace()&&taT==='Rouler'){e.stopImmediatePropagation();e.preventDefault();roule()}},{capture:true});
$('#tb').onclick=()=>{if(G.mode==='world'&&G.mt){monter();return}lancer()};
$('#prompt').addEventListener('pointerdown',e=>{if(!TACT())return;e.preventDefault();e.stopPropagation();if(near&&G.mode==='world')interact()});
$('#goal').addEventListener('pointerdown',e=>{if(TACT()){e.stopPropagation();$('#goal').classList.toggle('ouv')}});
$('#mini').addEventListener('click',()=>{if(TACT()&&G.mode==='world'&&G.f.starter)openMenu('carte')});
/* le tiroir */
function fermeP(){const p=$('#tpl');if(!p.hidden){p.hidden=true;$('#tp').classList.remove('on')}}
function dessineP(){const L=G.L,p=$('#tpl'),st=G.f.starter,B=(k,h,f)=>{const b=document.createElement('button');b.innerHTML=h;b.onclick=f;b.dataset.k=k;p.append(b)};p.innerHTML='';
 if(st&&L.mounts.cerf&&!WORLD.int)B('mt',G.mt?'Descendre':'Monture',()=>{fermeP();monter()});if(!G.mt){B('ac',G.acc?'Se relever':'S\'accroupir',()=>{accroupi();fermeP()});B('ro','Rouler',()=>{fermeP();roule()})}
 if(st&&!WORLD.int){B('ball',`<img src="${IT[L.sel==='grl'?'ball':L.sel]}" alt="">${nm(L.sel,1)}<b>${bn(L.sel)}</b>`,()=>{chBall();dessineP()});B('baie',`<img src="${IT[L.bsel]}" alt="">${NOMI[L.bsel]}<b>${bn2(L.bsel)}</b>`,()=>{baieSuiv();dessineP()});if(G.tg)B('lb','Lancer la baie',()=>{fermeP();appat()})}}
$('#tp').onclick=()=>{if(G.mode!=='world')return;const p=$('#tpl');if(!p.hidden){fermeP();return}dessineP();p.hidden=false;$('#tp').classList.add('on');AU.s('ui')};
const omP=openMenu;openMenu=function(...a){fermeP();return omP(...a)};
