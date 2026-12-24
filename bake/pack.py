import numpy as np, cv2, base64, json, io, glob, os
from PIL import Image
import creatures, humans, props
def bleed(rgb,a):
    m=(a>40).astype(np.float32);acc=rgb.astype(np.float32)*m[...,None];w=m.copy();out=rgb.astype(np.float32).copy();done=m.copy()
    for k in(3,9,27,81):
        ca=cv2.blur(acc,(k,k));cw=cv2.blur(w,(k,k));z=(done==0)&(cw>1e-4);out[z]=ca[z]/cw[z][:,None];done[z]=1
    return np.clip(out,0,255).astype(np.uint8)
def enc(im,q,**k): b=io.BytesIO();im.save(b,'WEBP',quality=q,method=6,**k);return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
A={}
def add(n,ext,cy,pitch,frames,views,kind,qa=80,qn=74,name=None):
    W=np.load(f'../out/{n}.npy');S=W.shape[1]//frames;a=W[...,3];rgb=bleed(W[...,:3],a);nr=bleed(W[...,4:7],a);nr[...,2][a<=40]=0
    A[name or n]=dict(a=enc(Image.fromarray(np.dstack([rgb,a])),qa,alpha_quality=80,exact=True),n=enc(Image.fromarray(nr),qn),ext=ext,cy=cy,pitch=pitch,f=frames,v=views,k=kind,S=S)
for n,(f,e,c) in creatures.SPEC.items(): add(n,e,c,14,4,5,'c')
add('hero',.86,.80,14,8,5,'h')
for n in humans.NPC: add(n,.92,.86,14,1,5,'h')
for n,(f,S,e,c) in props.P.items(): add(n,e,c,20,1,1,'p')
T=dict(chene1=(1.75,1.6),chene2=(1.75,1.6),erable1=(1.75,1.6),erable2=(1.75,1.6),sombre=(1.75,1.6),bouleau=(1.75,1.6),sapin1=(1.9,1.8),sapin2=(1.9,1.8),sapin3=(1.9,1.8),saule=(1.75,1.5),buisson=(.88,.6),baies=(.88,.6),buisson2=(.88,.6),fougere=(.8,.42),roseau=(.9,.78))
for n,(e,c) in T.items(): add(n,e,c,0,1,1,'t',74,66)
for t in('herbe','terre','sable','roche','litiere','neige','bruit','bati'):
    A['t_'+t]=dict(a='data:image/webp;base64,'+base64.b64encode(open(f'../out/t_{t}.webp','rb').read()).decode())
js='const ASSETS='+json.dumps(A,separators=(',',':')).replace('},"','},\n"')+';\n';open('../src/assets.js','w').write(js);print(len(js)/1e6,'Mo',len(A))
