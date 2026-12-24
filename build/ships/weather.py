"""The weathered paint of the ships made in Blender for the game, for client/js/render/germanLook.js:
a tile of plating, a tile of teak, and the streaks of rust, dirt and salt down the whole of her side.
All of it is made here from noise and drawn seams. Nothing photographed.

    python3 build/ships/weather.py

The streaks start at the Bismarck's own scuttles, scuppers and hawse pipes (bismarck.py's `sides`)."""
import base64, io, os
import numpy as np; from PIL import Image, ImageFilter
R=np.random.default_rng(7)
def fbm(h,w,sy,sx,oct=5,g=.55):
    "periodic noise, stretched by sy,sx (pixels of its broadest blot)"
    fy=np.fft.fftfreq(h)[:,None]*sy; fx=np.fft.rfftfreq(w)[None]*sx; k=np.sqrt(fy**2+fx**2); a=1/(1+k**2)**(1.05)*(k<2**oct); a[0,0]=0
    n=np.fft.irfft2(np.fft.rfft2(R.standard_normal((h,w)))*a,s=(h,w)); return n/n.std()
def sm(x,a,b): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def blur(a,s): # periodic
    h,w=a.shape; return np.fft.irfft2(np.fft.rfft2(a)*np.exp(-2*(np.pi*s)**2*(np.fft.fftfreq(h)[:,None]**2+np.fft.rfftfreq(w)[None]**2)),s=(h,w))
def runs(src,px,rng_len):
    "drag marks down the wall from what is in src: exponential fall"
    out=np.zeros_like(src); c=np.zeros(src.shape[1]); d=np.exp(-1/rng_len)
    for it in range(2):
        for y in range(src.shape[0]): c=np.maximum(c*d,src[y]); out[y]=c
    return out
def steel(W=2048,H=1024,m=128.0,seam=1.0,wear=1.0):  # 16 m by 8 m
    v=np.ones((H,W)); hgt=np.zeros((H,W)); rgb=np.ones((H,W,3)); x=np.arange(W)/m; y=np.arange(H)/m
    # plates in strakes 1.33 m deep, butts staggered
    ns=6; st=H/ns; seams=np.zeros((H,W)); riv=np.zeros((H,W))
    for i in range(ns):
        y0,y1=int(i*st),int((i+1)*st); off=(i%2)*2.4+R.uniform(-.4,.4); bx=[(off+4*k+R.uniform(-.5,.5))%16 for k in range(4)]; bx.sort()
        for k,b in enumerate(bx):
            a=int(b*m); e=int((bx[(k+1)%4]+(16 if k==3 else 0))*m); ix=np.arange(a,e)%W; v[y0:y1][:,ix]*=1+R.normal(0,.035); hgt[y0:y1][:,ix]+=R.normal(0,.12)
            seams[y0:y1,(a-1)%W]=1; seams[y0:y1,a%W]=1
            for yy in range(y0+7,y1-4,11):
                for q in (-7,8): riv[yy%H,(a+q)%W]=1
        seams[y0,:]=1; seams[(y0+1)%H,:]=.7
        for xx in range(4,W,11): riv[(y0+8)%H,xx]=1; riv[(y0-7)%H,xx]=1
    if seam==0: riv*=0; seams*=0
    # oil-canning between frames 0.75 m apart
    dent=np.sin(2*np.pi*x/.7619)[None]*(.5+.5*sm(fbm(H,W,500,500),-1,1)); hgt+=dent*.35
    big=fbm(H,W,420,560); mid=fbm(H,W,90,120); fine=fbm(H,W,9,9,4); streak=fbm(H,W,420,13,7); streak2=fbm(H,W,900,34,7)
    v*=1+.055*big+.035*mid+.014*fine
    v*=1-.20*wear*sm(streak,.6,2.4)-.15*wear*sm(streak2,.4,2.0)+.05*sm(-streak,.8,2.4)
    # patches touched up with fresh paint
    for _ in range(16):
        a,b,c,d=R.integers(0,W),R.integers(0,H),R.integers(30,150),R.integers(25,100); iy=(np.arange(b,b+d))%H; ix=(np.arange(a,a+c))%W; v[np.ix_(iy,ix)]*=1+R.choice([-.07,-.05,.05,.07])
    grime=blur(seams,3.0); v*=1-.36*seam*np.clip(blur(seams,.7)*1.5,0,1)*sm(mid,-2,.6)-.32*seam*np.clip(grime*3,0,.6)*sm(mid,-1,1); v*=1-.13*wear*sm(big,.2,1.7)
    rb=blur(riv,1.1)*9; v*=1-.05*np.clip(rb,0,1); hgt+=np.clip(rb,0,1)*.8-blur(seams,.9)*2.2
    dirt=runs((seams>0)*sm(streak,.2,1.6)*.8,m,150); v*=1-.22*dirt*sm(streak,.0,1.5)
    rgb*=v[...,None]
    # rust: out of seams and rivets here and there, and its runs
    seed=np.zeros((H,W)); hot=sm(fbm(H,W,140,110),1.25,2.3); seed=np.maximum(seed,(seams>0)*hot); seed=np.maximum(seed,(blur(riv,.8)>.06)*sm(fbm(H,W,120,120),1.5,2.4)); chips=(fine>2.35)*sm(mid,.5,1.8); seed=np.maximum(seed,chips*.9)
    ru=blur(seed,1.0)*1.6; rr=blur(runs(np.clip(ru,0,1)*sm(fbm(H,W,60,7,6),-.2,1.2),m,95),1.0); k=np.clip(ru*.95+rr*.5,0,.85)[...,None]
    col=np.array([1.02,.56,.34]); rgb=rgb*(1-k)+rgb*col*k
    return rgb,hgt
