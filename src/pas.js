/* ================= V00.29 : marcher laisse une trace. Empreintes en relief, poussiere, eclaboussures et bruits de pas selon le sol =================
 Les empreintes vivent dans une petite image du sol (1024 x 1024, 24 m de cote) qui suit le joueur. Le programme du sol la lit pour creuser la neige, la boue et le sable (engine.js, uTr). */
/* ---- quel sol, ici ? memes calculs que le programme graphique du sol ---- */
let BRU=null;const lisBruit=()=>{if(BRU)return BRU;try{const t=TEX.bruit,f=gl.createFramebuffer();gl.bindFramebuffer(gl.FRAMEBUFFER,f);gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,t,0);let n=256;for(const k of[1024,512,256,128]){const d=new Uint8Array(4);gl.readPixels(k-1,k-1,1,1,gl.RGBA,gl.UNSIGNED_BYTE,d);if(d[3]){n=k;break}}const D=new Uint8Array(n*n*4);gl.readPixels(0,0,n,n,gl.RGBA,gl.UNSIGNED_BYTE,D);gl.bindFramebuffer(gl.FRAMEBUFFER,null);gl.deleteFramebuffer(f);BRU={n,D}}catch(e){BRU={n:1,D:new Uint8Array([128,128,128,255])}}return BRU};
const brt=(u,v,c)=>{const{n,D}=lisBruit(),x=u*n-.5,y=v*n-.5,i=Math.floor(x),j=Math.floor(y),a=x-i,b=y-j,q=(p,r)=>D[(((r%n)+n)%n*n+((p%n)+n)%n)*4+c]/255;return mix(mix(q(i,j),q(i+1,j),a),mix(q(i,j+1),q(i+1,j+1),a),b)};
const GRAV={neige:1,boue:.95,sable:.85,cendre:.62,terre:.34,feuilles:.24};
function solIci(x,z){const W=WORLD,C=W.C;if(W.int){if(W.donj){const q=W.donj.q||{};if(q.di)return{k:'cristal',f:0};const g=W.donj.pl&&W.donj.pl.g,c=g&&(g[W.donj.cj(z)]||[])[W.donj.ci(x)];return{k:c==='i'?'glace':'pierre',f:0,e:1}}const P=PIE[W.int]||{};return{k:P.sol===6||P.sol===undefined?'bois':'pierre',f:0,e:1}}
 const g=W.ground(x,z),h=W.h(x,z),pal=C.pal||{},bio=pal.bio||[0,0,0,0];if(h>g+.12)return{k:W.sol&&Math.abs(x-W.sol.x)<W.sol.hx&&Math.abs(z-W.sol.z)<W.sol.hz?'pierre':'bois',f:0};if(g<.06)return{k:pal.lava?'cendre':'eau',f:0};
 const br=brt(x*.09,z*.09,1),vil=sst(9.5,4.5,W.plaza(x,z)),cz=C.champ&&Math.abs(x-C.champ.x)<C.champ.w-.1&&Math.abs(z-C.champ.z)<C.champ.d-.1?1:0,p=Math.max(cz,sst(2.15,.75,W.distVue(x,z)),vil*.86)*sst(-.1,.25,g),wp=sst(.30,.70,p+(br-.5)*.75),ws=sst(.30,.70,sst(1.02,.34,g)+(br-.5)*.5),wl=sst(.28,.72,W.forestM(x,z)*(1-p)+(br-.5)*.8),wr=sst(.34,.62,sst(.62,1.02,W.slope(x,z))+(br-.5)*.55)*(1-wp*.8);
 const wn=C.old?sst(.35,.65,sst(7.4,10.6,g)+(br-.5)*.6):C.snow?sst(.35,.65,.9+(br-.5)*.6):0,sm=sst(.33,.60,brt(x*.045,z*.045,1)*.6+brt(x*.16,z*.16,0)*.4),hs=(FR.snow||0)*sm*(1-wp*.72)*(1-wl*.35)*sst(.15,.5,g),ne=Math.max(wn,hs);
 if(ne>.42)return{k:'neige',f:ne};if((pal.fl||0)>0&&!pal.lava&&wp>.7&&W.slope(x,z)<.2&&brt(x*.052+.31,z*.052+.31,0)*.7+brt(x*.17,z*.17,1)*.3-(.74-.17*pal.fl)>.02)return{k:'flaque',f:0};
 if(wr>.55)return{k:'pierre',f:0};if(wp>.5)return{k:W.id==='marais'?'boue':pal.lava?'cendre':W.id==='cote'?'sable':'terre',f:wp};if(ws>.45)return{k:W.id==='marais'?'boue':pal.lava?'cendre':'sable',f:ws};
 if(bio[0]>0&&sst(3.4,1.5,g+(br-.5)*2)>.5)return{k:'sable',f:.9};if(bio[1]>.5)return{k:'cendre',f:.8};if(wl>.45)return{k:'feuilles',f:wl};return{k:'herbe',f:0,h:W.tallAt(x,z)?1:0}}
