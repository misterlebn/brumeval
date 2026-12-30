# icones d'objets, sculptees puis pixelisees -> src/icones.js
from outils import *;from pix import *;import objets as O,io,base64,json
def m0(f): m=M();f(m);return m
def baie(m,c,l,g='#4a8a3a',n=1):
    P=[(0,0)] if n==1 else [(-.10,-.02),(.10,.0),(0,.12)] if n==3 else [(.10*C_(i*TAU/6),.10*S_(i*TAU/6)) for i in range(6)]+[(0,0)]
    r=.17 if n==1 else .11 if n==3 else .075
    for i,(x,y) in enumerate(P): m.e((x,.20+y,.02*(i%2)),(r,r*.98,r),c,k=.004);m.pt((x-r*.4,.20+y+r*.45,r*.85),(r*.25,r*.25,r*.3),l,k=.004,em=.7)
    feuille(m,(0,.35,0),(.15,.46,.02),.05,g);feuille(m,(0,.35,0),(-.13,.44,.02),.045,g);m.path([(0,.34,0),(.01,.42,0)],[.016,.012],'#6b4a2c',k=.004)
def pierre(m,c,l,em=.35):
    for a,h,r in((0,.40,.10),(.9,.30,.075),(-.8,.32,.08),(1.7,.20,.055),(-1.7,.22,.06)): cristal(m,(.09*S_(a),.06,0),(.09*S_(a)+.14*S_(a),.06+h,.02),r,c if abs(a)<1 else l,em)
    m.e((0,.06,0),(.20,.05,.13),'#6a6470',k=.02)
def fiole(m,c,bou='#8a5a34'): m.e((0,.17,0),(.155,.145,.155),c,k=.02,em=.25);m.cap((0,.28,0),(0,.38,0),.055,.055,'#dfe9ee',k=.02);m.cap((0,.40,0),(0,.44,0),.065,.055,bou,k=.002);m.pt((-.07,.22,.12),(.03,.05,.04),'#fff',k=.006,em=.8);m.tor((0,.30,0),.062,.013,'#d9b25a',k=.001,rot=(90,0,0))
def et(m,c,l,n=5,R=.22):
    for i in range(n): a=math.pi/2+TAU*i/n;m.path([(0,.24,0),(R*C_(a),.24+R*S_(a),0)],[.10,.012],c,k=.02,em=.45)
    m.pt((0,.26,.09),(.05,.05,.03),l,k=.01,em=1)
def fil(m): 
    for i in range(5): m.tor((0,.14+.055*i,0),.135-.012*abs(i-2),.032,('#e8b0f0','#c98af0')[i%2],k=.004,rot=(82,0,8*(-1)**i))
    m.cap((0,.06,0),(0,.44,0),.045,.045,'#9a6c42',k=.002);m.e((0,.06,0),(.12,.03,.12),'#9a6c42',k=.004);m.e((0,.43,0),(.12,.03,.12),'#9a6c42',k=.004)
