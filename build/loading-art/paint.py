# An oil-on-canvas sea battle, painted over the game's own ships.
import numpy as np, cv2
from scipy.ndimage import gaussian_filter as gf, map_coordinates
R=np.random.default_rng(42)
W,H=2400,1350; HZ=800
Y,X=np.mgrid[0:H,0:W].astype(np.float32)
def noise(sx,sy,oct=5,seed=0,w=W,h=H):
    r=np.random.default_rng(seed);o=np.zeros((h,w),np.float32);a=1;t=0
    for i in range(oct):
        gx=max(2,int(w/sx))+3;gy=max(2,int(h/sy))+3
        o+=a*cv2.resize(r.random((gy,gx),np.float32),(w,h),interpolation=cv2.INTER_CUBIC);t+=a;a*=.52;sx/=2;sy/=2
    o/=t;return np.clip((o-.5)*2.2+.5,0,1)
C=lambda *c:np.array(c,np.float32)
def mix(a,b,t):t=np.clip(t,0,1);t=t[...,None] if np.ndim(t)==2 else t;return a*(1-t)+b*t
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
img=np.zeros((H,W,3),np.float32)
# ---- sky
v=Y/HZ
img[:]=mix(np.broadcast_to(C(112,126,136),img.shape),np.broadcast_to(C(226,212,188),img.shape),ss(.05,1.0,v))
n1=noise(900,170,6,1);n2=noise(420,120,6,2);n3=noise(1300,300,6,3)
img=mix(img,C(238,230,214),ss(.5,.78,n1)*.85)
img=mix(img,C(92,98,106),ss(.52,.8,n2)*.6*ss(1.05,.2,v))
img=mix(img,C(96,78,68),ss(.55,.82,n3)*.75*ss(1.0,.35,v))
glow=np.exp(-(((X-820)/760)**2+((Y-700)/330)**2));img=mix(img,C(250,216,160),glow*.62)
def over(col,al):
    global img
    img=mix(img,col,al)
def puff(cx,cy,r,lit,dark,seed,a=1.,sq=1.,light=(-.55,-.7)):
    """a billow of smoke: a ball with a torn edge, lit from up left"""
    global img
    m=int(r*1.5);x0,x1=max(0,int(cx-m)),min(W,int(cx+m));y0,y1=max(0,int(cy-m)),min(H,int(cy+m))
    if x1-x0<4 or y1-y0<4:return
    x=(X[y0:y1,x0:x1]-cx)/r;y=(Y[y0:y1,x0:x1]-cy)/(r*sq)
    nn=NB[(y0+seed*37)%600:(y0+seed*37)%600+(y1-y0),(x0+seed*91)%1200:(x0+seed*91)%1200+(x1-x0)]
    nn=cv2.resize(nn,(x1-x0,y1-y0))
    d=np.sqrt(x*x+y*y)+(nn-.5)*.75
    al=ss(1.02,.8,d)*a
    z=np.sqrt(np.clip(1-d*d,0,1));l=np.clip(x*light[0]+y*light[1]+z*.45+(nn-.5)*.7,0,1)
    img[y0:y1,x0:x1]=mix(img[y0:y1,x0:x1],mix(np.broadcast_to(dark,al.shape+(3,)),lit,ss(.05,.85,l)),al)
