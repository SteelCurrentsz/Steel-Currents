import numpy as np, cv2, sys
from scipy.ndimage import gaussian_filter as gf
b=np.load('base.npy');H,W=b.shape[:2];r=np.random.default_rng(3)
hb=np.load('herobox.npy')
g=cv2.cvtColor(b,cv2.COLOR_RGB2GRAY).astype(np.float32)/255
gx=cv2.Sobel(g,5,1,0,ksize=5);gy=cv2.Sobel(g,5,0,1,ksize=5)
Jx=gf(gx*gx,7);Jy=gf(gy*gy,7);Jxy=gf(gx*gy,7);th=.5*np.arctan2(2*Jxy,Jx-Jy)+np.pi/2
det=gf(np.abs(gx)+np.abs(gy),5);det/=np.percentile(det,97)
canvas=cv2.GaussianBlur(b,(0,0),14).astype(np.float32)
detail=np.zeros((H,W),np.float32);detail[max(0,hb[1]-10):hb[1]+hb[3]-14,hb[0]:hb[0]+hb[2]]=1
# strokes with bristle marks
for rad,dens,amt in((26,1.0,.95),(13,1.3,.9),(7,1.4,.88),(3.6,1.2,.8)):
    src=cv2.GaussianBlur(b,(0,0),rad*.35).astype(np.float32)
    n=int(W*H/(rad*rad*7)*dens);xs=r.integers(0,W,n);ys=r.integers(0,H,n)
    err=np.abs(src-canvas).mean(-1);jit=r.normal(0,7,(n,3));jv=r.normal(0,8,n)
    cur=np.clip(canvas,0,255).astype(np.uint8).copy()
    hgt=np.zeros((H,W),np.uint8)
    for i in range(n):
        x,y=int(xs[i]),int(ys[i])
        if rad<14 and err[y,x]<5+r.random()*7: continue
        if rad>10 and detail[y,x] : continue
        a=th[y,x]+r.normal(0,.16);L=rad*r.uniform(1.6,4.2)*(1-.4*min(1,det[y,x]));dx,dy=np.cos(a)*L,np.sin(a)*L
        c=np.clip(src[y,x]+jit[i]*.55+jv[i]*.7,0,255);k=r.normal(0,.22)
        mx,my=x-dy*k,y+dx*k
        p=np.array([[x-dx,y-dy],[(x-dx+2*mx+0)/3,(y-dy+2*my)/3],[(x+dx+2*mx)/3,(y+dy+2*my)/3],[x+dx,y+dy]],np.float32).astype(np.int32)
        cv2.polylines(cur,[p],False,c.tolist(),max(1,int(rad*r.uniform(.7,1.25))),cv2.LINE_AA)
    canvas=canvas*(1-amt)+cur*amt
# the ships keep their drawing
f=cv2.edgePreservingFilter(b,flags=1,sigma_s=9,sigma_r=.28).astype(np.float32)
f=cv2.detailEnhance(f.astype(np.uint8),sigma_s=6,sigma_r=.12).astype(np.float32)
keep=gf(detail,6)*.72;edge=np.clip(gf((np.abs(b.astype(np.float32)-cv2.GaussianBlur(b,(0,0),5)).mean(-1)>14).astype(np.float32),2)*1.3,0,1)
m=np.clip(keep*edge+.22*edge,0,.88)[...,None];canvas=canvas*(1-m)+f*m
# impasto, canvas weave, varnish
l=cv2.cvtColor(np.clip(canvas,0,255).astype(np.uint8),cv2.COLOR_RGB2GRAY).astype(np.float32)
bump=(l-gf(l,2.2))*.35;canvas+=np.clip(np.roll(bump,1,0)-np.roll(bump,-1,0),-9,9)[...,None]*.8
Y,X=np.mgrid[0:H,0:W];wv=(np.sin(X*2*np.pi/4.2)*np.cos(Y*np.pi/4.2)+np.sin(Y*2*np.pi/4.2)*np.cos(X*np.pi/4.2))
canvas+=(wv*2.6+r.normal(0,3,(H,W)))[...,None]
v=((X-W/2)/(W*.62))**2+((Y-H/2)/(H*.66))**2;canvas*=(1-.28*np.clip(v,0,1.2)**1.5)[...,None]
c=np.clip(canvas/255,0,1);c=c+(c-c**2)*(c-.5)*.9;c*=np.array([1.03,1.0,.95]);c=c*.96+.012
o=(np.clip(c,0,1)*255).astype(np.uint8)
cv2.imwrite('paint.png',o[...,::-1]);cv2.imwrite('look.jpg',cv2.resize(o,(1600,900),interpolation=cv2.INTER_AREA)[...,::-1])
