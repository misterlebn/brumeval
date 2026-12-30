# effets d'attaque de Brumeval, dessines par calcul -> src/fxdata.js
import numpy as np,json,io,base64,math
from PIL import Image
T=json.load(open('fx_tailles.json'));TAU=math.tau
R=dict(feu=['#7a1f10','#d9481a','#ff8a2a','#ffd06a','#fff6d0'],bleu=['#123a7a','#2f78d0','#5fb8f0','#a9e8ff','#f4ffff'],eau=['#123a6a','#2a6fc0','#4fa8e8','#a0e0ff','#f4ffff'],elec=['#7a5a10','#e0a81a','#ffe14a','#fff6a0','#ffffff'],vert=['#1f4a20','#3f8a34','#6fbf4a','#b4e87a','#f4ffd0'],rose=['#7a2a5a','#d0508a','#f48ab8','#ffc4e0','#fff4fa'],glace=['#2a5a8a','#5aa8d8','#9adcf4','#d4f6ff','#ffffff'],terre=['#3f2c1c','#7a5836','#a88254','#d4b484','#f6e6c4'],pierre=['#3a3840','#66646c','#94928e','#c2beb4','#eeeade'],vent=['#5a7a9a','#94b8d0','#c4e0ec','#e8f6fa','#ffffff'],ombre=['#140c24','#38205a','#6a3f9a','#a87ad8','#e8d0ff'],violet=['#3a1450','#7a2f9a','#b060d0','#dca0f4','#fbe8ff'],metal=['#3a4252','#707c92','#a4b0c4','#d6deea','#ffffff'],blanc=['#8a86a0','#c0bcd0','#e6e2f0','#f8f6fc','#ffffff'],or_=['#7a5010','#c98a24','#f2bc3c','#ffe48a','#fffbe0'],gris=['#3a3844','#5e5c6a','#8a8894','#b8b6be','#e4e2e6'],rouge=['#5a1018','#b0242c','#ea4a44','#ff948a','#ffe8e0'])
def hx(h): return [int(h[i:i+2],16) for i in(1,3,5)]
R={k:np.array([hx(c) for c in v],np.uint8) for k,v in R.items()}
_n=np.random.RandomState(7).rand(64,64)
def bruit(x,y):
    xi,yi=np.floor(x).astype(int),np.floor(y).astype(int);fx,fy=x-xi,y-yi;fx=fx*fx*(3-2*fx);fy=fy*fy*(3-2*fy);g=lambda a,b:_n[a%64,b%64]
    return (g(xi,yi)*(1-fx)+g(xi+1,yi)*fx)*(1-fy)+(g(xi,yi+1)*(1-fx)+g(xi+1,yi+1)*fx)*fy
fbm=lambda x,y:bruit(x,y)*.6+bruit(x*2.1+7,y*2.1+3)*.3+bruit(x*4.3+1,y*4.3+9)*.15
def grille(w,h): y,x=np.mgrid[0:h,0:w];return (x+.5-w/2)/(w/2),-(y+.5-h/2)/(h/2)
def seg(x,y,a,b): ax,ay=a;bx,by=b;d=((bx-ax)**2+(by-ay)**2)or 1e-6;q=np.clip(((x-ax)*(bx-ax)+(y-ay)*(by-ay))/d,0,1);return np.hypot(x-ax-q*(bx-ax),y-ay-q*(by-ay)),q
C=lambda v:np.clip(v,0,1)
# chaque dessin rend une intensite : 0 vide, 1 coeur
def etoile(x,y,t,n=6,s=0): r=np.hypot(x,y);a=np.arctan2(y,x)+s;q=np.abs(np.cos(a*n/2))**3;return 1.25-r/((.35+.62*q)*(.35+.65*min(1,t*1.8))+1e-3)-max(0,t-.6)*1.6
def anneau(x,y,t,w=.16): r=np.hypot(x,y);return 1.15-np.abs(r-(.15+.75*t))/(w*(1.2-.6*t))
def boum(x,y,t,s=0):
    r=np.hypot(x,y);a=np.arctan2(y,x);q=.35+.62*min(1,t*1.7);k=fbm(x*3+s+5,y*3+t*2+5);v=1.3-r/(q*(.55+.48*k))-np.maximum(0,r-.80)*7;return v-np.clip(1.25-r/(max(0,t-.45)*1.7+1e-3),0,3)*(t>.45)
