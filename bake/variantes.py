# les timbres : un Echo ne ailleurs, avec une autre matiere, d'autres couleurs et d'autres pieces
from outils import *
import creatures as C,best1 as A,best2 as B,best3 as D,best4 as E_
def var(fn,cols,extra=None,sans=(),em={}):
    K=[(hexc(a),hexc(b)) for a,b in cols.items()];X=[hexc(a) for a in sans];EM=[(hexc(a),v) for a,v in em.items()]
    pr=lambda p,c:all(abs(p[12+i]-c[i])<.004 for i in range(3))
    def f(ph):
        m=fn(ph);m.p=[p for p in m.p if not any(pr(p,c) for c in X)]
        for p in m.p:
            for c,v in EM:
                if pr(p,c):p[15]=v
            for a,b in K:
                if pr(p,a):p[12:15]=b;break
        if extra:extra(m,ph)
        return m
    return f
BL='#ffffff';GL='#8fe4fa';GL2='#d8f7ff'
def cr(m,x,y,z,h,r,col=GL,dx=0,dz=0,em=.35): cristal(m,(x,y,z),(x+dx,y+h,z+dz),r,col,em)
# ---- Neiges
def x_truffin(m,ph):
    b=bob(ph);[cr(m,x,.5+b,-.02-.02*i,.17-.02*abs(i-1),.038,GL,x*.3,-.04) for i,x in enumerate((-.09,0,.09))];m.e((0,.36+b,.16),(.21,.16,.10),BL,k=.05,fur=.05,fs=18,fst=.9);cr(m,.06,.30+b,.40,.09,.02,GL2,.05,.05);cr(m,-.06,.30+b,.40,.09,.02,GL2,-.05,.05)
def x_sanglouton(m,ph):
    b=bob(ph)
    for i in range(6): cr(m,(.07 if i%2 else -.07),.92-.05*abs(i-2)+b,.30-.14*i,.34-.04*abs(i-2),.085,GL if i%2 else '#b9f0ff',(.10 if i%2 else -.10),-.08)
    m.e((0,.66+b,.36),(.33,.28,.16),BL,k=.06,fur=.08,fs=12,fst=.9)
def x_cairnou(m,ph):
    b=.02*abs(S_(ph*TAU));cr(m,.0,.90+b,0,.26,.05,GL,.03);cr(m,.07,.86+b,-.02,.17,.035,'#b9f0ff',.08);cr(m,-.07,.85+b,0,.15,.032,GL2,-.08);cr(m,.24,.52+b,-.02,.14,.04,GL,.10);cr(m,-.25,.30+b,-.02,.13,.04,GL,-.09)
def x_cairnivore(m,ph):
    b=bob(ph,.008)
    for x,y,z,h,r in((0,1.05,-.2,.34,.075),(.13,.96,-.24,.26,.06),(-.14,.94,-.18,.24,.06),(.27,.66,-.28,.22,.06),(-.28,.60,-.14,.2,.055)): cr(m,x,y+b,z,h,r,GL if x>=0 else '#b9f0ff',x*.6,-.06)
def x_menhir(m,ph):
    b=bob(ph,.012)
    for sg in(1,-1): cr(m,sg*.36,1.12+b,-.02,.40,.09,GL,sg*.14,-.03);cr(m,sg*.25,1.10+b,-.12,.30,.07,'#b9f0ff',sg*.05,-.08);cr(m,sg*.50,1.02+b,0,.22,.06,GL2,sg*.16)
    cr(m,.02,1.55+b,-.04,.34,.08,GL);cr(m,.14,1.52+b,-.04,.24,.06,'#b9f0ff',.10);cr(m,-.12,1.52+b,-.04,.22,.06,GL2,-.10)
def x_fennec(m,ph):
    b=bob(ph);m.e((0,.36+b,.10),(.17,.11,.12),BL,k=.04,fur=.05,fs=18,fst=.9);cr(m,0,.60+b,.22,.13,.03,'#c9a8ff',0,-.03,.7);[cr(m,sg*.05,.59+b,.21,.09,.022,GL,sg*.05,-.03) for sg in(1,-1)]
