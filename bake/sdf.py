import subprocess, numpy as np, math, os
from PIL import Image
def hexc(h):
    h=h.lstrip('#');h=h if len(h)==6 else ''.join(c*2 for c in h);return tuple((int(h[i:i+2],16)/255)**1.0 for i in (0,2,4))
class M:
    def __init__(s): s.p=[]
    def _add(s,t,paint,c,sz,rot,k,col,em,fur,fs,fst,b=(0,0,0),r2=0):
        s.p.append([t,paint,*c,*sz,*rot,k,*(hexc(col) if isinstance(col,str) else col),em,fur,fs,fst,*b,r2])
    def e(s,c,r,col,k=.06,rot=(0,0,0),em=0,fur=0,fs=14,fst=.35,sym=False,paint=0,t=0,r2=0):
        if not isinstance(r,(tuple,list)): r=(r,r,r)
        s._add(t,paint,c,r,rot,k,col,em,fur,fs,fst,r2=r2)
        if sym: s._add(t,paint,(-c[0],c[1],c[2]),r,(rot[0],-rot[1],-rot[2]),k,col,em,fur,fs,fst,r2=r2)
    def cap(s,a,b,r1,r2,col,k=.05,em=0,fur=0,fs=14,fst=.35,sym=False,paint=0):
        s._add(1,paint,a,(r1,0,0),(0,0,0),k,col,em,fur,fs,fst,b,r2)
        if sym: s._add(1,paint,(-a[0],a[1],a[2]),(r1,0,0),(0,0,0),k,col,em,fur,fs,fst,(-b[0],b[1],b[2]),r2)
    def box(s,c,h,col,r=.03,k=.02,rot=(0,0,0),**kw): s.e(c,h,col,k,rot,t=2,r2=r,**kw)
    def tor(s,c,R,r,col,k=.02,rot=(0,0,0),**kw): s.e(c,(R,r,0),col,k,rot,t=3,**kw)
    def pt(s,c,r,col,k=.03,rot=(0,0,0),**kw): s.e(c,r,col,k,rot,paint=1,**kw)
    def path(s,pts,rs,col,**kw):
        for i in range(len(pts)-1): s.cap(pts[i],pts[i+1],rs[i],rs[i+1],col,**kw)
    def eye(s,c,r,col='#1c1410',iris=None,hl=.36,rot=(0,0,0),sy=1.15):
        # oeil brillant, symetrique
        for sg in (1,-1):
            x,y,z=c;x*=sg
            s.e((x,y,z),(r,r*sy,r*.7),col,k=0,rot=(rot[0],rot[1]*sg,rot[2]*sg))
            if iris: s.e((x,y-r*.28,z+r*.28),(r*.68,r*.62,r*.5),iris,k=.004,em=.25)
            s.e((x-r*.28,y+r*.42,z+r*.55),r*hl,'#ffffff',k=0,em=.9)
            s.e((x+r*.3,y-r*.45,z+r*.5),r*hl*.5,'#dfeaff',k=0,em=.6)
VIEWS=[0,45,90,135,180]
def render(name,fn,S=192,SS=2,ext=.75,cy=.6,pitch=14,frames=4,views=VIEWS,out='../out'):
    n=len(views)*frames;t=[f'{S} {SS} {n} {ext} {cy} {pitch}']
    for v in views:
        for fr in range(frames):
            m=fn(fr/frames);t.append(f'{-v} {len(m.p)}');t+= [' '.join(('%d'%x if i<2 else '%.5f'%x) for i,x in enumerate(p)) for p in m.p]
    raw=f'/tmp/{name}.raw';r=subprocess.run(['./bake',raw],input='\n'.join(t),text=True);assert r.returncode==0,r.returncode
    a=np.fromfile(raw,np.uint8).reshape(n,S,S,8);os.remove(raw)
    W=np.zeros((len(views)*S,frames*S,8),np.uint8);W[...,4]=128;W[...,5]=128
    for i in range(n): W[(i//frames)*S:(i//frames+1)*S,(i%frames)*S:(i%frames+1)*S]=a[i]
    np.save(f'{out}/{name}.npy',W);return W
def preview(W,path,bg=(96,120,80)):
    a=W[...,3:4]/255.;n=W[...,4:7]/127.5-1;n[...,2]=np.sqrt(np.clip(1-n[...,0]**2-n[...,1]**2,0,1));L=np.array([.5,.7,.55]);L/=np.linalg.norm(L)
    d=np.clip((n*L).sum(-1,keepdims=True)*.6+.4,0,1);em=W[...,6:7]/255.
    c=W[...,:3]/255.*(d*np.array([1.15,1.08,.95])+.28*np.array([.8,.9,1.1]))*1.05;c=c*(1-em)+W[...,:3]/255.*1.3*em
    o=c*a+np.array(bg)/255.*(1-a);Image.fromarray((np.clip(o,0,1)*255).astype(np.uint8)).save(path)
