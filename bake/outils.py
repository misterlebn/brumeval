# briques communes du bestiaire
from sdf import *
import math
S_=math.sin;C_=math.cos;TAU=math.tau
REPOS=[0]                      # 1 : creature a l'arret (combat), les pattes ne marchent plus
def pas(ph,amp=.09,lift=.05):
    if REPOS[0]: return ((0,0),)*4
    f=lambda o:(amp*S_((ph+o)*TAU),lift*max(0,C_((ph+o)*TAU)))
    return f(0),f(.5),f(.5),f(0)
def bob(ph,a=.012): return a*S_(ph*TAU*(1 if REPOS[0] else 2))
def pattes(m,ph,x,zf,zb,h,r1,r2,col,pied=None,fr=None,amp=.08,lift=.05,k=.05,xb=None,hb=None,**kw):
    g=pas(ph,amp,lift)
    for i,(sx,z) in enumerate(((1,zf),(-1,zf),(1,zb),(-1,zb))):
        dz,dy=g[i];X=(x if i<2 else xb or x)*sx;HH=h if i<2 else hb or h;f=fr or r2*1.15
        m.path([(X,HH,z),(X*1.04,HH*.5+dy*.6,z+dz*.4+(.03 if i<2 else -.03)),(X,r2+dy,z+dz)],[r1,(r1+r2)/2*.95,r2],col,k=k,**kw)
        if pied: m.e((X,f*.75+dy,z+dz+.025),(f,f*.75,f*1.25),pied,k=.02)
def jambes(m,ph,x,h,r1,r2,col,pied=None,z=0,amp=.09,lift=.05,fr=None,**kw):   # bipede
    g=pas(ph,amp,lift)
    for i,sx in enumerate((1,-1)):
        dz,dy=g[i];f=fr or r2*1.3
        m.path([(x*sx,h,z),(x*1.1*sx,h*.5+dy*.6,z+dz*.4+.03),(x*sx,r2+dy,z+dz)],[r1,(r1+r2)/2,r2],col,**kw)
        m.e((x*sx,f*.6+dy,z+dz+.05),(f,f*.6,f*1.5),pied or col,k=.02)
def oreille(m,k,x,y,z,s,col,inn=None,b=0,inc=0):
    y+=b
    if k=='rond': m.e((x,y,z),(s,s*1.1,s*.55),col,k=.02,sym=True);inn and m.pt((x*1.02,y,z+s*.4),(s*.55,s*.65,s*.5),inn,k=.01,sym=True)
    if k=='pointe':
        m.path([(x,y-s*.2,z),(x*1.25,y+s*.9,z-inc*s),(x*1.42,y+s*1.8,z-inc*s*1.6)],[s*.62,s*.42,s*.08],col,k=.03,sym=True)
        inn and [m.pt((x*1.2*g,y+s*.6,z+s*.38),(s*.26,s*.7,s*.3),inn,k=.01) for g in(1,-1)]
    if k=='long':
        m.path([(x,y,z),(x*1.35,y+s*1.6,z-.02-inc*s),(x*1.6,y+s*3.,z-.05-inc*s*2)],[s*.45,s*.6,s*.2],col,k=.02,sym=True)
        inn and [m.pt((x*1.38*g,y+s*1.6,z+s*.35-inc*s),(s*.28,s*1.1,s*.4),inn,k=.01) for g in(1,-1)]
    if k=='tombe': m.path([(x,y,z),(x*1.7,y-s*.5,z+.01),(x*1.85,y-s*1.8,z+.03)],[s*.45,s*.6,s*.42],col,k=.03,sym=True)
def museau(m,y,z,r,L,col,nez='#2a1c1c',nr=None,ty=0):
    m.cap((0,y,z),(0,y+ty,z+L),r,r*.72,col,k=.05);n=nr or r*.36;m.e((0,y+ty+r*.35,z+L+r*.5),(n*1.2,n*.85,n*.8),nez,k=.005)