def save(rgb,name,mean=.80):
    rgb=rgb/rgb.mean(); a=np.clip(rgb*mean,0,1); Image.fromarray((a**(1/2.2)*255+.5).astype('u1')).save(name)
def nrm(h,name,s):
    gx=(np.roll(h,-1,1)-np.roll(h,1,1))*s; gy=(np.roll(h,-1,0)-np.roll(h,1,0))*s; z=np.ones_like(h); l=np.sqrt(gx**2+gy**2+1); Image.fromarray(((np.stack([-gx/l,gy/l,z/l],-1)*.5+.5)*255+.5).astype('u1')).save(name)
def teak(W=2048,H=2048,m=256.0): # 8 m athwart (x) by 8 m along (y); planks run along y
    n=62; pw=W/n; X=np.arange(W); k=(X/pw).astype(int); fr=(X/pw)%1; c=np.zeros((H,W,3)); base=np.array([1,1,1.]); hgt=np.ones((H,W))
    grain=fbm(H,W,700,3.2,7); wear=fbm(H,W,500,420); wet=fbm(H,W,260,300); v=np.ones((H,W)); warm=np.zeros((H,W)); lines=np.zeros((H,W))
    for i in range(n):
        ix=np.where(k==i)[0]; b=int(((i*3)%8+R.uniform(-.2,.2))/8*H)%H; cut=[b]
        t=R.normal(0,.075); v[:,ix]*=1+t; warm[:,ix]+=R.normal(0,.5); lines[np.ix_([b,(b+1)%H,(b+2)%H],ix)]=1
        half=(np.arange(H)-b)%H<H/2; v[np.ix_(half,ix)]*=1+R.normal(0,.04)
        for q in (.12,-.12):
            yy=int(b+q*m)%H; cx=int((i+.5)*pw)%W; v[np.ix_([(yy+d)%H for d in range(-3,4)],[(cx+d)%W for d in range(-3,4)])]*=.8
    e=np.minimum(fr,1-fr)*pw; lines=np.maximum(lines,np.repeat((e<1.5)[None],H,0)*1.0)
    v*=1+.06*grain*.8+.07*wear; v*=1-.20*sm(wet,.6,2.0); v*=1-.62*blur(lines,.6)*1.1
    v*=1-.10*sm(fbm(H,W,40,40),1.2,2.4)
    g=sm(wear,-.6,1.6)[...,None]; tint=(1-g)*np.array([1.06,.99,.90])+g*np.array([.98,1.0,1.02]); tint=tint*(1+warm[...,None]*np.array([.03,0,-.035]))
    return v[...,None]*tint,1-blur(lines,.8)*1.4+.05*grain