def fumee(x,y,t,s=0): r=np.hypot(x,y);k=fbm(x*2.6+s+4,y*2.6-t*1.5+4);return .95-r/(.42+.42*k+.15*t)-t*.45-np.maximum(0,r-.82)*7
def flamme(x,y,t,s=0,W=.62):
    v=(y+1)/2;k=fbm(x*2.4+s+3,y*1.7-t*4+9);w=W*(1-v**1.4)*(.75+.55*k)+.02;return (1.15-np.abs(x+.18*np.sin(v*5+t*TAU+s)*v)/w)*(v<.99)*(1-.35*v)
def jet(x,y,t): u=(x+1)/2;k=fbm(x*3-t*5+20,y*2.5+4);w=(.16+.75*u)*(.6+.6*k);return (1.2-np.abs(y+.1*np.sin(u*9-t*TAU))/w)*(1-.45*u)
def eclair(x,y,t,s=0,ep=.10,vert=1):
    rs=np.random.RandomState(int(s*97+t*50)+1);P=[(0,1)]+[(rs.uniform(-.55,.55),1-2*(i+1)/6) for i in range(5)]+[(rs.uniform(-.2,.2),-1)]
    if not vert:P=[(b,a) for a,b in P]
    d=np.min([seg(x,y,P[i],P[i+1])[0] for i in range(6)],0);i=rs.randint(1,4);e=(P[i][0]+rs.uniform(-.5,.5),P[i][1]-.5);d=np.minimum(d,seg(x,y,P[i],e)[0]*1.7);return 1.15-d/ep
def etinc(x,y,t,s=0,n=7):
    rs=np.random.RandomState(int(s*31)+int(t*20));v=np.full(x.shape,-1.)
    for i in range(n): a=rs.uniform(0,TAU);r0=rs.uniform(.1,.4);r1=r0+rs.uniform(.25,.55);m=(r0+r1)/2;b=a+rs.uniform(-.4,.4);v=np.maximum(v,1.1-np.minimum(seg(x,y,(r0*math.cos(a),r0*math.sin(a)),(m*math.cos(b),m*math.sin(b)))[0],seg(x,y,(m*math.cos(b),m*math.sin(b)),(r1*math.cos(a),r1*math.sin(a)))[0])/.085)
    return v
def boule(x,y,t,s=0): r=np.hypot(x,y);a=np.arctan2(y,x);return (1.3-r/(.72+.10*np.sin(a*5+t*TAU+s)))+.25*np.sin(a*3-r*7+t*TAU)
def bulle(x,y,t,s=0): r=np.hypot(x,y);return np.maximum(1.05-np.abs(r-.84)/.12,np.maximum((1.1-np.hypot(x+.36,y-.40)/.20),.24*(r<.84)))
def plouf(x,y,t,s=0):
    v=np.full(x.shape,-1.)
    for i in range(9): a=math.pi*(i+.5)/9;L=.4+.55*math.sin(t*math.pi*.9+.3);px,py=math.cos(a)*L*(.5+.6*t),-.85+math.sin(a)*1.55*L-1.0*t*t;v=np.maximum(v,1.2-np.hypot(x-px,y-py)/(.24-.10*t));v=np.maximum(v,(1.1-seg(x,y,(math.cos(a)*.25,-.95),(px,py))[0]/(.13*(1-t)+.02)))
    return np.maximum(v,1.1-np.hypot(x/(.5+.45*t),(y+.88)/.12))
def colonne(x,y,t,s=0): k=fbm(x*3+s,y*2-t*5+9);return 1.2-np.abs(x)/(.55+.45*k+.25*(y<-.6))+.25*np.sin(y*9+t*TAU*2)*(np.abs(x)<.5)
def tornade(x,y,t,s=0):
    v=(y+1)/2;w=.18+.74*v;cx=.10*np.sin(v*7+t*TAU);b=np.sin((v*7-t*2-.35*(x-cx)/w)*TAU*.7);return np.where(np.abs(x-cx)<w,.62+.55*b-np.abs(x-cx)/w*.25,-1)
