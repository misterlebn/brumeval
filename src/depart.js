/* ================= le reveil dans la chambre, la maison de maman, et les compagnons repartis au loin ================= */
/* les textes et les especes sont dans DEPD (departdata.js) */
DEPD.portrait&&(DRF.maman=MAMAN_);
/* ---- mobilier ---- */
Object.assign(MEU,{
 /* lit en long, tete a gauche : l'oreiller, le matelas, la couverture */
 litx:(A,O,x,z)=>{A.B(x,0,z,1.35,.74,.42,3,{ht:12,s:1.4});A.B(x-1.42,0,z,.08,.82,1.2,3,{s:1.4});A.B(x+1.42,0,z,.08,.82,.66,3,{s:1.4});{const X=x-1+IX,Y=.55+IY,Z=z+IZ,h=.3,l=.56;A.B(x-1,.42,z,h,l,.12,12,{s:5});A.Q([X+h,Y+.005,Z+l],[X+h,Y+.005,Z-l],[X-h,Y+.005,Z-l],[X-h,Y+.005,Z+l],[0,1,0],1,.2,12,1.15)}A.B(x+.45,.42,z+.04,.9,.7,.38,8,{ht:12,s:7});O(x,z,1.5,.8)},
 /* tremie de l'escalier, vue d'en haut : les marches s'enfoncent dans le noir, garde-corps sur trois cotes */
 tremie:(A,O,x,z)=>{for(let i=0;i<7;i++)A.sol(x-1.2+i*.4,z,.2,.62,6,.022+i*.0005,{s:1.6,sh:[.95,.72,.52,.36,.23,.13,.05][i]});for(let i=0;i<7;i++)A.B(x-1.4+i*.4,.02,z,.025,.62,.03,3,{s:1,sh:.9-i*.11});for(const b of[-.72,.72]){A.B(x+.05,.78,z+b,1.42,.05,.09,3,{s:1.2});for(let i=0;i<6;i++)A.B(x-1.3+i*.54,0,z+b,.04,.04,.8,3,{s:1})}A.B(x+1.46,.78,z,.05,.76,.09,3,{s:1.2});A.B(x+1.46,0,z,.05,.05,.95,3,{s:1});O(x+.25,z,1.2,.72);O(x,z-.72,1.42,.08);O(x,z+.72,1.42,.08)},
 /* escalier qui monte vers la droite, contre le mur du fond */
 escalier:(A,O,x,z)=>{for(let i=0;i<8;i++)A.B(x-1.6+i*.44,0,z,.23,.68,.28*(i+1),3,{ht:6,s:1.5,sh:1-.02*i});for(let i=0;i<8;i+=1){const h=.28*(i+1);A.B(x-1.6+i*.44,h,z+.64,.035,.035,.72,3,{s:1});A.B(x-1.6+i*.44,h+.7,z+.64,.24,.05,.08,3,{s:1})}O(x+.2,z,1.75,.72)},
 bureau:(A,O,x,z)=>{A.B(x,.7,z,.95,.42,.1,6,{s:1.6});A.B(x+.62,0,z,.3,.38,.7,3,{s:1.2});A.B(x-.85,0,z,.06,.36,.7,3,{s:1});A.B(x-.2,.8,z-.05,.28,.2,.05,9,{s:.6});A.B(x+.4,.8,z-.1,.16,.12,.24,9,{s:.5});O(x,z,.98,.46)},
 /* l'etage n'a pas de porte : on ferme l'ouverture du bas */
 ferme:(A,O,x,z)=>{A.B(x,-.3,z+.1,1.9,.1,.42,3,{s:1.6});A.sol(x,z+.72,1.5,1,3,.0,{s:2,sh:.03});A.sol(x,z-.55,1.2,.62,6,.034,{s:2.6});O(x,z+.1,2,.3)}});
