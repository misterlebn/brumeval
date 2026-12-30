/* ================= fluidite : la finesse de l'image suit la carte graphique ================= */
/* fx : 0 rien, 1 occlusion, reflets et rayons, 2 en plus fin avec la penombre douce */
const NIV=[{px:.42,aa:1,om:1024,gd:.35,fl:9,fx:0},{px:.75,aa:1,om:1024,gd:.5,fl:12,fx:0},{px:1.05,aa:1,om:1024,gd:.7,fl:14,fx:1},{px:1.36,aa:1,om:1536,gd:.85,fl:16,fx:1},{px:2,aa:1,om:1536,gd:1,fl:18,fx:2},{px:2.8,aa:1,om:2048,gd:1,fl:22,fx:2},{px:3.8,aa:2,om:2048,gd:1,fl:26,fx:2},{px:9,aa:4,om:2048,gd:1,fl:26,fx:2}];
const FLU={n:-1,I:0,N:0,g:0,gn:0,mal:0,bon:0,plaf:[],q:[],k:0,lent:0,ext:null,men:0,es:null,ver:null,pl:[]};
function niveau(n){n=cl(n,0,NIV.length-1);const L=NIV[n];FLU.n=n;FLU.mal=FLU.bon=0;R.scale=1;R.px=L.px;R.msaa=L.aa;R.refl=true;R.refl2=n<5;R.gd=L.gd;R.dofN=L.fl;metsFx();if(SH.n!==L.om){R.shadow=L.om;mkShadow()}resize(true)}
const coutN=L=>Math.min(L.px,innerWidth*innerHeight*Math.min(devicePixelRatio||1,1.5)**2/1e6)*(L.aa>2?1.7:L.aa>1?1.4:1)*(L.om>1500?1.05:1)*(G.opt.fx===false?1:1+.17*L.fx);
function nivDepart(){try{const v=localStorage.getItem('brumeval2_niv2');if(v!==null&&v>=0&&v<NIV.length)return+v}catch(e){}const x=gl.getExtension('WEBGL_debug_renderer_info'),c=x?String(gl.getParameter(x.UNMASKED_RENDERER_WEBGL)):'';return/RTX|Radeon (RX|Pro)|Apple M|Arc/i.test(c)?5:/Mali|Adreno|PowerVR|SwiftShader|Basic Render/i.test(c)?1:3}
/* 3 : automatique ; 0, 1, 2 : choix du joueur */
function choixQ(){return G.opt.qm?G.opt.q:3}
function metsQ(v){G.opt.qm=v<3?1:0;if(v<3)G.opt.q=v;quality()}
quality=function(){if(/shot/.test(location.hash))return;if(G.opt.qm)niveau([1,4,7][G.opt.q]);else if(FLU.n<0||FLU.main)niveau(nivDepart());FLU.main=G.opt.qm};
G.autoQ=0;
function mesureFlu(rd){if(rd>.25||document.visibilityState!=='visible'){/* moins de 4 images par seconde, plusieurs fois de suite : la machine est debordee, ou la page est cachee */
  const g=FLU.gn?FLU.g/FLU.gn:0;if(rd>.25&&++FLU.lent>3){if(!G.opt.qm&&FLU.n>0&&document.hasFocus()&&(!g||g>25))niveau(FLU.n-1);FLU.lent=0}FLU.I=FLU.N=0;return}FLU.lent=0;
 FLU.I+=rd;FLU.N++;if(FLU.I<.5)return;const i=FLU.I/FLU.N*1000,g=FLU.gn?FLU.g/FLU.gn:0,n=FLU.n,t=performance.now()/1000;FLU.I=FLU.N=FLU.g=FLU.gn=0;FLU.der=[i,g];
 if(G.opt.qm||n<0)return;const V=FLU.ver&&FLU.ver.t>t&&n<=FLU.ver.n&&i<FLU.ver.i*1.3;
 if(i>(n>3?19.5:27)&&(!g||g>13)&&!V){FLU.bon=0;if(++FLU.mal>1){FLU.mal=0;const E=FLU.es;
   /* baisser n'a rien change : c'est l'ecran ou la carte graphique au ralenti qui limite, pas la finesse. On rend la belle image. */
   if(E&&i<45&&i>E.i*.88){if(E.n-n>1||n<2){FLU.es=null;FLU.ver={n:E.n,i:Math.max(i,E.i),t:t+300};niveau(E.n);gardeN();return}}else FLU.es={n,i};
   if(n>0){FLU.pl[n]=Math.min(3600,(FLU.pl[n]||40)*3);FLU.plaf[n]=t+FLU.pl[n];niveau(n-(i>34&&n>3?2:1));if(!FLU.es||FLU.es.n-FLU.n<2)gardeN()}}}
 else{FLU.mal=0;if(i<=(n>3?19.5:27))FLU.es=null;const h=NIV[n+1];if(h&&i<17.9&&!(FLU.plaf[n+1]>t)&&(!g||g<16.4)){FLU.bon+=!g||g*coutN(h)/coutN(NIV[n])<14?1:.3;if(FLU.bon>9){niveau(n+1);gardeN()}}else FLU.bon=0}}
const gardeN=()=>{try{localStorage.setItem('brumeval2_niv2',FLU.n)}catch(e){}};
/* temps reel de la carte graphique, une image sur quatre */
const renderF=render;render=function(dt){if(FLU.n<0)return renderF(dt);if(G.mode==='menu'&&FLU.men++%4)return;
 const E=FLU.ext===null?FLU.ext=gl.getExtension('EXT_disjoint_timer_query_webgl2')||0:FLU.ext;let q=null;
 if(E){while(FLU.q.length&&gl.getQueryParameter(FLU.q[0],gl.QUERY_RESULT_AVAILABLE)){const a=FLU.q.shift();if(!gl.getParameter(E.GPU_DISJOINT_EXT)){FLU.g+=gl.getQueryParameter(a,gl.QUERY_RESULT)/1e6;FLU.gn++}gl.deleteQuery(a)}if(FLU.k++%4===0&&FLU.q.length<4&&!(OP.on)){q=gl.createQuery();gl.beginQuery(E.TIME_ELAPSED_EXT,q)}}
 try{renderF(dt)}finally{if(q){gl.endQuery(E.TIME_ELAPSED_EXT);FLU.q.push(q)}}};
const tickF=tick;tick=function(dt){tickF(dt);if(FLU.n<0&&G.mode==='title')quality();if(FLU.n>=0&&!OP.on)mesureFlu(G.rd||dt)};
/* menu ouvert : le monde est en pause, il ne doit rien ajouter a l'ecran */
const partF=part;part=function(o){if(G.mode!=='menu')partF(o)};
