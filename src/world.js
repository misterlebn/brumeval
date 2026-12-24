/* ================= la vallee de Brumeval ================= */
const WORLD=(()=>{
 const W=160,RES=.5,N=W/RES+1,rg=mulberry(20261224);
 const hsh=(x,y)=>{let h=Math.imul(x,374761393)+Math.imul(y,668265263);h=Math.imul(h^h>>>13,1274126177);return((h^h>>>16)>>>0)/4294967295};
 const vn=(x,y)=>{const i=Math.floor(x),j=Math.floor(y);let u=x-i,v=y-j;u=u*u*(3-2*u);v=v*v*(3-2*v);return mix(mix(hsh(i,j),hsh(i+1,j),u),mix(hsh(i,j+1),hsh(i+1,j+1),u),v)};
 const fbm=(x,y,o=4)=>{let s=0,a=.5,t=0;for(let i=0;i<o;i++){s+=a*vn(x,y);t+=a;a*=.5;x=x*2.03+17.1;y=y*2.03+9.7}return s/t};
 const seg=(px,pz,a,b)=>{const dx=b[0]-a[0],dz=b[1]-a[1],t=cl(((px-a[0])*dx+(pz-a[1])*dz)/(dx*dx+dz*dz||1),0,1);return[Math.hypot(px-a[0]-dx*t,pz-a[1]-dz*t),t]};
 const poly=(px,pz,P)=>{let m=1e9;for(let i=0;i<P.length-1;i++){const d=seg(px,pz,P[i],P[i+1])[0];if(d<m)m=d}return m};
 const smooth=P=>{const o=[];for(let i=0;i<P.length-1;i++){const a=P[Math.max(0,i-1)],b=P[i],c=P[i+1],d=P[Math.min(P.length-1,i+2)];for(let k=0;k<8;k++){const t=k/8,t2=t*t,t3=t2*t;o.push([0,1].map(j=>.5*((2*b[j])+(-a[j]+c[j])*t+(2*a[j]-5*b[j]+4*c[j]-d[j])*t2+(-a[j]+3*b[j]-3*c[j]+d[j])*t3)))}}o.push(P[P.length-1]);return o};
 const PATHS=[[[76,119],[77,110],[74,100],[73,90],[75,82],[79,72],[77,60],[78,48],[78,38],[78,29],[78,22]],[[75,82],[66,77],[56,75],[47,67],[39,61],[33,55]],[[75,82],[85,76],[95,71],[104,66],[114,62],[122,57],[128,52]],[[77,112],[86,111],[94,109],[101,107]],[[73,90],[62,94],[52,99],[45,108]]].map(smooth);
 const RIV=smooth([[104,42],[101,50],[105,60],[110,69],[112,80],[114,90]]),RIV2=smooth([[132,102],[141,112],[146,124],[151,138],[156,152],[161,161]]);
 const Z={village:[76,118],lac:[118,96],foret:[34,58],ruines:[128,50],sommet:[78,19],prairie:[56,100]};
 // zones de hautes herbes : x,z,r,biome
 const TALL=[[56,103,8,'prairie'],[61,88,5.5,'prairie'],[88,97,6,'prairie'],[43,118,6,'prairie'],[64,68,5,'prairie'],[90,64,4.6,'prairie'],[27,66,6,'foret'],[42,49,5.6,'foret'],[24,48,5,'foret'],[47,77,4.4,'foret'],[97,86,4.6,'lac'],[107.6,116.4,5.2,'lac'],[136,86,5,'lac'],[118,44,5,'ruines'],[136,60,5.2,'ruines'],[139,44,4.4,'ruines']];
 const distPath=(x,z)=>{let m=1e9;for(const P of PATHS){const d=poly(x,z,P);if(d<m)m=d}return m};
 const lakeD=(x,z)=>Math.hypot((x-118)/22,(z-96)/15.5)+(fbm(x*.085+3,z*.085,3)-.5)*.42;
 const forestM=(x,z)=>sst(1.12,.72,Math.hypot((x-34)/24,(z-59)/23)+(fbm(x*.07,z*.07+40,3)-.5)*.55);
 function rawH(x,z,dp){
  let h=1.55+(fbm(x*.042,z*.042)-.42)*4.2+(fbm(x*.16+9,z*.16,3)-.5)*.75;
  const dv=Math.hypot(x-76,z-118);h=mix(1.75,h,sst(13,24,dv));h=Math.max(h,.95);
  const fo=Math.hypot((x-33)/20,(z-56)/18);h=mix(2.1+(fbm(x*.09,z*.09,3)-.5)*1.1,h,sst(.55,1.2,fo));
  // plateau des ruines
  const r=Math.hypot(x-129,(z-50)*1.08)+(fbm(x*.13,z*.13+7,3)-.5)*5;const ra=sst(20,13.5,r);const ramp=sst(5.5,2.5,seg(x,z,[106,64],[126,53])[0]);const rt=seg(x,z,[106,64],[126,53])[1];h=mix(h,4.6+(fbm(x*.2,z*.2,2)-.5)*.35,ra);h=mix(h,mix(1.7,4.6,sst(.08,.92,rt)),ramp);
  // haut plateau et sommet
  const n=z+(fbm(x*.09,3.3,3)-.5)*9;const np=sst(39,31,n);h=h+np*(8.2-h*.35);const pr=sst(6,2.7,Math.abs(x-78));if(z<54){const s=sst(50,27,z);h=mix(h,mix(2.3,9.6,s),pr*sst(54,49,z))}const ds=Math.hypot(x-78,z-19);h=mix(9.6,h,sst(9,14.5,ds));
  // chaine de montagnes au bord
  const e=Math.min(x,W-x,z,W-z)+(fbm(x*.085+31,z*.085,4)-.5)*13;const mt=sst(17,1.5,e);h+=mt*(9+fbm(x*.11,z*.11+60,4)*11);
  // eau
  const ld=lakeD(x,z);h=mix(-2.9,h,sst(.70,1.12,ld));const rd=Math.min(poly(x,z,RIV),poly(x,z,RIV2))+(fbm(x*.2,z*.2,2)-.5)*1.1;h=mix(Math.min(h,-1.15),h,sst(1.3,4.6,rd));
  return h}
 const H=new Float32Array(N*N),G=(i,j)=>H[j*N+i],hAt=(x,z)=>{x=cl(x/RES,0,N-1.001);z=cl(z/RES,0,N-1.001);const i=x|0,j=z|0,u=x-i,v=z-j;return mix(mix(G(i,j),G(i+1,j),u),mix(G(i,j+1),G(i+1,j+1),u),v)};
 const DP=new Float32Array(N*N),MASK=new Uint8Array(N*N);
 const BRIDGE={x:107.4,z:64.6,hw:5.6,hd:1.45,y:1.42},PIER={x0:101.5,x1:110.2,z:105.6,hd:1.15,y:.62};
 const O={W,N,RES,H,Z,TALL,PATHS,BRIDGE,PIER,ob:[],decor:[],lamps:[],fbm,vn,distPath,forestM};
 O.h=(x,z)=>{let h=hAt(x,z);const b=BRIDGE;if(Math.abs(x-b.x)<b.hw&&Math.abs(z-b.z)<b.hd){const t=1-Math.abs(x-b.x)/b.hw;h=Math.max(h,b.y+Math.sin(t*Math.PI/2)*.62-.15)}const p=PIER;if(x>p.x0&&x<p.x1&&Math.abs(z-p.z)<p.hd)h=Math.max(h,p.y);return h};
 O.ground=hAt;O.slope=(x,z)=>Math.hypot(hAt(x+.6,z)-hAt(x-.6,z),hAt(x,z+.6)-hAt(x,z-.6))/1.2;
 O.waterNear=(x,z)=>{const i=cl(x/8|0,0,19),j=cl(z/8|0,0,19);return O.wn[j*20+i]};
 O.tallAt=(x,z)=>{for(const t of TALL){const d=Math.hypot(x-t[0],z-t[1]);if(d<t[2]+2.5){const m=d/t[2]+(vn(x*.45,z*.45)-.5)*.42;if(m<1)return t}}return null};
 O.tallM=(x,z)=>{let m=0;for(const t of TALL){const d=Math.hypot(x-t[0],z-t[1]);if(d<t[2]+3){m=Math.max(m,sst(1.1,.86,d/t[2]+(vn(x*.45,z*.45)-.5)*.42))}}return m};
 /* collisions */
 const HASH=new Map(),hk=(i,j)=>i*1000+j;O.addOb=o=>{O.ob.push(o);const r=o.r||Math.hypot(o.hx,o.hz);for(let i=Math.floor((o.x-r)/4);i<=(o.x+r)/4;i++)for(let j=Math.floor((o.z-r)/4);j<=(o.z+r)/4;j++){const k=hk(i,j);(HASH.get(k)||HASH.set(k,[]).get(k)).push(o)}};
 O.near=(x,z)=>HASH.get(hk(Math.floor(x/4),Math.floor(z/4)))||[];
 O.blocked=(x,z,r=.3,fly)=>{if(x<6||z<6||x>W-6||z>W-6)return true;const h=O.h(x,z);if(!fly&&h<-.05)return true;if(O.h(x,z)===hAt(x,z)&&O.slope(x,z)>1.12)return true;if(O.fogWall&&z<45.2&&z>40&&Math.abs(x-78)<9)return true;if(z>35.2&&z<36.6&&Math.abs(x-78)>9&&!fly)return true;const c=[[0,0],[r,0],[-r,0],[0,r],[0,-r]];for(const q of c)for(const o of O.near(x+q[0],z+q[1])){if(o.off)continue;if(o.r){if(Math.hypot(x-o.x,z-o.z)<o.r+r)return true}else if(Math.abs(x-o.x)<o.hx+r&&Math.abs(z-o.z)<o.hz+r)return true}return false};
 O.move=(e,dx,dz,r,fly)=>{const h0=O.h(e.x,e.z);const ok=(x,z)=>!O.blocked(x,z,r,fly)&&(O.h(x,z)-h0)<.42&&(fly||h0-O.h(x,z)<1.0);if(ok(e.x+dx,e.z+dz)){e.x+=dx;e.z+=dz;return true}let m=false;if(ok(e.x+dx,e.z)){e.x+=dx;m=true}if(ok(e.x,e.z+dz)){e.z+=dz;m=true}if(!m&&O.blocked(e.x,e.z,r,fly)){for(let k=1;k<12;k++)for(let a=0;a<8;a++){const x=e.x+Math.cos(a*.785)*k*.3,z=e.z+Math.sin(a*.785)*k*.3;if(!O.blocked(x,z,r,fly)){e.x=x;e.z=z;return true}}}return m};
 /* --- batiments --- */
 const V=[];const quadB=(a,b,c,d,n,uw,uh,tile,sh=1,u0=0,v0=0)=>{const pts=[[a,u0,v0+uh],[b,u0+uw,v0+uh],[c,u0+uw,v0],[a,u0,v0+uh],[c,u0+uw,v0],[d,u0,v0]];for(const[p,u,v]of pts)V.push(...p,...n,u,v,tile,sh)};
 function boxB(x,y,z,hx,hy,hz,t,o={}){const s=o.s||2.4,X=[x-hx,x+hx],Y=[y,y+hy*2],Zz=[z-hz,z+hz],q=o.sh||1;const f=(o.f||'nsewtb');if(f.includes('s'))quadB([X[0],Y[0],Zz[1]],[X[1],Y[0],Zz[1]],[X[1],Y[1],Zz[1]],[X[0],Y[1],Zz[1]],[0,0,1],2*hx/s,2*hy/s,t,q);if(f.includes('n'))quadB([X[1],Y[0],Zz[0]],[X[0],Y[0],Zz[0]],[X[0],Y[1],Zz[0]],[X[1],Y[1],Zz[0]],[0,0,-1],2*hx/s,2*hy/s,t,q);if(f.includes('e'))quadB([X[1],Y[0],Zz[1]],[X[1],Y[0],Zz[0]],[X[1],Y[1],Zz[0]],[X[1],Y[1],Zz[1]],[1,0,0],2*hz/s,2*hy/s,t,q);if(f.includes('w'))quadB([X[0],Y[0],Zz[0]],[X[0],Y[0],Zz[1]],[X[0],Y[1],Zz[1]],[X[0],Y[1],Zz[0]],[-1,0,0],2*hz/s,2*hy/s,t,q);if(f.includes('t'))quadB([X[0],Y[1],Zz[1]],[X[1],Y[1],Zz[1]],[X[1],Y[1],Zz[0]],[X[0],Y[1],Zz[0]],[0,1,0],2*hx/s,2*hz/s,t,q);if(f.includes('b'))quadB([X[0],Y[0],Zz[0]],[X[1],Y[0],Zz[0]],[X[1],Y[0],Zz[1]],[X[0],Y[0],Zz[1]],[0,-1,0],2*hx/s,2*hz/s,t,q)}
 // pose un panneau (porte, fenetre) avec cadre sur une facade sud, est ou ouest
 function panel(x,y,z,w,h,side,t){const d=.07;if(side==='s'){boxB(x,y-h/2,z+d/2,w/2+.07,h/2+.07-.0,d/2,3,{s:1.4,f:'sewtb'});quadB([x-w/2,y-h/2+.07,z+d+.012],[x+w/2,y-h/2+.07,z+d+.012],[x+w/2,y+h/2+.07,z+d+.012],[x-w/2,y+h/2+.07,z+d+.012],[0,0,1],1,1,t)}else{const s=side==='e'?1:-1;boxB(x+s*d/2,y-h/2,z,d/2,h/2+.07,w/2+.07,3,{s:1.4});const X=x+s*(d+.012);quadB([X,y-h/2+.07,z+s*w/2],[X,y-h/2+.07,z-s*w/2],[X,y+h/2+.07,z-s*w/2],[X,y+h/2+.07,z+s*w/2],[s,0,0],1,1,t)}}
 function house(x,z,w,d,o={}){const y=O.h(x,z)-.25,wh=o.h||2.5,rh=o.rh||1.95,hx=w/2,hz=d/2,ov=.5,T=o.roof||2,wl=o.wall||1,g=o.along;boxB(x,y,z,hx+.08,.42,hz+.08,0,{s:2});const yb=y+.84,yt=yb+wh;
  boxB(x,yb,z,hx,wh/2,hz,wl,{s:wh,f:'nsew'});
  // pignon est/ouest, versants nord/sud
  for(const s of[1,-1]){const X=x+s*hx;const a=[X,yt,z+s*hz],b=[X,yt,z-s*hz],c=[X,yt+rh,z];V.push(...a,s,0,0,0,1,3,1,...b,s,0,0,d/2,1,3,1,...c,s,0,0,d/4,0,3,1)}
  const sl=Math.hypot(hz+ov,rh*(hz+ov)/hz),ey=yt-rh*ov/hz,ny=hz/Math.hypot(hz,rh),nz=rh/Math.hypot(hz,rh),L=w+ov*2,th=.13;
  for(const s of[1,-1]){const x0=x-L/2,x1=x+L/2,zo=z+s*(hz+ov);const A=s>0?[x0,ey+th,zo]:[x1,ey+th,zo],B=s>0?[x1,ey+th,zo]:[x0,ey+th,zo],C=s>0?[x1,yt+rh+th,z]:[x0,yt+rh+th,z],D=s>0?[x0,yt+rh+th,z]:[x1,yt+rh+th,z];quadB(A,B,C,D,[0,ny,s*nz],L/1.9,sl/1.9,T);const dn=p=>[p[0],p[1]-th*1.7,p[2]];quadB(dn(A),dn(B),B,A,[0,-.2,s],L/2,.12,3,.75);for(const[u,v]of[[A,D],[B,C]]){const sx=u[0]>x?1:-1;quadB(dn(u),dn(v),v,u,[sx,0,0],sl/2,.12,3,.9)}quadB(dn(B),dn(A),dn(D),dn(C),[0,-ny,-s*nz],L/2,sl/2,3,.5)}
  boxB(x,yt+rh+.06,z,L/2+.03,.07,.11,3,{s:1.5});
  const cx=x+(o.cx||.28)*w,cz=z-hz*.42;boxB(cx,yt+.2,cz,.30,(rh+.55)/2,.30,0,{s:1.6});boxB(cx,yt+rh+.72,cz,.38,.07,.38,0,{s:1.6,sh:.8});O.chim.push([cx,yt+rh+1.0,cz]);
  const dx=x+(o.dx||0)*w;panel(dx,yb+.92,z+hz,1.0,1.84,'s',4);boxB(dx,y+.55,z+hz+.42,.75,.14,.36,0,{s:1.5});boxB(dx,y+.40,z+hz+.95,.85,.10,.28,0,{s:1.5});
  for(const q of o.win||[-.32,.32])panel(x+q*w,yb+1.38,z+hz,.92,.98,'s',5);panel(x+hx,yb+1.38,z,.9,.98,'e',5);panel(x-hx,yb+1.38,z,.9,.98,'w',5);
  // auvent de porte et bac a fleurs
  const az=z+hz;quadB([dx-.85,yb+2.02,az+.78],[dx+.85,yb+2.02,az+.78],[dx+.85,yb+2.36,az],[dx-.85,yb+2.36,az],[0,.92,.4],.9,.45,T);quadB([dx-.85,yb+1.96,az+.78],[dx+.85,yb+1.96,az+.78],[dx+.85,yb+2.02,az+.78],[dx-.85,yb+2.02,az+.78],[0,0,1],1,.05,3,.8);for(const s of[1,-1])boxB(dx+s*.72,yb+1.55,az+.36,.04,.24,.34,3,{s:1});
  for(const q of o.win||[-.32,.32]){boxB(x+q*w,yb+.70,az+.19,.5,.11,.13,3,{s:1});O.fl.push([x+q*w,yb+.90,az+.2])}
  O.lamps.push({x:dx,y:yb+1.7,z:az+1.3,r:5.5,c:[1.5,.95,.42],win:1});O.addOb({x,z,hx:hx+.15,hz:hz+.15});for(let k=-1;k<2;k++)O.addOb({x:dx,z:az+.5,hx:.6,hz:.4})}
 O.chim=[];O.fl=[];
 O.gen=async(step)=>{
  for(let j=0;j<N;j++){for(let i=0;i<N;i++){const x=i*RES,z=j*RES;DP[j*N+i]=distPath(x,z);H[j*N+i]=rawH(x,z,DP[j*N+i])}if(j%64===0)await step(.0+.35*j/N)}
  // adoucit sous les chemins
  for(let it=0;it<3;it++){const C=H.slice();for(let j=1;j<N-1;j++)for(let i=1;i<N-1;i++){const k=j*N+i,w=sst(3.4,1.2,DP[k]);if(w>0&&C[k]>.35){H[k]=mix(C[k],(C[k-1]+C[k+1]+C[k-N]+C[k+N]+C[k-N-1]+C[k+N+1]+C[k-N+1]+C[k+N-1])/8,w)}}}
  // maillage
  const vd=new Float32Array(N*N*14);for(let j=0;j<N;j++)for(let i=0;i<N;i++){const k=j*N+i,x=i*RES,z=j*RES,h=H[k],hx=(G(Math.min(i+1,N-1),j)-G(Math.max(i-1,0),j)),hz=(G(i,Math.min(j+1,N-1))-G(i,Math.max(j-1,0)));const n=V3.nrm([-hx,2*RES,-hz]),sl=Math.hypot(hx,hz)/(2*RES);
   const fm=forestM(x,z),tm=O.tallM(x,z),vil=sst(9.5,4.5,Math.hypot((x-76)*.9,(z-118.5)*1.15)+(fbm(x*.3,z*.3,2)-.5)*2.5);const p=Math.max(sst(2.15,.75,DP[k]),vil*.86)*sst(-.1,.25,h);const s=sst(1.02,.34,h);const alt=sst(7.4,10.6,h);const r=Math.max(sst(.62,1.02,sl),sst(4.0,4.5,h)*sst(16,12,Math.hypot(x-129,z-50))*.42*fbm(x*.3,z*.3,2)*1.5);const o=k*14;vd.set([x,h,z,...n,p,s,r,fm*(1-p),alt,tm,sst(20,8,Math.hypot(x-129,z-51))*.9,0],o)}
  await step(.42);
  const idx=[];O.ch=[];const CS=32;for(let cj=0;cj<N-1;cj+=CS)for(let ci=0;ci<N-1;ci+=CS){const o=idx.length;let mn=99,mxh=-99;for(let j=cj;j<Math.min(cj+CS,N-1);j++)for(let i=ci;i<Math.min(ci+CS,N-1);i++){const a=j*N+i;idx.push(a,a+N,a+1,a+1,a+N,a+N+1)}O.ch.push({x:(ci+CS/2)*RES,z:(cj+CS/2)*RES,r:17,o,n:idx.length-o})}
  O.terV=gl.createVertexArray();gl.bindVertexArray(O.terV);buf(vd);[[0,3,0],[1,3,12],[2,4,24],[3,4,40]].forEach(([l,n,f])=>{gl.enableVertexAttribArray(l);gl.vertexAttribPointer(l,n,gl.FLOAT,false,56,f)});buf(new Uint32Array(idx),gl.ELEMENT_ARRAY_BUFFER);gl.bindVertexArray(null);
  O.hT=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,O.hT);gl.texImage2D(gl.TEXTURE_2D,0,gl.R16F,N,N,0,gl.RED,gl.FLOAT,H);for(const[k,v]of[[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]])gl.texParameteri(gl.TEXTURE_2D,k,v);
  // distance a l'eau par case
  O.wn=new Float32Array(400);const wp=[];for(let j=0;j<N;j+=8)for(let i=0;i<N;i+=8)if(G(i,j)<-.1)wp.push([i*RES,j*RES]);for(let j=0;j<20;j++)for(let i=0;i<20;i++){let m=1e9;for(const w of wp){const d=Math.hypot(w[0]-i*8-4,w[1]-j*8-4);if(d<m)m=d}O.wn[j*20+i]=m-6}
  O.watV=gl.createVertexArray();gl.bindVertexArray(O.watV);buf(new Float32Array([90,30,W,30,90,W,W,30,W,W,90,W]));gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0);
  await step(.5);
  /* village */
  house(66.5,111.5,6.4,4.6,{dx:.0});house(86.5,109.2,5.8,4.4,{roof:7,wall:0,cx:-.28,dx:.12,win:[-.28,.36]});house(63.8,121.5,5.6,4.4,{wall:3,roof:2,dx:-.1,win:[.28]});house(88.2,120.5,6.6,4.8,{dx:-.05,cx:-.3});house(76.2,106.0,7.2,4.8,{wall:0,h:2.8,rh:2.4,win:[-.33,.33]});house(55.2,114.4,5.8,4.4,{roof:7,wall:3,dx:.1,win:[-.3]});
  // pont
  {const b=BRIDGE,n=16;for(let i=0;i<n;i++){const x=b.x-b.hw+(i+.5)*2*b.hw/n,t=1-Math.abs(x-b.x)/b.hw,y=b.y+Math.sin(t*Math.PI/2)*.62-.15;boxB(x,y-.12,b.z,b.hw/n-.015,.06,b.hd+.12,6,{s:1.6,sh:.85+.2*hsh(i,3)});if(i%3===0||i===n-1)for(const s of[1,-1]){boxB(x,y-1.9,b.z+s*(b.hd+.02),.08,1.42,.08,3,{s:1})}}for(const s of[1,-1])for(let i=0;i<n;i++){const x=b.x-b.hw+(i+.5)*2*b.hw/n,t=1-Math.abs(x-b.x)/b.hw,y=b.y+Math.sin(t*Math.PI/2)*.62-.15;boxB(x,y+.78,b.z+s*(b.hd+.02),b.hw/n+.01,.045,.055,3,{s:1});boxB(x,y+.42,b.z+s*(b.hd+.02),b.hw/n+.01,.03,.035,3,{s:1,sh:.85})}for(const s of[1,-1])O.addOb({x:b.x,z:b.z+s*(b.hd+.25),hx:b.hw-.3,hz:.12})}
  // ponton
  {const p=PIER,n=13;for(let i=0;i<n;i++){const x=p.x0+(i+.5)*(p.x1-p.x0)/n;boxB(x,p.y-.10,p.z,(p.x1-p.x0)/n/2-.02,.05,p.hd,6,{s:1.6,sh:.8+.25*hsh(i,8)});if(i%3===1)for(const s of[1,-1])boxB(x,p.y-2.6,p.z+s*(p.hd-.05),.09,1.6,.09,3,{s:1})}}
  // clotures du village
  const fence=(a,b)=>{const L=Math.hypot(b[0]-a[0],b[1]-a[1]),n=Math.round(L/1.5);for(let i=0;i<=n;i++){const x=mix(a[0],b[0],i/n),z=mix(a[1],b[1],i/n),y=O.h(x,z);boxB(x,y-.2,z,.07,.55,.07,3,{s:1});if(i<n){const x2=mix(a[0],b[0],(i+1)/n),z2=mix(a[1],b[1],(i+1)/n),y2=O.h(x2,z2);for(const q of[.42,.74]){const nn=V3.nrm([-(z2-z),0,x2-x]);for(const s of[1,-1]){const o=[nn[0]*.03*s,0,nn[2]*.03*s];const A=[x+o[0],y+q-.05,z+o[2]],B=[x2+o[0],y2+q-.05,z2+o[2]],C=[x2+o[0],y2+q+.05,z2+o[2]],D=[x+o[0],y+q+.05,z+o[2]];quadB(A,B,C,D,[nn[0]*s,0,nn[2]*s],1,.07,6,.95)}quadB([x-nn[0]*.03,y+q+.05,z-nn[2]*.03],[x2-nn[0]*.03,y2+q+.05,z2-nn[2]*.03],[x2+nn[0]*.03,y2+q+.05,z2+nn[2]*.03],[x+nn[0]*.03,y+q+.05,z+nn[2]*.03],[0,1,0],1,.05,6)}O.addOb({x:(x+x2)/2,z:(z+z2)/2,hx:Math.abs(x2-x)/2+.08,hz:Math.abs(z2-z)/2+.08})}}};
  fence([58,126.5],[69,128.5]);fence([58,126.5],[57.5,116]);fence([94.5,115.8],[94.5,126]);fence([85.5,127.5],[94.5,126]);
  // dallage du sommet et des sanctuaires : marches de pierre
  for(let i=0;i<22;i++){const a=i/22*TAU,r=6.6,x=78+Math.cos(a)*r,z=19+Math.sin(a)*r;if(z>24.6)continue;boxB(x,O.h(x,z)-.25,z,.34,.2+.12*hsh(i,2),.34,0,{s:1.7,sh:.9})}
  O.batN=V.length/10;O.batV=gl.createVertexArray();gl.bindVertexArray(O.batV);buf(new Float32Array(V));[[0,3,0],[1,3,12],[2,4,24]].forEach(([l,n,f])=>{gl.enableVertexAttribArray(l);gl.vertexAttribPointer(l,n,gl.FLOAT,false,40,f)});
  await step(.6);
  /* decor : chaque element garde sa distance, sur le sol qui lui va */
  const D=O.decor,cells=new Map();const free=(x,z,r)=>{const R=3.4;for(let i=Math.floor((x-r-R)/4);i<=(x+r+R)/4;i++)for(let j=Math.floor((z-r-R)/4);j<=(z+r+R)/4;j++)for(const o of cells.get(hk(i,j))||[])if(Math.hypot(o.x-x,o.z-z)<o.sp+r)return false;return true};
  const put=(k,x,z,s,sp,o={})=>{const d=Object.assign({k,x,z,y:O.ground(x,z)-(o.dy||.06),s,sp,flip:rg()<.5&&k!=='lampe'&&k!=='panneau'&&k!=='stele',tint:o.nt?null:[.90+.2*rg(),.92+.16*rg(),.88+.2*rg()],em:1},o);D.push(d);const c=hk(Math.floor(x/4),Math.floor(z/4));(cells.get(c)||cells.set(c,[]).get(c)).push(d);if(o.col)O.addOb({x,z:z,r:o.col,d});return d};O.put=put;
  const inHouse=(x,z,m)=>O.ob.some(o=>o.hx&&Math.abs(x-o.x)<o.hx+m&&Math.abs(z-o.z)<o.hz+m);
  put('fontaine',76,117.5,1.45,2.6,{col:1.35,nt:1,dy:.1});
  for(const[x,z]of[[70.6,115.6],[82.4,114.6],[70.8,122.6],[82.6,123.2],[77.6,103.0],[74.4,92.5],[99.6,107.4],[90.2,113.2]]){const d=put('lampe',x,z,1.25,.8,{col:.16,nt:1});O.lamps.push({x:x+.34,y:d.y+1.95,z:z+.15,r:8.5,c:[2.1,1.35,.62]})}
  for(const[k,x,z]of[['foret',33,54],['lac',126.6,113.4],['ruines',129.5,47.5]]){O['st_'+k]=put('stele',x,z,1.35,1.6,{col:.55,nt:1,em:0})}
  put('panneau',72.6,81.2,1.05,1,{col:.2,nt:1});put('panneau',79.6,103.4,1.0,1,{col:.2,nt:1});put('tonneau',69.9,114.9,1.05,.9,{col:.5,nt:1});put('tonneau',91.8,123.4,1.05,.9,{col:.5,nt:1});put('tonneau',102.6,104,.95,.9,{col:.45,nt:1});
  for(const[x,z,b]of[[123,45.4,0],[135.5,45.2,0],[122.6,53.4,1],[136,53,0],[126,41.4,1],[133,41,1],[139.6,49.6,1]])put(b?'colonne2':'colonne1',x,z,1.35,1.3,{col:.42,nt:1});
  for(const[x,z]of[[70.6,17],[85.4,17],[73.4,12.6],[82.6,12.6]])put('colonne1',x,z,1.45,1.3,{col:.42,nt:1});
  // eboulis : ferme les pentes douces qui contourneraient le col
  for(let x=9;x<152;x+=1.9){if(Math.abs(x-78)<9)continue;for(const z of[34.2,35.8,37.4]){if(O.slope(x,z)<1.16&&O.ground(x,z)>0){const X=x+(rg()-.5)*.5,Z=35.9+(rg()-.5)*.7;put(rg()<.6?'roche3':'roche2',X,Z,1.7+.5*rg(),1.2,{col:1.15});break}}}
  await step(.66);
  const tryN=(n,f)=>{for(let i=0;i<n;i++)f(5+rg()*150,5+rg()*150)};const okp=(x,z,m)=>distPath(x,z)>m&&!inHouse(x,z,m*.75)&&Math.hypot(x-76,z-118)>11.5&&Math.hypot(x-78,z-19)>11&&O.tallM(x,z)<.12;
  const clear=[[33,58,6],[126.6,116.4,4.6],[129,51,7],[107.4,64.6,6],[102.5,68,5.5],[112.5,67.5,5],[98.6,109.5,6],[104,106,5]],okc=(x,z)=>!clear.some(c=>Math.hypot(x-c[0],z-c[1])<c[2]);
  // saules au bord du lac, assez loin de l'eau
  tryN(5200,(x,z)=>{const h=O.ground(x,z);if(h<.75||h>1.7||O.waterNear(x,z)>9||!okp(x,z,3.4)||!okc(x,z))return;for(let a=0;a<8;a++)if(O.ground(x+Math.cos(a*.785)*2.7,z+Math.sin(a*.785)*2.7)<.15)return;if(forestM(x,z)>.2||!free(x,z,3.6)||rg()<.55)return;put('saule',x,z,2.0+.35*rg(),3.6,{col:.5})});
  tryN(9000,(x,z)=>{const h=O.ground(x,z),sl=O.slope(x,z);if(h<.95||sl>.62||!okp(x,z,2.6)||!okc(x,z))return;const f=forestM(x,z);
   if(h>8.3){if(sl<.5&&free(x,z,1.9)&&rg()<.7)put('sapin3',x,z,1.75+.6*rg(),1.9,{col:.4});return}
   if(h>4.9){if(free(x,z,1.7)&&rg()<.8)put(rg()<.6?'sapin1':'sapin2',x,z,1.7+.65*rg(),1.7,{col:.4});return}
   if(f>.62){if(free(x,z,2.15))put(['erable1','sombre','erable2','sombre'][rg()*4|0],x,z,1.75+.5*rg(),2.15,{col:.45});return}
   if(f<.12){const g=fbm(x*.05+80,z*.05,2),e=Math.min(x,W-x,z,W-z);if(g+(e<24?.16:0)<.5&&rg()<.93)return;if(Math.hypot(x-129,z-50)<17)return;const b=fbm(x*.03+5,z*.03,2)>.52;if(free(x,z,b?1.8:2.4))put(b?'bouleau':['chene1','chene2'][rg()*2|0],x,z,b?1.6+.4*rg():1.75+.5*rg(),b?1.8:2.4,{col:.45})}});
  await step(.74);
  tryN(5200,(x,z)=>{const h=O.ground(x,z),sl=O.slope(x,z),f=forestM(x,z);if(h<.55||!okp(x,z,1.5)||!okc(x,z))return;const r=rg();
   if((sl>.35&&sl<.95||h>4&&h<8)&&r<.35){if(free(x,z,1.25)){const k=pick2(['roche1','roche2','roche3'],rg);put(k,x,z,(k==='roche3'?1.1:1.0)*(.75+.7*rg()),1.25,{col:k==='roche2'?.5:.75,dy:.12})}return}if(sl>.5)return;
   if(f>.6){if(r<.32&&free(x,z,.75))put('fougere',x,z,.9+.6*rg(),.75);else if(r<.36&&free(x,z,1))put('champis',x,z,.8+.5*rg(),1,{nt:1});else if(r<.40&&free(x,z,1.1))put('souche',x,z,.9+.35*rg(),1.1,{col:.36,nt:1});else if(r<.46&&free(x,z,1.1))put('buisson2',x,z,.9+.35*rg(),1.1,{col:.42});return}
   if(f<.1&&h<4.6&&r<.10&&free(x,z,1.15))put('buisson',x,z,.9+.45*rg(),1.15,{col:.45});else if(r>.985&&free(x,z,1.2))put('roche2',x,z,.7+.4*rg(),1.2,{col:.4,dy:.1})});
  O.berries=[];for(const[x,z]of[[67,104],[84,87],[58,81],[51,92],[95,98],[30,62],[44,57],[122,62],[134,56],[95,117],[70,73],[66,98]])for(let k=0;k<30;k++){const a=x+(rg()-.5)*8,b=z+(rg()-.5)*8;if(O.ground(a,b)>.8&&O.slope(a,b)<.45&&distPath(a,b)>1.6&&free(a,b,1.1)&&O.tallM(a,b)<.2&&!inHouse(a,b,1)&&forestM(a,b)<.35|| (k>20&&free(a,b,1.1)&&forestM(a,b)<.35&&O.ground(a,b)>.8&&!inHouse(a,b,1))){O.berries.push(put('baies',a,b,1.05,1.1,{col:.45,nt:1}));break}}
  tryN(9000,(x,z)=>{const h=O.ground(x,z);if(h<.04||h>.34||O.waterNear(x,z)>8||distPath(x,z)<2||Math.hypot(x-106,z-105.6)<6||Math.hypot(x-107,z-64.6)<7||!free(x,z,.7)||rg()<.5)return;put('roseau',x,z,.95+.5*rg(),.7,{dy:.12})});
  for(let i=0;i<70;i++){const a=rg()*TAU,r=11+rg()*16,x=129+Math.cos(a)*r,z=50+Math.sin(a)*r;if(O.slope(x,z)<.5&&O.ground(x,z)>1&&okp(x,z,1.4)&&free(x,z,1.2))put(rg()<.5?'roche1':'roche2',x,z,.6+.5*rg(),1.2,{col:.45,dy:.12})}
  await step(.8);
  /* herbe */
  const gd=[];O.gc=[];const GC=8;for(let cj=0;cj<W;cj+=GC)for(let ci=0;ci<W;ci+=GC){const L=[];for(let k=0;k<GC*GC*9;k++){const x=ci+rg()*GC,z=cj+rg()*GC,h=O.ground(x,z);if(h<.36||h>9.3)continue;const dp=distPath(x,z),pn=vn(x*1.4,z*1.4);if(dp<1.05+pn*.8)continue;if(Math.hypot((x-76)*.9,(z-118.5)*1.15)<6.4+pn*2)continue;const sl=O.slope(x,z);if(sl>.78)continue;if(Math.hypot(x-129,z-50)<9&&pn<.75)continue;if(inHouse(x,z,.12))continue;const t=O.tallAt(x,z);const warm=vn(x*.11+5,z*.11)*.8+(Math.hypot(x-129,z-50)<22?.5:0);const f=forestM(x,z);
    if(t){L.push([x,h,z,.92+.42*rg(),rg()*TAU,t[3]==='foret'?.1:Math.min(1,warm),t[3]==='foret'?.2:t[3]==='ruines'?1:.35+.65*vn(x*.2,z*.2),1])}
    else{if(k>GC*GC*5.2)continue;if(h>7&&rg()<.6)continue;if(f>.35){if(rg()<f*.93)continue;L.push([x,h,z,.26+.2*rg(),rg()*TAU,.2,.3,3]);continue}const fl=vn(x*.23+50,z*.23)*vn(x*.9,z*.9+20);if(fl>.42&&rg()<.30&&h<5)L.push([x,h,z,.34+.2*rg(),rg()*TAU,.5,(vn(x*.13+7,z*.13)*1.6%1),2]);else L.push([x,h,z,.24+.20*rg()*(1+vn(x*.3,z*.3)),rg()*TAU,Math.min(1,warm),.2,0])}}
   O.gc.push({x:ci+GC/2,z:cj+GC/2,o:gd.length/8,n:L.length});for(const l of L)gd.push(...l);if(ci===0&&cj%40===0)await step(.8+.17*cj/W)}
  O.graV=gl.createVertexArray();gl.bindVertexArray(O.graV);const bv=[],bi=[],SG=4;for(let b=0;b<5;b++){const o=bv.length/3;for(let i=0;i<=SG;i++){const t=i/SG;if(i<SG){bv.push(b,t,-1,b,t,1)}else bv.push(b,1,0)}for(let i=0;i<SG;i++){const a=o+i*2;if(i<SG-1)bi.push(a,a+1,a+2,a+1,a+3,a+2);else bi.push(a,a+1,a+2)}}buf(new Float32Array(bv));gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,3,gl.FLOAT,false,0,0);O.graB=buf(new Float32Array(gd));for(const l of[1,2]){gl.enableVertexAttribArray(l);gl.vertexAttribPointer(l,4,gl.FLOAT,false,32,(l-1)*16);gl.vertexAttribDivisor(l,1)}buf(new Uint16Array(bi),gl.ELEMENT_ARRAY_BUFFER);O.graN=bi.length;gl.bindVertexArray(null);O.graC=gd.length/8;
  await step(.98)};
 function pick2(a,r){return a[r()*a.length|0]}
 return O})();