def oeil(m,x,y,z,r,iris=None,rot=22,col='#1c1410'): m.eye((x,y,z),r,rot=(0,rot,0),iris=iris,col=col)
def colere(m,x,y,z,r,col): [m.cap((sg*(x-r*.9),y+r*.75,z+r*.6),(sg*(x+r*1.1),y+r*1.5,z+r*.1),r*.36,r*.26,col,k=.005) for sg in(1,-1)]
def panache(m,y,z,L,r,col,bout=None,haut=.35,ph=0,fur=.05,fs=13):      # queue touffue relevee
    s=.05*S_(ph*TAU);m.path([(0,y,z),(s*.4,y+haut*.35,z-L*.55),(s,y+haut,z-L*.85)],[r*.45,r,r*.8],col,k=.04,fur=fur,fs=fs)
    bout and m.e((s*1.2,y+haut+r*.6,z-L*.85),(r*.75,r*.8,r*.75),bout,k=.05,fur=fur,fs=fs)
def fouet(m,y,z,L,r0,r1,col,ph=0,haut=.1,n=4,kw={}):                   # queue fine ondulante
    P=[(.07*S_(ph*TAU+i*1.2)*i/n,y+haut*(i/n)**1.5,z-L*i/n) for i in range(n+1)];m.path(P,[r0+(r1-r0)*i/n for i in range(n+1)],col,k=.03,**kw);return P[-1]
def aile(m,x,y,z,L,col,bout,a,plumes=5,larg=.1,rec=.5,ep=.028,fs=20):  # a : angle d'ouverture (0 repliee le long du corps, 1 a l'horizontale, 1.6 levee)
    for sg in(1,-1):
        th=-1.35+a*1.35;ex,ey=C_(th),S_(th)
        px,py=x+ex*L*.5,y+ey*L*.5
        m.cap((sg*x,y,z),(sg*px,py,z-.02),larg*.75,larg*.6,col,k=.04,fur=.012,fs=fs)
        for i in range(plumes):
            u=i/(plumes-1);t2=th-u*rec*1.6;l=L*(1-.42*u);bx,by=x+ex*L*(.42-.36*u),y+ey*L*(.42-.36*u)
            m.cap((sg*bx,by,z-.02-.03*u),(sg*(bx+C_(t2)*l*.62),by+S_(t2)*l*.62,z-.05-.10*u),ep*1.7,ep*.9,col if i%2==0 else bout,k=.012)
            m.e((sg*(bx+C_(t2)*l*.66),by+S_(t2)*l*.66,z-.055-.10*u),(ep*1.35,ep*1.35,ep*1.),bout,k=.015)
def flamme(m,x,y,z,s,c1='#ff8a2a',c2='#ffe07a',ph=0,k=.01,sym=False):
    w=.18*s*S_(ph*TAU+x*9+z*7)
    for sg in((1,-1) if sym else (1,)):
        m.path([(sg*x,y,z),(sg*(x+w*.4),y+s*.55,z),(sg*(x+w),y+s*1.25,z-.01)],[s*.42,s*.34,s*.05],c1,k=k,em=.85);m.path([(sg*x,y+.0,z+s*.16),(sg*(x+w*.3),y+s*.45,z+s*.14)],[s*.24,s*.08],c2,k=.01,em=1)
def cristal(m,a,b,r,col,em=.25): m.path([a,tuple(a[i]+(b[i]-a[i])*.65 for i in range(3)),b],[r*.8,r,r*.08],col,k=.004,em=em)
def champi(m,x,y,z,r,h,cap,pied='#efe3c8',pt=None,inc=0):
    m.cap((x,y,z),(x+inc,y+h,z),r*.3,r*.24,pied,k=.02);m.e((x+inc,y+h,z),(r,r*.62,r),cap,k=.004)
    if pt:
        for a in range(6): m.pt((x+inc+r*.72*C_(a*1.05),y+h+r*.38,z+r*.72*S_(a*1.05)),r*.2,pt,k=.008)
        m.pt((x+inc,y+h+r*.6,z),r*.26,pt,k=.008)
def feuille(m,a,b,r,col,nerv=None,k=.01):
    mid=tuple((a[i]+b[i])/2 for i in range(3));m.path([a,mid,b],[r*.35,r,r*.12],col,k=k)
def corne(m,x,y,z,pts,rs,col,sym=True,em=0,k=.01):
    for sg in((1,-1) if sym else (1,)): m.path([(sg*(x+p[0]),y+p[1],z+p[2]) for p in pts],rs,col,k=k,em=em)
