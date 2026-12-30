/* ================= V00.23 : le timing, un coup de pouce =================
 Regle de Nolan : cliquer au bon moment aide un peu, mais ne decide jamais. Sans cliquer, on ne perd rien.
 Attaque : plus de chances de coup critique. Defense : plus de chances de bien encaisser. Capture : plus de chances de capture critique.
 0 : rien, 1 : bien, 2 : parfait. Resultat rendu a attaque() : 3 neutre, 2 critique ou encaisse. */
const CHQ={att:[.06,.16,.30],def:[.05,.20,.42],cap:[.05,.12,.22]};
const runT=QTE.run;const clicT=(p,dur,col,label)=>G.opt.auto?wait(dur*.55).then(()=>0):runT.call(QTE,p,dur,col,label);
QTE.run=function(p,dur,col,label){const mien=label==='Frappe !',c=BT.A&&BT.A.c;if(!G.opt.auto&&!G.f.tCercle){G.f.tCercle=1;toast('Un cercle se ferme : appuie au bon moment pour un petit bonus. Si tu rates, tu ne perds rien.',5200)}return clicT(p,dur,col,label).then(q=>{let k=CHQ[mien?'att':'def'][q];if(mien&&c&&tl_(c)==='sniper')k*=2;if(rnd()>=k)return 3;floatT(typeof p==='function'?p():p,mien?'Coup critique !':'Bien encaissé !','per',1.05,q?112:74);AU.s(mien?'parfait':'bloc');return 2})};
/* pendant le vol du grelot : le cercle se ferme quand elle touche */
const lanceT=E=>clicT(pos(E,.6)(),.77,'#ffd97a','Lance !').then(q=>{BT.qc=q});
/* capture en combat : une chance, affichee sur le bouton. PV bas, statut et meilleure Grelot aident */
function chanceB(c,k,boss){if(k==='master')return 1;const s=SP[c.sp],h=c.hp/maxHp(c),dl=Math.max(0,c.lv-(10+rnk()*7));return cl(s.r*BM[k]*(1.75-1.25*h)*(BT.E.st.length?1.35:1)*cl(1.12-dl*.03,.35,1.12)*(c.al?.5:1)*(boss?.75:1),boss?.04:.05,.97)}
const tireCap=(c,k,boss,q)=>{const crit=rnd()<CHQ.cap[q],p0=chanceB(c,k,boss),p=crit?p0**.5:p0;return{crit,p,ok:rnd()<p}};
accord=async function(c,boss){const{crit,ok,p}=tireCap(c,BT.bk||'grl',boss,BT.qc||0);BT.qc=0;if(crit){AU.s('parfait');R.flashC=[1,.9,.5];R.flash=.35;floatT(pos(BT.E,1.1)(),'Capture critique !','per',1.2,60)}const n=crit?1:ok?3:Math.min(2,(rnd()<p+.45?1:0)+(rnd()<p+.25?1:0));await wait(.35);
 for(let i=0;i<n;i++){AU.s('note'+(i+1));await anim(.42,u=>{if(BT.ball)BT.ball.l=Math.sin(u*Math.PI*2)*.5*(1-u*.4)});if(BT.ball)BT.ball.l=0;await wait(.34)}
 if(ok){const P=pos(BT.E,.3)();for(let i=0;i<14;i++){const a=i/14*TAU;part({x:P[0],y:BT.E.y+.5,z:P[2],vx:Math.cos(a)*1.6,vy:1.4+Math.sin(a),g:2,s:.14,s1:.01,c:[2,1.6,.6],l:.7,k:4,vr:3})}}return ok};
/* le pourcentage sur le bouton Capturer, mis a jour avec le grelot choisie */
const bmObs=new MutationObserver(()=>{const b=$('#bmenu [data-v="acc"]');if(!b||b.disabled||!BT.E||!BT.E.c||b.querySelector('.pcb'))return;b.insertAdjacentHTML('beforeend',` <b class="pcb">${Math.round(chanceB(BT.E.c,G.L.sel,BT.boss)*100)} %</b>`)});bmObs.observe($('#bmenu'),{childList:true,subtree:true});
document.head.insertAdjacentHTML('beforeend','<style>.pcb{float:right;color:var(--saf)}#bmenu button:hover .pcb,#bmenu button:focus-visible .pcb{color:var(--ink)}</style>');
