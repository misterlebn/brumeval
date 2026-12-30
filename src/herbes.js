/* ================= V00.22 : dans les hautes herbes, on ne voit qu'une ombre qui depasse =================
 Tant qu'il ne t'a pas vu, un Echo des hautes herbes est une silhouette a demi enfoncee. Il se montre s'il te repere, s'il mange une baie ou s'il sort des herbes. */
const cacheH=w=>!w.cap&&!WORLD.int&&w.st==='erre'&&!!(w.z0&&!w.z0.pre)&&!!WORLD.tallAt(w.x,w.z);
const nomW=w=>w.oh>.5&&!G.own[w.sp]?'???':SP[w.sp].n;
const wDrawH=wDraw;wDraw=function(w){if(w.cap)return;const c=cacheH(w)?1:0,d=Math.min(.1,Math.max(0,G.t-(w.ot===undefined?G.t:w.ot)));w.ot=G.t;w.oh=w.oh===undefined?c:c>w.oh?Math.min(c,w.oh+d*2):Math.max(c,w.oh-d*5);const k=w.oh;if(k<.02)return wDrawH(w);
 const S=SP[w.sp],b=w.al?[1.12,.82,.80]:[1,1,1],O=[.028,.034,.05],e=(w.al?1.9:.94)*w.sc,fr=Math.sin(G.t*3.1+w.x*2)*.5+.5;
 drawEnt(spk(w),w.x,w.z,w.dir,w.an,{s:e,up:(S.fly?(S.fly+.1*Math.sin(G.t*2+w.x))*(1-.75*k):0)-k*(w.al?.5:.05)*(S.fly?.6:1),sq:1+.012*Math.sin(G.t*3+w.x),em:1-k,tint:b.map((v,i)=>mix(v,O[i],Math.min(1,k*1.15)))});
 if(!S.fly||k>.5)FR.bend.push([w.x,w.z,(w.al?1.7:.8)*(1-.55*k),.8-k*(.55-.22*fr)])};
/* un frisson dans l'herbe trahit celui qui bouge ; une etincelle, celui qui brille */
const tickH=tickL;tickL=function(dt){tickH(dt);if(G.mode!=='world')return;for(const w of G.wild)if(w.oh>.6&&Math.hypot(w.x-G.p.x,w.z-G.p.z)<20){if(rnd()<dt*(w.st==='erre'&&Math.hypot(w.tx-w.x,w.tz-w.z)>.3?3.2:.5))part({x:w.x+rnd(-.4,.4),y:hy(w.x,w.z)+rnd(.5,.9),z:w.z+.2,vx:rnd(-.7,.7),vy:rnd(.5,1.1),g:2.6,s:.07,s1:.03,c:WORLD.C.snow?[.9,1,1.1]:[.35,.62,.2],l:rnd(.4,.7),vr:4});if(w.sh&&rnd()<dt*4)part({x:w.x+rnd(-.4,.4),y:hy(w.x,w.z)+rnd(.5,1.2),z:w.z+.25,vy:.2,s:.13,s1:.01,c:[2,1.9,1],l:.6,k:4,vr:3})}};
