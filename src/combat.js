/* ================= V00.08 : sprites de combat animes (Noir 2 / Blanc 2), par lots de 25 especes (dossier combat/) ================= */
const CBS=160,CBP=.0165,CBL={};           /* taille de la case, metres par pixel, planches deja lues */
const CBD={},CBQ={};                       /* images recues, lots demandes : 1 en route, 2 recu, -1 absent */
function cbLot(k,L){Object.assign(CBD,L);CBQ[k]=2}
const cbNL=n=>((n-1)/25|0)+1;
function cbCharge(k){if(CBQ[k])return;CBQ[k]=1;const e=document.createElement('script');e.src=`combat/lot${String(k).padStart(2,'0')}.js`;e.onerror=()=>{CBQ[k]=-1};document.head.append(e)}
/* le reste arrive doucement pendant qu'on joue */
setInterval(()=>{if(!CBN()||document.hidden||Object.values(CBQ).includes(1))return;for(let k=1;k<=5;k++)if(!CBQ[k]){cbCharge(k);return}},1500);
function cbLit(sp,sh,d){const m=/^p(\d+)$/.exec(sp);let n=m?+m[1]:0;if(n===9092)n=92;const M=AND[n];if(!M)return null;const id=n+(d?'b':'')+(sh?'s':'');let L=CBL[id];if(L){if(L.im0&&CBD[n]){L.im0.src='data:image/webp;base64,'+CBD[n][d];L.im0=null}return L}cbCharge(cbNL(n));const q=M[d];L=CBL[id]={id,ok:0,n,w:q[0],h:q[1],c:q[2],seq:q[4],t:q[4].reduce((s,v,i)=>i&1?s+v:s,0),pal:sh?q[5]:0,im:null,F:{},vu:0};
 const im=new Image();im.onload=()=>{L.im=im;L.ok=1};im.onerror=()=>{L.ok=-1};L.im0=im;
 const K=Object.keys(CBL);if(K.length>64){const v=K.filter(k=>k!==id&&CBL[k].ok).sort((a,b)=>CBL[a].vu-CBL[b].vu)[0];if(v)delete CBL[v]}return cbLit(sp,sh,d)}
let cbC=null;
/* une image : pixels bordes et relief, calcules une seule fois puis gardes */
function cbImg(L,i){if(L.F[i])return L.F[i];const S=CBS;if(!cbC){cbC=document.createElement('canvas');cbC.width=cbC.height=S}const x=cbC.getContext('2d',{willReadFrequently:true});x.clearRect(0,0,S,S);x.imageSmoothingEnabled=false;const ox=(S-L.w)>>1,oy=S-2-L.h;x.drawImage(L.im,i%L.c*L.w,(i/L.c|0)*L.h,L.w,L.h,ox,oy,L.w,L.h);const d=x.getImageData(0,0,S,S),p=d.data,A=new Float32Array(S*S);
 if(L.pal&&!L.map)L.map=new Map(Object.entries(L.pal).map(([a,b])=>[+a,b]));for(let k=0;k<S*S;k++){const a=p[k*4+3]>127;A[k]=a?1:0;p[k*4+3]=a?255:0;if(a&&L.map){const v=L.map.get(p[k*4]<<16|p[k*4+1]<<8|p[k*4+2]);if(v!==undefined){p[k*4]=v>>16;p[k*4+1]=v>>8&255;p[k*4+2]=v&255}}}
 let h=A;for(let n=0;n<3;n++){const g=new Float32Array(S*S);for(let y=1;y<S-1;y++)for(let q=1;q<S-1;q++){const k=y*S+q;if(A[k])g[k]=(h[k]*2+h[k-1]+h[k+1]+h[k-S]+h[k+S])/6}h=g}
 const nm=new Uint8Array(S*S*4);for(let k=S;k<S*S-S;k++){const gx=(h[k+1]-h[k-1])*.9,gy=(h[k-S]-h[k+S])*.9,l=Math.hypot(gx,gy,.8);nm[k*4]=128-127*gx/l;nm[k*4+1]=128-127*gy/l;nm[k*4+2]=26;nm[k*4+3]=255}
 for(let k=S+1;k<S*S-S-1;k++)if(!A[k])for(const j of[k-1,k+1,k-S,k+S])if(A[j]){p[k*4]=p[j*4];p[k*4+1]=p[j*4+1];p[k*4+2]=p[j*4+2];break}
 return L.F[i]={d,nm}}
