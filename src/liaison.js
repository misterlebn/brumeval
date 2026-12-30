/* ================= V00.20 : objets d'evolution. Pierres : a tout niveau. Evolutions par echange : niveau 40, avec le Fil de Liaison ou l'objet propre au Echo ================= */
const FILN=40,
/* cle : [nom, prix, etoiles, famille p(ierre) ou r(are), niveau minimum, [[de, vers]...]] */
OBEV={
feu:['Éclat de Braise',2500,1,'p',1,[[63,64]]],
eau:['Éclat d\'Onde',2500,1,'p',1,[[49,50]]],
foudre:['Éclat de Foudre',2500,1,'p',1,[[20,21]]],
plante:['Éclat de Mousse',2500,1,'p',1,[[37,38]]],
lune:['Éclat de Lune',2500,1,'p',1,[[43,44]]],
soleil:['Éclat de Soleil',2500,1,'p',1,[[16,17]]],
glace:['Éclat de Givre',3500,2,'p',1,[[68,69]]],
nuit:['Éclat de Nuit',3500,2,'p',1,[[24,25]]],
pecl:['Éclat de Gemme',3500,2,'p',1,[[39,40]]],
aube:['Éclat d\'Aube',3500,2,'p',1,[[33,34]]],
fil:['Fil de Liaison',8000,3,'r',FILN,[[31,32]]]};
/* SP[x].obe : liste [objet, forme, niveau]. Ces formes sortent de l'evolution par niveau */
for(const k in OBEV){NOMI[k]=OBEV[k][0];for(const[a,b]of OBEV[k][5]){const S=SP['p'+a];(S.obe=S.obe||[]).push([k,'p'+b,OBEV[k][4]])}}
for(const p of ORDER){const S=SP[p];if(!S.obe)continue;S.fil=S.obe.map(o=>o[1]);const R=S.evo?[].concat(S.evo[1]).filter(q=>!S.fil.includes(q)):[];/* br : plusieurs voies, le joueur choisit dans le menu */if(R.length){S.evo=[S.evo[0],R.length>1?R:R[0]];S.br=1}else delete S.evo}
/* la tache « Faire evoluer » reste valable pour eux */
const tachF=taches;taches=function(sp){const T=tachF(sp),s=SP[sp];if(s.obe&&!s.evo&&!s.leg)T.push(['e','Faire évoluer',[1],2]);return T};
const lier=(c,q)=>(SP[c.sp].obe||[]).some(o=>o[1]===q)&&evoluer(c,q);
const besO=o=>`${NOMI[o[0]]}${o[2]>1?`, niveau ${o[2]}`:''}`;
const menuF=drawMenu;drawMenu=function(){menuF();const b=document.querySelector('#menu');
 if(tab==='atelier'){const L=Object.keys(OBEV).filter(k=>bn(k)>0),h=b.querySelector('h3');if(h&&L.length)h.nextElementSibling.insertAdjacentHTML('afterend',`<h3 style="margin-top:22px">Objets d'évolution</h3><div class="row">${L.map(k=>`<span class="mat">${NOMI[k]} <b>${bn(k)}</b></span>`).join('')}</div><p>À utiliser dans l'onglet Équipe, sur la fiche de l’Écho.</p>`);return}
 if(tab!=='equipe')return;const c=[...G.team,...G.box].find(c=>c.id===selC),row=b.querySelector('.fiche .row');if(!c||!row||!SP[c.sp].obe)return;const L=SP[c.sp].obe,non=[];
 for(const o of L)if(c.lv<o[2]||!bn(o[0]))non.push(besO(o));
 if(non.length)row.insertAdjacentHTML('afterend',`<p class="obev">${non.length<L.length?'Évolue aussi avec':'Évolue avec'} : ${non.join(' ; ')}.</p>`)};
const ficF=fiche;fiche=function(s){const r=ficF(s),o=SP[s].obe;return o&&(G.seen[s]||G.own[s])?r.replace('</small>',`. Évolue avec : ${o.map(besO).join(' ; ')}</small>`):r};
/* boutique : un rayon de plus. Le nom d'un Echo de l'equipe qui peut s'en servir est indique */
document.head.insertAdjacentHTML('beforeend','<style>#cho{max-height:calc(100vh - 52px);overflow-y:auto}</style>');
async function rayonEv(){for(;;){const f=await choose(`Tu as ${G.L.money} sous`,['Éclats d\'évolution','Objets rares','Retour']);if(f===2)return;const F=f?'r':'p';for(;;){const L=Object.keys(OBEV).filter(k=>OBEV[k][3]===F&&rnk()>=OBEV[k][2]);if(!L.length){toast(`Ce rayon ouvre à ${F==='p'?1:2} étoile${F==='p'?'':'s'} de recherche.`);break}
 const i=await choose(`Tu as ${G.L.money} sous`,[...L.map(k=>{const q=[...G.team,...G.box].find(c=>(SP[c.sp].obe||[]).some(o=>o[0]===k));return`${NOMI[k]} : ${OBEV[k][1]} sous${bn(k)?` (${bn(k)} en poche)`:''}${q?`, pour ${SP[q.sp].n}`:''}`}),'Retour']);if(i>=L.length)break;const k=L[i];if(G.L.money<OBEV[k][1]){AU.s('non');toast('Pas assez d\'argent.')}else{G.L.money-=OBEV[k][1];bs(k,1);AU.s('capture');floatTop('+1 '+NOMI[k])}hud()}}}
/* gisements : une pierre de temps en temps, selon la region */
const PIR={clairval:['lune','plante','foudre'],marais:['nuit','eau','plante'],cote:['eau','soleil','foudre'],volcan:['feu','soleil','nuit'],gel:['glace','aube','lune'],temple:['pecl','aube','feu']};
const cueP=cueillir;cueillir=function(n){const d=nodK()[n.i];cueP(n);if(!d&&nodK()[n.i]&&n.t==='fer'&&rnd()<.15){const k=pick(PIR[WORLD.id]||PIR.clairval);bs(k,1);AU.s('capture');floatTop('Dans la roche : '+NOMI[k]+' !',1);hud()}};
