/* ================= V00.27 : la beaute. Les effets sont dans src/engine.js, ici les reglages et quelques particules =================
 Relief et rugosite des matieres, occlusion ambiante, ciel en haute dynamique qui eclaire les reflets, penombre douce, feuillages translucides, rayons de lumiere, flaques, flou de mouvement.
 La finesse suit le niveau choisi par src/fluide.js : rien aux deux niveaux les plus legers. */
function metsFx(res){const n=FLU.n,shot=/shot/.test(location.hash),v=G.opt.fx===false||P.fxKo?0:n<0?shot?2:1:NIV[n].fx,m=G.opt.flou!==false&&!P.fxKo&&(n<0?shot:n>1)?1:0;if(R.fx===v&&R.mvb===m)return;R.fx=v;R.mvb=m;if(res)resize(true)}
const loadBe=load;load=function(o){loadBe(o);metsFx(1)};
/* petales a la Cote, spores au Marais, souffle froid au Gel (la poussiere des pas est dans src/pas.js) */
let souf=0;const ambBe=ambiance;ambiance=function(dt){ambBe(dt);if(WORLD.int||BT.on||G.mode==='title')return;const c=R.cam,id=WORLD.id,n=FR.D?FR.D.night:0,p=G.p,F=(rate,f)=>{let k=rate*dt;while(k>0){if(rnd()<k)f();k--}};
 if(id==='cote')F(5,()=>{const x=c.tx+rnd(-13,11),z=c.tz+rnd(-12,7);if(WORLD.ground(x,z)<.2)return;part({x,y:WORLD.ground(x,z)+rnd(2.5,5),z,vx:rnd(.3,.9),vy:-rnd(.3,.6),vz:rnd(-.2,.2),s:.07,sx:.6,c:[1.1,.62,.74].map(v=>v*(n>.5?.25:.9)),k:4,vr:rnd(-3,3),l:6})});
 if(id==='marais')F(6,()=>{const x=c.tx+rnd(-13,13),z=c.tz+rnd(-12,7);part({x,y:Math.max(0,WORLD.ground(x,z))+rnd(.2,1.6),z,vx:rnd(-.15,.15),vy:rnd(.05,.2),s:.045,c:n>.5?[.5,1.3,1.1]:[.8,.9,.7],l:rnd(3,6),a:.6})});
 if(G.mode!=='world')return;const v=vitC;
 if(id==='gel'&&!G.vol){souf-=dt;if(souf<0){souf=v>4?1.1:2.6;const d=p.dir,x=p.x+Math.sin(d)*.35,z=p.z+Math.cos(d)*.35;for(let i=0;i<4;i++)part({x:x+rnd(-.05,.05),y:hy(p.x,p.z)+.95,z:z+rnd(-.05,.05),vx:Math.sin(d)*rnd(.2,.5),vy:rnd(.1,.25),vz:Math.cos(d)*rnd(.2,.5),s:.09,s1:.34,c:[.75,.8,.9],k:5,a:.28,l:1.1,r:rnd(6)})}}};
document.head.insertAdjacentHTML('beforeend','<style>@media(max-height:860px) and (min-width:761px){#title #tpan label{min-height:36px;font-size:18px}#title #tpan h2{font-size:36px;margin-bottom:2px}#title #tpan{gap:2px}#title #tpan select{padding-top:3px;padding-bottom:3px;min-height:32px}}@media(max-height:660px) and (min-width:761px) and (min-height:481px){#title:has(#tpan:not([hidden])) h1{display:none}}</style>');