/* ---- l'image des empreintes ---- */
const TRL=24,TRN=1024,TRB0=64,TRP=TRN/TRL;let trM=null,trI=0,trW=null;const TRP_=[];
function trInit(){if(TRC.t)return;trM=new Uint8Array(TRN*TRN).fill(TRB0);TRC.t=gl.createTexture();gl.activeTexture(gl.TEXTURE8);gl.bindTexture(gl.TEXTURE_2D,TRC.t);gl.pixelStorei(gl.UNPACK_ALIGNMENT,1);gl.texImage2D(gl.TEXTURE_2D,0,gl.R8,TRN,TRN,0,gl.ALIX,gl.UNSIGNED_BYTE,trM);gl.pixelStorei(gl.UNPACK_ALIGNMENT,4);for(const[k,v]of[[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],[gl.TEXTURE_WRAP_S,gl.REPEAT],[gl.TEXTURE_WRAP_T,gl.REPEAT]])gl.texParameteri(gl.TEXTURE_2D,k,v)}
function trVide(){TRP_.length=0;trI=0;TRC.on=0;if(!TRC.t)return;trM.fill(TRB0);trEnvoi(0,0,TRN,TRN)}
function trEnvoi(x,y,w,h){gl.activeTexture(gl.TEXTURE8);gl.bindTexture(gl.TEXTURE_2D,TRC.t);gl.pixelStorei(gl.UNPACK_ALIGNMENT,1);gl.pixelStorei(gl.UNPACK_ROW_LENGTH,TRN);const X=((x%TRN)+TRN)%TRN,Y=((y%TRN)+TRN)%TRN;for(const[a,b]of X+w>TRN?[[X,TRN-X],[0,X+w-TRN]]:[[X,w]])for(const[c,d]of Y+h>TRN?[[Y,TRN-Y],[0,Y+h-TRN]]:[[Y,h]]){gl.pixelStorei(gl.UNPACK_SKIP_PIXELS,a);gl.pixelStorei(gl.UNPACK_SKIP_ROWS,c);gl.texSubImage2D(gl.TEXTURE_2D,0,a,c,b,d,gl.ALIX,gl.UNSIGNED_BYTE,trM)}for(const k of[gl.UNPACK_ROW_LENGTH,gl.UNPACK_SKIP_PIXELS,gl.UNPACK_SKIP_ROWS])gl.pixelStorei(k,0);gl.pixelStorei(gl.UNPACK_ALIGNMENT,4)}
/* formes : des ovales [travers, long, demi-largeur, demi-longueur] en metres */
const FORM={botte:[[0,.055,.062,.090],[0,-.095,.052,.050]],patte:[[0,-.03,.075,.062],[-.075,.055,.030,.036],[0,.080,.031,.038],[.075,.055,.030,.036]],sabot:[[-.040,0,.036,.085],[.040,0,.036,.085]],griffe:[[0,-.02,.05,.05],[-.06,.08,.018,.06],[0,.10,.018,.065],[.06,.08,.018,.06]]};
/* v>0 : creux, v<0 : le bourrelet repousse autour */
function trPose(x,z,a,k,s,f,vie){trInit();const F=FORM[k],R=Math.ceil(.24*s*TRP)+1,cx=Math.round(x*TRP),cz=Math.round(z*TRP),c=Math.cos(a),n=Math.sin(a),L=[],w=R*2+1;for(let j=-R;j<=R;j++)for(let i=-R;i<=R;i++){const X=(cx+i+.5)/TRP-x,Z=(cz+j+.5)/TRP-z,u=(X*c-Z*n)/s,v=(X*n+Z*c)/s;let d=9;for(const q of F)d=Math.min(d,Math.hypot((u-q[0])/(q[2]+.006),(v-q[1])/(q[3]+.006)));L.push(d<1.12?sst(1.12,.62,d):d<1.9?-.8*Math.exp(-Math.pow((d-1.4)/.24,2)):0)}
 const p={x,z,cx,cz,R,w,L:Float32Array.from(L),f,t:0,vie,d:-1};TRP_.push(p);if(TRP_.length>240){const o=TRP_.shift();o.f=0;trPeint(o)}trPeint(p);TRC.on=1}