/* ---- les deux pieces ---- */
const LITX=[-3.1,-1.9],TRE=[3.3,-2.6],ESC=[2.9,-3.5];
const dorsD=async()=>{G.mode='cine';const v=await choose('Ton lit',['Dormir jusqu\'au matin','Dormir jusqu\'à la nuit','Rester debout']);if(v<2){await fade(1,.6);G.tod=v?.87:.33;healAll();G[DEPD.sac]=Math.max(G[DEPD.sac],10);await wait(.4);await fade(0,.8);floatTop('Ton équipe est en pleine forme')}G.mode='world';G.lock=.3;hud();save()};
const litD=n=>async()=>{G.mode='cine';await DLG.say(null,null,[pick(DEPD.vues[n])]);G.mode='world';G.lock=.35};
Object.assign(PIE,{
 maman:{r:'clairval',m:6,n:'Chez maman',hx:6,hz:4.7,sol:6,mur:1,meu:[['foyer',-2.7,-4.2],['table',-1.2,.1,1.35,.8],['banc',-1.2,1.35],['banc',-1.2,-1.05],['escalier',...ESC],['livres',-5.1,-4.3,.8],['coffre',-5.3,1.2],['comptoir',5.1,1.1,.6]],tapis:[[-2.7,-2.7,1.3,.9],[0,2.7,1.5,.8]],fen:[-.4],feu:[[-2.7,-4.1]],spr:DEPD.spr,pk:DEPD.pk,
  act:[[1,-2.7,'Monter dans ta chambre',()=>passeE('chambre',TRE[0]-2,TRE[1],-Math.PI/2)],[-5.1,-3.6,'Regarder les livres',litD('livres')]],
  pnj:[{k:'maman',n:'Maman',x:-2.3,z:-1.7,dir:.3,f:maman_}]},
 chambre:{r:'clairval',m:6,priv:1,n:'Ta chambre',hx:5.3,hz:4.1,sol:6,mur:1,meu:[['litx',...LITX],['bureau',.2,-3.5],['tremie',...TRE],['coffre',-4.6,1.4],['livres',-4.2,-3.75,.7],['ferme',0,4.1]],tapis:[[-.6,.5,1.9,1.3]],fen:[.2,3.3],spr:DEPD.spr2,pnj:[],
  act:[[TRE[0]-1.6,TRE[1],'Descendre',()=>passeE('maman',ESC[0]-2.5,ESC[1]+.9,.4)],[-3,-.8,'Ton lit',()=>G.f.starter?dorsD():litD('lit')()],[.2,-2.8,'Regarder ton bureau',litD('bureau')],[-4.6,2,'Regarder la malle',litD('malle')]]}});
/* ---- passer d'un etage a l'autre ---- */
function poseP(k,x,z,dir){const p=G.p,P=PIE[k];if(DEH)WORLD.free();else{const d=porteI('maman');DEH={W:WORLD,id:WORLD.id,portes:WORLD.portes,npc:G.npc,pas:G.pas,wild:G.wild,x:d[0],z:d[1]+.5,cy:G.cy,k:'maman'};for(const b of G.balls)if(b.k!=='baie')bs(b.k,1)}
 DEH.k='maman';WORLD=batirI(k);G.npc=[];G.pas=[];G.wild=[];G.balls.length=0;PT.length=0;LIGHTS.length=0;for(const n of P.pnj)poseG({k:n.k,n:n.n,x:IX+n.x,z:IZ+n.z,dir:n.dir||.1,fx:q=>scene(q,n.f)});
 G.mt=G.vol=G.ms=0;G.sa=null;G.ro=0;G.acc=0;p.x=IX+x;p.z=IZ+z;p.dir=dir;p.mv=0;G.fol.x=p.x+.7;G.fol.z=p.z+.5;if(WORLD.blocked(G.fol.x,G.fol.z,.2)){G.fol.x=p.x;G.fol.z=p.z}G.cy=0;document.body.classList.add('int');camInt(9,1);G.zone=P.n;hud()}
let enE=false;async function passeE(k,x,z,dir){if(enE||!DEH||!WORLD.int)return;enE=true;try{G.mode='cine';AU.s('pas');await fade(1,.24);poseP(k,x,z,dir);banner(PIE[k].n);G.mode='world';G.lock=.35;await fade(0,.3)}finally{enE=false}}
/* a l'etage, on ne sort pas par le mur : on redescend */
const sortirE=sortir;sortir=async function(){if(WORLD.int==='chambre'&&G.mode==='world')return passeE('maman',ESC[0]-2.5,ESC[1]+.9,.4);return sortirE()};
const fnE=findNear;findNear=function(){fnE();if(!near)return;if(WORLD.int==='chambre'&&near.t==='Sortir')near=null;else if(!WORLD.int&&near.t==='Entrer : Chez maman')near.f=()=>entrer('maman')};
/* ---- maman ---- */
async function maman_(S){const f=G.f,g=GU();
 if(!f.intro){await S(DEPD.av[g.mm0?1:0]);g.mm0=1;return}
 if(!f.starter){await S(DEPD.av[2]);return}
 if(!g.mm){g.mm=1;await S(DEPD.premier(SP[f.starter].n));cadI(DEPD.don);save();return}
 const n=ORD.filter(r=>STORY[r]&&fini(r)).length,L=DEPD.suite[Math.min(n,DEPD.suite.length-1)];g.mi=((g.mi===undefined||g.mn!==n)?0:g.mi+1)%L.length;g.mn=n;await S([L[g.mi]]);
 const v=await choose('Maman',['Me reposer un peu','Merci maman, à bientôt']);if(!v){await fade(1,.4);healAll();G[DEPD.sac]=Math.max(G[DEPD.sac],10);AU.s('soin');await wait(.3);await fade(0,.6);await S([DEPD.repos])}}