def tourb(x,y,t,s=0): r=np.hypot(x,y);a=np.arctan2(y,x);return np.where(r<.96,.45+.7*np.cos(a*2+r*7-t*TAU),-1)-np.maximum(0,r-.75)*2
def feuille(x,y,t,s=0,fin=.42): a=t*TAU+s;u=x*math.cos(a)+y*math.sin(a);v=-x*math.sin(a)+y*math.cos(a);w=fin*(1-u*u)*1.25;o=1.15-np.abs(v)/(w+1e-3);return np.where(np.abs(u)<.98,np.where(np.abs(v)<.07,.95,o*.75),-1)
def fouet(x,y,t,s=0): P=[(-.95+1.9*i/9*min(1,t*1.5+.2),.55*math.sin(i*.75+t*5)*(1-.4*i/9)) for i in range(10)];return 1.15-np.min([seg(x,y,P[i],P[i+1])[0]/(.16-.010*i) for i in range(9)],0)
def tige(x,y,t,s=0): h=-1+1.85*min(1,t*1.3+.15);v=1.1-seg(x,y,(0,-1),(.12*math.sin(t*4),h))[0]/.16;[None for _ in()];l=[(sg,q) for q in(.35,.65,.9) for sg in(1,-1) if q<t*1.3+.2];return np.maximum.reduce([v]+[1.1-np.hypot((x-sg*.42)/.42,(y-(-1+1.85*q*min(1,t*1.3+.15)))/.17) for sg,q in l])
def pics(x,y,t,s=0,n=3):
    v=np.full(x.shape,-1.)
    for i in range(n): c=-.7+1.4*i/max(1,n-1) if n>1 else 0;h=(1.7-.45*abs(i-(n-1)/2))*min(1,t*2+.25);w=.9/n+.10;q=(y+1)/h;v=np.maximum(v,np.where((q>0)&(q<1),1.2-np.abs(x-c)/(w*(1-q)+1e-3)*.95+.3*(x-c>0),-1))
    return v
def cristal(x,y,t,s=0): q=np.abs(x)*1.35+np.abs(y);b=.35+.65*min(1,t*2.2);v=1.2-q/b;return v+np.where(x>0,.25,0)*(v>0)-np.maximum(0,t-.7)*1.8
def flocon(x,y,t,s=0): r=np.hypot(x,y);a=np.arctan2(y,x)+t*.9;k=np.abs(np.sin(a*3));q=np.abs(((a/TAU*6)%1)-.5);d=np.minimum(r*k*.9,np.abs(r-.55)*.8+k*.25*r);return np.where(r<.95,1.15-d/.12,-1)
def roc(x,y,t,s=0): a=np.arctan2(y,x)+t*TAU+s;r=np.hypot(x,y);b=.76+.12*np.cos(a*3+1)+.09*np.cos(a*5+s);return np.where(r<b,.55+.5*(-x*.5+y*.75)+.3*(fbm(x*3+s+3,y*3+5)-.5),-1)
def griffes(x,y,t,s=0,n=3):
    v=np.full(x.shape,-1.);p=min(1,t*1.5+.25)
    for i in range(n):
        o=(-.55+1.1*i/(n-1)) if n>1 else 0;q=np.clip((1-y)/2,0,1);cx=o+.45*(q-.5)*-1+.10*np.sin(q*3);w=.13*np.sin(np.pi*np.clip(q/p,0,1))+.001;v=np.maximum(v,np.where(q<p,1.2-np.abs(x-cx)/w,-1))
    return v-max(0,t-.75)*1.5
