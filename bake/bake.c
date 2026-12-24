// SDF sprite baker : lit une scene texte, sort albedo RGBA + normales/emission
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <stdint.h>
typedef float f; typedef struct{f x,y,z;}V;
static inline V v(f x,f y,f z){V r={x,y,z};return r;}
static inline V add(V a,V b){return v(a.x+b.x,a.y+b.y,a.z+b.z);} static inline V sub(V a,V b){return v(a.x-b.x,a.y-b.y,a.z-b.z);}
static inline V mul(V a,f s){return v(a.x*s,a.y*s,a.z*s);} static inline f dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
static inline f len(V a){return sqrtf(dot(a,a));} static inline V nrm(V a){f l=len(a);return l>1e-9f?mul(a,1/l):v(0,1,0);}
static inline f cl(f x,f a,f b){return x<a?a:x>b?b:x;} static inline f mx(f a,f b){return a>b?a:b;} static inline f mn(f a,f b){return a<b?a:b;}
typedef struct{int t,paint;V c;V s;f R[9];f k;V col;f em,fur,fs,fst;V b;f r2;f br;V bc;}P;
static P pr[400];static int np;
static inline uint32_t hs(int x,int y,int z){uint32_t h=x*374761393u+y*668265263u+z*2147483647u;h=(h^(h>>13))*1274126177u;return h^(h>>16);}
static inline f hv(int x,int y,int z){return (hs(x,y,z)&0xffffff)/16777215.f;}
static f noise(V p){int x=floorf(p.x),y=floorf(p.y),z=floorf(p.z);f u=p.x-x,w=p.y-y,q=p.z-z;u=u*u*(3-2*u);w=w*w*(3-2*w);q=q*q*(3-2*q);
#define L(a,b,t) ((a)+((b)-(a))*(t))
 return L(L(L(hv(x,y,z),hv(x+1,y,z),u),L(hv(x,y+1,z),hv(x+1,y+1,z),u),w),L(L(hv(x,y,z+1),hv(x+1,y,z+1),u),L(hv(x,y+1,z+1),hv(x+1,y+1,z+1),u),w),q);}
static f psdf(const P*o,V p){
 if(o->t==1){V pa=sub(p,o->c),ba=sub(o->b,o->c);f h=cl(dot(pa,ba)/mx(dot(ba,ba),1e-9f),0,1);return len(sub(pa,mul(ba,h)))-(o->s.x+(o->r2-o->s.x)*h);}
 V d=sub(p,o->c);V q=v(o->R[0]*d.x+o->R[3]*d.y+o->R[6]*d.z,o->R[1]*d.x+o->R[4]*d.y+o->R[7]*d.z,o->R[2]*d.x+o->R[5]*d.y+o->R[8]*d.z);
 if(o->t==0){V a=v(q.x/o->s.x,q.y/o->s.y,q.z/o->s.z);f k0=len(a);V b=v(a.x/o->s.x,a.y/o->s.y,a.z/o->s.z);f k1=len(b);return k1<1e-6f?-mn(o->s.x,mn(o->s.y,o->s.z)):k0*(k0-1)/k1;}
 if(o->t==2){f r=o->r2;V a=v(fabsf(q.x)-o->s.x+r,fabsf(q.y)-o->s.y+r,fabsf(q.z)-o->s.z+r);V m=v(mx(a.x,0),mx(a.y,0),mx(a.z,0));return len(m)+mn(mx(a.x,mx(a.y,a.z)),0)-r;}
 if(o->t==3){f l=sqrtf(q.x*q.x+q.y*q.y)-o->s.x;return sqrtf(l*l+q.z*q.z)-o->s.y;}
 return 1e9;}
typedef struct{f d;V col;f em;f fur;}H;
static H map(V p,int full){H h={1e9,{0,0,0},0,0};f fur=0,fs=1,fst=1;
 for(int i=0;i<np;i++){const P*o=&pr[i];if(o->paint)continue;f lb=len(sub(p,o->bc))-o->br;if(lb>h.d+o->k+0.02f)continue;
  f d=psdf(o,p);if(o->k<=1e-5f){if(d<h.d){h.d=d;h.col=o->col;h.em=o->em;fur=o->fur;fs=o->fs;fst=o->fst;}}
  else{f t=cl(.5f+.5f*(h.d-d)/o->k,0,1);if(h.d>1e8)t=1;h.d=(h.d>1e8?d:h.d+(d-h.d)*t-o->k*t*(1-t));
   if(full||1){h.col=add(h.col,mul(sub(o->col,h.col),t));h.em+=(o->em-h.em)*t;fur+=(o->fur-fur)*t;if(t>.5f){fs=o->fs;fst=o->fst;}}}}
 if(fur>1e-5f&&h.d<fur*2.5f){V q=v(p.x*fs,p.y*fs*fst,p.z*fs*(fst<1?(.5f+.5f*fst):1));f n=noise(q)*.6f+noise(mul(q,2.1f))*.4f;h.d-=fur*(n-.35f);h.fur=n;}else h.fur=.5f;
 if(full)for(int i=0;i<np;i++){const P*o=&pr[i];if(!o->paint)continue;f d=psdf(o,p)+(noise(mul(p,o->fs))-.5f)*o->fur;f t=cl(.5f-d/mx(o->k,1e-4f),0,1);h.col=add(h.col,mul(sub(o->col,h.col),t));h.em+=(o->em-h.em)*t;}
 return h;}