def x_renard(m,ph):
    b=bob(ph);m.e((0,.66+b,.26),(.23,.2,.17),BL,k=.05,fur=.09,fs=12,fst=.9)
    for x,h in((0,.22),(.06,.16),(-.06,.16)): cr(m,x,1.05+b,.44,h,.035,GL2,x*1.2,-.05,.5)
    for sg in(1,-1): cr(m,sg*.13,.72+b,-.02,.2,.04,GL,sg*.12,-.10);cr(m,sg*.12,.70+b,-.2,.16,.035,GL,sg*.10,-.09)
# ---- Salines
def x_herbelette(m,ph):
    b=.014*S_(ph*TAU*2)
    for a in range(5): m.e((.075*S_((a-2)*.55),.33+b-.01*abs(a-2),.36+.03*C_((a-2)*.55)),.022,'#ffb8a8' if a%2 else BL,k=.004,em=.15)
    m.path([(0,.42+b,.05),(0,.50+b,-.06),(0,.40+b,-.2)],[.03,.04,.012],'#3fb3b0',k=.01)
def x_fauchelette(m,ph):
    b=bob(ph)
    for y,z,r in((.72,-.66,.045),(.86,-.70,.035),(1.0,-.70,.05),(1.13,-.64,.035),(1.25,-.52,.045),(1.33,-.34,.03)): m.e((.02,y+b,z),r,'#f4ffff',k=.01,em=.25)
    for i in range(3): m.path([(0,.93+b-.10*i,.36-.10*i),(0,1.06+b-.11*i,.26-.12*i),(0,1.04+b-.12*i,.16-.12*i)],[.035,.04,.008],'#2aa7b8',k=.01)
    [m.e((sg*.09,.62+b,.38),.028,'#ffb8a8',k=.004,em=.15) for sg in(1,-1)];m.e((0,.60+b,.43),.034,BL,k=.004,em=.2)
def x_toilune(m,ph):
    b=bob(ph)
    for i in range(7): a=-1.2+.4*i;m.path([(0,.52+b,-.20),(.20*S_(a),.50+b-.10*abs(S_(a)),-.24-.20*C_(a))],[.02,.026],'#ffcfae' if i%2 else '#f2a08c',k=.006)
    m.e((0,.60+b,-.18),.045,'#ffffff',k=.006,em=.3)
def x_arach(m,ph):
    b=bob(ph,.016);y,z=1.05+b,-.42;m.e((0,y,z),(.13,.13,.06),'#ffc23c',k=.004,em=.9)
    for i in range(10): a=i*TAU/10;m.path([(.15*C_(a),y+.15*S_(a),z),(.25*C_(a),y+.25*S_(a),z-.01)],[.03,.006],'#ff9a4a',k=.003,em=.8)
    [m.e((sg*.12,.42+b,.24),.034,'#ffffff',k=.004,em=.25) for sg in(1,-1)]
# ---- Ambre
def x_noisard(m,ph):
    b=bob(ph);flamme(m,.03,.86+b,.02,.13,ph=ph);w=0;flamme(m,0,.74+b,-.36,.17,'#ff8a1e','#ffe07a',ph,.02);[m.e((sg*.10,.76+b,.14),.022,'#fff0b0',k=.003,em=.9) for sg in(1,-1)]
def x_casque(m,ph):
    b=bob(ph)
    for x,z,q in((0,-.55,.26),(.10,-.6,.18),(-.10,-.5,.18)): flamme(m,x,1.14+b,z,q,'#ff8a1e','#ffe07a',ph,.02)
    for i in range(3): flamme(m,0,1.18-.03*i+b,.10-.12*i,.13,'#ff8a1e','#ffe07a',ph,.01)
    flamme(m,.22,1.05+b,.28,.12,ph=ph)
def x_mouettard(m,ph):
    b=bob(ph);[flamme(m,x,.62+b,z,s,ph=ph) for x,z,s in((0,.08,.13),(.04,.03,.09),(-.04,.03,.09))];flamme(m,0,.30+b,-.36,.10,ph=ph)
def x_goelair(m,ph):
    b=.04*S_(ph*TAU);[flamme(m,0,1.0-.03*i+b,.28-.11*i,.15-.02*i,ph=ph) for i in range(3)];[flamme(m,x,.60+b,-.62,.15,ph=ph) for x in(-.18,0,.18)]
