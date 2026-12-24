import numpy as np, subprocess, math, sys
from sdf import *
rg=np.random.default_rng(7)
def nz(a): return a/np.maximum(np.linalg.norm(a,axis=-1,keepdims=True),1e-6)
def ras(name,sp,S,ext,cy,SS=2):
    sp=np.concatenate(sp).astype(np.float32);sp.tofile('/tmp/sp.bin')
    o=subprocess.run(['./splat',str(S),str(SS),str(ext),str(cy),str(len(sp)),'/tmp/sp.bin'],capture_output=True).stdout
    W=np.frombuffer(o,np.uint8).reshape(S,S,8).copy();W[W[...,3]==0,4:6]=128;np.save(f'../out/{name}.npy',W);preview(W,f'/tmp/p_{name}.png');return W
def pack(p,u,L,W,n,c,em=0):
    N=len(p);b=lambda v:np.broadcast_to(np.asarray(v,float).reshape(-1,1) if np.ndim(v)<2 else v,(N,1 if np.ndim(v)<2 else np.shape(v)[1]))
    return np.hstack([p,u,b(L),b(W),n,c,b(em)])
def limb(P,R,col,rough=.25,dens=900):
    P=np.array(P,float);R=np.array(R,float);out=[]
    for i in range(len(P)-1):
        d=P[i+1]-P[i];l=np.linalg.norm(d);n=max(60,int(dens*l*(R[i]+R[i+1])*3/.3*.35));t=rg.random(n)[:,None];a=rg.random(n)*TAU
        ax=d/l;s=nz(np.cross(ax,[0,0,1.]) if abs(ax[2])<.9 else np.cross(ax,[1.,0,0]));q=np.cross(s,ax);r=(R[i]+(R[i+1]-R[i])*t);nn=np.cos(a)[:,None]*s+np.sin(a)[:,None]*q;nn[nn[:,2]<-.2]*=-1
        p=P[i]+d*t+nn*r;v=.55+.6*rg.random(n)[:,None]*(.6+.4*np.sin(a*9)[:,None]);out.append(pack(p,np.broadcast_to(ax,(n,3))+rg.normal(0,.12,(n,3)),r[:,0]*.55+.02,r[:,0]*.13+.008,nz(nn+rg.normal(0,rough,(n,3))),np.array(hexc(col))*v))
    return np.concatenate(out)
TAU=math.tau
def crown(cl,cols,L,Wd,dens,cc,cr,droop=.3,flat=.35,hang=0):
    out=[];cols=np.array([hexc(c) for c in cols]);cc=np.array(cc);cr=np.array(cr)
    for (x,y,z,r) in cl:
        n=int(dens*r*r);d=nz(rg.normal(0,1,(n,3)));rr=r*(1-.45*rg.random(n)[:,None]**2.2);p=np.array([x,y,z])+d*rr*[1,.8,1]
        k=(p-cc)/cr;kr=np.linalg.norm(k,axis=1);nn=nz(d*.75+nz(k)*.55+rg.normal(0,.28,(n,3))+[0,.12,0]);nn[:,2]=np.abs(nn[:,2])*.9+.05
        ao=np.clip((kr-.35)/.6,0,1)*.45+.55*np.clip((rr[:,0]/r-.55)/.45,0,1);ao=ao*(.62+.38*np.clip(d[:,1]*.6+.55,0,1));f=rg.random(n);idx=np.clip((f*.65+.35*np.clip(d[:,1]*.5+.5,0,1))*(len(cols)-1),0,len(cols)-1.001);i=idx.astype(int);t=(idx-i)[:,None]
        c=(cols[i]*(1-t)+cols[i+1]*t)*(.34+.78*ao[:,None])*(.88+.24*rg.random((n,1)))
        a=rg.random(n)*TAU;u=np.stack([np.cos(a),np.sin(a)*(1-hang)-droop-hang*2,rg.normal(0,.5,n)],1)
        out.append(pack(p,u,L*(.75+.5*rg.random(n)),Wd*(.75+.5*rg.random(n)),nz(nn),c))
    return np.concatenate(out)