NB=noise(70,70,5,9,3000,2400)
def splash(cx,base,h,w,lo,hi,sh,seed,a=1.):
    """a shell splash: jets thrown up, each a tapering spout, frayed at the head"""
    global img
    r=np.random.default_rng(seed);al=np.zeros((H,W),np.float32);sd=np.zeros((H,W),np.float32)
    x0,x1=max(0,int(cx-w*1.6)),min(W,int(cx+w*1.6));sl=np.s_[:,x0:x1]
    x=X[sl];y=Y[sl];fr=cv2.resize(r.random((int(H/38)+2,int((x1-x0)/9)+2),np.float32),(x1-x0,H),interpolation=cv2.INTER_CUBIC)
    fine=cv2.resize(r.random((int(H/14)+2,int((x1-x0)/6)+2),np.float32),(x1-x0,H),interpolation=cv2.INTER_CUBIC)
    A=np.zeros_like(x);S=np.zeros_like(x)
    for i in range(16):
        u=r.normal(0,.42);u=np.clip(u,-.8,.8);hh=h*(1-.55*abs(u)**1.6)*r.uniform(.66,1.0);ww=w*r.uniform(.26,.46)
        t=(base-y)/hh;px=cx+u*w*(.42+.62*np.clip(t,0,1)**.8)
        q=np.abs(x-px)/(ww*(1.0-.38*np.clip(t,0,1)**3)+1)
        d=q+(fr-.5)*.7+(fine-.5)*.35+2.6*np.clip(t-.86,0,1)*(.4+1.6*fr)
        a1=ss(1.05,.62,d)*(t>0)*ss(1.0,.86,t+(fine-.5)*.16)
        shade=np.clip(.5-(x-px)/(ww*2.2)+(fr-.5)*.9,0,1)
        S=S*(1-a1)+shade*a1;A=np.maximum(A,a1)
    S=gf(S/np.maximum(A,.05),3)
    col=mix(np.broadcast_to(sh,A.shape+(3,)),np.broadcast_to(lo,A.shape+(3,)),ss(.1,.45,S));col=mix(col,hi,ss(.5,.95,S))
    side=ss(cx-w*.2,cx+w*.9,x);col=mix(col,sh,side*.45)
    A*=a*(0.72+.28*ss(0,.35,(base-y)/h))
    img[sl]=mix(img[sl],col,A)
    # the foot: white water
    img=mix(img,mix(hi,C(250,244,230),.6),np.exp(-((X-cx)/(w*1.5))**2-((Y-base)/(h*.16+6))**2)*(Y<base+8)*.8*a)
    for k in range(12):
        puff(cx+r.normal(0,w*.75),base-abs(r.normal(0,h*.05)),r.uniform(.12,.3)*w,C(246,240,226),mix(sh,C(150,160,166),.6),int(r.integers(0,30)),.75,.6)
FN=noise(46,9,5,31);FN2=noise(150,16,4,32)
def foam(d,a=1.,sh=C(140,160,172)):
    '''white water where d (0..1) is high, torn by the run of the sea'''
    global img
    k=FN*.6+FN2*.4;al=ss(.0,.16,d-(1-k)*.92)*a
    sl=np.clip(.5+(k-np.roll(k,3,0))*7,0,1);img=mix(img,mix(np.broadcast_to(sh,img.shape),C(250,247,236),sl),al)
def ship(name,cx,wl,scale,flip=False,haze=0.,hc=C(200,196,186),gain=1.45,hzrow=None):
    global img
    a=cv2.imread(name+'.png',-1).astype(np.float32)
    ys,xs=np.where(a[...,3]>40);a=a[ys.min():ys.max()+1,xs.min():xs.max()+1]
    if flip:a=a[:,::-1]
    h,w=a.shape[:2];w2,h2=int(w*scale),int(h*scale)
    al=a[...,3:]/255;pm=np.dstack([a[...,:3][...,::-1]*al,al*255])
    pm=cv2.resize(pm,(w2,h2),interpolation=cv2.INTER_AREA)
    al=pm[...,3]/255;c=pm[...,:3]/np.maximum(al[...,None],.02)
    c=np.clip((c/255)**.8*255*gain,0,255);c=mix(c,C(128,136,146)*(c.mean(-1,keepdims=True)/110),.35)
    c=mix(c,np.broadcast_to(hc,c.shape),haze)
    if name=='hero':
        yy=np.linspace(0,1,h2)[:,None];L=c.mean(-1);k=1.0+.55*ss(.62,.28,yy)-.42*ss(.72,1.0,yy)
        c=c*k[...,None];b=noise(120,60,4,77,w2,h2);c*=(.84+.34*b)[...,None]
        c=mix(c,c*C(1.28,1.08,.84),ss(70,150,L)*.7);c=mix(c,c*C(.78,.92,1.12),ss(90,40,L)*.7)
        c=np.clip((c-92)*1.45+92,8,246)
    x0=int(cx-w2/2);y0=int(wl-h2)
    X0,X1=max(0,x0),min(W,x0+w2)
    s=np.s_[y0:y0+h2,X0:X1];cc=np.s_[:,X0-x0:X1-x0]
    img[s]=mix(img[s],c[cc],np.clip(al[cc]*1.1,0,1));return x0,y0,w2,h2
