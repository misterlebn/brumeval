/* ================= V00.12 : la camera ne passe plus sous le sol, dans une falaise ou dans une maison ================= */
const CAML={d:99,W:null};
const dansMur=(x,y,z,m)=>{for(const o of WORLD.near(x,z)){if(o.off||o.d)continue;const b=WORLD.ground(o.x,o.z);if(o.hx>1.7&&o.hz>1.3){if(Math.abs(x-o.x)<o.hx+m&&Math.abs(z-o.z)<o.hz+m&&y<b+(o.H||6.3)+m)return true}else if(o.r>=1.2&&Math.hypot(x-o.x,z-o.z)<o.r+m&&y<b+(o.vol?4.4:8.5)+m)return true}return false};
/* S : point vise, E : oeil voulu. On avance du premier vers le second et on s'arrete avant le relief. */
limEye=function(S,E,dt){const dx=E[0]-S[0],dy=E[1]-S[1],dz=E[2]-S[2],L=Math.hypot(dx,dy,dz)||1,ux=dx/L,uy=dy/L,uz=dz/L,sol=(x,z)=>Math.max(WORLD.h(x,z),WORLD.h(x+.6,z),WORLD.h(x-.6,z),WORLD.h(x,z+.6),WORLD.h(x,z-.6),0),y0=Math.max(S[1],WORLD.h(S[0],S[2])+.9);let d=L;
 for(let u=1.4;u<L+.3;u+=.35){const x=S[0]+ux*u,z=S[2]+uz*u,y=y0+uy*u+(S[1]-y0)*Math.min(1,u/L);if(sol(x,z)>y-.42){d=Math.max(2.2,u-.55);break}}
 while(d>2.4&&dansMur(S[0]+ux*d,S[1]+uy*d,S[2]+uz*d,.5))d-=.35;
 if(CAML.W!==WORLD||d<CAML.d)CAML.d=d;else CAML.d+=(d-CAML.d)*Math.min(1,dt*3.2);CAML.W=WORLD;d=Math.min(d,CAML.d);
 const e=[S[0]+ux*d,S[1]+uy*d,S[2]+uz*d],g=sol(e[0],e[2])+.6;if(e[1]<g)e[1]=g;return e};
