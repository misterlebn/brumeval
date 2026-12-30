# V00.11 : ombres floues des petits sprites, pour le film d'ouverture -> src/ombres.js (ajoute la planche « om » aux effets)
import re,base64,io,cv2,numpy as np
from PIL import Image
t=open('../src/sheets.js',encoding='utf8').read();N=(86,42,54,58,67,90,91);C=96;Z=np.zeros((C*6,C*10),np.float32);fr={}
for i,n in enumerate(N):
    im=Image.open(io.BytesIO(base64.b64decode(re.search(r'"%d":\["([^"]+)"'%n,t)[1]))).convert('RGBA')
    for r in(0,1):       # 0 : de face, 1 : de profil, tourne vers la gauche
        L=[]
        for f in range(4):
            w=im.width//4;a=np.array(im.crop((f*w,r*w,f*w+w,r*w+w)))[...,3];a=(a>127).astype(np.uint8)*255
            q=np.zeros((C,C),np.float32);q[14:78+4,14:82]=cv2.resize(a,(68,68),interpolation=cv2.INTER_NEAREST)/255.
            q=cv2.GaussianBlur(q,(0,0),2.2)*.72+cv2.GaussianBlur(q,(0,0),4.6)*.28
            y=(i//5*2+r)*C;x=(i*4+f)
            X=(x%10)*C;Y=(x//10*2+r)*C
            Z[Y:Y+C,X:X+C]=np.clip(q*1.12,0,1);L.append([X,Y,C,C,0,0])
        fr['o%d_%d'%(n,r)]=L
print(Z.shape,len(fr))
im=np.zeros(Z.shape+(4,),np.uint8);im[...,:3]=(26,20,34);im[...,3]=(Z*255).astype(np.uint8)
b=io.BytesIO();Image.fromarray(im).save(b,'WEBP',quality=80,alpha_quality=80,method=6,exact=True)
import json
open('../src/ombres.js','w').write('/* planche fabriquee par bake/ombres.py : silhouettes floues */\nFXA.om='+json.dumps(dict(w=Z.shape[1],h=Z.shape[0],src='data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode(),fr=fr),separators=(',',':'))+';\n');print(len(b.getvalue()))
Image.alpha_composite(Image.new('RGBA',(Z.shape[1],Z.shape[0]),(112,136,104,255)),Image.fromarray(im)).save('/tmp/omb.png')