/* ---- le reveil ---- */
/* le heros couche : son image de dos, tournee d'un quart de tour. Refaite si le personnage change */
let COU=0,CCH='';function couche(){const k=PF[ge()].k;if(CCH===k)return;CCH=k;const im=new Image();im.onload=()=>{const S=im.width/4,c=document.createElement('canvas'),x=c.getContext('2d');c.width=c.height=S;x.imageSmoothingEnabled=false;x.translate(S/2,S/2);x.rotate(-Math.PI/2);x.drawImage(im,0,3*S,S,S,-S/2,-S/2,S,S);const d=x.getImageData(0,0,S,S).data;let b=0;for(let y=0;y<S;y++)for(let q=0;q<S;q++)if(d[(y*S+q)*4+3]>127)b=y;const h=ASSETS[k],e=h.ext;ASSETS.herocou={lazy:1,ext:e,cy:e*(1-2*(S-b-1)/S),pitch:0,f:1,v:1,k:'h',S,q:1,H:.7,src:c.toDataURL()};needS('herocou')};im.src=SRC[k]}
const drawEntE=drawEnt;drawEnt=function(k,x,z,d,an,o={}){if(COU&&!CI.on&&WORLD.int==='chambre'&&(k==='hero'||k==='herorun'))return drawEntE('herocou',IX+LITX[0]-.42,IZ+LITX[1]-.05,0,0,{s:.98,up:.36,still:1,sq:1+.02*Math.sin(G.t*1.7)});return drawEntE(k,x,z,d,an,o)};
document.body.insertAdjacentHTML('beforeend','<button id="sautD" hidden>Passer</button>');document.head.insertAdjacentHTML('beforeend','<style>body.revd #cine{z-index:9}#sautD{position:fixed;right:22px;top:20px;z-index:21;background:rgba(6,14,18,.55);color:#f4efdc;border:1px solid rgba(244,239,220,.45);border-radius:8px;font:inherit;font-size:16px;padding:9px 16px;min-height:44px}#sautD[hidden]{display:none}</style>');
let REV=null;const sauteD=()=>{if(REV&&!REV.s){REV.s=1;AU.s('ui');REV.go()}};$('#sautD').onclick=e=>{e.stopPropagation();sauteD()};$('#sautD').addEventListener('pointerdown',e=>e.stopPropagation());
addEventListener('keydown',e=>{if(REV&&e.code==='Escape'){e.preventDefault();e.stopImmediatePropagation();sauteD()}},true);
async function reveilD(){const R_=REV={s:0},stop=new Promise(r=>R_.go=r),ou=p=>R_.s?0:Promise.race([p,stop]),noir=$('#noir'),S=async L=>{if(R_.s)return;await ou(DLG.say('maman','Maman',L))};
 needS('maman');needS('hero');G.mode='cine';noir.style.opacity=1;$('#cine').hidden=false;document.body.classList.add('film','revd');for(const q of['#cap','#logo'])$(q).classList.remove('on');$('#skip').hidden=true;$('#sautD').hidden=false;G.tod=.31;COU=1;couche();
 poseP('chambre',LITX[0]+.2,LITX[1]+1.45,.1);const M=poseG({k:'maman',n:'Maman',x:IX+LITX[0]-.1,z:IZ+LITX[1]+1.35,dir:Math.PI,fx:q=>scene(q,maman_)});G.p.x=IX+LITX[0]+1.9;G.p.z=IZ+LITX[1]+.4;
 const cam=(x,z,d,p,y,yaw)=>{G.camO={x:IX+x,z:IZ+z,d,p,y,yaw}};cam(LITX[0],LITX[1]+.3,8.6,.62,.75,.1);Object.assign(R.cam,{tx:IX+LITX[0],tz:IZ+LITX[1]+.3,ty:IY+.75,dist:8.2,pitch:.62,yaw:.1,fov:.52});
 try{await ou(wait(.5));AU.joue&&AU.joue('aube');document.body.classList.remove('film');await S(DEPD.reveil[0]);
  /* les yeux s'ouvrent en deux fois */
  if(!R_.s)await ou(anim(.55,u=>{if(!R_.s)noir.style.opacity=(1-.55*Math.sin(u*Math.PI)).toFixed(3)}));if(!R_.s)await ou(anim(.9,u=>{if(!R_.s)noir.style.opacity=(1-u).toFixed(3)}));noir.style.opacity=0;await ou(wait(.3));await S(DEPD.reveil[1]);
  /* debout */
  if(!R_.s){AU.s('herbe');COU=0;const x0=IX+LITX[0]+.5,z0=IZ+LITX[1]+.3,x1=IX+LITX[0]+1.3,z1=IZ+LITX[1]+1.6;await ou(anim(.55,u=>{if(R_.s)return;G.p.x=mix(x0,x1,u);G.p.z=mix(z0,z1,u);G.p.dir=-1.2}));cam(LITX[0]+.7,LITX[1]+1,9.6,.6,.8,-.06);M.dir=1.35;await ou(wait(.35));AU.s('pas')}
  await S(DEPD.reveil[2]);
  /* elle descend la premiere */
  if(!R_.s){cam(.2,-.8,13,.72,.7,0);const x0=M.x,z0=M.z,W=[[x0,z0],[IX-.2,IZ-.6],[IX+TRE[0]-1.75,IZ+TRE[1]]];for(let i=1;i<W.length;i++){const[a,b]=W[i-1],[c,d]=W[i];M.dir=dirOf(c-a,d-b);await ou(anim(.95,u=>{if(R_.s)return;M.x=mix(a,c,u);M.z=mix(b,d,u);G.p.dir=dirOf(M.x-G.p.x,M.z-G.p.z)}))}}
 }finally{REV=null;$('#sautD').hidden=true;$('#skip').hidden=false;$('#cine').hidden=true;document.body.classList.remove('film','revd');COU=0;DLG.on=false;DLG.full=null;$('#dlg').hidden=true;G.camO=null;poseP('chambre',LITX[0]+1.4,LITX[1]+1.7,.1);G.f.reveil=1;noir.style.opacity=0;R.flash=0;G.mode='world';G.lock=.5;save();
  banner(PIE.chambre.n);toast(document.body.classList.contains('touch')?'Glisse ton pouce à gauche pour marcher. L\'escalier est '+DEPD.cote+'.':'Marche avec Z Q S D ou les flèches. L\'escalier est '+DEPD.cote+', Espace pour descendre.',5600)}}