const trFor=p=>p.f*cl(p.t<p.vie*.45?1:1-(p.t-p.vie*.45)/(p.vie*.55),0,1);
function trPeint(p){const x0=p.cx-p.R,y0=p.cz-p.R,w=p.w,M=trM,m=TRN-1;for(let j=0;j<w;j++)for(let i=0;i<w;i++)M[((y0+j)&m)*TRN+((x0+i)&m)]=TRB0;for(const q of TRP_){const r=q.R+p.R;if(Math.abs(q.cx-p.cx)>r||Math.abs(q.cz-p.cz)>r)continue;const f=q===p&&!p.f?0:trFor(q);if(f<=0)continue;const X=q.cx-q.R,Y=q.cz-q.R,a0=Math.max(x0,X),a1=Math.min(x0+w,X+q.w),b0=Math.max(y0,Y),b1=Math.min(y0+w,Y+q.w);for(let j=b0;j<b1;j++)for(let i=a0;i<a1;i++){const v=q.L[(j-Y)*q.w+i-X];if(!v)continue;const k=(j&m)*TRN+(i&m);if(v>0){const e=TRB0+v*f*(255-TRB0);if(e>M[k])M[k]=e}else if(M[k]<=TRB0){const e=TRB0+v*f*TRB0;if(e<M[k])M[k]=e}}}p.d=trFor(p);trEnvoi(x0,y0,w,w)}
function trTemps(dt){const id=WORLD.id+(WORLD.int||'');if(trW!==id){trW=id;if(TRP_.length||TRC.on)trVide()}const p=G.p;TRC.x=p.x;TRC.z=p.z;TRC.m=WORLD.id==='marais'?1:.15;if(!TRP_.length)return;const neige=WORLD.id==='gel'?1.6:1;for(const q of TRP_)q.t+=dt*neige;
 for(let n=0,k=0;n<3&&k<40&&TRP_.length;k++){trI=(trI+1)%TRP_.length;const q=TRP_[trI],e=trFor(q);if(e<=0||Math.max(Math.abs(q.x-p.x),Math.abs(q.z-p.z))>11.6){TRP_.splice(trI,1);q.f=0;trPeint(q);n++}else if(Math.abs(e-q.d)>.05){trPeint(q);n++}}}