def blob(cc,cr,n,r0,r1,shell=.7,ymin=-1):
    L=[]
    while len(L)<n:
        d=nz(rg.normal(0,1,3));
        if d[1]<ymin: continue
        q=np.array(cc)+d*np.array(cr)*(shell+(1-shell)*rg.random());L.append((*q,r0+(r1-r0)*rg.random()))
    return L
def oak(name,cols,seed,H=3.1,trunk='#5c4634',wide=1.0,cl=26,S=448):
    global rg;rg=np.random.default_rng(seed);cc=(0,H*.68,0);cr=(1.25*wide,.98,1.1);b=rg.normal(0,.1,4)
    sp=[limb([(0,-.05,0),(b[0]*.6,.5,0),(b[0],1.15,0),(b[1],1.7,0)],[.23,.155,.125,.08],trunk),limb([(-.05,0,.1),(-.3,-.07,.18)],[.12,.03],trunk),limb([(.05,0,.1),(.32,-.07,.12)],[.12,.03],trunk)]
    for sx,y in((.75,1.9),(-.8,1.8),(.35,2.3),(-.3,2.35),(.55,1.55),(-.6,1.5)): sp.append(limb([(b[0],1.0,0),(sx*.5*wide,y*.82,rg.normal(0,.2)),(sx*wide,y,rg.normal(0,.3))],[.09,.06,.03],trunk))
    sp.append(crown(blob(cc,np.array(cr)*.72,cl,.32,.52,.55,-.75)+[(0,H*.68,.1,.6)],cols,.05,.03,5200,cc,cr));return ras(name,sp,S,1.75,1.6)
def birch(name,seed,cols):
    global rg;rg=np.random.default_rng(seed);cc=(0,2.15,0);cr=(.85,1.2,.8);sp=[]
    for x,l in((0,0),(.18,.12)):
        P=[(x*.4,-.05,x),(x+.03,1,x),(x*1.6-.02,2,0),(x*2,2.9,0)];t=limb(P,[.095,.075,.05,.02],'#e9e6dc',.15,1600)
        m=rg.random(len(t))<.1;t[m,11:14]=.13;t[m,3:6]=[1,0,0];t[m,6]=.03;t[m,7]=.011;t[m,0]*=.55;t[m,0]+=.45*(x*1.0+.02);t[m,2]+=.03;sp.append(t)
    for i in range(9): y=1.2+.18*i;s=(-1)**i*(.65-.03*i);sp.append(limb([(.05,y-.2,0),(s*.6,y+.12,.1),(s,y+.05,rg.normal(0,.25))],[.03,.018,.008],'#8d857a'))
    sp.append(crown(blob(cc,(.6,1.0,.55),30,.2,.34,.3),cols,.042,.026,6800,cc,cr,.7,hang=.12));return ras(name,sp,448,1.75,1.6)