async function mkTextures(){for(const k in ASSETS){const a=ASSETS[k];if(k.startsWith('t_')){const n=k.slice(2);if(n==='bruit')TEX.bruit=tex2(a.ia,{rep:1});else if(n==='bati')TEX.bati=tex2(a.ia,{max:4,an:4});continue}a.ta=tex2(a.ia,{max:4});a.tn=tex2(a.in,{max:4});a.ia.close&&a.k!=='c'&&a.k!=='h'&&a.ia.close();a.in.close&&a.in.close()}
 const L=['herbe','terre','sable','roche','litiere','neige'];const t=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D_ARRAY,t);gl.texStorage3D(gl.TEXTURE_2D_ARRAY,10,gl.RGBA8,512,512,6);L.forEach((n,i)=>gl.texSubImage3D(gl.TEXTURE_2D_ARRAY,0,0,0,i,512,512,1,gl.RGBA,gl.UNSIGNED_BYTE,ASSETS['t_'+n].ia));gl.generateMipmap(gl.TEXTURE_2D_ARRAY);for(const[k,v]of[[gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],[gl.TEXTURE_WRAP_S,gl.REPEAT],[gl.TEXTURE_WRAP_T,gl.REPEAT]])gl.texParameteri(gl.TEXTURE_2D_ARRAY,k,v);if(EXTA)gl.texParameterf(gl.TEXTURE_2D_ARRAY,EXTA.TEXTURE_MAX_ANISOTROPY_EXT,4);WORLD.ta=t}
