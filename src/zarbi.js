/* ================= les 28 lettres de Miroitin =================
 L'espece reste la 201 ; la lettre est dans c.fo (0 = A ... 25 = Z, 26 = !, 27 = ?). Images 576 a 602 : src/zarbidata.js. Lettres trouvees : G.L.zb. */
Object.assign(AND,ANDZ);
const ZBN=[...'ABCDEFGHIJKLMNOPQRSTUVWXYZ!?'],ZBG={clairval:[0,1,2,3],marais:[4,5,6,7,8],cote:[9,10,11,12],volcan:[13,14,15,16,17],gel:[18,19,20,21],temple:[22,23,24,25]},ZBZ={clairval:'ruines',marais:'steles',cote:'falaise',volcan:'carriere',gel:'glacier',temple:'ciel'};
const ZB=()=>G.L.zb||(G.L.zb={}),zbA=()=>{let n=0;for(let i=0;i<26;i++)if(ZB()[i])n++;return n},zbN=()=>ZBN.filter((_,i)=>ZB()[i]).length,zbK=n=>n?'p'+(575+n):'p80';
/* la lettre d'un Miroitin sauvage : celles de la region, en montrant surtout celles qui manquent encore. En partie aleatoire, toutes peuvent sortir partout */
function zbTire(){const P=zbA()===26&&(ALE_||WORLD.id==='marais')?[26,27]:[],L=ALE_?[...Array(26).keys()]:ZBG[WORLD.id]||ZBG.marais,B=G.wild.filter(w=>w.sp==='p80'&&w.fo!==undefined).map(w=>w.fo),M=[...L,...P].filter(i=>!ZB()[i]),N=M.filter(i=>!B.includes(i));if(M.length&&rnd()<.85)return pick(N.length?N:M);return pick([...L,...P])}
function zSk(o){if(o.fo===undefined){if(o.id||o.x===undefined||!G.wild.includes(o))return'p80';o.fo=zbTire()}return zbK(o.fo)}
/* un Miroitin cree sans lettre (accordeur, cadeau) en recoit une au hasard */
const mkCZ=mkC;mkC=function(sp,lv,o={}){const c=mkCZ(sp,lv,o);if(c.fo===undefined){delete c.fo;if(sp==='p80')c.fo=rnd(26)|0}return c};
const CADZ=[['z10',()=>zbN()>=10,{hyper:5,eclat:2},'Dix lettres de Miroitin ! On commence à pouvoir écrire. La doyenne Orélie t\'envoie'],['z26',()=>zbA()===26,{bonbon:3,eclat:4},'De A à Z, tout l\'alphabet ! On dit que deux Miroitin inconnus se montrent maintenant au Ronds de Sorcières. La doyenne Orélie t\'envoie'],['z28',()=>zbN()===28,{master:1,bonbon:5,a:30000},'Les 28 Miroitin, ! et ? compris ! La doyenne Orélie n\'en revient pas. Il t\'envoie']];
function zbNote(c,muet){if(c.sp!=='p80')return;const n=c.fo||0;if(ZB()[n])return;ZB()[n]=1;if(!muet)setTimeout(()=>floatTop(`Nouvelle lettre : Miroitin ${ZBN[n]} (${zbN()} sur 28)`,1),700)}
function zbBilan(){const v=G.L.zr||(G.L.zr={});let d=1500;for(const[k,ok,w,t]of CADZ)if(!v[k]&&ok()){v[k]=1;const g=give(w);setTimeout(()=>toast(`${t} : ${g}.`,6200),d);d+=6400}}
const zbTout=()=>{for(const c of[...G.team,...G.box])zbNote(c,1)};
const catZ=onCatch;onCatch=function(c,...a){const r=catZ(c,...a);if(c.sp==='p80'){zbNote(c);zbBilan()}return r};
const loadZ=load;load=function(o){loadZ(o);if(G.L){zbTout();zbBilan()}};
/* il dit sa lettre */
const nomZ=nomW;nomW=function(w){const n=nomZ(w);return w.sp==='p80'&&n!=='???'?(zSk(w),`${n} ${ZBN[w.fo||0]}${ZB()[w.fo||0]?'':' (nouvelle)'}`):n};
/* fiche du Carnet : l'alphabet */
const meZ=drawMenu;drawMenu=function(){meZ();if(tab!=='journal'||G.ds!=='p80')return;zbTout();const f=document.querySelector('#mbody .ds');if(!f)return;const A=ALE_,av=zbA()===26;
 f.insertAdjacentHTML('afterend',`<div class="zb"><h3>L'alphabet : ${zbN()} sur 28</h3>${Object.keys(ZBG).map(r=>`<section><h4>${A?'':REG[r].n+(ouvert(r)?`<small>${BN[ZBZ[r]]}</small>`:'')}</h4><div>${ZBG[r].map(zbC).join('')}</div></section>`).join('')}<section><h4>Les deux inconnus<small>${av?A?'Partout':BN.steles:'Il faut d\'abord les 26 lettres'}</small></h4><div>${[26,27].map(i=>av||ZB()[i]?zbC(i):'<figure class="nv"><b>·</b></figure>').join('')}</div></section></div>`)};
const zbC=i=>`<figure class="${ZB()[i]?'':'nv'}"><img src="${portrait(zbK(i),144)}" alt=""><b>${ZBN[i]}</b></figure>`;
document.head.insertAdjacentHTML('beforeend','<style>.zb{margin:0 0 24px}.zb h3{margin:0 0 12px}.zb{display:grid;grid-template-columns:repeat(auto-fit,minmax(310px,1fr));gap:16px 22px}.zb h3{grid-column:1/-1}.zb h4{margin:0 0 6px;font-size:16px;display:flex;justify-content:space-between;gap:10px}.zb small{font-weight:400;font-size:14px;opacity:.85}.zb section>div{display:grid;grid-template-columns:repeat(5,1fr);gap:6px}.zb figure{margin:0;background:#10241f;border-radius:8px;text-align:center;padding:6px 2px}.zb img{width:46px;height:46px;image-rendering:pixelated;display:block;margin:auto}.zb figure b{font-size:16px}.zb figure:not(.nv){background:#5f9484}.zb .nv{opacity:.75}.zb .nv img{filter:brightness(0) opacity(.55)}</style>');
const poZ=potins;potins=function(n){const r=poZ(n);if(!G.f.starter||zbN()>=28||rnd()>.06)return r;return pick(['Les signes sur les vieilles pierres... Certains jours, il en manque un. Il est parti se promener.','Mon grand-père disait que chaque région a ses propres lettres vivantes. Il en cherchait vingt-six. Il en a trouvé une.'])};
