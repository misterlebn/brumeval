# fabrique src/planches.js (petites planches + mesures des grandes) et combat/lotNN.js
import sys,io,base64,json,os,colorsys,numpy as np
from PIL import Image
from multiprocessing import Pool
from pix import *;import outils;from ordre import ORDRE,FN
W=.0215
def b64(a,al=True):
    b=io.BytesIO();Image.fromarray(a).save(b,'WEBP',lossless=True,quality=100,method=6,exact=False);return base64.b64encode(b.getvalue()).decode()
def boite(L):
    m=np.any([x[...,3]>0 for x in L],0);y=np.where(m.any(1))[0];x=np.where(m.any(0))[0];return x[0],y[0],x[-1]+1,y[-1]+1
DH=[.36,.52,.64,.80,.28,.44,.90]
def rare(p,i):   # couleur rare : on tourne la teinte, les gris prennent une legere teinte
    o=[]
    for c in p:
        h,l,s=colorsys.rgb_to_hls(*[v/255 for v in c])
        if s<.14 and .16<l<.93: s=.24;h=(DH[i%7]+.1)%1
        else: h=(h+DH[i%7])%1
        r=colorsys.hls_to_rgb(h,l,min(1,s*1.04));o.append([round(v*255) for v in r])
    return np.array(o,np.uint8)
def recol(im,i):
    m=im[...,3]>0;px=im[m][:,:3];u,inv=np.unique(px,axis=0,return_inverse=True);n=rare(u,i);o=im.copy();o[m,:3]=n[inv.ravel()];return o,u,n
def un(a):
    i,n=a;fn,e,cy=FN[n]
    # petites planches
    S=int(np.ceil(2*e/W/4)*4);outils.REPOS[0]=0
    sc=[(ang,fn(p)) for ang in(0,-90,90,180) for p in(0,.25,.5,.75)];P=pixels(rendre(n,sc,S*4,e,cy),4,24)
    x0,y0,x1,y1=boite(P);k=int(np.ceil((max(x1-x0,y1-y0)+2)/4)*4);cx=(x0+x1)//2;N=np.zeros((16,k,k,4),np.uint8)
    for j in range(16):
        c=P[j][y0:y1,x0:x1];ox=(k-c.shape[1])//2;N[j,k-1-c.shape[0]:k-1,ox:ox+c.shape[1]]=c
    sh=np.zeros((4*k,4*k,4),np.uint8)
    for j in range(16): sh[j//4*k:j//4*k+k,j%4*k:j%4*k+k]=N[j]
    f=boite([N[0]]);h=(y1-y0)*W;g=1.32 if h<.85 else 1.18 if h<1.3 else 1.08 if h<1.8 else 1.
    foot=k-1
    PM=[k,foot,int(f[0]),int(f[1]),int(f[2]-f[0]),int(f[3]-f[1]),round(W*g,5)]
    s2,_,_=recol(sh,i);PS=[b64(sh),b64(s2)]
    # grandes planches de combat
    outils.REPOS[0]=1;hw=(x1-x0)*W;hh=(y1-y0)*W;dens=min(150/max(hw,.1),150/hh,44/hh+38);AN=[];CB=[]
    S=int(np.ceil(2*e*dens/4)*4);NF=8
    for ang in(-34,148):
        sc=[(ang,fn(p/NF)) for p in range(NF)];P=pixels(rendre(n+'c',sc,S*4,e,cy),4,30,.5)
        # images identiques regroupees
        x0,y0,x1,y1=boite(P);w,hB=x1-x0,y1-y0;uniq=[];seq=[]
        for j in range(NF):
            c=P[j][y0:y1,x0:x1];q=next((q for q,u in enumerate(uniq) if (u==c).all()),None)
            if q is None: uniq.append(c);q=len(uniq)-1
            seq+=[q,120]
        cols=4;r=(len(uniq)+cols-1)//cols;I=np.zeros((r*hB,cols*w,4),np.uint8)
        for q,u in enumerate(uniq): I[q//cols*hB:q//cols*hB+hB,q%cols*w:q%cols*w+w]=u
        _,u,v=recol(I,i);AN.append([int(w),int(hB),cols,len(uniq),seq,{str(int(a[0])<<16|int(a[1])<<8|int(a[2])):int(b[0])<<16|int(b[1])<<8|int(b[2]) for a,b in zip(u,v)}]);CB.append(b64(I))
    return i+1,n,PM,PS,AN,CB
if __name__=='__main__':
    with Pool(2) as p: R=p.map(un,list(enumerate(ORDRE)),chunksize=2)
    os.makedirs('../src',exist_ok=True);os.makedirs('../combat',exist_ok=True)
    J=lambda x:json.dumps(x,separators=(',',':'))
    open('../src/sheets.js','w').write('/* petites planches des Echos, fabriquees par bake/cuire.py */\nconst PM='+J({str(r[0]):r[2] for r in R})+';\nconst PS='+J({str(r[0]):r[3] for r in R}).replace('],"','],\n"')+';\n')
    open('../src/animdata.js','w').write('/* mesures des grandes planches animees, fabriquees par bake/cuire.py */\nconst AND='+J({str(r[0]):r[4] for r in R})+';\n')
    for f in os.listdir('../combat'): os.remove('../combat/'+f)
    for k in range((len(R)+24)//25): open(f'../combat/lot{k+1:02d}.js','w').write(f'cbLot({k+1},'+J({str(r[0]):r[5] for r in R[k*25:k*25+25]})+');\n')
    for f in('../src/sheets.js','../src/animdata.js'): print(f,os.path.getsize(f)//1000,'Ko')
    print('combat',sum(os.path.getsize('../combat/'+f) for f in os.listdir('../combat'))//1000,'Ko');print([(r[1],r[4][0][:2]) for r in R if max(r[4][0][:2]+r[4][1][:2])>156])