const departE=depart;depart=function(){if(G.f.starter||G.f.intro||G.f.reveil)return departE();return reveilD()};
const goalE=goal;goal=function(){if(!G.f.intro&&WORLD.int==='chambre')return['Descendre voir maman',null];if(!G.f.intro&&WORLD.int==='maman')return['Sortir retrouver '+DEPD.qui,null];return goalE()};
/* ---- l'ouverture : la nuit a la fontaine, puis la maison au matin ---- */
const filmE=film;film=function(L,o={}){if(o.pre===preIntro){couche();const n=L.length;L=L.slice();L[n-2]=Object.assign({},L[n-2],{d:7.4,fi:1,fo:.9,noir:undefined,mus:'mystere',tod:[.19,.225],fog:1.35,a:[76,120.9,1,8.6,.2,.34,.52],b:[76,120.9,1,6.4,.14,.1,.52],foc:.7,txt:[[.8,4,'À l’aube, quelqu’un dormait au pied de la fontaine.'],[4.4,7,'Et trois petites ombres montaient la garde.']],
   step(u,t,dt){brouillard(76,120,dt,8);LIGHTS.push({x:76.9,y:hy(76,121)+1.6,z:122.6,r:6,c:[1.1,.8,.42],pr:.1})},draw(u,t){drawEnt('herocou',76.1,121.6,0,0,{s:1,up:0,still:1,sq:1+.02*Math.sin(t*1.6)});STARTERS.forEach((s,i)=>vit(s[0],[74.3,78,77.1][i],[121.9,121.9,120.8][i],[.9,-.9,-.2][i],SP[s[0]].s*.92,{up:0,sq:1+.02*Math.sin(t*2+i)}))}});
  const f=L[n-1],S0=f.step,X=65.6,Z=132.4;L[n-1]=Object.assign({},f,{d:7.6,fi:1.1,fo:1,mus:'aube',a:[X,Z,3.2,14.5,.26,.34,.78],b:[X,Z,2.9,12.5,.2,.1,.74],tod:[.265,.3],txt:[[.5,3.4,'Trois jours plus tard...']],step(u,t,dt){if(t>3.3)S0(u,t,dt)},draw(){}})}return filmE(L,o)};
