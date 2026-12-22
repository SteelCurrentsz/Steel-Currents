import numpy as np
from scipy.optimize import least_squares
from osc_cam import cam
C=(750,504); R=.6477
m2=lambda x,y:((420+x/3)*1.5625,(y/3)*1.5625)
m1=lambda x,y:((130+x/3)*1.5625,(120+y/3)*1.5625)
m3=lambda x,y:((660+x/5)*1.5625,(330+y/5)*1.5625)
# params: cam8, xw(outer face of felloe), zw(axle z=0) ; shield: yh,zh(z at hinge), ks, xh, yt, kf, xt ; yb, xb (bottom inner corner) ; muzzle y,z ; bore elev e
def pts(q):
    xw,yh,zh,ks,xh,yt,kf,xt,yb,xb,ym,zm,e,xf0,kf2,yar,hp,zb,aw,ya1,ya2,ya3,ya4,tw,xp,yp,zp=q
    zs=lambda y: zh+(yh-y)*ks; zf=lambda y: zh-(y-yh)*kf
    P={}
    for n,a in (('wl',None),): pass
    P['hub']=(-xw-hp,R,0)
    P['nHO']=(-xh,yh,zh); P['fHO']=(xh,yh,zh); P['nTO']=(-xt,yt,zf(yt)); L=np.hypot(yt-yh,(yt-yh)*kf); h2=L/np.hypot(1,kf2); P['fTO']=(xt,yh+h2,zh-h2*kf2); P['nTI']=(-xf0,yt,zf(yt))
    P['np']=(-xp,yp,zp); P['fp']=(xp,yp,zp); P['nB']=(-xb,yb,zb); P['fB']=(xb,yb,zb); P['arch']=(0,yar,zs(yar))
    for n,x,y in (('a1',-aw,ya1),('a2',-aw,ya2),('a3',aw,ya3),('a4',aw,ya4)): P[n]=(x,y,zs(y))
    c,s=np.cos(e),np.sin(e); m=np.array([0,ym,zm]); P['mz']=m; P['bt']=m+.05*np.array([0,c,-s]); P['bb']=m-.05*np.array([0,c,-s])
    return P
ob={'nHO':(445,207),'fHO':(1135,224),'nTO':(410,14),'fTO':(1045,112),'nTI':(755,28),'nB':(697,522),'fB':(1437,520),'arch':m2(320,392),'mz':m2(1293,552),'bt':m2(1290,482),'bb':m2(1290,622),'hub':m1(378,842),'np':m1(915,1015),'fp':m3(1150,492),'a1':m2(241,460),'a2':m2(275,630),'a3':m2(480,610),'a4':m2(437,440)}
def wheel_res(p,xw):
    a=np.linspace(0,2*np.pi,73)[:-1]; X=np.stack([-xw+0*a,R+R*np.sin(a),R*np.cos(a)],1); u=cam(p,X,C)
    ex=[u[:,0].min()-m1(44,0)[0],u[:,0].max()-m1(872,0)[0],u[:,1].min()-m1(0,102)[1],u[:,1].max()-m1(0,1564)[1]]
    i=np.argmin(u[:,1]); j=np.argmax(u[:,1]); return ex+[(u[i,0]-m1(440,0)[0])/3,(u[j,0]-m1(480,0)[0])/3]
q0=np.array([.80,1.30,.25,.1,.62,1.75,.3,.55,.70,.55,1.2,1.4,.12,.1,.8,1.33,.15,.5,.17,1.25,1.1,1.1,1.25,.09,.7,.7,.4]); sq=np.array([.1,.3,.3,.2,.3,.4,.3,.3,.3,.4,.4,.5,.1,.3,.4,.4,.06,.4,.1,.3,.3,.3,.3,.03,.3,.3,.6])
def far(p):
    xw=p[8]; w=p[8+23]; out=[]; a=np.linspace(-np.pi*.55,.6,120)
    def at(x,q):
        X=np.stack([x+0*a,R+R*np.sin(a),R*np.cos(a)],1); u=cam(p[:8],X,C); m=a>-np.pi/2+.1; return np.interp(-q[1],-u[m,1],u[m,0])-q[0], u[:,1].max()
    for q in ((1005,640),(860,930)): out.append(at(xw-w,m3(*q))[0])
    for q in ((1110,640),(1000,950)): out.append(at(xw,m3(*q))[0])
    out.append(max(at(xw,m3(1110,640))[1],at(xw-w,m3(1110,640))[1])-m3(0,1293)[1]); out.append(at(-xw+w,m1(945,830))[0]); return out