def anneau(m,c,g): m.tor((0,.20,0),.15,.034,c,k=.003,rot=(8,0,0));cristal(m,(0,.34,.0),(0,.47,.0),.06,g,.6);m.e((0,.355,0),(.05,.03,.04),c,k=.004)
def plume(m,c,l): m.path([(-.12,.04,0),(0,.24,0),(.13,.46,0)],[.014,.012,.006],'#f3ead2',k=.002);m.path([(-.06,.13,0),(.02,.27,0),(.13,.46,0)],[.05,.085,.012],c,k=.01);m.pt((.02,.24,.07),(.02,.14,.04),l,k=.01)
def dent(m,c): m.path([(-.10,.40,0),(.03,.28,0),(.08,.06,0)],[.10,.085,.010],c,k=.02);m.e((-.12,.42,0),(.10,.055,.08),'#7a5a44',k=.006)
def ecaille(m,c,l): m.path([(0,.42,0),(0,.24,0),(0,.05,0)],[.10,.17,.03],c,k=.03);[m.tor((0,.30-.07*i,.10),.10-.02*i,.012,l,k=.004,rot=(20,0,0)) for i in range(3)]
def tissu(m,c,l): m.box((0,.22,0),(.18,.15,.03),c,r=.02,k=.01,fur=.02,fs=12);[m.cap((-.15,.13+.09*i,.045),(.15,.13+.09*i,.045),.010,.010,l,k=.001) for i in range(3)]
def boite(m,c,l): m.box((0,.20,0),(.17,.13,.12),c,r=.02,k=.004);m.box((0,.30,0),(.18,.03,.13),l,r=.01,k=.002);m.box((0,.24,.125),(.035,.045,.01),'#f0cf6a',r=.006,k=.001)
def rouleau(m,c): m.cap((-.17,.22,0),(.17,.22,0),.085,.085,'#f1e2be',k=.002);m.tor((0,.22,0),.09,.022,c,k=.001,rot=(0,90,0));[m.cap((sg*.17,.22,0),(sg*.21,.22,0),.10,.10,'#a8743c',k=.002) for sg in(1,-1)]
I=dict(ball=lambda m:0,baie=lambda m:baie(m,'#3f78d8','#bfe0ff'),sitrus=lambda m:baie(m,'#f0c23c','#fff2b0'),framby=lambda m:baie(m,'#d9386a','#ffc0d0',n=7),nanab=lambda m:baie(m,'#e88a3c','#ffe0b0',n=3),
 etoile=lambda m:et(m,'#a9c8ff','#ffffff',6),noig=lambda m:(m.e((0,.20,0),(.15,.17,.15),'#c98a4a',k=.004),m.e((0,.32,0),(.17,.075,.17),'#7a5230',k=.004,fur=.012,fs=30,fst=1),m.cap((0,.38,0),(.02,.45,0),.018,.014,'#5a3a22',k=.004),m.pt((-.06,.24,.13),(.03,.05,.03),'#ffe0b0',k=.006,em=.5)),
 herbe=lambda m:[feuille(m,(0,.05,0),(.20*S_(a),.05+.38*C_(a*.8),.02),.05,('#3f8a4a','#6fc06a')[i%2]) for i,a in enumerate((-1.2,-.6,0,.6,1.2))],
 eclat=lambda m:et(m,'#ffd84a','#ffffff'),rubis=lambda m:(cristal(m,(0,.22,0),(0,.46,0),.15,'#e0365a',.35),cristal(m,(0,.24,0),(0,.02,0),.15,'#a81f44',.35)),poussiere=lambda m:[m.e((x,y,z),r,c,k=.004,em=.9) for x,y,z,r,c in((-.10,.10,0,.06,'#d8b4ff'),(.09,.14,.02,.05,'#ffe08a'),(0,.24,0,.07,'#a9e6ff'),(.14,.32,0,.035,'#ffd0ea'),(-.13,.32,0,.04,'#ffe08a'),(.02,.42,0,.03,'#fff'))],
 potion=lambda m:fiole(m,'#e05a7a'),rappel=lambda m:(et(m,'#ffe07a','#fff',4,.24),m.tor((0,.24,0),.20,.018,'#e8a03c',k=.001)),bonbon=lambda m:(m.e((0,.22,0),(.13,.12,.12),'#8a6af0',k=.004),m.tor((0,.22,0),.10,.03,'#d8ccff',k=.004,rot=(0,0,0)),[m.path([(sg*.12,.22,0),(sg*.24,.22,0)],[.03,.09],'#b9a6ff',k=.01) for sg in(1,-1)]),
 fer=lambda m:[m.box((x,y,z),(.12,.045,.06),c,r=.012,k=.002,rot=(0,8*i,0)) for i,(x,y,z,c) in enumerate(((-.09,.08,0,'#8a93a6'),(.10,.08,.03,'#747d90'),(0,.18,0,'#a4aec0')))],
 feu=lambda m:pierre(m,'#f0622a','#ffb04a',.5),eau=lambda m:pierre(m,'#3a86e0','#8fd4ff',.5),foudre=lambda m:pierre(m,'#f2c62a','#fff09a',.6),plante=lambda m:pierre(m,'#4fa84a','#a4e07a',.4),lune=lambda m:pierre(m,'#8a94c8','#d9e0ff',.5),soleil=lambda m:pierre(m,'#f29a3c','#ffe49a',.6),glace=lambda m:pierre(m,'#8fdcf2','#e6fbff',.5),nuit=lambda m:pierre(m,'#5a3f9a','#a88ae0',.4),aube=lambda m:pierre(m,'#f08ab8','#ffd0e4',.5),roche=lambda m:pierre(m,'#8a7a68','#c2b094',0),
 pecl=lambda m:pierre(m,'#c98af0','#f2d8ff',.6),fil=fil,electr=lambda m:boite(m,'#3a4a78','#ffe14a'),magmar=lambda m:boite(m,'#7a2f22','#ff9a3c'),protec=lambda m:ecaille(m,'#8a93a6','#dfe6f0'),amelio=lambda m:rouleau(m,'#3f8ad0'),cd=lambda m:rouleau(m,'#8a4ac8'),metal=lambda m:ecaille(m,'#b4bccc','#ffffff'),draco=lambda m:ecaille(m,'#6a7ad0','#c9d2ff'),belec=lambda m:et(m,'#ffe14a','#fff',8),tissu=lambda m:tissu(m,'#6a4a8a','#d9b0f0'),dento=lambda m:dent(m,'#dff1f0'),ecailo=lambda m:ecaille(m,'#4ab0c0','#d9fbff'),griffe=lambda m:dent(m,'#4a4a58'),croc=lambda m:dent(m,'#f3ead2'),
 obsi=lambda m:pierre(m,'#2a2436','#5a4a78',.1),tourbe=lambda m:m.box((0,.18,0),(.18,.11,.12),'#5a4030',r=.03,k=.01,fur=.03,fs=16),
 poudre=lambda m:(m.e((0,.10,0),(.20,.07,.15),'#e8c86a',k=.02,fur=.02,fs=30,fst=1),m.e((0,.17,0),(.11,.07,.09),'#ffe7a0',k=.03,fur=.02,fs=30,fst=1)),morceau=lambda m:et(m,'#ff9ac0','#fff',5,.18),pepite=lambda m:(m.e((-.03,.18,0),(.16,.12,.12),'#f0c23c',k=.01,fur=.02,fs=8),m.e((.09,.24,.02),(.10,.09,.09),'#ffe07a',k=.02),m.pt((-.06,.24,.10),(.03,.03,.03),'#fff',k=.004,em=.9)),maxi=lambda m:champi(m,0,.05,0,.21,.22,'#d9453c','#f3e8d0','#fff2e0'),comete=lambda m:(m.e((.06,.17,0),(.11,.11,.10),'#8fb8ff',k=.01,em=.4),m.path([(.04,.20,0),(-.08,.34,0),(-.20,.46,0)],[.09,.05,.008],'#dfe9ff',k=.02,em=.7)),
 medaille=lambda m:anneau(m,'#e8b83c','#ff6a8a'))
