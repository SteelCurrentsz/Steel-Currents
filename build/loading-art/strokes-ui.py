import numpy as np, cv2, subprocess
r=np.random.default_rng(7)
def n1(w,h,sx,sy):
    return cv2.resize(r.random((max(2,int(h/sy))+2,max(2,int(w/sx))+2)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def stroke(w,h,core,ragL,ragR):
    Y,X=np.mgrid[0:h,0:w].astype(np.float32);v=(Y/h-.5)*2
    top=n1(w,h,46,h*4)*.5+n1(w,h,11,h*4)*.22;br=n1(w,h,170,2.2)*.6+n1(w,h,60,1.4)*.4
    a=ss(1,.78,np.abs(v)/core+(top-.36)*.55)
    endL=ss(0,1,(X-ragL*br*1.6)/8);endR=ss(0,1,((w-X)-ragR*br*1.6)/8)
    a*=endL*endR*(1-.75*ss(.66,.8,br)*ss(.3,.9,np.abs(v)));return X,Y,v,a,br
W,H=880,34
X,Y,v,a,br=stroke(W,H,.86,46,46)
c=np.zeros((H,W,3),np.float32);c[:]=(34,28,26);c+=(br[...,None]-.5)*np.array([60,48,40])+(-v[...,None])*8
save=lambda n,c,a:cv2.imwrite(n+'.png',np.dstack([np.clip(c,0,255)[...,::-1],np.clip(a,0,1)*255]).astype(np.uint8))
save('track',c,a*.86)
X,Y,v,a,br=stroke(W,H,.62,120,3)
t=X/W;C=lambda *q:np.array(q,np.float32);m=lambda p,q,k:p*(1-k[...,None])+q*k[...,None]
c=m(np.broadcast_to(C(122,58,46),(H,W,3)),C(206,98,46),ss(.1,.62,t+(br-.5)*.3));c=m(c,C(242,172,88),ss(.6,.97,t+(br-.5)*.3)*ss(.9,.1,np.abs(v+.1)))
c=m(c,C(255,240,200),ss(.82,1.0,t+(br-.5)*.2)*ss(.42,.0,np.abs(v+.08)));c+=(br[...,None]-.5)*42
save('fill',c,a*(.35+.65*ss(0,.4,t)))
# the shell, brushed over
s=cv2.imread('shell-src.png',-1).astype(np.float32);h,w=s.shape[:2];Y,X=np.mgrid[0:h,0:w].astype(np.float32)
dx=(n1(w,h,14,9)-.5)*7;dy=(n1(w,h,22,9)-.5)*5;s[...,:3]*=s[...,3:]/255
s=cv2.remap(s,X+dx,Y+dy,cv2.INTER_LINEAR);al=s[...,3:]/255;c=s[...,:3]/np.maximum(al,.02)
c=cv2.bilateralFilter(c.astype(np.float32),7,40,5);c+=((n1(w,h,60,2.4)-.5)*46+(n1(w,h,9,2)-.5)*22)[...,None]
cv2.imwrite('shell.png',np.dstack([np.clip(c,0,255),al*255]).astype(np.uint8))