def flash(x,y,r,seed,dirx=-1):
    rr=np.random.default_rng(seed)
    for k in range(16):
        t=rr.random();puff(x+dirx*r*2.0*t+rr.normal(0,r*.25),y-r*.5*t+rr.normal(0,r*.3),r*(.35+.5*t)*rr.uniform(.7,1.2),C(255,214,110),C(186,96,34),int(rr.integers(0,30)),.95)
    for k in range(6):
        t=rr.random()*.6;puff(x+dirx*r*1.6*t,y-r*.3*t+rr.normal(0,r*.12),r*.36,C(255,250,214),C(255,206,92),int(rr.integers(0,30)),.9)
# ---- the far line
WH=(C(214,208,196),C(250,245,232),C(150,152,156))
OR=(C(204,112,74),C(244,186,136),C(140,84,86)); PU=(C(160,108,122),C(214,166,166),C(112,82,104))
for x,h,w,s in[(150,120,22,1),(505,150,24,2),(585,95,18,3),(1890,130,24,4),(2010,210,34,5),(2280,120,20,6)]:splash(x,HZ+4,h,w,*WH,s,.9)
a=ship('yam',330,HZ+8,.62,False,.2,C(196,186,170),1.0);b=ship('kon',690,HZ+5,.42,False,.34,C(196,186,170),1.0)
flash(250,HZ-52,20,3,-1);flash(618,HZ-32,12,4,-1)
for i in range(26):puff(385+i*17,HZ-112-i*3.1+R.normal(0,6),14+i*1.3,C(150,128,110),C(84,70,64),i,.62)
ship('dd2',2080,HZ+22,.7,False,.12,gain=1.05)
r=np.random.default_rng(5)
# ---- the dyed splashes behind her
splash(1010,HZ+30,560,108,*PU,21);splash(1110,HZ+34,690,135,*OR,22);splash(1670,HZ+26,470,92,*OR,23);splash(1590,HZ+24,330,60,*PU,24)
# ---- flak and aircraft
for i in range(26):
    x,y=r.uniform(1150,2330),r.uniform(50,330)
    if i<5:x=r.uniform(60,560)
    q=r.uniform(6,17)
    for k in range(5):puff(x+r.normal(0,q*.6),y+r.normal(0,q*.45),q*r.uniform(.5,1),C(110,92,84),C(38,32,34),int(r.integers(0,30)),.85)
# ---- the sea, in perspective
D=np.clip((Y-HZ)/(H-HZ),1e-3,1)
wz=1/(D+.045);wx=(X-W/2)*wz/W
def seaN(fx,fz,seed,oct=5):
    r=np.random.default_rng(seed);T=r.random((512,512)).astype(np.float32);o=0;a=1;t=0
    for i in range(oct):
        u=(wx*fx+wz*fz*.18)%512;vv=(wz*fz+seed*7)%512
        o=o+a*map_coordinates(T,[vv,u],order=1,mode='wrap');t+=a;a*=.55;fx*=2.03;fz*=2.03
    return o/t