I['super']=I['hyper']=I['master']=I['ball']
G4=dict(ball=('#c9803c','#8a4f24','#fff0d0',None),super=('#c3cede','#7f8ea8','#ffffff','#6fb0e8'),hyper=('#f0c23c','#a8741c','#fffbe0','#e0455a'),master=('#b9a0f0','#6a4fc0','#ffffff','#fff0a0'))
def une(k):
    if k in G4: m=O.grelot(*G4[k]);e,cy=.27,.245
    else: m=m0(I[k]);e,cy=.29,.25
    P=pixels(rendre('i_'+k,[(0,m)],176,e,cy,10),4,24,.55)[0];b=io.BytesIO();Image.fromarray(P).resize((88,88),0).save(b,'WEBP',lossless=True,quality=100,method=5);return k,P,'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
if __name__=='__main__':
    L=[une(k) for k in I];planche([p for _,p,_ in L],14).save('/tmp/ic.png')
    m=O.oeuf('#f4ead2','#8fc0a8','#fff');P=pixels(rendre('i_oeuf',[(0,m)],256,.32,.285,8),4,24,.55)[0];b=io.BytesIO();Image.fromarray(P).resize((128,128),0).save(b,'WEBP',lossless=True,quality=100);U='data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
    open('../src/icones.js','w').write('/* icones d objets, fabriquees par bake/icones.py */\nObject.assign(IT,'+json.dumps({k:u for k,_,u in L},separators=(',',':'))+');\n')
    s=open('../src/oeufdata.js').read().split('const OEUI')[0];open('../src/oeufdata.js','w').write(s+'const OEUI="'+U+'";\n');print(len(L))
    # objets tenus
    def coq(m): [m.path([(0,.08,0),(.20*S_(a),.10+.32*C_(a),0)],[.02,.055],('#f2b8a0','#fbe3d2')[i%2],k=.006) for i,a in enumerate((-1.1,-.66,-.22,.22,.66,1.1))];m.e((0,.09,0),(.08,.05,.05),'#e09a80',k=.01)
    H=dict(restes=lambda m:[m.e((x,y,z),r,c,k=.01,fur=.02,fs=26,fst=1) for x,y,z,r,c in((-.10,.10,0,.09,'#d9a45a'),(.10,.12,.02,.11,'#e8c07a'),(0,.23,0,.08,'#c98a42'),(.16,.27,0,.04,'#e8c07a'),(-.16,.24,0,.035,'#d9a45a'))],orbe=lambda m:(m.e((0,.24,0),.18,'#e0483c',k=.004,em=.3),m.e((-.06,.31,.12),.05,'#ffd9b0',k=.02,em=.9)),vgriffe=lambda m:dent(m,'#f0d9a0'),grelotc=coq,ceinture=lambda m:(m.tor((0,.24,0),.16,.045,'#d9453c',k=.004,rot=(70,0,0)),m.path([(.10,.14,.10),(.20,.05,.12)],[.045,.05],'#b8322e',k=.004)),bandeau=lambda m:(m.tor((0,.25,0),.17,.05,'#f0ece2',k=.004,rot=(70,0,0)),m.path([(-.12,.16,.08),(-.20,.04,.1)],[.04,.045],'#d9d2c4',k=.004)),casque=lambda m:(m.e((0,.20,0),(.19,.17,.17),'#8a93a6',k=.004),m.tor((0,.14,0),.19,.025,'#5a6072',k=.003,rot=(86,0,0)),[m.path([(x,y,0),(x*1.7,y+.13,0)],[.04,.006],'#dfe6f0',k=.003) for x,y in((-.12,.28),(0,.33),(.12,.28))]),evoluroc=lambda m:pierre(m,'#6f8f5a','#b9d49a',.2),piece=lambda m:(m.e((0,.24,0),(.17,.17,.03),'#e8b83c',k=.004),m.tor((0,.24,.03),.13,.014,'#a8741c',k=.002),m.e((0,.24,.04),(.04,.07,.01),'#a8741c',k=.002)),oeuf=lambda m:(m.e((0,.24,0),(.14,.19,.14),'#f6d25a',k=.004,em=.15),m.pt((-.05,.31,.10),(.03,.05,.04),'#fff',k=.006,em=.8)),lum=lambda m:baie(m,'#8fe0b0','#f0fff4'),b_feu=lambda m:(m.e((0,.16,0),(.16,.11,.12),'#33262c',k=.01,fur=.02,fs=10),flamme(m,0,.24,.03,.13,ph=.2)),b_eau=lambda m:fiole(m,'#3a86e0'),b_plante=lambda m:(m.path([(0,.08,0),(0,.24,0),(0,.36,0)],[.06,.13,.02],'#e8c23c',k=.02),feuille(m,(0,.34,0),(.13,.45,0),.05,'#5fae5a')),b_elec=lambda m:(m.path([(-.13,.40,0),(-.14,.20,0),(0,.09,0),(.14,.20,0),(.13,.40,0)],[.05]*5,'#d9453c',k=.01),[m.box((sg*.133,.40,0),(.052,.045,.052),'#dfe6f0',r=.01,k=.002) for sg in(1,-1)]),b_glace=lambda m:pierre(m,'#a9ecff','#ffffff',.6),b_fee=lambda m:(cristal(m,(0,.10,0),(0,.45,0),.14,'#f4c0e0',.5),cristal(m,(.08,.10,.02),(.17,.34,.02),.08,'#c0e0ff',.5)),b_normal=lambda m:(m.tor((0,.26,0),.15,.030,'#8a5a34',k=.003,rot=(60,0,0)),m.e((0,.12,.10),.055,'#e8b83c',k=.003)),b_dragon=lambda m:fiole(m,'#a9b0e8'),b_roche=lambda m:(m.e((0,.18,0),(.19,.13,.14),'#8b8a86',k=.004,fur=.012,fs=10),m.e((.03,.29,0),(.10,.06,.09),'#a8a49a',k=.004)),b_spectre=lambda m:(m.cap((0,.08,0),(0,.28,0),.05,.05,'#2a2238',k=.004),flamme(m,0,.33,0,.11,'#8a5af0','#e8d8ff',.2)))
    def une2(k): m=m0(H[k]);P=pixels(rendre('i_'+k,[(0,m)],176,.29,.25,10),4,24,.55)[0];b=io.BytesIO();Image.fromarray(P).resize((88,88),0).save(b,'WEBP',lossless=True,quality=100,method=5);return k,P,'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
    L2=[une2(k) for k in H];planche([p for _,p,_ in L2],11).save('/tmp/ic2.png')
    open('../src/icones.js','a').write('const ICOBJ='+json.dumps({k:u for k,_,u in L2},separators=(',',':'))+';\n')
    open('oeuf_img.js','w').write('const OEUI="'+U+'";\n');import subprocess as sp;sp.run(['python3','../outils/donnees.py'])
