# rendu en pixels des creatures et des personnages de Brumeval : on sculpte (sdf.py), on eclaire, puis on reduit et on cerne
import numpy as np,subprocess,os
from PIL import Image
from sdf import M
LUM=np.array([-.45,.72,.55]);LUM=LUM/np.linalg.norm(LUM)
def rendre(nom,scenes,S,ext,cy,pitch=12):
    n=len(scenes);t=[f'{S} 1 {n} {ext} {cy} {pitch}']
    for ang,m in scenes:
        t.append(f'{-ang} {len(m.p)}');t+=[' '.join(('%d'%x if i<2 else '%.5f'%x) for i,x in enumerate(p)) for p in m.p]
    raw=f'/tmp/{nom}_{os.getpid()}.raw';r=subprocess.run(['./bake',raw],input='\n'.join(t),text=True);assert r.returncode==0,(nom,r.returncode)
    a=np.fromfile(raw,np.uint8).reshape(n,S,S,8).copy();os.remove(raw);return a
def lit(W):
    a=W[...,3]/255.;n=W[...,4:7]/127.5-1;n[...,2]=np.sqrt(np.clip(1-n[...,0]**2-n[...,1]**2,0,1))
    d=np.clip((n*LUM).sum(-1),-1,1);em=W[...,6:7]/255.
    # quatre paliers de lumiere, bords adoucis
    e=np.clip((d+.25)/1.15,0,1);p=e*4;f=np.floor(p);q=np.clip((p-f-.5)*3.2+.5,0,1);e=(f+q)/4
    c=W[...,:3]/255.;o=np.array([.50,.47,.66]);h=np.array([1.16,1.12,1.02]);L=o+(h-o)*e[...,None]
    rim=np.clip(1-n[...,2],0,1)**3*.10
    v=c*L+rim[...,None]*np.array([.7,.8,1.]);v=v*(1-em)+np.clip(c*1.12+.03,0,1)*em
    return np.clip(v,0,1),a
def reduire(c,a,k,net=.55):
    n,h,w=a.shape;H,L=h//k,w//k
    A=a.reshape(n,H,k,L,k).mean((2,4));P=(c*a[...,None]).reshape(n,H,k,L,k,3).mean((2,4))/np.maximum(A,1e-3)[...,None]
    i=k//2;C=(c[:,i-1::k,i-1::k]+c[:,i::k,i-1::k]+c[:,i-1::k,i::k]+c[:,i::k,i::k])/4;ca=(a[:,i-1::k,i-1::k]+a[:,i::k,i::k])/2
    m=ca[...,None]>.95;return np.where(m,P*(1-net)+C*net,P),A>.48
def palette(px,ncol):
    im=Image.fromarray(px.reshape(1,-1,3));q=im.quantize(ncol,method=0,dither=0,kmeans=2);p=np.array(q.getpalette()[:ncol*3]).reshape(-1,3);return p,np.asarray(q)[0]
def cerner(o,m,force=.34):
    n,H,L=m.shape;d=np.zeros_like(m)
    for dy,dx in((0,1),(1,0),(0,-1),(-1,0)):d|=np.roll(m,(dy,dx),(1,2))
    e=d&~m;s=np.zeros((n,H,L,3));k=np.zeros((n,H,L,1))
    for dy in(-1,0,1):
        for dx in(-1,0,1):q=np.roll(m,(dy,dx),(1,2))[...,None];s+=np.roll(o,(dy,dx),(1,2))[...,:3]*q;k+=q
    v=s/np.maximum(k,1)*force;v=(v//22*22+np.array([8,6,14]));return e,np.clip(v,0,255).astype(np.uint8)
def pixels(W,k,ncol=22,net=.55):
    c,a=lit(W.astype(np.float32));c,m=reduire(c,a,k,net);m[:,:1]=m[:,-1:]=0;m[:,:,:1]=m[:,:,-1:]=0
    px=(np.clip(c**.94*1.03,0,1)*255).astype(np.uint8);p,i=palette(px[m],ncol);o=np.zeros(px.shape[:3]+(4,),np.uint8);o[m]=np.column_stack([p[i],np.full(len(i),255)])
    e,v=cerner(o.astype(np.float32),m);o[e]=np.column_stack([v[e],np.full(e.sum(),255)]);return o
def planche(L,cols,fond=(104,126,92),z=2,cell=None):
    n=len(L);H=max(x.shape[0] for x in L);w=max(x.shape[1] for x in L);r=(n+cols-1)//cols;I=Image.new('RGB',(cols*(w*z+4),r*(H*z+4)),fond)
    for i,x in enumerate(L):
        q=Image.fromarray(x).resize((x.shape[1]*z,x.shape[0]*z),0);I.paste(q,((i%cols)*(w*z+4)+(w-x.shape[1])*z//2,(i//cols)*(H*z+4)+(H-x.shape[0])*z),q)
    return I