s1=seaN(9,5.5,1);s2=seaN(26,13,2);ri=1-np.abs(s1*2-1);h_=(ri*.62+s2*.38)
gy=np.gradient(gf(h_,(1,2)),axis=0);gy/=(np.abs(gy).mean(axis=1,keepdims=True)+1e-5)
sea=mix(np.broadcast_to(C(142,150,150),img.shape),np.broadcast_to(C(44,66,84),img.shape),ss(0,.55,D))
sea=mix(sea,C(22,40,56),ss(.3,2.2,-gy)*.75);sea=mix(sea,C(148,166,172),ss(.4,2.4,gy)*.6)
ref=np.exp(-((X-1090)/330)**2)*ss(1.,.05,D);sea=mix(sea,C(226,140,86),ref*ss(.1,1.6,gy)*.75)
ref=np.exp(-((X-1650)/210)**2)*ss(.7,.03,D);sea=mix(sea,C(224,136,84),ref*ss(.1,1.6,gy)*.6)
sea=mix(sea,C(240,204,160),np.exp(-((X-700)/520)**2)*ss(.95,.0,D)*ss(.9,2.4,gy)*.7)
crest=ss(.80,.9,ri*.72+s2*.28)*ss(.1,.4,D);sea=mix(sea,C(236,238,230),crest*.9)
m=ss(HZ-1,HZ+3,Y+ (noise(300,300,3,8)-.5)*3);img=mix(img,sea,m)
for x,w,y,h in[(330,170,HZ+7,5),(690,110,HZ+5,4),(2080,330,HZ+22,8),(2230,260,HZ+30,9)]:foam(np.exp(-((X-x)/(w*.6))**2-((Y-y)/h)**2)*1.05)
for x,w in[(1010,190),(1110,230),(1670,170)]:foam(np.exp(-((X-x)/w)**2-((Y-HZ-34)/17)**2)*1.1,1,C(196,160,150))
FX,FY,FX2,FY2=np.loadtxt('fun.txt')
# ---- her funnel smoke, rolling away aft
def smoke(x0,y0,n,dx,seed):
    r=np.random.default_rng(seed);P=[]
    for i in range(n):
        t=i/n;P.append((x0+dx*t+r.normal(0,18*t+3),y0-36*np.sin(t*2.6)-60*t+r.normal(0,30*t+3)-34*t,13+120*t**.7*r.uniform(.6,1.1),t))
    for x,y,q,t in P[::-1]:puff(x,y,q,mix(C(150,112,90),C(172,146,126),t),mix(C(34,28,30),C(66,52,50),t),int(r.integers(0,30)),.93)
smoke(FX,FY,190,2500-FX,11);smoke(FX2,FY2,110,900,12)
# ---- the hero
WL=958
# her shadow and reflection on the water, under everything
sh=np.exp(-((Y-WL-26)/34)**2)*ss(420,560,X)*ss(1830,1640,X)*(Y>WL-14);img=mix(img,C(26,38,50),sh*.75*ss(.3,.6,FN2+.15))
hx,hy,hw,hh=ship('hero',1130,WL,1.0,gain=1.02)
np.save('herobox.npy',[hx,hy,hw,hh])
x0=hx+26;t=(X-x0)/(hw-26);y0=WL-13-13*np.clip(t,0,1.4)      # her waterline
on=ss(-.02,.0,t)
# wash along her side, the bow wave thrown up and curling back, the wake astern
foam(np.exp(-((Y-y0-3)/9)**2)*on*ss(1.05,.98,t)*.95)
lift=62*np.exp(-np.clip(t,0,9)/.045)+20*np.exp(-((t-.17)/.06)**2)
q=(y0+16-Y)/(lift+17);foam(ss(-.35,.05,q)*ss(1.06,.55,q)*ss(-.035,.0,t)*ss(.42,.1,t)*1.02)
arm=y0+14+ (t+.03)*150;foam(np.exp(-((Y-arm)/(10+42*np.clip(t,0,1)))**2)*ss(-.05,.0,t)*ss(.75,.1,t)*.86)
foam(np.exp(-((Y-WL+6-((t-1)*46))/(15+60*np.clip(t-.9,0,1)))**2)*ss(.86,1.0,t)*ss(1.75,1.0,t)*.95)
fr=np.random.default_rng(8)
for k in range(260):
    u=fr.random()**2;puff(x0-26*fr.random()+u*200,WL+4-fr.random()**1.6*74*np.exp(-u*3),fr.uniform(2,7),C(252,249,240),C(196,206,210),int(fr.integers(0,30)),.8,.8)
for g in np.loadtxt('guns.txt').reshape(-1,4):flash(hx+g[0],hy+g[1],g[2],int(abs(g[3])),np.sign(g[3]))
# ---- near splash, lower left, and spray across the front
splash(120,H+30,470,150,C(206,214,214),C(252,250,240),C(110,132,148),41)
# ---- paint it: strokes laid along the form, big to small
base=np.clip(img,0,255).astype(np.uint8);np.save('base.npy',base);cv2.imwrite('base.png',base[...,::-1])