function cbTex(f){const t=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,t);gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,false);gl.pixelStorei(gl.UNPACK_COLORSPACE_CONVERSION_WEBGL,gl.NONE);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA8,CBS,CBS,0,gl.RGBA,gl.UNSIGNED_BYTE,null);for(const[z,v]of[[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,f],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]])gl.texParameteri(gl.TEXTURE_2D,z,v);return t}
const CBN=()=>G.opt.anime!==false;
/* l'animation prete pour ce combattant, ou null : on garde alors la petite planche fixe */
function cbDe(a,d){if(!CBN()||!a||!a.c)return null;const L=cbLit(skn(a.c),a.c.sh,d);if(!L||L.ok<1)return null;L.vu=G.t;return L}
const hautB=a=>{const L=cbDe(a,a===BT.A?1:0);return L?L.h*CBP*(SP[a.c.sp].cbk||1)/1.15*1.05:needS(a.c.sp).H};
/* la texture d'un acteur : une par emplacement (combat) ou par espece (films, legendaires, Souverains) */
function cbAff(id,L,i,o){let T=ASSETS[id];if(!T)T=ASSETS[id]={ext:CBS*CBP/2,cy:CBS*CBP/2*(1-4/CBS),pitch:0,f:1,v:1,k:'c',S:CBS,q:1,H:1,ta:cbTex(gl.NEAREST),tn:cbTex(gl.LINEAR),cle:''};
 const cle=L.id+'/'+i;if(T.cle!==cle){let f;try{f=cbImg(L,i)}catch(e){L.ok=-1;return false}T.cle=cle;gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,false);gl.pixelStorei(gl.UNPACK_COLORSPACE_CONVERSION_WEBGL,gl.NONE);gl.bindTexture(gl.TEXTURE_2D,T.ta);gl.texSubImage2D(gl.TEXTURE_2D,0,0,0,gl.RGBA,gl.UNSIGNED_BYTE,f.d);gl.bindTexture(gl.TEXTURE_2D,T.tn);gl.texSubImage2D(gl.TEXTURE_2D,0,0,0,CBS,CBS,gl.RGBA,gl.UNSIGNED_BYTE,f.nm)}
 spr(id,o);return true}
const cbQuand=(L,ms)=>{let m=ms%L.t,s=0;for(let q=0;q<L.seq.length;q+=2){s+=L.seq[q+1];if(m<s)return L.seq[q]}return L.seq[0]};
function cbDraw(k,a,o){let r=a.dir-R.cam.yaw;r=Math.abs(Math.atan2(Math.sin(r),Math.cos(r)));const dos=r>Math.PI*.5?1:0,L=cbDe(a,dos);if(!L)return false;
 /* endormi, il respire lentement ; fige ou assomme, il ne bouge plus */
 const v=has(a,'fige')||a.c.hp<=0?0:has(a,'dodo')?.3:has(a,'lent')?.62:has(a,'hate')?1.45:1;a.at=(a.at||0)+(G.t-(a.aT===undefined?G.t:a.aT))*v;a.aT=G.t;
 return cbAff('cb'+k,L,cbQuand(L,a.at*1000),Object.assign({x:a.x+a.ox,y:hy(a.x+a.ox,a.z+a.oz)-.02+(o.up||0),z:a.z+a.oz,view:0,fr:0,flip:false},o,{s:o.s0}))}
/* meme signature que drawEnt, pour les films, les legendaires et les Souverains. Renvoie faux tant que l'animation n'est pas prete */
function cbEnt(k,x,z,dir,an,o={}){if(!CBN())return false;const m=/^(p\d+)(s?)$/.exec(k);if(!m)return false;if(CI.mute)return true;let r=dir-R.cam.yaw;r=Math.atan2(Math.sin(r),Math.cos(r));const dos=Math.abs(r)>Math.PI*.62?1:0,L=cbLit(m[1],!!m[2],dos),F=needS(k);if(!L||L.ok<1||!F)return false;L.vu=G.t;const w=Math.sin(r),y=o.y!==undefined?o.y:hy(x,z);
 return cbAff('ce'+L.id,L,cbQuand(L,G.t*1000+x*77),{x,y:y-.02+(o.up||0),z,view:0,fr:0,flip:dos?w<-.25:w>.25,s:(o.s||1)*F.H*1.16/(L.h*CBP),sq:o.sq||1,lean:o.lean||0,em:o.em===undefined?1:o.em,tint:o.tint})}
const cbPre=L=>{if(CBN())for(const k of L){const m=/^(p\d+)(s?)$/.exec(k);m&&cbLit(m[1],!!m[2],0)}};
const film0=film;film=function(L,o={}){cbPre(o.pre||[]);return film0(L,o)};
/* precharge l'equipe et les adversaires pendant la transition */
function cbPrep(foes){if(!CBN())return;for(const c of foes)cbLit(skn(c),c.sh,0);for(const c of G.team)if(c.hp>0)cbLit(skn(c),c.sh,1)}