def fir(name,seed,cols,H=3.5,w=1.0,snow=0):
    global rg;rg=np.random.default_rng(seed);sp=[limb([(0,-.05,0),(0,H*.5,0),(0,H*.95,0)],[.15,.09,.015],'#4f3a2b')];cols=np.array([hexc(c) for c in cols]);lv=17
    for i in range(lv):
        t=i/(lv-1);y=.42+(H-.5)*t**.92;R=(1.08*(1-t)**.85+.05)*w;nb=int(15-7*t)
        for j in range(nb):
            a=(j+rg.random()*.7)/nb*TAU+i*1.1;l=R*(.82+.32*rg.random());n=int(150*l+22);s=rg.random(n)**.75
            dr=np.array([math.cos(a),0,math.sin(a)]);p=np.outer(s*l,dr);p[:,1]=y-.34*l*s**1.4+.1*s*l;side=np.array([-dr[2],0,dr[0]]);w_=(1-s*.75)*.24*l+.03;q=rg.uniform(-1,1,n);p+=np.outer(q*w_,side);p[:,1]-=np.abs(q)*w_*.35
            ns=nz(dr*.75+np.array([0,.55,0])+rg.normal(0,.22,(n,3)));ns[:,2]=np.abs(ns[:,2])*.8+.06;f=np.clip(s*.8+.35*rg.random(n)-.1,0,.999)*(len(cols)-1);k=f.astype(int);c=cols[k]*(1-(f-k))[:,None]+cols[np.minimum(k+1,len(cols)-1)]*(f-k)[:,None]
            c=c*(.32+.85*np.clip(s*1.1,0,1))[:,None]*(.85+.3*rg.random((n,1)))
            if snow: g=rg.random(n)<snow*np.clip(1.2-np.abs(q),0,1)*(.4+.6*s);c[g]=np.array([.90,.94,1.])*(.8+.2*rg.random((g.sum(),1)))
            u=dr*1.0+np.outer(np.sign(q)*.8,side)+np.array([0,-.35,0]);sp.append(pack(p,u,.075,.013 if not snow else .017,ns,c))
    sp.append(crown([(0,H*.93,0,.1),(0,H*.85,0,.15)],['#2d5631','#467540'] if not snow else ['#467540','#e8f0ff'],.05,.014,9000,(0,H*.8,0),(.2,.4,.2),.6));return ras(name,sp,448,1.9,1.8)
def willow(name,seed):
    global rg;rg=np.random.default_rng(seed);cc=(0,2.15,0);cr=(1.4,1.2,1.1);tr='#5a4c38'
    sp=[limb([(0,-.05,0),(.08,.6,0),(-.04,1.3,0),(.05,1.8,0)],[.26,.18,.15,.1],tr)]
    cols=np.array([hexc(c) for c in('#4f6a2c','#7d9a3e','#a9c052','#c7d670')])
    for i in range(8): a=i/8*TAU;sp.append(limb([(0,1.5,0),(.55*math.cos(a),2.2,.4*math.sin(a)),(1.05*math.cos(a),2.35,.75*math.sin(a))],[.08,.05,.02],tr))
    sp.append(crown(blob((0,2.45,0),(.75,.35,.6),16,.25,.4,.3),('#4f6a2c','#7d9a3e','#a9c052'),.05,.016,5200,cc,cr,.8,hang=.4))
    for i in range(230):
        a=rg.random()*TAU;r=.35+.95*rg.random()**.6;x,z=r*math.cos(a),r*.8*math.sin(a);y0=2.62-.42*r*r+rg.normal(0,.08);l=(1.05+.75*rg.random())*(.55+.45*r);l=min(l,y0-.28);n=int(62*l);s=rg.random(n);sw=rg.normal(0,.09)
        p=np.stack([x*(1+.12*np.sin(s*2.4))+sw*s*s+rg.normal(0,.017,n),y0-s*l,np.full(n,z)],1);nn=nz(np.array([x,.45,z+.5])+rg.normal(0,.3,(n,3)));nn[:,2]=np.abs(nn[:,2])
        f=np.clip(.25+.35*(z/.9+.5)+.3*rg.random(n)+.15*s,0,.999)*3;k=f.astype(int);c=(cols[k]*(1-(f-k))[:,None]+cols[k+1 if k.max()<3 else np.minimum(k+1,3)]*(f-k)[:,None])*(.5+.4*(z+.9)/1.8+.15*rg.random((n,1)))
        sp.append(pack(p,np.stack([rg.normal(0,.35,n),-np.ones(n),np.zeros(n)],1),.055,.0125,nn,c))
    return ras(name,sp,448,1.75,1.5)
def bush(name,seed,cols,berry=None,S=224):
    global rg;rg=np.random.default_rng(seed);cc=(0,.42,0);cr=(.72,.46,.5);sp=[crown(blob(cc,(.42,.24,.3),16,.2,.3,.3)+[(0,.22,0,.32),(.3,.2,.05,.24),(-.32,.2,.05,.24)],cols,.052,.03,6500,cc,cr)]
    if berry:
        for i in range(17):
            a=rg.uniform(-1,1);p=np.array([[a*.55,.42+.3*rg.uniform(-.8,1)*(1-a*a*.6),.62]]);
            for d,cx in(((0,0),1),((.012,.014),1.9)): sp.append(pack(p+[[d[0],d[1],.02*cx]],np.array([[1,0,0.]]),.042 if cx==1 else .013,.042 if cx==1 else .013,np.array([[0,.4,.9]]),np.minimum(np.array([hexc(berry)])*cx,1),.12))
    return ras(name,sp,S,.88,.6)