def x_viperine(m,ph):
    b=bob(ph,.014);w=S_(ph*TAU)*.05;AM='#ffb02c'
    for x,y,z,h in((w,.64+b,.10,.17),(w+.07,.62+b,.06,.12),(w-.07,.62+b,.06,.12),(.02,.22+b,-.24,.14),(.24,.12,-.2,.13),(-.22,.13,-.22,.13),(-.02,.12,.0,.10)): cr(m,x,y,z,h,.036,AM,(x-w)*.35,-.04,.45)
def x_basiliane(m,ph):
    b=bob(ph,.018);w=S_(ph*TAU)*.06;AM='#ffb02c'
    for i in range(5): a=-1.0+.5*i;cristal(m,(w+.10*S_(a),1.30+.06*C_(a)+b,.14),(w+.36*S_(a),1.30+.42*C_(a)+b,.02),.06,AM if i%2 else '#ffd36a',.5)
    for x,y,z in((.42,.14,-.6),(.42,.2,-.3),(.04,.22,-.08),(-.36,.24,-.24),(-.36,.27,-.54),(0,.34,-.5)): cr(m,x,y+b,z,.24,.055,AM,.05,-.05,.45)
# ---- Sporees
def x_grenoclac(m,ph):
    b=.0 if REPOS[0] else .10*abs(S_(ph*TAU));champi(m,0,.50+b,-.0,.13,.11,'#d8487a',pt='#ffe6f4');champi(m,.13,.40+b,-.14,.075,.09,'#e87aa8',pt=None,inc=.02);champi(m,-.12,.41+b,-.15,.065,.08,'#e87aa8',inc=-.02)
def x_batra(m,ph):
    b=bob(ph);champi(m,0,.98+b,-.06,.27,.17,'#c2408a',pt='#f6ffd0');[champi(m,x,.80+b,z,r,.12,'#e07ab8',inc=x*.15) for x,z,r in((.24,-.26,.11),(-.26,-.24,.10),(.05,-.42,.09))]
def x_tortille(m,ph):
    b=bob(ph,.008);m.e((0,.36+b,-.08),(.20,.07,.22),'#7fae42',k=.03,fur=.05,fs=20,fst=1);champi(m,.02,.38+b,-.10,.12,.14,'#d9543c',pt='#fff3d8');champi(m,-.12,.34+b,.02,.065,.10,'#e88a4a',inc=-.02);champi(m,.13,.33+b,-.22,.06,.09,'#e88a4a',inc=.02)
def x_carapharos(m,ph):
    b=bob(ph,.01);y=.80+b;m.path([(0,y,-.18),(.03,y+.34,-.18),(0,y+.62,-.18)],[.17,.13,.12],'#efe3c8',k=.03);m.e((0,y+.66,-.18),(.44,.26,.44),'#c9423c',k=.006);m.e((0,y+.58,-.18),(.37,.07,.37),'#ffe9a0',k=.004,em=.85)
    for i in range(7): a=i*TAU/7+.3;m.pt((.33*C_(a),y+.78,-.18+.33*S_(a)),.07,'#fff3d8',k=.008)
    m.pt((0,y+.92,-.18),.09,'#fff3d8',k=.008);[champi(m,x,.76+b,z,r,.15,c,inc=x*.1) for x,z,r,c in((.30,.10,.12,'#e88a4a'),(-.32,-.02,.11,'#d9a04a'),(-.22,-.50,.13,'#e88a4a'),(.28,-.46,.10,'#d9a04a'))]
# ---- Cimes
def halo(m,y,z,R,col,n=12,em=.8,r=.018):
    m.tor((0,y,z),R,r,col,k=.003,em=em)
    for i in range(n): a=i*TAU/n;m.path([(R*1.10*C_(a),y+R*1.10*S_(a),z),(R*(1.42 if i%2 else 1.26)*C_(a),y+R*(1.42 if i%2 else 1.26)*S_(a),z)],[r*1.4,.004],col,k=.002,em=em)
def x_hulotin(m,ph): b=bob(ph,.016);halo(m,.46+b,-.10,.27,'#ffd36a',10)
def x_minuitier(m,ph): b=.03*S_(ph*TAU);halo(m,1.12+b,-.10,.36,'#ffd36a',14,r=.024)
def lune(m,x,y,z,r,col='#ffe9a0'):
    for i in range(7): a=.9+i*.72;m.e((x+r*C_(a),y+r*S_(a),z),r*(.10+.30*S_(i*math.pi/6)),col,k=.02,em=.9)
