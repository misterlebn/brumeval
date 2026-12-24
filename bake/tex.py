import numpy as np, cv2, math
from PIL import Image
S=512;rg=np.random.default_rng(1)
def fbm(f,o=5,g=.5,seed=0,ax=1,S=S):
    r=np.random.default_rng(seed);out=np.zeros((S,S),np.float32);a=1;t=0
    for i in range(o):
        n=int(f*2**i);m=max(2,int(n*ax));
        if n>S or m>S: break
        v=r.random((m,n)).astype(np.float32);v=np.pad(v,2,mode='wrap');z=cv2.resize(v,((n+4)*S//n if S%n==0 else int((n+4)*S/n),int((m+4)*S/m)),interpolation=cv2.INTER_CUBIC);ox=int(2*S/n);oy=int(2*S/m);out+=a*z[oy:oy+S,ox:ox+S];t+=a;a*=g
    return out/t
def hx(h): return np.array([int(h[i:i+2],16) for i in(1,3,5)],np.float32)/255
def wrapdraw(img,fn,x,y,r):
    for ox in(-S,0,S):
        for oy in(-S,0,S):
            if -r<x+ox<S+r and -r<y+oy<S+r: fn(img,x+ox,y+oy)
def ramp(t,cols):
    t=np.clip(t,0,.9999)*(len(cols)-1);i=t.astype(int);f=(t-i)[...,None];C=np.array([hx(c) for c in cols]);return C[i]*(1-f)+C[i+1]*f
def light(h,k=3): gx=np.roll(h,-1,1)-np.roll(h,1,1);gy=np.roll(h,-1,0)-np.roll(h,1,0);return 1-(gx*.6+gy*.8)*k
def save(n,im,q=86): Image.fromarray((np.clip(im,0,1)*255).astype(np.uint8)).save(f'../out/{n}.webp',quality=q,method=6)
# herbe rase
im=(ramp(fbm(6,5,seed=2),('#33501f','#41632a','#4f7431'))*.8).astype(np.float32).copy()
for i in range(15000):
    x,y=rg.random(2)*S;a=rg.normal(-1.57,.75);l=rg.uniform(7,17);t=i/15000;c=ramp(np.array([[rg.random()*.6+t*.4]]),('#2f4b1c','#4d7530','#6b9440','#93b152'))[0,0]*(.62+.42*t)
    wrapdraw(im,lambda m,X,Y:cv2.line(m,(int(X*8),int(Y*8)),(int((X+math.cos(a)*l)*8),int((Y+math.sin(a)*l)*8)),c.tolist(),1+(i%5==0),cv2.LINE_AA,3),x,y,20)
save('t_herbe',im)
# chemin de terre
h=fbm(4,7,.55,3);im=ramp(h*1.5-.3,('#6b4f35','#8d6c48','#a98659','#c1a175'))*light(h,2.5)[...,None];im=im.astype(np.float32).copy()
for i in range(520):
    x,y=rg.random(2)*S;r=rg.uniform(2,9)*(1 if i%9 else 1.5);a=rg.uniform(0,180);c=ramp(np.array([[rg.random()]]),('#7d7468','#a39a8b','#c0b6a4'))[0,0]
    def f(m,X,Y): cv2.ellipse(m,(int(X+1.5),int(Y+2)),(int(r),int(r*.72)),a,0,360,(.30,.22,.15),-1,cv2.LINE_AA);cv2.ellipse(m,(int(X),int(Y)),(int(r),int(r*.72)),a,0,360,(c*.8).tolist(),-1,cv2.LINE_AA);cv2.ellipse(m,(int(X-r*.15),int(Y-r*.18)),(max(1,int(r*.7)),max(1,int(r*.48))),a,0,360,(c*1.05).tolist(),-1,cv2.LINE_AA)
    wrapdraw(im,f,x,y,14)
save('t_terre',cv2.GaussianBlur(im,(0,0),.6))
# sable
h=fbm(3,8,.6,4);rp=np.sin((np.arange(S)[:,None]/S*TAU*14 if False else np.arange(S)[:,None]/S*2*math.pi*14)+fbm(4,3,seed=9)*7)*.5+.5
im=ramp(h*.9+rp*.16-.05,('#a98d62','#c9ae7e','#dfc99b','#eedcb4'))*light(h*.6+rp*.05,3)[...,None];im+=rg.normal(0,.03,(S,S,1));save('t_sable',im)
# roche : fissures de Voronoi
pts=rg.random((46,2))*S;yy,xx=np.mgrid[0:S,0:S].astype(np.float32);wx=xx+(fbm(5,4,seed=11)-.5)*70;wy=yy+(fbm(5,4,seed=12)-.5)*70;D=[];
for p in pts: dx=np.abs(wx-p[0])%S;dx=np.minimum(dx,S-dx);dy=np.abs(wy-p[1])%S;dy=np.minimum(dy,S-dy);D.append(np.hypot(dx,dy*1.5))
D=np.sort(np.stack(D),0);cr=np.clip((D[1]-D[0])/15,0,1);h=fbm(5,7,.55,5)*.75+.4*np.clip(D[1]-D[0],0,60)/60
im=ramp(h*.9-.05,('#4e4c4c','#75726f','#989389','#b9b2a4'))*light(h,2.6)[...,None]*(.42+.58*cr**.6)[...,None];ms=np.clip(fbm(4,6,seed=6)*3.2-1.75,0,1)[...,None]*.55;im=im*(1-ms)+ramp(fbm(20,4,seed=8),('#46591f','#7a8f42'))*ms;save('t_roche',im)
# litiere de foret
im=(ramp(fbm(6,6,seed=7),('#2e2417','#443421','#5a4529'))).astype(np.float32).copy()
for i in range(2700):
    x,y=rg.random(2)*S;r=rg.uniform(5,11);a=rg.uniform(0,360);t=i/2700;c=ramp(np.array([[rg.random()]]),('#5a3a1c','#8a5a28','#b07a34','#7c6a30','#c4933f'))[0,0]*(.45+.5*t)
    def f(m,X,Y): cv2.ellipse(m,(int(X+1),int(Y+2)),(int(r),int(r*.45)),a,0,360,(.13,.09,.05),-1,cv2.LINE_AA);cv2.ellipse(m,(int(X),int(Y)),(int(r),int(r*.45)),a,0,360,c.tolist(),-1,cv2.LINE_AA);q=math.radians(a);cv2.line(m,(int(X-r*math.cos(q)),int(Y-r*math.sin(q))),(int(X+r*math.cos(q)),int(Y+r*math.sin(q))),(c*.62).tolist(),1,cv2.LINE_AA)
    wrapdraw(im,f,x,y,14)
save('t_litiere',im)
# neige/aiguilles d'altitude
h=fbm(4,7,.5,21);im=ramp(h*1.3-.15,('#a9b8cc','#d3deea','#eef4fa','#ffffff'))*(.9+.1*light(h,1.5))[...,None];save('t_neige',im)
# bruit (r: fbm doux, g: fbm fin, b: vagues)
w=fbm(6,5,.55,31);n=np.stack([fbm(4,6,seed=30),fbm(16,5,seed=32),w],-1);n=(n-n.min((0,1)))/(n.max((0,1))-n.min((0,1)));Image.fromarray((n*255).astype(np.uint8)).save('../out/t_bruit.webp',quality=92)
# batiments : 4x2 tuiles de 256
T=256;A=np.zeros((T*2,T*4,3),np.float32);Em=np.zeros((T*2,T*4),np.float32)
def tn(f,o=5,seed=0,ax=1): return fbm(f,o,.55,seed,ax)[:T,:T]
def put(i,im): A[(i//4)*T:(i//4+1)*T,(i%4)*T:(i%4+1)*T]=np.clip(im,0,1)
def stones(seed,cols,n=7,mort='#6d655a'):
    im=np.ones((T,T,3),np.float32)*hx(mort)*.75;r=np.random.default_rng(seed);hh=T//n
    for j in range(n):
        x=-r.integers(0,30)
        while x<T:
            w=int(r.integers(26,58));c=ramp(np.array([[r.random()]]),cols)[0,0];y=j*hh
            cv2.rectangle(im,(x+3,y+3),(x+w-3,y+hh-3),c.tolist(),-1);cv2.rectangle(im,(x+3,y+3),(x+w-3,y+hh-3),(c*.7).tolist(),2,cv2.LINE_AA);cv2.line(im,(x+5,y+5),(x+w-6,y+5),(c*1.2).tolist(),2,cv2.LINE_AA);x+=w
    im=cv2.GaussianBlur(im,(0,0),1.3);return im*(.72+.6*tn(10,6,seed)[...,None])
def planks(seed,cols,n=6,vert=True):
    im=np.zeros((T,T,3),np.float32);r=np.random.default_rng(seed);w=T/n;g=tn(24,5,seed,ax=.08)
    for i in range(n): a,b=int(i*w),int((i+1)*w);im[:,a:b]=ramp(np.array([[r.random()]]),cols)[0,0];im[:,a:a+3]*=.35;im[:,b-2:b]*=.7
    im=im*(.55+.9*g[...,None]);return im if vert else im.transpose(1,0,2)
put(0,stones(1,('#8d8577','#aaa191','#c4baa6')))
pl=ramp(tn(5,6,3)*1.3-.1,('#cdbb98','#e2d4b4','#efe5cb'));bm=planks(5,('#4d3826','#5d4530'),1)
for a,b in((0,18),(T-18,T)): pl[:,a:b]=bm[:,:b-a]
for a,b in((0,16),(T-16,T),(118,134)): pl[a:b,:]=bm[:,:b-a].transpose(1,0,2)
mk=np.zeros((T,T),np.uint8);cv2.line(mk,(10,T-12),(122,126),255,15,cv2.LINE_AA);cv2.line(mk,(T-10,T-12),(T-122,126),255,15,cv2.LINE_AA);k=(mk/255.)[...,None];pl=pl*(1-k)+bm*k*.95;put(1,pl)
sl=np.zeros((T,T,3),np.float32);r=np.random.default_rng(9)
for j in range(-1,9):
    for i in range(-1,9):
        x=i*32+(16 if j%2 else 0);y=j*32;c=ramp(np.array([[r.random()]]),('#4a5a6c','#5f7084','#76879a','#56656a'))[0,0];p=np.array([[x,y-2],[x+31,y-2],[x+31,y+26],[x+25,y+36],[x+6,y+36],[x,y+26]]);cv2.fillPoly(sl,[p],(c*.95).tolist(),cv2.LINE_AA)
for j in range(9,-2,-1):
    for i in range(-1,9):
        x=i*32+(16 if j%2 else 0);y=j*32;r2=np.random.default_rng((i%8)*37+(j%8)*101);c=ramp(np.array([[r2.random()]]),('#46566a','#5c6d82','#75879b','#59696b'))[0,0];p=np.array([[x+1,y-6],[x+31,y-6],[x+31,y+25],[x+25,y+35],[x+7,y+35],[x+1,y+25]]);cv2.fillPoly(sl,[p+[0,3]],(c*.35).tolist(),cv2.LINE_AA);cv2.fillPoly(sl,[p],c.tolist(),cv2.LINE_AA);cv2.line(sl,(x+3,y+26),(x+28,y+26),(c*1.18).tolist(),1,cv2.LINE_AA)
put(2,sl*(.72+.56*tn(14,5,11)[...,None]))
put(3,planks(7,('#6d4a2c','#7e5836','#8c6440')))
d=planks(12,('#5a3420','#6a3f27'),4);cv2.rectangle(d,(0,0),(T-1,T-1),(.22,.14,.09),26)
for y in(60,190): cv2.rectangle(d,(16,y-9),(T-60,y+9),(.13,.13,.14),-1);[cv2.circle(d,(x,y),4,(.32,.32,.34),-1,cv2.LINE_AA) for x in(34,94,154)]
cv2.circle(d,(T-46,128),13,(.82,.63,.28),-1,cv2.LINE_AA);cv2.circle(d,(T-49,124),5,(1,.9,.6),-1,cv2.LINE_AA);put(4,d)
wd=planks(15,('#5d4530','#6a4f36'),3);gl=ramp(tn(4,4,17),('#e9a94a','#ffd98a','#fff0bd'));wd[24:T-24,24:T-24]=gl[24:T-24,24:T-24]
for a in(122,): wd[24:T-24,a:a+12]=hx('#4d3826');wd[a:a+12,24:T-24]=hx('#4d3826')
put(5,wd);e=np.zeros((T,T),np.float32);e[24:T-24,24:T-24]=1;e[:,122:134]=0;e[122:134,:]=0;Em[T:2*T,T:2*T]=e
put(6,planks(21,('#7a5836','#8e6a42','#9c7850'),7,False));th=planks(25,('#a5773a','#c0903f','#d2a653'),16);put(7,th*(.7+.5*tn(30,4,4)[...,None]))
Image.fromarray((np.dstack([np.clip(A,0,1),1-Em*.75])*255).astype(np.uint8)).save('../out/t_bati.webp',quality=88,exact=True)
L=[Image.open(f'../out/{n}.webp').convert('RGB').resize((384,384)) for n in('t_herbe','t_terre','t_sable','t_roche','t_litiere','t_neige','t_bruit')];W=Image.new('RGB',(384*4,384*2+384))
for i,l in enumerate(L): W.paste(l,((i%4)*384,(i//4)*384))
W.paste(Image.open('../out/t_bati.webp').convert('RGB').resize((768,384)),(0,768));W.save('/tmp/tex.png')
