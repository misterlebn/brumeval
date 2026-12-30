/* ================= V00.09 : grands accordeurs en combat, de face, et le joueur de dos qui lance son grelot ================= */
const DRL={};
function drLit(k){if(k==='rival')k=PF[ge()].r;const F=DRF[k];if(!F)return null;if(DRL[k])return DRL[k];const L=DRL[k]={id:'dr_'+k,w:F[0],h:F[1],c:1,F:{},ok:0,im:null},im=new Image();im.onload=()=>{L.im=im;L.ok=1};im.onerror=()=>{L.ok=-1};im.src='data:image/webp;base64,'+F[2];return L}
/* vrai si le grand sprite est affiche ; sinon le combat garde le petit */
function drFace(k,x,z,o={}){if(!CBN())return false;const L=drLit(k);if(!L||L.ok<1)return false;return cbAff('drE',L,0,{x,y:hy(x,z)-.02,z,view:0,fr:0,flip:false,s:.92,sq:1+.007*Math.sin(G.t*1.9),lean:.008*Math.sin(G.t*.9),em:1})}
/* le dos du joueur : en bas a gauche, le temps d'envoyer le premier Echo */
const DOS={im:{},c:null,on:0};
{const c=document.createElement('canvas');c.id='dosj';c.width=c.height=80;c.hidden=true;document.body.append(c);DOS.c=c;document.head.insertAdjacentHTML('beforeend','<style>#dosj{position:fixed;left:5vw;bottom:0;width:min(46vh,62vw);height:min(46vh,62vw);image-rendering:pixelated;z-index:4;pointer-events:none;will-change:transform;filter:drop-shadow(0 0 1.6vh #0006)}#dosj[hidden]{display:none}@media(orientation:portrait){#dosj{left:0;bottom:24vh}}</style>')}
const dosK=()=>{const t=G.L.ten&&G.L.ten.k;return t&&DRD[t]?t:'h_'+ge()};
function dosLit(k){let L=DOS.im[k];if(!L){L=DOS.im[k]=new Image();L.src='data:image/webp;base64,'+DRD[k]}return L}
function dosImg(f){const x=DOS.c.getContext('2d'),im=dosLit(dosK());if(!im.complete||!im.naturalWidth)return;x.clearRect(0,0,80,80);x.imageSmoothingEnabled=false;x.drawImage(im,f*80,0,80,80,0,0,80,80)}
const dosX=v=>{DOS.c.style.transform=`translateX(${v.toFixed(1)}%)`};
/* il glisse dans l'image pendant que l'adversaire arrive */
function dosEntre(){DOS.on=0;if(!CBN())return;dosImg(0);dosX(-130);DOS.c.hidden=false;DOS.on=1;anim(.55,u=>{if(DOS.on===1)dosX(-130*(1-u)*(1-u))})}
async function dosLance(){if(!DOS.on)return;DOS.on=2;await anim(.42,u=>dosImg(Math.min(4,1+Math.floor(u*4))));AU.s('vent');anim(.38,u=>{if(DOS.on===2){dosX(-150*u*u);if(u>=1){DOS.c.hidden=true;DOS.on=0}}})}
const dosFin=()=>{DOS.on=0;DOS.c.hidden=true};
const battleR=battle;battle=async function(o){if(o.tr)drLit(o.tr.k);dosLit(dosK());try{return await battleR(o)}finally{dosFin()}};
const secR=secours;secours=function(){dosFin();secR()};