def fern(name,seed,S=192):
    global rg;rg=np.random.default_rng(seed);sp=[];c0=np.array(hexc('#3f6b2a'));c1=np.array(hexc('#8fb64a'))
    for i in range(19):
        a=rg.random()*TAU;l=.5+.3*rg.random();dx,dz=math.cos(a),math.sin(a)
        for j in range(30):
            s=j/29;x=dx*l*s;y=.05+1.45*l*s-1.15*l*s*s;z=dz*l*s*.7;w=.13*math.sin(math.pi*min(1,s*.85+.12))
            for sg in(1,-1):
                c=(c0+(c1-c0)*(s*.7+.3*rg.random()))*(.6+.25*(dz+1));sp.append(pack(np.array([[x+sg*w*.45*abs(dz)+.0,y+sg*w*.4*abs(dx)*.5,z]]),np.array([[sg*abs(dz)+dx*.5,.35*sg*abs(dx)-.1,0]]),w*.6,.014,nz(np.array([[dx*.4,.7,.55]])),c[None]))
    return ras(name,sp,S,.8,.42)
def reeds(name,seed,S=224):
    global rg;rg=np.random.default_rng(seed);sp=[]
    for i in range(46):
        x=rg.normal(0,.28);z=rg.uniform(-.3,.3);h=.8+.65*rg.random();b=rg.normal(0,.22);n=26;s=np.linspace(0,1,n);p=np.stack([x+b*s*s,s*h,np.full(n,z)],1);c=np.array(hexc('#5d7a35'))*(1-s[:,None])*.75+np.array(hexc('#b6bb62'))*s[:,None];u=np.stack([2*b*s/n,np.full(n,h/n),np.zeros(n)],1);sp.append(pack(p,u,.045,.014*(1.15-s),nz(np.array([[.2*(i%3-1),.4,.8]]))*np.ones((n,1)),c*(.75+.4*rg.random())))
        if i%6==0: s=np.linspace(.86,1.05,8);sp.append(pack(np.stack([x+b*s*s,s*h+.1,np.full(8,z+.05)],1),np.array([[.1*b,1,0]])*np.ones((8,1)),.045,.032,np.array([[0,.2,.95]])*np.ones((8,1)),np.array([hexc('#6b4426')])*(.8+.3*rg.random((8,1)))))
    return ras(name,sp,S,.9,.78)
if __name__=='__main__':
    G=('#2f5223','#4a7a2e','#6f9f3c','#9cc253');oak('chene1',G,3);oak('chene2',('#345a26','#54822f','#7da83f','#b2cc5e'),11,wide=1.08,cl=30)
    oak('erable1',('#7a2f1c','#b8481f','#dd7a2a','#f2b04a'),5,trunk='#4a3a30');oak('erable2',('#8a5a1c','#c78a28','#e6b43c','#f5d873'),21,trunk='#54443a',wide=.95)
    oak('sombre',('#1d3b2a','#2c5a38','#45784a','#6b9a62'),31,trunk='#3b2f28',wide=1.05);birch('bouleau',4,('#5f8a34','#8fb548','#bcd367','#e0e58a'))
    F=('#1c3822','#2d5631','#467540','#7a9f5a');fir('sapin1',2,F);fir('sapin2',9,F,H=3.1,w=1.12);fir('sapin3',5,F,H=3.4,snow=.75);willow('saule',6)
    bush('buisson',3,G);bush('baies',8,('#2f5223','#4a7a2e','#6f9f3c'),'#c8324a');bush('buisson2',5,('#7a4a1c','#b8781f','#dda02a'));fern('fougere',2);reeds('roseau',4)