/* ---- les textes du debut qui changent ---- */
Object.assign(TXT,DEPD.txt);TXT.orelie2.splice(TXT.orelie2.length-1,0,DEPD.partis);
/* ================= les deux autres compagnons : tres loin, tres rares, tres mefiants ================= */
const LOIN=DEPD.loin,LOINQ=new Set(DEPD.lignee),HABL=[];
/* toute la famille quitte les hautes herbes ordinaires. L'aventure aleatoire les remet avant de melanger */
for(const b in HAB)for(const c of['j','u'])HAB[b][c]=HAB[b][c].filter(q=>!LOINQ.has(q[0])||(HABL.push([b,c,q]),false));
for(const s of LOINQ){delete ZH[s];if(!LOIN.some(l=>l.s===s)&&!/change/.test(SP[s].h||''))SP[s].h='Par évolution'}
for(const l of LOIN)SP[l.s].h=l.h;
const poseAleaE=poseAlea;poseAlea=function(g){if(!ALE_)for(const[b,c,q]of HABL)HAB[b][c].push(q);poseAleaE(g)};
const loinOn=l=>!G.L.alea&&!ALE_&&G.f.starter&&G.f.starter!==l.s&&ouvert('gel'),estLoin=s=>!G.L.alea&&!ALE_&&LOIN.some(l=>l.s===s);
const swE=spawnWild;spawnWild=function(first){const n=G.wild.length;swE(first);if(first||WORLD.int||!WORLD.C||G.wild.length<=n)return;const w=G.wild[n];if(!w.z0||w.al||w.sh||w.fa||w.cap||G.ev&&G.ev.z===w.z0||masIci().some(m=>zoneM(m)===w.z0))return;
 for(const l of LOIN)if(l.r===WORLD.id&&w.z0[3]===l.z&&loinOn(l)&&night()===!!l.nuit&&!G.wild.some(q=>q.loin)&&rnd()<l.p){Object.assign(w,{sp:l.s,lv:l.lv[0]+(rnd()*(l.lv[1]-l.lv[0]+1)|0),T:'fuit',loin:1,sh:rnd()<1/300});needS(l.s+(w.sh?'s':''));AU.cri(l.s);return}};
/* ni grande troupe, ni fêlure : ces evenements ne doivent pas les donner plus tot */
const sansL=f=>{if(G.L.alea||ALE_)return f();const L=[...LOINQ].filter(s=>!SP[s].leg);for(const s of L)SP[s].leg=1;try{return f()}finally{for(const s of L)delete SP[s].leg}};
const creeE=creeMasse;creeMasse=function(...a){return sansL(()=>creeE(...a))};const evtE=evt;evt=function(dt){return G.ev?evtE(dt):sansL(()=>evtE(dt))};
/* mefiants : quatre fois plus durs a capturer. La meilleure capsule reste sure */
const chE=chance;chance=function(w,k){const c=chE(w,k);return k!=='master'&&estLoin(w.sp)?cl(c*.22,.012,.3):c};
const cbE=chanceB;chanceB=function(c,k,b){const v=cbE(c,k,b);return k!=='master'&&estLoin(c.sp)&&c.sp!==G.f.starter?cl(v*.35,.02,.4):v};
const potE=potins;potins=function(n){const r=potE(n);if(!G.f.starter||G.L.alea||!ouvert('gel')||rnd()>.22)return r;const L=LOIN.filter(l=>loinOn(l)&&!G.own[l.s]);return L.length?pick(L).on:r};