def coupe(x,y,t,s=0): a=(np.arctan2(y,x)+s)%TAU;r=np.hypot(x,y);p=(.25+.75*min(1,t*1.4))*2.6;q=np.clip(a/p,0,1);w=.26*np.sin(np.pi*q)+.001;return np.where(a<p,1.2-np.abs(r-.74)/w,-1)-max(0,t-.75)*1.4
def croix(x,y,t,s=0): p=min(1,t*1.6+.2);v=np.maximum(np.where((x+y+1.9)/3.8<p,1.2-np.abs(x-y)/(.24*(1.05-np.abs(x+y)/2)),-1),np.where((y-x+1.9)/3.8<p,1.2-np.abs(x+y)/(.24*(1.05-np.abs(x-y)/2)),-1));return v-max(0,t-.7)*1.6
def poing(x,y,t,s=0): v=1.2-np.maximum(np.abs(x)/.70,np.abs(y+.05)/.62);l=(np.abs(((x+.7)/1.4*4)%1-.5)>.42)&(y>.05)&(np.abs(x)<.66);return np.where(v>0,np.where(l,.12,.45+.45*y+.2),-1)
def pied(x,y,t,s=0): a=1.15-np.maximum(np.abs(x+.25)/.42,np.abs(y-.3)/.7);b=1.15-np.maximum(np.abs(x-.1)/.8,np.abs(y+.62)/.32);v=np.maximum(a,b);return np.where(v>0,.45+.4*y+.2*(-x),-1)
def patte(x,y,t,s=0): v=1.2-np.hypot(x/.50,(y+.35)/.42);return np.maximum.reduce([v]+[1.2-np.hypot((x-a)/.20,(y-b)/.26) for a,b in((-.66,.12),(-.24,.55),(.24,.55),(.66,.12))])
def onde(x,y,t,s=0): return 1.15-np.abs((x+.35)-.55*np.cos(y*1.45))/.30-np.maximum(0,np.abs(y)-.85)*3
def crocs(x,y,t,s=0):
    o=.95*(1-min(1,t*1.6));f=lambda yy:np.where((yy>0)&(yy<.85),1.15-np.abs(((x+1)*2.5)%1-.5)*2/(1-yy/.9+1e-3),-1);return np.maximum(f(.92+o*.3-y+.0),f(.92+o*.3+y))
def dents(x,y,t,s=0,haut=1): q=(1-haut*y)/2;return np.where(q<.95,1.15-np.abs(((x+1)*3.5)%1-.5)*2/(1-q+1e-3),-1)
def crane(x,y,t,s=0): b=.08*math.sin(t*TAU);v=1.25-np.hypot(x/.8,(y-.25-b)/.62);q=np.where(y<.1,1.15-np.abs(x+.16*np.sin(y*6+t*TAU))/(.62*(y+1.05)+.02),-1);v=np.maximum(v,q);e=np.minimum(np.hypot((np.abs(x)-.32)/.18,(y-.28-b)/.22),np.hypot(x/.24,(y+.12-b)/.14));return np.where((v>0)&(e<1),.04,v*.8)
def coeur(x,y,t,s=0): b=.85+.12*math.sin(t*TAU);X,Y=x/b*1.15,y/b*1.15+.1;q=(X*X+Y*Y-.62)**3-X*X*Y**3*1.6;return np.where(q<0,.72+.35*(y-x)*.5,-1)
def lune(x,y,t,s=0): r=np.hypot(x,y);k=np.hypot(x-.38,y-.18);return np.where((r<.92)&(k>.72),.55+.5*(1-r),-1)
def note(x,y,t,s=0): b=.10*math.sin(t*TAU);v=1.2-np.hypot((x+.34)/.34,(y+.62-b)/.26);v=np.maximum(v,1.15-seg(x,y,(-.06,-.58+b),(-.06,.78+b))[0]/.13);return np.maximum(v,1.15-seg(x,y,(-.06,.78+b),(.56,.36+b))[0]/.17)
def points(x,y,t,s=0,n=9,haut=1):
    rs=np.random.RandomState(int(s*13)+3);v=np.full(x.shape,-1.)
    for i in range(n): px=rs.uniform(-.8,.8);py=((rs.uniform(-1,1)+haut*t*1.4+1)%2)-1;q=rs.uniform(.10,.20);v=np.maximum(v,1.2-np.hypot(x-px-.1*math.sin(t*6+i),y-py)/q)
    return v
def scint(x,y,t,s=0,n=5):
    rs=np.random.RandomState(int(s*13)+5);v=np.full(x.shape,-1.)
    for i in range(n): px,py=rs.uniform(-.7,.7,2);q=.42*abs(math.sin(t*math.pi+i*1.1))+.05;dx,dy=np.abs(x-px),np.abs(y-py);v=np.maximum(v,1.15-(dx**.5+dy**.5)**2/q)
    return v
