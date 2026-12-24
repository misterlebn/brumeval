from sdf import *
import sys
S_=math.sin;TAU=math.tau
def human(ph,walk=True,skin='#e3b08c',hair='#5a3a26',top='#2f6f73',pants='#4a4038',boots='#5b3c28',H=1.0,W=1.0,style='mop',cape=None,hood=False,robe=None,beard=None,hat=None,belt='#7a5230',prop=None,scarf=None,bag=False,apron=None,sleeve=None):
    m=M();a=ph*TAU;sw=S_(a) if walk else 0;b=(.022*abs(math.cos(a)) if walk else 0);sleeve=sleeve or top
    hip=.60*H;sh=1.08*H;hd=1.32*H
    for sg in(1,-1):
        s=sw*sg;ft=(sg*.085*W,.055+(.09*max(0,math.cos(a)*sg) if walk else 0),.23*s);kn=(sg*.09*W,.33*H+b*.5,.13*s+.05+(.06*max(0,math.cos(a)*sg) if walk else 0))
        m.path([(sg*.075*W,hip+b,0),kn,(ft[0],ft[1]+.06,ft[2]-.01)],[.088*W,.068*W,.052],pants,k=.03,fur=.006,fs=24)
        m.cap((ft[0],ft[1]+.13,ft[2]-.012),(ft[0],ft[1]+.01,ft[2]),.064,.058,boots,k=.01);m.e((ft[0],ft[1]-.01,ft[2]+.05),(.06,.045,.105),boots,k=.02)
        # bras
        sx=sg*.17*W;el=(sg*.225*W,sh-.2*H+b,-.09*s-.02);hn=(sg*.215*W,sh-.40*H+b,-.2*s+.05)
        if prop=='canne' and sg==1: el=(.24,sh-.18+b,.06);hn=(.27,sh-.27+b,.20)
        if prop=='peche' and sg==1: el=(.25,sh-.2+b,.05);hn=(.27,sh-.22+b,.22)
        m.path([(sx,sh-.03+b,0),el,hn],[.07*W,.056,.045],sleeve,k=.03,fur=.005,fs=24);m.e(hn,(.043,.05,.045),skin,k=.01)
        m.tor((hn[0],hn[1]+.05,hn[2]-.01),.04,.012,belt,k=.01,rot=(90,0,0))
        if prop=='canne' and sg==1: m.path([(.27,.03,.22),(.27,1.1,.2),(.25,1.22,.2)],[.018,.02,.024],'#6b4a2e',k=.01);m.e((.25,1.27,.2),(.04,.05,.04),'#8ff0d0',k=.005,em=.9)
        if prop=='peche' and sg==1: m.path([(.27,sh-.3,.16),(.29,1.55,.62),(.30,1.75,.95)],[.016,.01,.004],'#8a6a3e',k=.005)
    m.e((0,hip+.03+b,0),(.14*W,.11,.105*W),pants,k=.04)
    m.cap((0,hip+.12+b,0),(0,sh-.09+b,.0),.128*W,.142*W,top,k=.05,fur=.006,fs=22);m.e((0,sh-.05+b,0),(.185*W,.085,.115*W),top,k=.05)
    m.tor((0,hip+.09+b,0),.128*W,.02,belt,k=.005,rot=(90,0,0));m.e((0,hip+.09+b,.135*W),(.03,.028,.014),'#e3c069',k=0)
    if robe: m.cap((0,sh-.12+b,0),(0,.25+b*.3,.02*sw),.14*W,.235*W,robe,k=.04,fur=.012,fs=9,fst=.12)
    if apron: m.e((0,hip-.04+b,.10),(.13,.24,.065),apron,k=.02);
    m.cap((0,sh+b,0),(0,sh+.1+b,.01),.052,.05,skin,k=.02)
    hy=hd+b
    m.e((0,hy,.015),(.135,.15,.14),skin,k=.02);m.e((0,hy-.075,.05),(.09,.07,.085),skin,k=.05)
    m.e((0,hy-.03,.158),(.022,.02,.022),skin,k=.03);m.e((.135,hy-.02,.0),(.024,.035,.02),skin,k=.01,sym=True)
    for sg in(1,-1):
        m.e((sg*.055,hy+.0,.142),(.022,.03,.013),'#241a18',k=0);m.e((sg*.055-.006,hy+.012,.154),.007,'#ffffff',k=0,em=.8)
        m.e((sg*.056,hy+.048,.144),(.028,.007,.012),hair if style!='bald' else (beard or hair),k=.004,rot=(0,0,-8*sg))
        m.pt((sg*.085,hy-.045,.12),(.026,.016,.03),'#e58f7a',k=.03)
    m.pt((0,hy-.082,.13),(.03,.006,.03),'#a4554a',k=.004)
    hf=dict(fur=.022,fs=22,fst=.3)
    if style=='mop':
        m.e((0,hy+.055,-.03),(.158,.135,.15),hair,k=.01,**hf)
        for x,y,z,r in((.1,.12,.07,.06),(-.03,.145,.09,.068),(-.11,.10,.06,.06),(.03,.17,.02,.075),(.13,.03,-.02,.055),(-.135,.02,-.02,.055),(0,-.03,-.13,.08),(.07,-.06,-.12,.06),(-.08,-.05,-.12,.06),(-.06,.17,-.05,.07)): m.e((x,hy+y,z),(r,r*.85,r),hair,k=.025,**hf)
        m.path([(.02,hy+.12,.09),(.07,hy+.11,.14),(.09,hy+.06,.15)],[.045,.03,.012],hair,k=.02,**hf);m.path([(-.03,hy+.13,.09),(-.08,hy+.1,.13),(-.115,hy+.03,.12)],[.045,.03,.012],hair,k=.02,**hf)
    if style in('bun','braid','long'):
        m.e((0,hy+.045,-.035),(.155,.135,.145),hair,k=.01,**hf);m.path([(0,hy+.14,.08),(.09,hy+.09,.11),(.135,hy-.0,.06)],[.04,.035,.025],hair,k=.02,**hf);m.path([(0,hy+.14,.08),(-.09,hy+.09,.11),(-.135,hy-.0,.06)],[.04,.035,.025],hair,k=.02,**hf)
    if style=='bun': m.e((0,hy+.2,-.05),(.085,.075,.08),hair,k=.01,**hf);m.cap((-.12,hy+.2,-.05),(.12,hy+.22,-.05),.008,.008,'#e3c069',k=0)
    if style=='braid':
        for i in range(7): m.e((.10+.015*S_(i),hy-.06-.065*i,-.10+.03*(i>2)+.01*i),(.05-.003*i,.045,.045-.003*i),hair,k=.01,**hf)
        m.e((.11,hy-.5,-.02),(.022,.03,.022),'#e3c069',k=0)
    if style=='long': m.e((0,hy-.12,-.10),(.14,.22,.075),hair,k=.03,**hf)
    if beard: m.e((0,hy-.11,.085),(.10,.105,.075),beard,k=.02,fur=.03,fs=20,fst=.3);m.e((0,hy-.055,.15),(.065,.018,.025),beard,k=.01,fur=.01,fs=30)
    if hat=='paille': m.e((0,hy+.1,-.0),(.29,.022,.28),'#d9b763',k=.01,fur=.008,fs=40,fst=1,rot=(-6,0,0));m.e((0,hy+.15,-.01),(.15,.09,.145),'#d9b763',k=.015,fur=.008,fs=40,fst=1);m.tor((0,hy+.12,-.01),.145,.016,'#a8483a',k=.005,rot=(84,0,0))
    if hat=='bonnet': m.e((0,hy+.075,-.02),(.165,.12,.16),'#b5443a',k=.01,fur=.01,fs=30,fst=.4);m.tor((0,hy+.06,-.005),.145,.028,'#efe6d6',k=.01,rot=(80,0,0),fur=.012,fs=30);m.e((0,hy+.21,-.03),.045,'#efe6d6',k=.01,fur=.03,fs=30,fst=1)
    if hat=='capuche':
        m.e((0,hy+.045,-.05),(.175,.165,.155),cape,k=.02,fur=.008,fs=14);m.tor((0,hy+.01,.035),.158,.026,cape,k=.03,rot=(-14,0,0));
    if cape:
        f=.05*S_(a*2) if walk else 0;bk=.05+abs(sw)*.03+(.05 if walk else 0)
        m.e((0,sh-.02+b,-.02),(.205*W,.09,.15*W),cape,k=.03,fur=.006,fs=16)
        for i in range(-2,3): m.path([(i*.065*W,sh-.03+b,-.10),(i*.08*W,sh-.28*H+b,-.155-bk*.5),(i*.092*W,.42*H+b,-.17-bk-f*S_(i+a))],[.055,.062,.05],cape,k=.045,fur=.012,fs=9,fst=.12)
    if hood: m.e((0,sh+.05+b,-.11),(.13,.085,.075),cape,k=.03);m.tor((0,sh+.06+b,-.035),.115,.032,cape,k=.03,rot=(72,0,0))
    if scarf: m.tor((0,sh+.065+b,.0),.092,.042,scarf,k=.02,rot=(82,0,0),fur=.012,fs=26,fst=1);m.path([(.06,sh+.04+b,.1),(.085,sh-.12+b,.14+.02*sw)],[.036,.04],scarf,k=.02,fur=.012,fs=26)
    if bag:
        m.path([(-.15*W,sh+b,.04),(0,sh-.18+b,.145),(.15,hip+.1+b,.09)],[.016,.016,.016],'#8a5f38',k=.004);m.path([(-.15*W,sh+b,-.04),(0,sh-.2+b,-.2),(.15,hip+.1+b,-.06)],[.016,.016,.016],'#8a5f38',k=.004)
        m.box((.205,hip+.0+b,-.01),(.055,.085,.095),'#9a6c42',r=.03,k=.01,fur=.004,fs=20);m.box((.232,hip+.03+b,-.01),(.035,.05,.10),'#7d5433',r=.02,k=.004);m.e((.27,hip-.01+b,-.01),.016,'#e3c069',k=0)
        # grelot a la ceinture
        m.e((-.15,hip+.0+b,.075),(.036,.04,.036),'#f0cf6a',k=.004,em=.25);m.tor((-.15,hip+.045+b,.075),.014,.006,'#f0cf6a',k=.002)
    return m
