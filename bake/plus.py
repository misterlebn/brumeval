from plants import *
import plants
def palm(name,seed):
    plants.rg=rg=np.random.default_rng(seed);sp=[limb([(-.35,-.05,0),(-.22,.8,0),(.02,1.7,0),(.18,2.45,0)],[.15,.11,.09,.08],'#8a6b48',.35,1500)]
    top=np.array([.18,2.45,0]);c0=np.array(hexc('#2f6a2c'));c1=np.array(hexc('#a8cf56'))
    for i in range(17):
        a=i/17*TAU+rg.random()*.2;l=1.15+.3*rg.random();dx,dz=math.cos(a),math.sin(a);up=.35+.35*rg.random()
        for j in range(46):
            s=j/45;x=top[0]+dx*l*s;y=top[1]+up*s*1.5-1.35*s*s*l;z=dz*l*s*.8;w=.30*math.sin(math.pi*min(1,s*.8+.18))
            for sg in(1,-1):
                c=(c0+(c1-c0)*(s*.5+.45*rg.random()))*(.55+.25*(dz+1));sp.append(pack(np.array([[x+sg*w*.4*abs(dz),y-w*.35,z]]),np.array([[sg*abs(dz)+dx*.7,-.7,0]]),w*.62,.016,nz(np.array([[dx*.4,.75,.5]])),c[None]))
    for k in range(4): 
        q=rg.normal(0,1,(420,3));q=nz(q);q[:,2]=abs(q[:,2]);sp.append(pack(top+[.1*(k-1.5),-.12,.12]+q*.1,q*0+[1,0,0],.02,.02,q,np.array(hexc('#7a4f2c'))*(.7+.5*rg.random((420,1)))))
    return ras(name,sp,448,1.75,1.6)
def dead(name,seed,col):
    plants.rg=rg=np.random.default_rng(seed);sp=[limb([(0,-.05,0),(.08,.7,0),(-.05,1.4,0),(.1,2.1,0),(.05,2.6,0)],[.22,.15,.11,.06,.02],col)]
    for i in range(16):
        y=.9+.11*i;s=(-1)**i*(1.05-.045*i)*(.8+.4*rg.random());a=(s*.45,y+.2+.1*rg.random(),rg.normal(0,.15));b=(s*.8,y+.35+.3*rg.random(),rg.normal(0,.3));e=(s,y+.4+.5*rg.random(),rg.normal(0,.3));sp.append(limb([(0,y,0),a,b,e],[.06,.04,.025,.008],col));sp.append(limb([a,(a[0]+s*.1,a[1]+.45,a[2])],[.025,.006],col))
    return ras(name,sp,448,1.75,1.6)
palm('palmier',3);oak('cerisier',('#a8456e','#d9749c','#f3a5c4','#ffdcea'),8,trunk='#4a342e',wide=1.12,cl=30);dead('mort',5,'#4b4440');bush('algue',4,('#4a2f5c','#7a4a8c','#a878b8'))