def spirale(x,y,t,s=0): r=np.hypot(x,y);a=np.arctan2(y,x);return np.where(r<.95,1.1-np.abs(((a/TAU+r*1.6-t)%1)-.5)*2/.62,-1)
def pof(x,y,t,s=0): v=np.full(x.shape,-1.);[None for _ in()];q=.25+.6*t;return np.maximum.reduce([1.2-np.hypot(x-q*math.cos(i*TAU/7),y-q*math.sin(i*TAU/7))/(.34*(1-t)+.08) for i in range(7)])
def comete(x,y,t,s=0): u=(x+1)/2;return np.where(np.abs(y)<1,1.2-np.abs(y)/(.12+.75*u**1.6),-1)*(u>.04)*(1.1-.25*(1-u))
def crois(x,y,t,s=0): return 1.15-np.abs(x-.5+y*y*1.1)/.42-np.maximum(0,np.abs(y)-.92)*4
def fus(x,y,t,s=0): q=(1-y)/2;return 1.2-np.abs(x)/(.62*np.sin(np.pi*np.clip(q,0,1)**.6)+.02)+.2*np.sin(q*12-t*TAU)
def mur(x,y,t,s=0): q=np.maximum(np.abs(x),np.abs(y));b=min(1,t*1.8+.2);g=(np.abs(((x*2.0+(np.floor(y*3)%2)*.5)%1)-.5)>.42)|(np.abs(((y*3)%1)-.5)>.43);return np.where(q<b*.97,np.where((q>b*.86)|g,.95,.30+.25*((x+y+t*2)%1>.8)),-1)-max(0,t-.8)*2
def vagueL(x,y,t,s=0): return 1.1-np.abs(y-.35*np.sin(x*4+t*TAU))/.26
def cible(x,y,t,s=0): r=np.hypot(x,y/1.0);return np.maximum(1.1-np.abs(r-.85)/.10,np.maximum(1.1-np.abs(r-.5)/.08,1.1-r/.14))
def bloc(x,y,t,s=0): q=np.maximum(np.abs(x)*.92+np.abs(y)*.25,np.abs(y)*.92+np.abs(x)*.25);return np.where(q<.9,.35+.35*(y-x)*.6+.4*(np.abs((x*1.3+y*.8)%.7-.35)<.05),-1)
def toile(x,y,t,s=0): r=np.hypot(x,y);a=np.arctan2(y,x);k=np.abs(((a/TAU*8)%1)-.5);q=r*(1+.10*np.cos(a*8));return np.where(r<.96,np.maximum(1.1-(.5-k)*r*7,1.1-np.abs((q*3.6)%1-.5)/.16),-1)
def fleche(x,y,t,s=0): v=1.15-np.maximum(np.abs(y)/.26,np.abs(x+.3)/.62);h=np.where((x>.15)&(x<.98),1.15-np.abs(y)/(1.02*(.98-x)/.83+1e-3),-1);return np.maximum(v,h)
def larme(x,y,t,s=0): q=(1-y)/2;return 1.2-np.abs(x)/(.85*np.clip(q,0,1)**1.3*(q<.75)+.85*np.sqrt(np.clip(1-((q-.72)/.28)**2,0,1))*(q>=.72)+.02)
def dodo(x,y,t,s=0): v=np.minimum.reduce([seg(x,y,(-.6,.7),(.6,.7))[0],seg(x,y,(.6,.7),(-.6,-.7))[0],seg(x,y,(-.6,-.7),(.6,-.7))[0]]);return 1.2-v/.24
def epee(x,y,t,s=0): v=np.where((y>-.45)&(y<.98),1.15-np.abs(x)/(.42*np.clip((.98-y)/.25,0,1)+.01),-1);v=np.maximum(v,1.15-np.maximum(np.abs(x)/.85,np.abs(y+.5)/.06));return np.maximum(v,1.15-np.maximum(np.abs(x)/.18,np.abs(y+.75)/.22))
def trou(x,y,t,s=0): r=np.hypot(x,y);a=np.arctan2(y,x);return np.where(r<.95,np.where(r<.45,.05,.35+.6*np.cos(a*3+r*9-t*TAU)*.6+.2),-1)
def draco(x,y,t,s=0): v=flamme(-y*.9,x*.95,t,2,.55);return np.maximum(v,1.2-np.hypot((x+.45)/.42,y/.40))
def oiseau(x,y,t,s=0): b=np.hypot(x/.16,(y+.05)/.60);w=1.15-np.abs(y-.55*np.abs(x)**.6+.15)/(.30*(1-np.abs(x))+.02);return np.maximum(np.maximum(1.2-b,np.where(np.abs(x)<.97,w,-1)),1.15-np.hypot(x/.12,(y-.62)/.16))
def sceau(x,y,t,s=0): r=np.hypot(x,y);a=np.arctan2(y,x)+t;v=np.maximum(1.1-np.abs(r-.88)/.06,1.1-np.abs(r-.66)/.045);q=np.abs(np.cos(a*2.5));return np.maximum(v,np.where(r<.66,1.05-np.abs(r-.62*(.42/(np.abs(((a/TAU*5)%1)-.5)*1.1+.42)))/.07,-1))
F={}
def d(noms,fn,ramp,**k): [F.__setitem__(n,(fn,ramp,k)) for n in noms.split()]
d('choc',etoile,'or_',n=8);d('etoiles',scint,'or_');d('coupe arc',coupe,'blanc',s=2.2);d('griffes',griffes,'blanc');d('poing frappe',poing,'terre');d('patte',patte,'terre');d('pied',pied,'terre');d('onde',onde,'blanc');d('hyper',boum,'or_');d('expl',boum,'feu',s=2);d('fumee',fumee,'gris')
d('flammes feusol',flamme,'feu');d('jetfeu',jet,'feu');d('braise',flamme,'feu',s=4,W=.75);d('cercle',anneau,'feu',w=.22);d('boum',boum,'feu',s=5);d('gerbe',plouf,'feu');d('feubleu',flamme,'bleu',s=1);d('blast',boum,'feu',s=9);d('lave',flamme,'feu',s=7,W=.8);d('colere',flamme,'rouge',s=3)
d('boule_e',boule,'eau');d('trombe',tornade,'eau');d('jeteau colonne',colonne,'eau');d('eclat_e plouf',plouf,'eau');d('bulle',bulle,'eau');d('goutte larmes',larme,'eau');d('tourb',tourb,'eau')
d('choc_l arcs segm etinc',etinc,'elec');d('boule_l',boule,'elec');d('fin_l',etoile,'elec',n=9);d('orage',fumee,'gris',s=3);d('etin_i',etinc,'vert',n=6)
d('feuille',feuille,'vert');d('petale',feuille,'rose',fin=.6);d('fouet',fouet,'vert');d('pousse racine',tige,'vert');d('boule_p',boule,'vert');d('fin_p',etoile,'vert',n=7);d('tornf',tornade,'vert');d('eclat_p',pof,'vert');d('tornp',tornade,'rose');d('eclat_r',pof,'rose')
d('neige',flocon,'glace');d('cristal',cristal,'glace');d('pic',pics,'glace',n=1);d('bloc',bloc,'glace');d('aurore',colonne,'glace',s=4);d('souffle',fumee,'glace',s=6);d('grelon',roc,'glace')
d('roc caillou',roc,'pierre');d('boue',pof,'terre');d('eclat_s',roc,'terre');d('terre',plouf,'terre');d('poussiere',fumee,'terre');d('picroc',pics,'pierre',n=1)
d('vent',coupe,'vent',s=.6);d('tornade',tornade,'vent');d('lame',coupe,'vent',s=1.2);d('nuage',fumee,'vent',s=8)
d('ombre',fumee,'ombre',s=2);d('fin_o',boum,'ombre',s=3);d('spectre',crane,'ombre');d('griffe_o',griffes,'ombre');d('brume',fumee,'violet',s=5);d('nuit',scint,'ombre',n=2);d('trou',trou,'ombre');d('mains',patte,'ombre');d('aura',anneau,'ombre',w=.3)
d('draco',draco,'violet');d('boule_d',boule,'violet');d('anneau_d',anneau,'violet');d('griffe_d',griffes,'violet');d('cri',anneau,'blanc',w=.10)
d('anneau',anneau,'rose');d('psycho',spirale,'rose');d('sphere',boule,'rose');d('cercles',cible,'rose');d('fleche',fleche,'rouge')
d('croix',croix,'blanc');d('croix_v',croix,'vert');d('toile',toile,'blanc');d('bulle_p',bulle,'violet');d('poison coule',points,'violet',haut=-1);d('nuage_p',fumee,'violet',s=11);d('smog',fumee,'gris',s=12);d('ordure',roc,'violet')
d('crocs',crocs,'blanc');d('croc_h',dents,'blanc');d('croc_b',dents,'blanc',haut=-1);d('metal',pof,'metal');d('epee',epee,'metal');d('eclair_m',eclair,'metal',ep=.08)
d('coeur',coeur,'rose');d('fee',scint,'rose');d('lune',lune,'or_');d('soin',scint,'vert');d('abri',boule,'bleu');d('mur',mur,'glace');d('miroir',mur,'rose');d('note',note,'or_');d('dodo',dodo,'blanc');d('poudre',points,'or_',haut=-1);d('fige',etinc,'elec',n=3)
for q,r in(('f','feu'),('p','vert'),('v','violet'),('e','bleu')): d('spir_'+q,spirale,r);d('pof_'+q,pof,r);d('comete_'+q,comete,r);d('crois_'+q,crois,r);d('fus_'+q,fus,r);d('etin_'+q,scint,r,n=3)
d('l_expl l_boum',boum,'feu',s=1);d('l_lum',etoile,'or_',n=14);d('l_glace',pics,'glace',n=5);d('l_terre',plouf,'terre');d('l_elec',etinc,'elec',n=12);d('l_foudre',eclair,'elec',ep=.09);d('l_nuit',boum,'ombre',s=6);d('l_trou',trou,'ombre');d('l_vent',tornade,'vent');d('l_tox',fumee,'violet',s=9);d('l_bulles',points,'eau',n=12);d('l_soin',scint,'vert',n=9);d('l_lame',croix,'metal');d('l_coupe',coupe,'blanc',s=1.6);d('l_feu',flamme,'feu',s=2,W=.8);d('l_oiseau',oiseau,'or_');d('l_sceau',sceau,'violet');d('l_fumee',fumee,'gris',s=14);d('l_mete',draco,'feu');d('l_eau',plouf,'eau');d('l_colf',colonne,'feu',s=2)
if __name__=='__main__':
    OUT={}
    for q in('px','lz'):
        L=[]
        for n,(k,w,h) in T[q].items():
            fn,ramp,kw=F[n];x,y=grille(w,h);r=R[ramp]
            for i in range(k):
                t=(i+.5)/k if k>1 else .4;v=fn(x,y,t,**kw);v=np.asarray(v,float);im=np.zeros((h,w,4),np.uint8);m=v>.04;lv=np.clip((v*5).astype(int),0,4);im[m]=np.column_stack([r[lv[m]],np.full(m.sum(),255)]);L.append((n,i,im))
        L.sort(key=lambda a:-a[2].shape[0]);W=1024;x=y=hl=0;P=[]
        for n,i,im in L:
            h,w=im.shape[:2]
            if x+w+1>W:x=0;y+=hl+1;hl=0
            P.append((n,i,x,y,im));x+=w+1;hl=max(hl,h)
        A=np.zeros((y+hl+1,W,4),np.uint8);fr={n:[None]*k for n,(k,_,_) in T[q].items()}
        for n,i,x,y,im in P: h,w=im.shape[:2];A[y:y+h,x:x+w]=im;fr[n][i]=[x,y,w,h,0,0]
        b=io.BytesIO();Image.fromarray(A).save(b,'WEBP',lossless=True,quality=100,method=5);OUT[q]=dict(w=W,h=A.shape[0],src='data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode(),fr=fr);Image.alpha_composite(Image.new('RGBA',(W,A.shape[0]),(60,74,66,255)),Image.fromarray(A)).save(f'/tmp/fx_{q}.png')
    js='/* effets d attaque de Brumeval, calcules par bake/effets.py : [x,y,largeur,hauteur,decalage x,decalage y] */\nconst FXA='+json.dumps(OUT,separators=(',',':'))+';\n';open('../src/fxdata.js','w').write(js);print(len(js)//1000,'Ko',OUT['px']['h'],OUT['lz']['h'],[n for q in T for n in T[q] if n not in F])
