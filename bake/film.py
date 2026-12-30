# images du film d'ouverture : bandes animees des creatures et ombres des Souverains -> film/
import json,re,io,base64,os,numpy as np,cv2
from PIL import Image,ImageFilter
os.makedirs('../film',exist_ok=True);C={}
for k in range(1,5): s=open(f'../combat/lot{k:02d}.js').read();C.update(json.loads(s[s.index('{'):s.rindex('}')+1]))
A=json.loads(re.search(r'const AND=(.*);',open('../src/animdata.js').read())[1])
for n in(1,4,7,3,6,9,17,44,50,64,71,79,90,91,22): open(f'../film/p{n}.webp','wb').write(base64.b64decode(C[str(n)][0]))
O=Image.new('RGBA',(480*4,480),(0,0,0,0))
for i,n in enumerate((42,54,58,67)):
    q=A[str(n)][0];im=Image.open(io.BytesIO(base64.b64decode(C[str(n)][0]))).convert('RGBA').crop((0,0,q[0],q[1]));z=min(430/q[0],430/q[1]);im=im.resize((int(q[0]*z),int(q[1]*z)),3);a=im.split()[3].filter(ImageFilter.GaussianBlur(5));s=Image.new('RGBA',im.size,(8,6,16,255));s.putalpha(a);O.paste(s,(i*480+240-im.width//2,470-im.height),s)
O.save('../film/ombres.webp',quality=80)