def x_louvelin(m,ph):
    b=bob(ph);lune(m,0,.62+b,.325,.05);[m.e((sg*.14,.36+b,z),.018,'#ffe9a0',k=.002,em=.95) for sg in(1,-1) for z in(-.02,-.2)]
def x_loubise(m,ph):
    b=bob(ph);lune(m,0,1.27+b,.655,.065)
    for x,y,z in((.235,.80,.05),(.215,.66,-.10),(.205,.82,-.22),(.19,.68,-.34)): m.e((x,y+b,z),.024,'#ffe9a0',k=.002,em=.95,sym=True)
# ---- Outre-Brume
def x_sequoiard(m,ph):
    b=bob(ph,.016)
    for x,y,z,r in((-.18,1.62,-.1,.27),(.2,1.5,-.3,.22),(-.06,1.44,-.52,.2),(.02,1.72,-.24,.22)): m.e((x,y+b,z),(r,r*.72,r),('#f7b4cc','#ffd3e2','#f09abc','#ffe6ee')[int(r*100)%4],k=.05,fur=.09,fs=14,fst=1)
    for i in range(5): a=i*1.3+ph*TAU;m.e((.52*C_(a),1.05+.13*i+.04*S_(ph*TAU+i),.42*S_(a)-.1),(.032,.016,.026),'#ffc4d8',k=.001)
    for x,z in((.36,.42),(-.36,.42)): m.cap((x,1.44+b,z),(x,1.30+b,z),.008,.008,'#4a3a3a',k=.001);m.e((x,1.24+b,z),(.055,.065,.055),'#ffd36a',k=.004,em=.9)
def x_magma(m,ph):
    b=bob(ph,.012)
    for i in range(4): a=i*TAU/4+ph*TAU;flamme(m,.50*C_(a),.70+.08*S_(a*2)+b,.50*S_(a)-.05,.10,'#2fb8ff','#d0fff8',ph)
    m.pt((0,1.06+b,.64),(.07,.13,.06),'#e8e4f6',k=.02)
def x_abyssire(m,ph):
    b=bob(ph,.014);J='#fff06a'
    for sg in(1,-1): m.path([(sg*.30,.88+b,.05),(sg*.37,.76+b,-.05),(sg*.33,.74+b,-.16),(sg*.36,.58+b,-.30)],[.022,.028,.028,.008],J,k=.003,em=.95);m.path([(sg*.15,1.30+b,.44),(sg*.165,1.18+b,.38),(sg*.15,1.14+b,.44),(sg*.19,.98+b,.38)],[.014,.02,.02,.006],J,k=.003,em=.95)
    for i,h in enumerate((.14,.2,.26,.2,.14)): m.path([((i-2)*.06,1.66+b,.50),((i-2)*.09,1.66+h+b,.46)],[.026,.005],J,k=.003,em=.8)
