# habitants de Brumeval : silhouettes de poupee, tete grande, vetements dessines piece par piece
from outils import *
def perso(ph=0,marche=True,peau='#edbf9a',ch='#6a4327',coif='court',haut='#4f7a8a',bas='#4b4a52',pied='#5a3b28',tenue='pantalon',manche=None,cape=None,col=None,chap=None,cc='#8a5a3a',cr=None,barbe=None,lun=None,echarpe=None,tab=None,ceint='#6b4a2c',prop=None,pc='#8a6a3e',H=1.,W=1.,yeux='#2a1c1a',motif=None,mc='#e8c86a',gants=None,pose=0,course=0,colere_=0,joues=1,lance=None):
    m=M();a=ph*TAU;sw=S_(a) if marche else 0;b=.018*abs(C_(a)) if marche else .008*S_(a);manche=manche or haut
    hip=.40*H;sh=.76*H;hy=1.05*H+b+(.0);z0=.03*course;am=.17+.07*course
    ro=tenue in('robe','jupe','toge')
    for sg in(1,-1):
        s=sw*sg;up=max(0,C_(a)*sg)*.07 if marche else 0
        m.path([(sg*.075*W,hip+b,0),(sg*.085*W,.22*H+up*.6,am*.55*s+.02),(sg*.082*W,.075+up,am*s)],[.082*W,.068*W,.058],bas if not ro or tenue=='jupe' else (bas),k=.03)
        m.cap((sg*.082*W,.13+up,am*s),(sg*.082*W,.05+up,am*s),.066,.064,pied,k=.008);m.e((sg*.084*W,.04+up,am*s+.045),(.064,.042,.10),pied,k=.02)
    # tronc
    m.cap((0,hip+.06+b,0),(0,sh-.07+b,0),.150*W,.150*W,haut,k=.04);m.e((0,sh-.03+b,0),(.175*W,.075,.115*W),haut,k=.05);m.e((0,hip+.02+b,0),(.145*W,.09,.12*W),bas,k=.03)
    m.tor((0,hip+.085+b,0),.150*W,.020,ceint,k=.004,rot=(90,0,0));m.e((0,hip+.085+b,.165*W),(.030,.028,.014),mc,k=0)
    if tenue=='robe': m.path([(0,sh-.10+b,0),(0,hip+b,0),(0,.27+b*.3,.03*sw)],[.150*W,.178*W,.205*W],haut,k=.04,fur=.008,fs=8,fst=.15);m.tor((0,.125+b*.3,.03*sw),.190*W,.045,haut,k=.05,rot=(90,0,0));m.tor((0,.085+b*.3,.03*sw),.215*W,.018,mc,k=.004,rot=(90,0,0))
    if tenue=='toge': m.path([(0,sh-.10+b,0),(0,.42+b,0),(0,.25+b*.3,.03*sw)],[.155*W,.18*W,.195*W],haut,k=.04,fur=.01,fs=7,fst=.12);m.tor((0,.11+b*.3,.03*sw),.180*W,.05,haut,k=.05,rot=(90,0,0));m.path([(.17*W,sh+b,.05),(0,.58*H+b,.18*W),(-.14*W,hip+b,.13)],[.05,.05,.05],mc,k=.02)
    if tenue=='jupe': m.path([(0,hip+.07+b,0),(0,hip-.13+b,.02*sw)],[.150*W,.220*W],mc,k=.02,fur=.008,fs=9,fst=.15)
    if tenue=='manteau': m.path([(0,sh-.10+b,-.015),(0,hip+b,-.03),(0,.23+b*.3,-.04-.03*sw)],[.160*W,.180*W,.205*W],haut,k=.04,fur=.006,fs=9,fst=.12);m.pt((0,.42*H+b,.20*W),(.045,.42*H,.10),motif or '#efe6d6',k=.01);m.path([(.05,sh+.02+b,.11),(.03,sh-.2+b,.17)],[.035,.02],mc,k=.006,sym=True)
    if tenue=='salopette': m.pt((0,hip+.16+b,.13),(.10,.13,.08),bas,k=.01);[m.path([(sg*.09,sh-.10+b,.14),(sg*.11,sh+.04+b,.06),(sg*.09,sh-.10+b,-.12)],[.022]*3,bas,k=.006) for sg in(1,-1)]
    if tenue=='armure': m.e((0,sh-.13+b,.04),(.165*W,.15,.135*W),mc,k=.01);m.e((.20*W,sh-.01+b,0),(.085,.07,.09),mc,k=.004,sym=True)
    if motif and tenue not in('manteau',):
        if tenue=='gilet': m.pt((0,sh-.17+b,.15*W),(.05,.26,.08),motif,k=.006)
        elif tenue=='rayures': [m.tor((0,sh-.09-.075*i+b,0),.153*W,.016,motif,k=.004,rot=(90,0,0)) for i in range(4)]
        else: m.pt((0,sh-.15+b,.16*W),(.05,.055,.05),motif,k=.004)
    if tab: m.e((0,hip-.0+b,.125*W),(.115,.20,.055),tab,k=.01);m.e((0,sh-.13+b,.13*W),(.075,.08,.03),tab,k=.01)
    # bras
    for sg in(1,-1):
        s=-sw*sg;sx=sg*.165*W
        if prop and sg==1 and lance is None and prop not in('sac','grelot','dos'): el,hn=(sg*.235*W,sh-.15+b,.06),(sg*.225*W,sh-.22+b,.19)
        elif lance is not None and sg==1: q=[(.23,-.18,-.06,.20,-.30,.10),(.30,-.02,-.10,.36,.14,-.16),(.27,.12,-.02,.30,.34,-.06),(.24,.10,.14,.22,.22,.32),(.22,-.02,.20,.20,-.06,.40)][lance];el,hn=(q[0]*W,sh+q[1]+b,q[2]),(q[3]*W,sh+q[4]+b,q[5])
        elif pose==1: el,hn=(sg*.27*W,sh-.10+b,.03),(sg*.19*W,sh-.24+b,.15)
        elif pose==2 and sg==-1: el,hn=(sg*.28*W,sh+.02+b,.05),(sg*.33*W,sh+.20+b,.12)
        elif course: el,hn=(sg*.235*W,sh-.16+b,.10*s-.03),(sg*.20*W,sh-.17+b,.24*s+.08)
        else: el,hn=(sg*.225*W,sh-.16+b,.08*s-.01),(sg*.235*W,sh-.31+b,.17*s+.03)
        m.path([(sx,sh-.03+b,0),el,hn],[.070*W,.060,.050],manche,k=.02);m.e(hn,(.050,.052,.050),gants or peau,k=.008)
        if sg==1: M0=hn
    # tete
    m.cap((0,sh+b,0),(0,sh+.09+b,.01),.055,.055,peau,k=.02);m.e((0,hy,.01),(.205,.195,.195),peau,k=.01);m.e((0,hy-.09,.05),(.150,.105,.13),peau,k=.05);m.e((.205,hy-.03,.0),(.03,.045,.026),peau,k=.01,sym=True)
    for sg in(1,-1):
        m.e((sg*.080,hy-.025,.190),(.030,.050,.018),yeux,k=0);m.e((sg*.080-.010,hy+.002,.206),.012,'#ffffff',k=0,em=.9)
        sc=barbe or ch;m.cap((sg*.045,hy+.052-(.018 if colere_ else 0),.202),(sg*.118,hy+.058+(.014 if colere_ else -.004),.178),.011,.009,sc if coif!='chauve' else (barbe or '#8a7a70'),k=.001)
        if joues: m.pt((sg*.125,hy-.085,.155),(.032,.020,.035),'#ec9a86',k=.02)
    m.path([(-.025,hy-.105,.193),(.025,hy-.105,.193)],[.007,.007],'#9a5548',k=.001)
    f=dict(fur=.016,fs=18,fst=.3)
    base=lambda r=(.222,.165,.212),y=.062,z=-.028:m.e((0,hy+y,z),r,ch,k=.006,**f)
    if coif in('court','raie','mop','frange','long','tresse','queue','couettes','bun','boucles','pics','crete','lisse'):
        base();m.e((0,hy-.03,-.085),(.200,.16,.14),ch,k=.03,**f)
    if coif in('court','raie'): m.path([(-.15,hy+.10,.11),(.02,hy+.145,.165),(.16,hy+.09,.11)],[.06,.062,.05],ch,k=.02,**f)
    if coif=='raie': m.path([(-.10,hy+.16,.10),(.08,hy+.18,.14),(.17,hy+.06,.12)],[.05,.06,.03],ch,k=.02,**f)
    if coif in('mop','boucles'):
        for i in range(9): q=TAU*i/9;m.e((.17*C_(q),hy+.10+.03*S_(i*2.3),.02+.17*S_(q)),(.080,.066,.080) if coif=='mop' else (.088,.082,.088),ch,k=.02 if coif=='mop' else .008,**f)
        for x in(-.12,-.03,.07,.14): m.path([(x,hy+.15,.13),(x*1.1-.01,hy+.065,.195)],[.050,.018],ch,k=.015,**f)
    if coif=='boucles': [m.e((sg*.20,hy-.06-.09*i,-.04),(.07,.07,.07),ch,k=.008,**f) for sg in(1,-1) for i in range(2)]
    if coif in('frange','long','lisse','bun','tresse','queue','couettes'):
        for x in(-.13,-.065,0,.065,.13): m.path([(x,hy+.15,.12),(x*1.08,hy+.072,.192-abs(x)*.35)],[.052,.026],ch,k=.018,**f)
        m.path([(.17,hy+.10,.10),(.205,hy-.02,.075),(.195,hy-.13,.05)],[.05,.042,.022],ch,k=.015,sym=True,**f)
    if coif in('frange','lisse'): m.e((0,hy-.09,-.09),(.205,.12,.13),ch,k=.03,**f)
    if coif in('long',): m.path([(0,hy-.04,-.13),(0,sh-.08+b,-.17),(0,hip+.10+b,-.17-.03*abs(sw))],[.17,.15,.09],ch,k=.04,**f)
    if coif=='bun': m.e((0,hy+.245,-.05),(.105,.095,.10),ch,k=.008,**f);m.tor((0,hy+.19,-.045),.075,.018,mc,k=.002,rot=(84,0,0))
    if coif=='tresse': [m.e((.13,hy-.13-.075*i,-.10+.03*i),(.060-.004*i,.05,.055),ch,k=.006,**f) for i in range(5)];m.e((.13,hy-.50,.03),(.03,.035,.03),mc,k=.002)
    if coif=='queue': w=.04*sw;m.e((0,hy+.13,-.20),.05,mc,k=.004);m.path([(0,hy+.13,-.20),(w,hy+.04,-.31),(w*2,hy-.16,-.29),(w*2,hy-.28,-.24)],[.06,.085,.065,.012],ch,k=.02,**f)
    if coif=='couettes': [(m.e((sg*.21,hy+.09,-.03),.042,mc,k=.003),m.path([(sg*.22,hy+.09,-.03),(sg*.32,hy+.02,-.03),(sg*.33,hy-.17,-.01)],[.05,.078,.014],ch,k=.02,**f)) for sg in(1,-1)]
    if coif=='pics':
        for i in range(9): q=-1.25+.312*i;m.path([(.15*S_(q),hy+.10+.05*C_(q),-.02),(.30*S_(q),hy+.13+.22*C_(q),-.05)],[.09,.010],ch,k=.02)
        for x in(-.11,0,.11): m.path([(x,hy+.16,.12),(x*1.3,hy+.07,.205)],[.05,.012],ch,k=.015)
    if coif=='crete': [m.path([(0,hy+.17-.03*abs(i-2),.12-.08*i),(0,hy+.34-.04*abs(i-2),.08-.09*i)],[.055,.016],mc,k=.02) for i in range(5)]
    if coif=='couronne': m.path([(.19,hy-.0,.06),(.20,hy-.03,-.06),(.10,hy-.04,-.18),(0,hy-.04,-.20)],[.05,.06,.065,.065],ch,k=.03,sym=True,**f)
    if barbe=='#0' : pass
    elif barbe: m.e((0,hy-.155,.105),(.135,.105,.085),barbe,k=.02,fur=.022,fs=18,fst=.3);m.path([(0,hy-.085,.20),(.085,hy-.10,.175)],[.024,.014],barbe,k=.006,sym=True,fur=.008,fs=22)
    if lun: [m.tor((sg*.080,hy-.022,.205),.046,.010,lun,k=.001) for sg in(1,-1)];m.cap((-.034,hy-.018,.21),(.034,hy-.018,.21),.007,.007,lun,k=.001)
    if col: m.tor((0,sh+.055+b,.005),.085,.034,col,k=.008,rot=(84,0,0))
    if echarpe: m.tor((0,sh+.065+b,.005),.100,.046,echarpe,k=.01,rot=(82,0,0),fur=.008,fs=22,fst=1);m.path([(.07,sh+.04+b,.11),(.095,sh-.15+b,.16+.03*sw)],[.040,.046],echarpe,k=.01)
    if cape:
        fl=.05*S_(a*2) if marche else 0;bk=.04+.05*abs(sw)+.16*course
        m.e((0,sh+.0+b,-.02),(.195*W,.085,.15*W),cape,k=.02)
        for i in range(-2,3): m.path([(i*.06*W,sh-.02+b,-.10),(i*.085*W,sh-.24+b,-.16-bk*.5),(i*.105*W,.20+b+.10*course,-.17-bk-fl*S_(i+a))],[.06,.066,.05],cape,k=.045,fur=.006,fs=9,fst=.12)
        m.e((0,sh+.035+b,.13),(.032,.032,.02),mc,k=.002)
    # couvre-chefs
    cr=cr or mc;T=hy+.075
    if chap=='paille': m.e((0,T+.035,-.01),(.38,.024,.36),cc,k=.008,rot=(-6,0,0),fur=.006,fs=34,fst=1);m.e((0,T+.10,-.02),(.205,.125,.20),cc,k=.012,fur=.006,fs=34,fst=1);m.tor((0,T+.055,-.015),.200,.022,cr,k=.003,rot=(84,0,0))
    if chap=='bonnet': m.e((0,T+.03,-.025),(.235,.165,.225),cc,k=.006,fur=.008,fs=24);m.tor((0,T-.0,-.005),.208,.042,cr,k=.006,rot=(80,0,0),fur=.01,fs=24);m.e((0,T+.215,-.03),.058,cr,k=.006,fur=.03,fs=24,fst=1)
    if chap=='capuche': m.e((0,hy+.055,-.05),(.255,.225,.225),cc,k=.01,fur=.006,fs=12);m.tor((0,hy+.01,.055),.215,.038,cc,k=.02,rot=(-12,0,0));m.path([(0,hy+.20,-.12),(0,hy+.16,-.30)],[.12,.03],cc,k=.05)
    if chap=='casquette': m.e((0,T+.03,-.02),(.228,.145,.220),cc,k=.006);m.e((0,T+.005,.20),(.150,.018,.125),cr,k=.01,rot=(8,0,0));m.e((0,T+.175,-.02),.024,cr,k=.002)
    if chap=='beret': m.e((.035,T+.075,-.02),(.270,.075,.250),cc,k=.01,rot=(0,0,-10));m.e((.05,T+.155,-.02),.020,cc,k=.006)
    if chap=='feutre': m.e((0,T+.02,0),(.335,.026,.315),cc,k=.01,rot=(-5,0,0));m.e((0,T+.10,-.015),(.200,.140,.185),cc,k=.015);m.pt((0,T+.24,.02),(.04,.06,.14),'#2a2020',k=.03);m.tor((0,T+.05,-.01),.193,.026,cr,k=.003,rot=(86,0,0))
    if chap=='haut': m.e((0,T+.03,0),(.30,.024,.28),cc,k=.006);m.cap((0,T+.10,-.01),(0,T+.27,-.01),.175,.185,cc,k=.006);m.tor((0,T+.07,-.01),.178,.026,cr,k=.002,rot=(88,0,0))
    if chap=='casque': m.e((0,T+.02,-.02),(.236,.165,.228),cc,k=.006);m.tor((0,T-.01,-.01),.215,.030,cr,k=.004,rot=(82,0,0));m.e((0,T+.06,.205),(.055,.055,.03),'#ffe9a0',k=.003,em=.9)
    if chap=='marin': m.e((0,T+.02,-.02),(.215,.105,.205),'#f4f2ec',k=.006);m.e((0,T+.09,-.02),(.255,.052,.240),'#f4f2ec',k=.01);m.tor((0,T+.02,-.01),.205,.030,cc,k=.003,rot=(84,0,0));m.e((0,T+.0,.20),(.13,.016,.09),'#1f2430',k=.006)
    if chap=='bandana': m.e((0,T+.015,-.02),(.228,.135,.220),cc,k=.006);m.path([(.0,T-.01,-.22),(.09,T-.10,-.27)],[.05,.03],cc,k=.01,sym=True);[m.pt((x,T+.09,.12),(.025,.025,.06),cr,k=.002) for x in(-.09,0,.09)]
    if chap=='fleurs': [(m.e((.19*C_(q),T+.055,.0+.18*S_(q)),(.050,.040,.050),(cc,cr,'#fff2d0')[i%3],k=.003)) for i,q in enumerate([TAU*j/9 for j in range(9)])]
    if chap=='couronne': m.tor((0,T+.055,-.01),.165,.030,cc,k=.003,rot=(86,0,0));[m.path([(.165*C_(q),T+.06,-.01+.16*S_(q)),(.185*C_(q),T+.17,-.01+.18*S_(q))],[.028,.008],cc,k=.004) for q in [TAU*j/7 for j in range(7)]];m.e((0,T+.065,.165),.030,cr,k=.002,em=.5)
    if chap=='pointu': w=.03*sw;m.e((0,T+.02,0),(.330,.024,.31),cc,k=.01,rot=(-5,0,4));m.path([(0,T+.05,-.01),(.03,T+.24,-.05),(.13+w,T+.38,-.10)],[.175,.10,.015],cc,k=.015);m.tor((0,T+.055,-.01),.175,.026,cr,k=.003,rot=(85,0,0))
    if chap=='turban': [m.tor((0,T+.02+.055*i,-.02),.185-.035*i,.055,cc if i%2==0 else cr,k=.01,rot=(80,0,14-14*i)) for i in range(3)];m.e((0,T+.07,.19),.030,mc,k=.002,em=.4)
    if chap=='lunettes': m.tor((0,T-.0,-.01),.215,.022,cc,k=.003,rot=(80,0,0));[m.e((sg*.080,T+.035,.185),(.055,.048,.030),cr,k=.003,em=.25) for sg in(1,-1)]
    if chap=='toque': m.cap((0,T+.05,-.02),(0,T+.15,-.02),.205,.205,'#fbf7ee',k=.01);[m.e((.13*C_(q),T+.24,-.02+.13*S_(q)),.10,'#fbf7ee',k=.03) for q in [TAU*j/5 for j in range(5)]]
    if chap=='oreilles': [m.path([(sg*.13,T+.08,.0),(sg*.19,T+.25,-.01)],[.075,.02],cc,k=.01) for sg in(1,-1)];m.tor((0,T+.03,-.01),.205,.020,cc,k=.002,rot=(70,0,0))
    # objets
    x,y,z=M0
    if prop=='canne': m.path([(x,.03,z+.02),(x,y+.32,z+.02),(x-.04,y+.42,z+.02)],[.018,.021,.024],pc,k=.006);m.e((x-.05,y+.46,z+.02),(.05,.06,.05),'#8ff0d0',k=.003,em=.95)
    if prop=='baton': m.path([(x,.04,z+.02),(x,y+.62,z+.02)],[.018,.018],pc,k=.004);m.tor((x,y+.70,z+.02),.075,.018,mc,k=.002);m.e((x,y+.70,z+.02),.036,'#ffe9a0',k=.002,em=1)
    if prop=='peche': m.path([(x,y-.05,z),(x+.06,y+.55,z+.25),(x+.08,y+.85,z+.55)],[.017,.011,.005],pc,k=.003)
    if prop=='marteau': m.path([(x,y-.16,z+.04),(x,y+.22,z+.04)],[.020,.020],pc,k=.003);m.box((x,y+.27,z+.04),(.10,.055,.055),'#8a93a6',r=.012,k=.003)
    if prop=='pioche': m.path([(x,y-.18,z+.04),(x,y+.34,z+.04)],[.020,.020],pc,k=.003);m.path([(x-.18,y+.28,z+.04),(x,y+.37,z+.04),(x+.18,y+.28,z+.04)],[.010,.032,.010],'#8a93a6',k=.003)
    if prop=='luth': m.e((x-.10,y-.03,z+.06),(.13,.11,.05),pc,k=.004,rot=(0,0,-25));m.e((x-.10,y-.03,z+.11),(.035,.035,.01),'#2a1a14',k=.001);m.path([(x-.03,y+.01,z+.06),(x+.20,y+.13,z+.05)],[.024,.022],'#5a3a22',k=.004)
    if prop=='livre': m.box((x-.08,y+.02,z+.05),(.09,.065,.020),pc,r=.008,k=.003,rot=(-35,0,0));m.box((x-.08,y+.03,z+.065),(.08,.055,.012),'#fbf4e0',r=.004,k=.001,rot=(-35,0,0))
    if prop=='ombrelle': m.path([(x,y-.05,z),(x-.10,hy+.38,.02)],[.013,.013],'#6b4a2c',k=.002);m.e((x-.12,hy+.36,.0),(.42,.12,.42),pc,k=.004);m.pt((x-.12,hy+.47,.0),(.12,.05,.12),mc,k=.01);[m.pt((x-.12+.30*C_(q),hy+.41,.30*S_(q)),(.05,.05,.05),mc,k=.01) for q in [TAU*j/8 for j in range(8)]]
    if prop=='lanterne': m.tor((x,y-.04,z+.02),.035,.009,mc,k=.001);m.e((x,y-.14,z+.02),(.062,.078,.062),'#fff0a8',k=.002,em=1);[m.cap((x+dx,y-.21,z+.02+dz),(x+dx*.6,y-.07,z+.02+dz*.6),.010,.010,'#6b4a2c',k=.001) for dx,dz in((.06,0),(-.06,0),(0,.06),(0,-.06))]
    if prop=='panier': m.e((x-.02,y-.11,z+.05),(.12,.075,.10),pc,k=.004,fur=.008,fs=26,fst=1);m.tor((x-.02,y-.04,z+.05),.095,.013,pc,k=.002);[m.e((x-.02+dx,y-.04,z+.05+dz),.042,q,k=.004) for dx,dz,q in((.05,.02,'#d9453c'),(-.05,.03,'#e8a83c'),(0,-.03,'#7fae42'))]
    if prop=='filet': m.path([(x,y-.10,z+.02),(x+.05,y+.50,z+.05)],[.014,.014],pc,k=.002);m.tor((x+.06,y+.62,z+.06),.12,.013,'#8a93a6',k=.001);m.e((x+.06,y+.60,z-.0),(.10,.10,.12),'#e8f2ee',k=.003)
    if prop=='sac': m.path([(-.16*W,sh+b,.05),(0,sh-.18+b,.165*W),(.16*W,hip+.08+b,.10)],[.019]*3,pc,k=.003);m.box((.225*W,hip+.0+b,-.01),(.055,.085,.10),pc,r=.03,k=.006);m.e((.28*W,hip+.02+b,-.01),.018,mc,k=.001)
    if prop=='dos': m.box((0,sh-.13+b,-.20),(.16,.18,.09),pc,r=.05,k=.01);m.e((0,sh+.08+b,-.20),(.17,.06,.08),cc,k=.004);m.path([(.11,sh+b,.09),(.12,sh+.04+b,-.05)],[.024,.024],'#5a3b28',k=.004,sym=True)
    if prop=='grelot' or prop=='sac': m.e((-.165*W,hip+.02+b,.10),(.042,.045,.042),'#f6d25a',k=.002,em=.35);m.tor((-.165*W,hip+.07+b,.10),.016,.007,'#f6d25a',k=.001)
    if H!=1:                     # enfants et grands : on garde le sol
        pass
    return m