def eye(p): az,el,D=p[:3]; return p[3:6]+np.exp(D)*np.array([np.sin(az)*np.cos(el),np.sin(el),np.cos(az)*np.cos(el)])
def res(p):
    P=pts(p[8:]); K=list(ob); e=(cam(p[:8],[P[k] for k in K],C)-np.array([ob[k] for k in K]))/2
    return np.concatenate([e.ravel(),np.array(wheel_res(p[:8],p[8]))/2,(p[8:]-q0)/sq*.7,[p[7]*8,(p[6]-7.6)*.3, *[v/3 for v in far(p)], (eye(p)[1]-1.55)/.12, (504+np.exp(p[6])*np.tan(-p[1])-225)/25]])
if __name__=='__main__':
    best=None
    for sh in (0,.15,.3):
        b=np.concatenate([[-.675,.066,1.679,-1.353,.995,1.81,8.358,.036],[.6,1.365,.285,.558,.771,1.676,.475,.764,.891,.807,1.281,1.497,.065,.042,1.306,1.38,.055,1.004,.121,1.316,1.172,1.192,1.34,.09,.70,.60,1.0]])
        d=sh/np.tan(.675); b[8]+=sh; b[3]+=0; b[5]-=d; b[[10,19,25,34]]-=d
        if sh==0: print('start far',np.round(far(b),1))
        s=least_squares(res,b,loss='soft_l1',max_nfev=200); print(sh,round(s.cost,2),np.round(s.x[:8],3))
        if best is None or s.cost<best.cost: best=s
    p=best.x; np.save('mer.npy',p); print(dict(zip('xw,yh,zh,ks,xh,yt,kf,xt,yb,xb,ym,zm,e,xf0,kf2,yar,hp,zb,aw,ya1,ya2,ya3,ya4,tw,xp,yp,zp'.split(','),np.round(p[8:],3).tolist()))); P=pts(p[8:])
    for k in ob: print(k,np.round(cam(p[:8],[P[k]],C)[0]-ob[k],1),end=' ')
    print(np.round(wheel_res(p[:8],p[8]),1)); az,el,D=p[:3]; print('eye',np.round(p[3:6]+np.exp(D)*np.array([np.sin(az)*np.cos(el),np.sin(el),np.cos(az)*np.cos(el)]),2))

    def back(px,ax,v):
        az,el,D,lx,ly,lz,lf,ro=p[:8]; e=eye(p); f=np.array([lx,ly,lz])-e; f/=np.linalg.norm(f); r=np.cross(f,[0,1,0]); r/=np.linalg.norm(r); u=np.cross(r,f); cr,sr=np.cos(ro),np.sin(ro); r,u=cr*r+sr*u,cr*u-sr*r
        F=np.exp(lf); w=f+r*(px[0]-C[0])/F-u*(px[1]-C[1])/F
        if ax=='s': n=np.array([0,p[11],1.]); d=p[10]+p[9]*p[11]; t=(d-n@e)/(n@w)
        else: t=(v-e[ax])/w[ax]
        return np.round(e+t*w,3)
    print('far',np.round(far(p),1)); print('ARCH edges'); print([back(m2(*q),'s',0).tolist() for q in ((240,460),(275,630),(480,610),(440,440),(330,390))])
    print('barrel'); 
    for n,q in dict(bore=(1293,552),mzB=(1280,650),st1t=(1110,512),step2t=(830,548),step2b=(780,712),brkt=(420,625),brkb=(350,785),spadeTip=(1425,830),crTopF=(1200,665),crTopR=(350,835),crBotF=(1370,965),crBotR=(395,1025)).items(): print(n,back(m2(*q),0,0).tolist(),end=' ')
    print('\nlower at z of shield foot'); zb=p[10]+(p[9]-.8)*p[11]
    for n,q in dict(skB=(80,1035),barL=(165,1300),barR=(1400,1190),stepL=(530,1425),stepR=(910,1350),stepTopL=(300,1050),stepTopR=(690,1060),hw=(520,1130),far1=(1300,1350),far2=(1600,1290)).items(): print(n,back(m2(*q),2,zb+(.25 if 'step' in n or 'far' in n else 0)).tolist(),end=' ')
    lp=[(1000,1400),(1140,1400),(880,1290),(1035,1010)]; print('\nlower apron 1500px',[back(q,2,zb-.1).tolist() for q in ((665,900),(700,935),(1190,870),(1235,835),(1180,690))])