const VIE={neige:95,boue:70,sable:45,cendre:40,terre:22,feuilles:14};
/* une empreinte, decalee du bon cote */
function empreinte(x,z,dir,cote,k,s,sol){const f=GRAV[sol.k]*Math.min(1,sol.f*1.15);if(!(f>.12))return;const e=k==='botte'?.085:k==='sabot'?.17*s:.10*s;trPose(x+Math.cos(dir)*e*cote,z-Math.sin(dir)*e*cote,dir+rnd(-.08,.08),k,s*rnd(.96,1.05),f,VIE[sol.k])}
/* ---- ce que le pied souleve ---- */
function souleve(sol,x,z,dir,v,s=1){const n=FR.D&&FR.D.night>.5?.30:1,y=hy(x,z)+.04,run=v>5,R=run?1:.42,q=c=>c.map(a=>a*n),bx=-Math.sin(dir),bz=-Math.cos(dir),P=(N,f)=>{N*=s;for(let i=0;i<N;i++)if(i+1<=N||rnd()<N-i)f()},grain=(N,c,h,t,g)=>P(N,()=>part({x:x+rnd(-.10,.10),y,z:z+rnd(-.10,.10),vx:bx*rnd(.1,.9)*R+rnd(-.5,.5)*R,vy:rnd(.5,1)*h,vz:bz*rnd(.1,.9)*R+rnd(-.4,.4)*R,g:g||6,s:rnd(.6,1.2)*t,s1:t*.5,c:q(c),k:3,l:rnd(.35,.6)})),voile=(N,c,a,t0,t1,h)=>P(N,()=>part({x:x+rnd(-.12,.12),y:y+.03,z:z+rnd(-.08,.08),vx:bx*rnd(.1,.5)*R+rnd(-.2,.2),vy:rnd(.5,1)*h,vz:bz*rnd(.1,.5)*R+rnd(-.15,.15),dr:1.6,s:t0,s1:t1,c:q(c).map(e=>e*rnd(.88,1.12)),k:5,a:Math.min(1,a*1.75),l:rnd(.7,1.2),r:rnd(6)}));
 switch(sol.k){case'neige':grain(run?9:4,[1.05,1.10,1.2],run?1.9:1.1,.046,5);voile(run?2.6:1.2,[1.10,1.15,1.25],run?.58:.42,.12,run?.52:.32,run?.65:.36);break;
 case'sable':grain(run?12:5,[1.05,.84,.50],run?1.9:1.1,.036,6);voile(run?3:1.4,[1.15,.97,.68],run?.58:.40,.13,run?.60:.36,run?.62:.36);break;
 case'boue':grain(run?9:2.2,[.17,.12,.085],run?2.2:1.1,.052,8);break;
 case'flaque':case'eau':grain(run?13:5,[.80,1.0,1.18],run?2.5:1.4,.044,8);voile(run?1.6:.6,[.75,.88,1.0],.28,.10,.40,.45);break;
 case'cendre':grain(run?5:2,[.26,.22,.20],run?1.5:.8,.038,5);voile(run?2.8:1.2,[.36,.32,.31],run?.55:.38,.13,run?.60:.34,run?.55:.32);break;
 case'terre':grain(run?5:1.4,[.40,.31,.21],run?1.4:.8,.034,6);voile(run?2.6:.9,[.70,.58,.42],run?.50:.28,.13,run?.54:.30,run?.52:.28);break;
 case'feuilles':P(run?2.6:.8,()=>part({x:x+rnd(-.2,.2),y:y+.04,z:z+rnd(-.15,.15),vx:rnd(-.8,.8),vy:rnd(.7,1.6),vz:rnd(-.6,.6),g:2.2,dr:1.4,s:.09,sx:.6,c:q(pick([[.80,.40,.14],[.72,.52,.16],[.55,.25,.12]])),k:4,vr:rnd(-6,6),l:rnd(.6,1.1)}));break;
 case'herbe':if(sol.h)P(run?5:3.4,()=>part({x:x+rnd(-.3,.3),y:y+rnd(.35,.85),z:z+rnd(-.3,.3),vx:rnd(-.7,.7),vy:rnd(.4,1.2),vz:rnd(-.5,.5),g:1.6,dr:1,s:.03,c:q([.75,.72,.36]),k:3,l:rnd(.6,1.3),a:.85}));else if(run)grain(3,[.42,.62,.22],1.5,.036,5);break;
 case'glace':if(run)grain(4,[.9,1.05,1.2],1.2,.030,6)}}