static void rot(f*R,f ax,f ay,f az){f D=M_PI/180;ax*=D;ay*=D;az*=D;f cx=cosf(ax),sx=sinf(ax),cy=cosf(ay),sy=sinf(ay),cz=cosf(az),sz=sinf(az);
 // R = Rz*Ry*Rx, colonnes = axes locaux
 R[0]=cz*cy;R[1]=cz*sy*sx-sz*cx;R[2]=cz*sy*cx+sz*sx;R[3]=sz*cy;R[4]=sz*sy*sx+cz*cx;R[5]=sz*sy*cx-cz*sx;R[6]=-sy;R[7]=cy*sx;R[8]=cy*cx;}
int main(int ac,char**av){ // av: out.raw
 int S,SS,N;f ext,cy,pitch;if(scanf("%d %d %d %f %f %f",&S,&SS,&N,&ext,&cy,&pitch)!=6)return 1;FILE*o=fopen(av[1],"wb");uint8_t*buf=malloc(S*S*8);
 for(int fi=0;fi<N;fi++){f yaw;if(scanf("%f %d",&yaw,&np)!=2)return 2;
  for(int i=0;i<np;i++){P*q=&pr[i];f ax,ay,az;memset(q,0,sizeof*q);
   if(scanf("%d %d %f %f %f %f %f %f %f %f %f %f %f %f %f %f %f %f %f %f %f %f %f",&q->t,&q->paint,&q->c.x,&q->c.y,&q->c.z,&q->s.x,&q->s.y,&q->s.z,&ax,&ay,&az,&q->k,&q->col.x,&q->col.y,&q->col.z,&q->em,&q->fur,&q->fs,&q->fst,&q->b.x,&q->b.y,&q->b.z,&q->r2)!=23)return 3;
   rot(q->R,ax,ay,az);if(q->t==1){q->bc=mul(add(q->c,q->b),.5f);q->br=len(sub(q->b,q->c))*.5f+mx(q->s.x,q->r2);}else if(q->t==3){q->bc=q->c;q->br=q->s.x+q->s.y;}else if(q->t==0){q->bc=q->c;q->br=mx(q->s.x,mx(q->s.y,q->s.z));}else{q->bc=q->c;q->br=len(q->s);}}
  f D=M_PI/180,ya=yaw*D,pi=pitch*D;V fw=v(-sinf(ya)*cosf(pi),-sinf(pi),-cosf(ya)*cosf(pi));V rt=v(cosf(ya),0,-sinf(ya));V up=v(rt.y*fw.z-rt.z*fw.y,rt.z*fw.x-rt.x*fw.z,rt.x*fw.y-rt.y*fw.x);
  V ct=v(0,cy,0);f px=2*ext/S;
  #pragma omp parallel for schedule(dynamic,4)
  for(int y=0;y<S;y++)for(int x=0;x<S;x++){f A=0;V C=v(0,0,0),Nn=v(0,0,0);f E=0;
   for(int s=0;s<SS*SS;s++){f sx=(x+(s%SS+.5f)/SS)*px-ext,sy=ext-(y+(s/SS+.5f)/SS)*px;V ro=add(ct,add(mul(rt,sx),add(mul(up,sy),mul(fw,-ext*2.2f))));
    f t=0;int hit=0;for(int i=0;i<90;i++){f d=map(add(ro,mul(fw,t)),0).d;if(d<px*.25f){hit=1;break;}t+=mx(d*.8f,px*.2f);if(t>ext*4.5f)break;}
    if(!hit)continue;V p=add(ro,mul(fw,t));f e=px*.8f;H h=map(p,1);f d0=h.d;
    V n=nrm(v(map(v(p.x+e,p.y,p.z),0).d-map(v(p.x-e,p.y,p.z),0).d,map(v(p.x,p.y+e,p.z),0).d-map(v(p.x,p.y-e,p.z),0).d,map(v(p.x,p.y,p.z+e),0).d-map(v(p.x,p.y,p.z-e),0).d));(void)d0;
    f ao=0,w=1;for(int i=1;i<=5;i++){f r=.035f*i*i*.5f+.02f;ao+=w*(r-mn(map(add(p,mul(n,r)),0).d,r))/r;w*=.75f;}ao=cl(1-ao*.36f,.18f,1);
    f fur=.72f+.56f*h.fur;f g=ao*(.86f+.14f*n.y)*fur;if(h.em>.3f)g=mx(g,.85f);
    A+=1;C=add(C,mul(h.col,g));E+=h.em;Nn=add(Nn,v(dot(n,rt),dot(n,up),-dot(n,fw)));}
   uint8_t*q=buf+(y*S+x)*8;f T=SS*SS;if(A>0){C=mul(C,1/A);E/=A;Nn=nrm(Nn);}else Nn=v(0,0,1);
   q[0]=cl(C.x,0,1)*255;q[1]=cl(C.y,0,1)*255;q[2]=cl(C.z,0,1)*255;q[3]=A/T*255;q[4]=(Nn.x*.5f+.5f)*255;q[5]=(Nn.y*.5f+.5f)*255;q[6]=cl(E,0,1)*255;q[7]=255;}
  fwrite(buf,1,S*S*8,o);}
 fclose(o);return 0;}
