import json,io,base64,re,sys,numpy as np,cv2
from PIL import Image
from multiprocessing import Pool
from pix import *;from persos import perso;from troupe import T;import objets as O,outils
A={}
def enc(im,**k): b=io.BytesIO();im.save(b,'WEBP',method=6,**k);return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
exec(open('planches.py').read())
E_,CY,PI=.8384,.735,8
def b64(a): b=io.BytesIO();Image.fromarray(a).save(b,'WEBP',lossless=True,quality=100,method=6);return base64.b64encode(b.getvalue()).decode()
def planch(L,r,c): S=L[0].shape[0];o=np.zeros((r*S,c*S,4),np.uint8);[o.__setitem__((slice(j//c*S,j//c*S+S),slice(j%c*S,j%c*S+S)),L[j]) for j in range(r*c)];return o
def un(a):
    q,k=a
    if q=='s':
        kw=dict(T[k.replace('_run','')]);kw['course']=1 if k.endswith('_run') else 0
        P=pixels(rendre('s_'+k,[(g,perso(p,**kw)) for g in(0,-90,90,180) for p in(0,.25,.5,.75)],256,E_,CY,PI),4,24,.6);return q,k,planch(list(P),4,4)
    if q=='f':
        P=pixels(rendre('f_'+k,[(-18,perso(0,marche=False,**{'pose':1 if T[k].get('prop') in(None,'grelot') else 0,**T[k]}))],672,E_*1.02,CY+.03,7),4,34,.5)[0]
        m=P[...,3]>0;y=np.where(m.any(1))[0];x=np.where(m.any(0))[0];c=P[y[0]:y[-1]+1,x[0]:x[-1]+1];return q,k,[int(c.shape[1]),int(c.shape[0]),b64(c)]
    if q=='d':
        P=pixels(rendre('d_'+k,[(158,perso(0,marche=False,lance=u,**T[k])) for u in range(5)],320,.60,.94,6),4,30,.5);return q,k,b64(planch(list(P),1,5))
if __name__=='__main__':
    T['h_m']=T['hero'];S=list(T);JO=[k for k in T if k.startswith('o_') or k in('hero','h_f','h_m','r_m','r_f')]
    import pickle,os
    if os.path.exists('/tmp/R_p.pkl') and '-n' not in sys.argv: R=pickle.load(open('/tmp/R_p.pkl','rb'))
    else:
     with Pool(2) as p: R=p.map(un,[('s',k) for k in S]+[('s',k+'_run') for k in JO]+[('f',k) for k in T]+[('d',k) for k in JO],chunksize=4)
     pickle.dump(R,open('/tmp/R_p.pkl','wb'))
    F={};D={}
    for q,k,v in R:
        if q=='s': sheet({'hero_run':'herorun'}.get(k,k),Image.fromarray(v),'h')
        elif q=='f': F[k]=v
        else: D[k]=v
    def obj(k,fn,S,nf=1,wpp=.0262,ang=0,cy=None,pitch=16):
        e=S*wpp/2;P=pixels(rendre('o_'+k,[(ang,fn(i/4) if nf>1 else fn()) for i in range(nf)],S*4,e,cy or e*.86,pitch),4,24,.55);sheet(k,Image.fromarray(planch(list(P),1,nf)),'h',rows=1,cols=nf)
    obj('ball',lambda:O.grelot('#c9803c','#8a4f24','#fff0d0',None),24);obj('ball2',lambda:O.grelot('#c3cede','#7f8ea8','#ffffff','#6fb0e8'),24);obj('ball3',lambda:O.grelot('#f0c23c','#a8741c','#fffbe0','#e0455a'),24);obj('ball4',lambda:O.grelot('#b9a0f0','#6a4fc0','#ffffff','#fff0a0'),24)
    obj('d_trophee',O.trophee,96,4);obj('d_piano',O.piano,96,4,.0205,-14);obj('d_citrouille',lambda ph:O.citrouille(),64,4);obj('d_gateau',O.gateau,64,4)
    for k,c in dict(rose='#f29ab8',rouge='#e0483c',bleu='#5f8fe6',jaune='#f2c83c').items(): obj('d_fl_'+k,lambda ph,c=c:O.fleurs(c,'#fff2b0' if c!='#f2c83c' else '#c9762a'),32,4)
    for k,(a,b,f) in dict(pl_baie=('#4a8a3a','#6fb04a','#3f6fd0'),pl_framby=('#3f7a3f','#62a052','#d9385a'),pl_nanab=('#5a8a2f','#86b03f','#f0c83c'),pl_noig=('#6a7a3a','#92a04a','#8a5a30'),pl_herbe=('#2f8a6a','#4fc090',None),pl_etoile=('#4a6a9a','#7aa0d0','#fff0a0')).items(): obj(k,lambda a=a,b=b,f=f:O.plant(a,b,f),32);A[k]['v']=1
    e=32*.0262
    P=pixels(rendre('roc',[(i*90,O.rocher()) for i in range(4)],128,.42,.36,14),4,24,.55);sheet('rocher',Image.fromarray(planch([P[i] for i in range(4) for _ in range(4)],4,4)),'h')
    obj('oeuf',lambda:O.oeuf('#f4ead2','#8fc0a8','#fff'),32)
    js='/* habitants et objets de Brumeval, fabriques par bake/cuire_p.py */\nObject.assign(ASSETS,'+json.dumps(A,separators=(',',':')).replace('},"','},\n"')+');\n';open('../src/sprites2.js','w').write(js)
    open('../src/dresdata.js','w').write('/* grands portraits en pied et dos du joueur, fabriques par bake/cuire_p.py */\nconst DRF='+json.dumps(F,separators=(',',':'))+';\nconst DRD='+json.dumps(D,separators=(',',':'))+';\n');print(len(A),len(js)//1000,'Ko')
    L=[np.array(Image.open(io.BytesIO(base64.b64decode(F[k][2]))).convert('RGBA')) for k in list(F)];planche(L,20,z=1).save('/tmp/f.png')
    L=[np.array(Image.open(io.BytesIO(base64.b64decode(A[k]['a'].split(',')[1]))).convert('RGBA')) for k in A if k[:2] in('ba','d_','pl','ro','oe')]+[np.array(Image.open(io.BytesIO(base64.b64decode(D[k]))).convert('RGBA')) for k in('hero','h_f','o_or')];planche(L,5,z=1).save('/tmp/o.png')