V=dict(
truffin_n=(var(A.truffin,{'#a8714a':'#dfe8f3','#b98058':'#f7fafc','#e9c99a':'#9fc6de','#d99c86':'#c9a6c4','#3b2a2a':'#7f94b6','#7d5236':'#b4c4da','#e8a99a':'#d9b6d0'},x_truffin),.60,.44),
sanglouton_n=(var(A.sanglouton,{'#5f4334':'#c6d5e8','#3d2c26':'#8fa6c6','#c98a78':'#b58fb0','#dff1f0':'#8fe4fa','#7f9a4a':BL,'#22191a':'#5a7096','#ffcc4a':'#5af0ff'},x_sanglouton,['#8a6a4a'],{'#dff1f0':.4}),.98,.76),
cairnou_n=(var(C.cairnou,{'#8d8a83':'#a9d2e8','#a09a8e':'#d3ecf7','#7c7b78':'#8dbedb','#aaa396':'#e4f7ff','#6f9440':BL,'#8ff0d0':'#ff9ae0','#8fbf4a':'#c9f4ff'},x_cairnou),.72,.60),
cairnivore_n=(var(A.cairnivore,{'#8b8a86':'#a6d2e8','#5f6066':'#6d9fc9','#6f8f45':BL,'#ffbe3c':'#ff9ae0'},x_cairnivore),.84,.72),
menhirsute_n=(var(A.menhirsute,{'#8f8d86':'#b2dbee','#6b6b6c':'#7aa8cc','#5f8a3c':'#eaf6fd','#83aa4a':BL,'#b9e6cf':'#ff9ae0','#7ff0c0':'#ff9ae0'},x_menhir),1.16,.98),
fenneclat_n=(var(D.fenneclat,{'#dcc09a':'#c3def0','#fbf2e0':BL,'#3f4a78':'#3f62ae','#8fe6ff':'#b48aff','#5a86d8':'#7a5cff','#e88a7a':'#d9a8e0'},x_fennec),.68,.56),
renardent_n=(var(D.renardent,{'#d9632c':'#9ccdea','#fff0d2':BL,'#33262c':'#2f4a8a','#ff8a1e':'#7a5cff','#ffd23c':'#a8fff4','#ffe07a':'#d9b8ff'},x_renard),1.02,.80),
herbelette_s=(var(C.herbelette,{'#c48a4c':'#e3cd9f','#d29a58':'#efdfba','#f0dcb6':'#fffaf0','#f4e6c6':'#fffaf0','#9aa64a':'#2f8f9a','#d9c66a':'#7fe0dc','#8fae48':'#3fb3b0','#6e4526':'#2f7f93','#a56f38':'#cdb27e','#eab08f':'#ffb8a8'},x_herbelette),.68,.54),
fauchelette_s=(var(A.fauchelette,{'#c8a24e':'#e6d5ab','#f6e8c4':'#fffdf6','#7fa83c':'#2aa7b8','#e8f3b0':'#e6ffff','#6b4a2e':'#22708a','#e8a99a':'#ffb8a8','#a9d04c':'#2ad0d8'},x_fauchelette),.88,.74),
toilune_s=(var(B.toilune,{'#2c2a46':'#efe3cf','#403c66':'#f2c2b4','#f4ecc0':'#ff9a6a','#6d66a8':'#58c6c8'},x_toilune),.62,.36),
arachnuit_s=(var(B.arachnuit,{'#1e1b36':'#f0e4cc','#4d4680':'#e8a294','#efe8f6':BL,'#8a2a5a':'#1f86a6','#ffe9a0':'#58c6c8'},x_arach),1.02,.66),
noisard_a=(var(B.noisard,{'#b5562e':'#573640','#c96a38':'#ee7f26','#f3dcb8':'#f4c98e','#8a6236':'#f2a02c','#6b4a2a':'#a8501c','#8a3f22':'#33222c','#c99a4e':'#ffc24a','#7a5530':'#d9701c'},x_noisard,(),{'#8a6236':.25}),.64,.52),
casquenoix_a=(var(B.casquenoix,{'#9c4526':'#46303c','#efd2a4':'#f4c98e','#aab0bd':'#f0a02c','#6a7080':'#a8501c','#b5562e':'#e8641c','#a47a46':'#ffb53c','#6b4a2a':'#5a2418','#e8b23c':'#fff0b0','#c99a4e':'#ffc24a','#7a5530':'#d9701c'},x_casque,(),{'#a47a46':.25}),.96,.80),
mouettard_a=(var(D.mouettard,{'#f4f4f0':'#4a3c44','#9fb2c4':'#8a3428','#51606f':'#ff7a2a','#d1453c':'#f4e3b8','#f2a63c':'#ffc23c'},x_mouettard),.56,.42),
goelair_a=(var(D.goelair,{'#f7f7f4':'#4c3d45','#7c93ab':'#8a3428','#36465a':'#ff7a2a','#2f6fb0':'#ffd23c','#d1453c':'#ff7a2a'},x_goelair),1.14,.74),
viperine_a=(var(B.viperine,{'#4f8a4e':'#b0623a','#e6dba0':'#f6d9a0','#5a6ee0':'#ffd36a','#ffd23c':'#5affe0'},x_viperine,['#ffe07a']),.68,.44),
basiliane_a=(var(B.basiliane,{'#2f6b46':'#9a4a2c','#d8e08a':'#ffd68a','#8a3a7a':'#ff8a1e','#5fae5a':'#e0a03c','#1f4a30':'#5a2416','#ff5a8a':'#5affe0'},x_basiliane),1.12,.86),
grenoclac_p=(var(B.grenoclac,{'#69b04a':'#8a5ab0','#2f5a24':'#4a2a66','#f0f2c4':'#ecdcf4','#b5483a':'#d8487a','#e9b04a':'#f6d6ff','#f2b13c':'#5fbf8a'},x_grenoclac),.58,.42),
batracordeon_p=(var(B.batracordeon,{'#3f7f5c':'#6a448e','#2f6549':'#4c306c','#1f4634':'#2a1840','#b5383a':'#c2408a','#e9dcb0':'#d9f0c0','#7a2428':'#4a1c4a','#6fae7c':'#b9e86a','#d9a53c':'#5fbf8a'},x_batra,(),{'#6fae7c':.5}),.86,.70),
tortille_p=(var(D.tortille,{'#6fbf9a':'#c9b48a','#c98a5a':'#4f7a3a','#f0c48a':'#86b04a','#f0dcb0':'#8a6a48','#f2a08c':'#d98a6a'},x_tortille),.56,.36),
carapharos_p=(var(D.carapharos,{'#3f8f86':'#b39a6a','#7d6650':'#5a4a38','#d9c290':'#8a6a48','#2f6f68':'#8a7448','#1f4a48':'#4a3a24','#8f8b84':'#7a6a54'},x_carapharos,['#c9423c','#f6f2ea','#4a4a56','#fff0a0']),1.12,.92),
hulotin_c=(var(B.hulotin,{'#5a4d78':'#f0bf92','#cfc3e6':'#fff3dc','#3c3358':'#e88a8a','#f3e7c4':BL,'#ffe07a':'#ff8a5a'},x_hulotin),.58,.46),
minuitier_c=(var(B.minuitier,{'#3a3260':'#eeb074','#221d40':'#d0687a','#8f82c4':'#fff0d0','#ffe07a':'#ff8a5a','#efe2bf':BL,'#ffcc3c':'#ff8a5a'},x_minuitier),1.08,.88),
louvelin_c=(var(D.louvelin,{'#8fa6c0':'#54478a','#f2f8fc':'#cbbcf2','#5a6f8c':'#2f2650','#7fd8ff':'#ffd36a','#e8a99a':'#a878c8'},x_louvelin),.62,.48) if hasattr(D,'louvelin') else None,
loubise_c=(var(D.loubise,{'#5f7ba6':'#43366e','#eef6fc':'#9a84d8','#3a4f74':'#1c1530','#a9e6fa':'#e0b0ff','#a9f0ff':'#ffd36a','#8a9ac0':'#a878c8'},x_loubise),1.14,.86) if hasattr(D,'loubise') else None,
sequoiard_o=(var(A.sequoiard,{'#6d4a32':'#cfc4b8','#7d583c':'#e4dcd2','#96704a':'#efe8df','#d2b083':'#fff6ec','#3f6630':'#e88fb2','#54803a':'#f7b4cc','#4f8a3a':'#f09abc','#7fae42':'#ffc4d8','#5f9a3c':'#f7b4cc','#5d4330':'#5a4444','#5b3e2a':'#b8aa9c','#44301f':'#6a5a52','#b8946a':'#fff6ec','#5a3c28':'#8a7468'},x_sequoiard),1.18,1.0),
magmarechal_o=(var(A.magmarechal,{'#33292d':'#33294e','#4b3e42':'#4a3f74','#ff7a22':'#3ce0d0','#ff8a2a':'#2fb8ff','#ffe07a':'#d0fff8','#8f7d74':'#d6cdec','#c9a25a':'#8a7ac8','#584a4c':'#5c5088','#6d5c5b':'#8478b0','#ffd23c':'#5affe8'},x_magma),.98,.78),
abyssire_o=(var(A.abyssire,{'#23507c':'#4a3f56','#17345a':'#2a2333','#a9d9de':'#ffe08a','#d1506f':'#ff7a3c','#8ff4ff':'#fff06a','#5fc0c9':'#ffc23c','#ffd36a':'#5af0ff'},x_abyssire),1.26,1.06))
ORDREV=list(V)