HERO=dict(hair='#6a4327',top='#e8ddc8',sleeve='#e8ddc8',pants='#4b4a52',boots='#6a4429',cape='#23767a',hood=True,scarf='#e0a03c',bag=True,style='mop')
NPC={
 'orelie':dict(hair='#d9d6cf',top='#6b4a72',robe='#5b3f66',cape='#8a6a94',style='bun',prop='canne',H=.93,skin='#dba886'),
 'basile':dict(hair='#4a3d33',top='#c9d4d2',pants='#3d5a6b',boots='#33424a',hat='paille',beard='#6a5a4a',prop='peche',style='mop',skin='#c98f68'),
 'sorbe':dict(hair='#a8442c',top='#50713a',pants='#5a4632',cape='#33522c',style='braid',skin='#edc3a4',robe='#4b6a36'),
 'aldric':dict(hair='#2f2a28',top='#8a5a3a',pants='#46403c',boots='#2e2624',W=1.28,H=1.08,beard='#2f2a28',apron='#5e4636',skin='#a87350',style='mop'),
 'pim':dict(hair='#c98a3c',top='#b5443a',pants='#4c5a78',H=.72,W=.86,style='mop',hat='bonnet',scarf='#efe6d6',skin='#efc6a6'),
 'maelle':dict(hair='#3a2a3e',top='#c9793f',robe='#8c4a35',style='long',apron='#ead9bd',skin='#d9a07c'),
}
if __name__=='__main__':
    f='-f' in sys.argv
    W=render('hero' if f else 't_hero',lambda p:human(p,**HERO),S=192,SS=2 if f else 1,ext=.86,cy=.80,frames=8 if f else 4);preview(W,'/tmp/p_hero.png')
    for n,k in NPC.items():
        W=render(n if f else 't_'+n,lambda p:human(0,walk=False,**k),S=192,SS=2 if f else 1,ext=.92,cy=.86,frames=1,views=[0,45,90,135,180]);preview(W,f'/tmp/p_{n}.png')
