#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
// splats elliptiques : float32 x15 : x y z  ux uy  uz  L W  nx ny nz  r g b  em
int main(int ac,char**av){int S=atoi(av[1]),SS=atoi(av[2]);float ext=atof(av[3]),cy=atof(av[4]);int n=atoi(av[5]);int R=S*SS;float*zb=malloc(R*R*4);float*c=calloc(R*R*7,4);for(int i=0;i<R*R;i++)zb[i]=-1e9;
 FILE*f=fopen(av[6],"rb");float q[15];float s=R/(2*ext);
 for(int i=0;i<n;i++){if(fread(q,4,15,f)!=15)break;float X=(q[0]+ext)*s,Y=(ext-(q[1]-cy))*s,L=q[6]*s,W=q[7]*s;if(W<.6f)W=.6f;if(L<.6f)L=.6f;float l=sqrtf(q[3]*q[3]+q[4]*q[4]);float ux=l>1e-5?q[3]/l:1,uy=l>1e-5?-q[4]/l:0;float r=L>W?L:W;
  for(int y=Y-r-1;y<=Y+r+1;y++)for(int x=X-r-1;x<=X+r+1;x++){if(x<0||y<0||x>=R||y>=R)continue;float dx=x+.5f-X,dy=y+.5f-Y;float a=(dx*ux+dy*uy)/L,b=(-dx*uy+dy*ux)/W;float t=1-fabsf(a);float w=1-a*a*a*a;if(fabsf(a)>1||fabsf(b)>w)continue;(void)t;
   float z=q[2]+a*q[5]*q[6]*.8f+ (1-b*b)*q[7]*.3f;float*zz=&zb[y*R+x];if(z<=*zz)continue;*zz=z;float*o=&c[(y*R+x)*7];float sh=.9f+.14f*(b>0?1:-1)*.5f-.10f*(fabsf(b)<.16f&&W>2.5f);o[0]=q[11]*sh;o[1]=q[12]*sh;o[2]=q[13]*sh;o[3]=1;o[4]=q[8]+b*.25f*-uy;o[5]=q[9]+b*.25f*ux;o[6]=q[14];}}
 uint8_t*out=malloc(S*S*8);for(int y=0;y<S;y++)for(int x=0;x<S;x++){float a[7]={0};for(int j=0;j<SS;j++)for(int i=0;i<SS;i++){float*o=&c[((y*SS+j)*R+x*SS+i)*7];if(o[3]>0)for(int k=0;k<7;k++)a[k]+=o[k];}
  uint8_t*p=out+(y*S+x)*8;float A=a[3];if(A>0){for(int k=0;k<7;k++)if(k!=3)a[k]/=A;}
#define C8(v) ((v)<0?0:(v)>1?255:(uint8_t)((v)*255))
  p[0]=C8(a[0]);p[1]=C8(a[1]);p[2]=C8(a[2]);p[3]=C8(A/(SS*SS));p[4]=C8(a[4]*.5f+.5f);p[5]=C8(a[5]*.5f+.5f);p[6]=C8(a[6]);p[7]=255;}
 fwrite(out,1,S*S*8,stdout);return 0;}