/* ---- le bruit ---- */
AU.pas=function(sol,o={}){const c=this.ctx;if(!c||!this.on||c.state!=='running')return;const t=c.currentTime+.005,run=o.run?1:0,V=3.3*({sable:1.35,feuilles:1.25,glace:1.25,bois:.72}[sol.k]||1)*(run?1.45:1)*(o.doux?.30:1)*(o.v||1)*rnd(.85,1.15),h=rnd(.92,1.08)*(run?1.06:1),rv=sol.e?1:0,N=(f,d,v,q={})=>this.noise(t+(q.dt||0),d,Object.assign({f:f*h,v:v*V,rv},q)),T=(f,d,v,q={})=>this.note(f*h,t+(q.dt||0),d,Object.assign({v:v*V,dst:this.m},q));
 const talon=(f,v)=>T(f,.07,v,{to:f*.55});
 switch(sol.k){
 /* la neige craque : une poignee de petits grains, puis le tassement */
 case'neige':talon(95,.05);for(let i=0;i<(run?4:6);i++)N(1500+rnd(1500),.035,.060*(1-i*.10),{dt:i*(run?.011:.019)+rnd(.006),q:2.2});N(520,.10,.050,{q:.8,a:.02});break;
 case'boue':N(420,.13,.085,{f2:170,q:1.1,a:.012});T(150,.10,.050,{to:78,dt:.01});N(900,.05,.045,{dt:run?.07:.11,f2:1700,q:2.4,a:.01});break;
 case'sable':N(2500,run?.10:.15,.036,{q:.5,a:.022});N(700,.08,.034,{q:.7,a:.01});break;
 case'cendre':N(1500,.12,.036,{q:.5,a:.02});talon(88,.045);N(3400,.03,.020,{dt:.05,q:2});break;
 case'eau':case'flaque':N(800,.16,.080,{f2:2100,q:.8,a:.008});T(420,.07,.026,{to:820,dt:.03});if(run)N(2600,.12,.035,{dt:.05,q:.7,a:.02});break;
 case'bois':T(176,.075,.075,{to:120});T(410,.035,.022);N(1100,.030,.040,{q:1.2});break;
 case'pierre':talon(150,.050);N(2100,.022,.050,{q:1.4});N(4200,.018,.022,{dt:.012,q:2});break;
 case'glace':N(3400,.030,.034,{q:3});T(1250,.09,.012,{to:1100});talon(130,.03);break;
 case'cristal':T(880,.30,.016,{h:[[1,1],[2.76,.3]]});talon(120,.03);break;
 case'feuilles':talon(90,.036);for(let i=0;i<4;i++)N(3000+rnd(2600),.030,.036,{dt:i*.017+rnd(.01),q:2.6});N(1200,.07,.022,{q:.7,a:.01});break;
 case'herbe':if(sol.h){N(2900,.17,.050,{q:.5,a:.03});N(4600,.10,.020,{dt:.05,q:.9,a:.02})}else{talon(92,.044);N(2300,.075,.030,{q:.6,a:.012})}break;
 default:talon(100,.062);N(760,.060,.046,{q:.8});N(2600,.028,.016,{dt:.018,q:1.4})}};
