/* ================= V00.22 : l'aventure aleatoire =================
 Une permutation des 458 especes ordinaires, tiree d'une graine gardee dans la partie : chaque espece vit encore quelque part, le Carnet reste completable.
 Echanges entre Echo de force proche. Ne bougent pas : legendaires, especes demandees par l'histoire, les missions et les quetes. */
/* les formes regionales restent a leur place : les parties aleatoires deja commencees ne changent pas */
const ORDV=ORDER.filter(s=>!FORMO[s.slice(1)]);
let ALE_=null;const ALE=s=>ALE_&&ALE_[s]||s,forceA=s=>SP[s].b.reduce((a,b)=>a+b,0);
const FIXEA=new Set(['p26']);for(const r in STORY)for(const s of STORY[r].steps)if(s.t==='catch')for(const q of s.sp)FIXEA.add(q);for(const m of MIS)for(const k of['c','b'])if(m.g[k])FIXEA.add(m.g[k]);for(const q of QU)for(const s of q.st)if(s.sp)FIXEA.add(s.sp);
const melA=(L,r)=>{for(let i=L.length-1;i>0;i--){const j=r()*(i+1)|0;[L[i],L[j]]=[L[j],L[i]]}return L};
function poseAlea(g){if(ALE_)return;const r=mulberry(g>>>0),L=ORDV.filter(s=>!SP[s].leg&&!FIXEA.has(s)).sort((a,b)=>forceA(a)-forceA(b)||(+a.slice(1))-(+b.slice(1))),N=28;ALE_={};
 for(let i=0,k=10+(r()*N|0);i<L.length;i=k,k+=N){if(L.length-k<14)k=L.length;const A=L.slice(i,k),B=melA(A.slice(),r);A.forEach((s,j)=>ALE_[s]=B[j])}
 for(const b in HAB)for(const c of['j','u'])for(const q of HAB[b][c])q[0]=ALE(q[0]);
 for(const k in ZH)delete ZH[k];for(const b in HAB)for(const c of['j','u'])for(const[q,w]of HAB[b][c])if(w>.3||c==='u')(ZH[q]=ZH[q]||{})[b]=(ZH[q][b]||0)|(c==='j'?1:2);
 for(const q of ORDER){const s=SP[q],z=ZH[q];if(!s.leg)s.h=z?Object.keys(z).map(b=>BN[b]+(z[b]===2?' (la nuit)':z[b]===1?' (le jour)':'')).join(', '):'Par évolution'}
 TXT.orelie1=['Alors ? Lequel sera ton partenaire ? Ces trois-là, même moi, je ne m’attendais pas à les voir ici ! Parle-leur, tu verras bien.'];
 /* trois Echo de depart : premieres formes qui evoluent, trois types differents */
 const evd=new Set();for(const s of ORDV){const S=SP[s];for(const q of[].concat(S.evo?S.evo[1]:[],S.fil||[]))evd.add(q)}
 const D=melA(ORDV.filter(s=>{if(s==='p11')return false;const S=SP[s],f=forceA(s);return!S.leg&&S.evo&&!evd.has(s)&&f>=270&&f<=340&&S.m.some(m=>m[0]<=5&&MV[m[1]]&&MV[m[1]].p)}),r),T=new Set();let n=0;for(const s of D){if(n>2)break;if(T.has(SP[s].t))continue;T.add(SP[s].t);SP[s].d=SP[s].d||'Un Écho qu\'on ne voit presque jamais à Clairval. Il te regarde avec de grands yeux !';STARTERS[n++][0]=s}}
const loadA=load;load=function(o){loadA(o);if(G.L.alea)poseAlea(G.L.alea)};
/* les accordeurs : meme niveau, force voisine. Un Gardien garde son type. Le Echo de depart du rival reste le sien : il en parle */
function advA(c,i,o,P){const S=SP[c.sp],n=(o.tr.n||'').replace(/^.*? : /,'');if(!S||S.leg||!ORDER.includes(c.sp)||c.sp==='p18'&&c.lv===3||/^rival/.test(o.tr.k||'')&&[0,1,2].some(k=>ctr(k)===c.sp))return c;
 let h=G.L.alea;for(const q of n+c.sp+c.lv+'_'+i)h=Math.imul(h^q.charCodeAt(0),16777619);const r=mulberry(h>>>0),f=forceA(c.sp),b=BDG.find(b=>n.startsWith(b[1])),t=b&&b[2];let L=[];for(const e of t?[45,90,150]:[30,60]){L=ORDV.filter(s=>!SP[s].leg&&!P.has(s)&&Math.abs(forceA(s)-f)<=e&&(!t||SP[s].t===t||SP[s].t2===t));if(L.length>=4)break}
 if(!L.length)return c;const s=L[r()*L.length|0],x={};for(const k of['hpx','it','sh','al'])if(c[k]!==undefined)x[k]=c[k];P.add(s);needS(s);return mkC(s,c.lv,x)}
const batA=battle;battle=function(o){if(G.L.alea&&o.tr&&o.foes){const P=new Set();o.foes=o.foes.map((c,i)=>advA(c,i,o,P))}return batA(o)};