def streaks():
    side_=[]; global R
    W,H=8192,512; Z0,Z1,Y0,Y1=-126,126,-1.0,10.5; pz=W/(Z1-Z0); py=H/(Y1-Y0)
    for side,seed in (('p',3),('s',11)):
        R=np.random.default_rng(seed); lerp=lambda a,b,t:a+(b-a)*t
        rust=np.zeros((H,W)); dirt=np.zeros((H,W)); col=lambda z:int((z-Z0)*pz); row=lambda y:int((Y1-y)*py)
        def spot(a,z,y,w,h,k): c,r_=col(z),row(y); hw=max(1,int(w*pz)); a[max(0,r_):r_+max(1,int(h*py)),max(0,c-hw):c+hw+1]=np.maximum(a[max(0,r_):r_+max(1,int(h*py)),max(0,c-hw):c+hw+1],k)
        for z0,z1,n,v in ((76,113,17,4.25),(78,110,13,1.85),(-80,-112,14,4.0),(-82,-108,10,1.9)):
            for i in range(n):
                z=lerp(z0,z1,i/(n-1)); y=v+(.35 if z0>0 and z>100 else 0); spot(dirt,z,y-.2,.14,.05,R.uniform(.35,.9)); 
                if R.random()<.55: spot(rust,z+R.uniform(-.08,.08),y-.2,R.uniform(.03,.09),.05,R.uniform(.3,.95))
        spot(rust,106.4,6.5,.34,.2,1); spot(rust,106.1,6.3,.12,.2,1); spot(rust,107.0,6.6,.1,.2,.9); spot(dirt,106.4,6.6,.7,.3,1)
        z=-120
        while z<120:                                      # scuppers at her deck's edge, and discharges low on her side
            spot(dirt,z,5.6+max(0,(z-60)/60)**2*3.0,R.uniform(.05,.16),.05,R.uniform(.4,1)); 
            if R.random()<.45: spot(rust,z,5.4+max(0,(z-60)/60)**2*3.0,R.uniform(.02,.07),.05,R.uniform(.3,.8))
            z+=R.uniform(2.2,6.5)
        for _ in range(26): z=R.uniform(-70,72); y=R.uniform(1.0,2.8); spot(rust,z,y,R.uniform(.05,.14),.1,R.uniform(.5,1)); spot(dirt,z,y,.2,.1,.8)
        for z in range(-104,104,13): spot(rust,z,3.3,.05,.05,R.uniform(.2,.8))
        q=(R.random(W)<.018)*R.uniform(.2,.8,W); rust[row(2.86)]=np.maximum(rust[row(2.86)],np.where((np.arange(W)>col(-73))&(np.arange(W)<col(73)),q,0))        # the ledge of her belt weeps
        br=.55+.45*sm(fbm(H,W,200,5,6),-1,1); D_=blur(runs(dirt,1,105)*br,1.0); K=blur(runs(rust,1,95)*br,1.3)*1.5
        y=Y1-(np.arange(H)+.5)/py; big=fbm(H,W,160,900); vs=fbm(H,W,300,11,6)
        v=1+.06*big+.05*np.repeat(fbm(8,W,3,1400)[:1],H,0); v*=1-.13*sm(vs,.5,2.3); v*=1-.42*np.clip(D_,0,1)
        line=.75+.28*fbm(4,W,2,300)[:1]+.10*fbm(4,W,2,30)[:1]; salt=np.exp(-((y[:,None]-line-.35)/.33)**2); v*=1+.13*salt*sm(vs,-1.5,1.5)
        scum=1-sm(y[:,None]-line,-.25,.35); 
        c=v[...,None]*np.ones(3); g=scum[...,None]*.55; c=c*(1-g)+c*np.array([.52,.55,.45])*g; k=np.clip(K,0,.9)[...,None]*.85; c=c*(1-k)+np.array([.80,.40,.20])*k*np.clip(v,.6,1.2)[...,None]
        side_.append(np.clip(c*.75,0,1))
    
    return side_

def small(a,w,h): return np.stack([np.asarray(Image.fromarray(a[...,k].astype('f4')).resize((w,h),Image.BOX if a.shape[1]%w==0 else Image.LANCZOS)) for k in range(3)],-1)
# (Kept as they are, not gamma coded: the game multiplies her paint by them.)
def url(a,q): b=io.BytesIO(); Image.fromarray((np.clip(a,0,1)*255+.5).astype('u1')).save(b,'JPEG',quality=q,subsampling=0); return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
norm=lambda a,m=.8: np.clip(a/a.mean()*m,0,1)
if __name__=='__main__':
    R=np.random.default_rng(7); wall=norm(steel(seam=.55,wear=1.25)[0]); full=norm(steel()[0]); wood=norm(teak()[0]); both=[]
    for o in streaks():
        z=-126+252*(np.arange(8192)+.5)/8192; y=10.5-11.5*(np.arange(512)+.5)/512; u=((z/16)%1*2048).astype(int); v=((-y/8)%1*1024).astype(int)
        both.append(small(o,4096,256)*small(full[v][:,u],4096,256))
    out=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../client/js/render/germanLook.data.js')
    open(out,'w').write(f'''// Generated by build/ships/weather.py: her plating, her teak and the streaks down her side,
// made from noise and drawn seams for Steel Currents. Nothing photographed.
// Do not hand-edit. Each tile and how many metres of ship it covers, across and up.
export const STEEL = {{ metres: [16, 8], src: "{url(small(norm(wall**1.35,.74),1024,512),82)}" }};
export const WOOD = {{ metres: [8, 8], src: "{url(small(wood,768,768),82)}" }};
// Her whole side: from z -126 to 126 along it and y -1 to 10.5 up it, port over starboard.
export const SIDE = {{ z: [-126, 126], y: [-1, 10.5], src: "{url(norm(np.concatenate(both)**1.45,.6),80)}" }};
'''); print(os.path.getsize(out)//1024,'KB')