/* le sabot : deux coups secs, plus la matiere du sol */
AU.sabot=function(sol,run){const c=this.ctx;if(!c||!this.on||c.state!=='running')return;const t=c.currentTime+.005,dur=/bois|pierre|glace|terre/.test(sol.k),v=run?1.25:.9;for(const d of[0,run?.075:.11]){this.note((dur?210:120)*rnd(.95,1.06),t+d,.07,{v:.13*v,to:dur?130:60,dst:this.m});this.noise(t+d,.03,{f:dur?1500:600,v:.13*v,q:1.2})}if(!dur)this.pas(sol,{v:.75})};
/* ---- qui marche ? ---- */
let pH=0,cH=1,sH=0;function pasHero(m){const p=G.p;if(WORLD.int===undefined&&!WORLD.C||G.vol||G.ms||G.sa)return;pH+=m;sH+=m;const v=p.mv;
 if(G.mt){if(pH>.95){pH=0;cH=-cH;const s=solIci(p.x,p.z);for(const a of[.42,-.42])empreinte(p.x+Math.sin(p.dir)*a,p.z+Math.cos(p.dir)*a,p.dir,a>0?cH:-cH,'sabot',1.05,s);souleve(s,p.x,p.z,p.dir,v,1.3)}if(sH>(v>8?2.6:1.9)){sH=0;AU.sabot(solIci(p.x,p.z),v>8)}return}
 const run=G.run?1:0,pas=run?.86:G.sneak?.50:.66;if(pH<pas)return;pH=0;cH=-cH;const s=solIci(p.x,p.z);empreinte(p.x,p.z,p.dir,cH,'botte',1.05,s);if(!G.sneak)souleve(s,p.x,p.z,p.dir,v,.8);
 /* un bruit tous les deux pas : a chaque pose de pied, ca mitraille */
 if(cH>0)AU.pas(s,{run,doux:G.sneak})}
/* le compagnon et les Echo sauvages laissent aussi leurs pattes */
const PAT=new WeakMap();function pattes(o,sp,dt){const S=SP[sp];if(!S||S.fly||S.t==='spectre'||S.t2==='spectre')return;const q=PAT.get(o);if(!q){PAT.set(o,{x:o.x,z:o.z,d:0,c:1});return}const m=Math.hypot(o.x-q.x,o.z-q.z);if(m>1.5){q.x=o.x;q.z=o.z;return}if(m<.02)return;const s=cl((S.s||.8)*1.0,.55,1.9);q.d+=m;const dir=Math.atan2(o.x-q.x,o.z-q.z);q.x=o.x;q.z=o.z;if(q.d<.42*s)return;q.d=0;q.c=-q.c;const g=solIci(o.x,o.z);empreinte(o.x,o.z,dir,q.c,/vol|dragon/.test(S.t+S.t2)?'griffe':'patte',s,g);if(rnd()<.5)souleve(g,o.x,o.z,dir,2,.4*s)}
const ambPa=ambiance;ambiance=function(dt){ambPa(dt);if(G.mode==='title'||G.mode==='load'||!G.p)return;trTemps(dt);if(BT.on||WORLD.int||CI.on||G.mode==='menu')return;const c0=G.team&&G.team[0];if(c0&&!G.mt)pattes(G.fol,c0.sp,dt);for(const w of G.wild)if(!w.gone&&Math.abs(w.x-G.p.x)<10&&Math.abs(w.z-G.p.z)<10)pattes(w,w.sp,dt);for(const n of G.npc)if((n.wa||n.riv||n.v)&&Math.abs(n.x-G.p.x)<10&&Math.abs(n.z-G.p.z)<10){const q=PAT.get(n);if(!q){PAT.set(n,{x:n.x,z:n.z,d:0,c:1});continue}const m=Math.hypot(n.x-q.x,n.z-q.z);if(m<.02)continue;const d=Math.atan2(n.x-q.x,n.z-q.z);q.x=n.x;q.z=n.z;if(m>1.5)continue;q.d+=m;if(q.d>.62){q.d=0;q.c=-q.c;empreinte(n.x,n.z,d,q.c,'botte',1,solIci(n.x,n.z))}}};

/* la carte d'abord, les adresses ensuite */
{const menuC=drawMenu;drawMenu=function(){menuC();const c=$('#bigmap');if(c)$('#mbody').prepend(c)}}
