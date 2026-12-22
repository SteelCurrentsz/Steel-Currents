import numpy as np
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as Ro
P1=dict(top=(1150,168),rb=(1460,772),rk=(1455,375),ft=(1605,560),fb=(1612,778),mz=(1838,508),br=(775,455),gear=(1157,475),wh=(562,860),wb=(588,965),bn0=(430,722),bn1=(435,535),bf0=(215,700),bf1=(212,555),hw=(180,750))
P2=dict(top=(515,1213),rb=(312,1750),rk=(315,1420),ft=(135,1570),fb=(140,1752),mz=(-466,1363),br=(890,1522),gear=(551,1524),wh=(1022,1845),wb=(1005,1920),bn0=(1110,1762),bn1=(1112,1650),bf0=(1272,1762),bf1=(1275,1645),hw=(1290,1785))
C1=(950,592); C2=((425-260)*3.415,1183+(203-95)*3.415)
N=['R','yt','yb','yk','yfs','zfs','ya','e','zb','xg','yg','zg','xw','rw','zw','xb','zx','y0','y1','hx','hy','hz']
X0=[1.9,4.3,1.3,3.3,2.4,1.4,2.7,.02,-2.6,.8,2.3,-.9,.6,.45,-4.0,.9,-4.2,1.4,2.1,0,1.5,-4.7]
def pts(q,s):
    d=dict(zip(N,q)); c,sn=np.cos(d['e']),np.sin(d['e'])
    return dict(top=(0,d['yt'],0),rb=(s*d['R'],d['yb'],0),rk=(s*d['R'],d['yk'],0),ft=(s*d['R'],d['yfs'],d['zfs']),fb=(s*d['R'],d['yb'],d['zfs']),mz=(0,d['ya']+11.2*sn,d['zb']+11.2*c),br=(0,d['ya'],d['zb']),
     gear=(s*d['xg'],d['yg'],d['zg']),wh=(s*(d['xw']+.18),d['rw'],d['zw']),wb=(s*d['xw'],0,d['zw']),bn0=(s*d['xb'],d['y0'],d['zx']),bn1=(s*d['xb'],d['y1'],d['zx']),bf0=(-s*d['xb'],d['y0'],d['zx']),bf1=(-s*d['xb'],d['y1'],d['zx']),hw=(d['hx'],d['hy'],d['hz']))
def cam(c,X,ctr):          # az, el, dist, look(3), logf, roll
    az,el,D,lx,ly,lz,lf,ro=c; L=np.array([lx,ly,lz]); d=np.array([np.sin(az)*np.cos(el),np.sin(el),np.cos(az)*np.cos(el)]); e=L+d*np.exp(D)
    f=-d; r=np.cross(f,[0,1,0]); r/=np.linalg.norm(r); u=np.cross(r,f); cr,sr=np.cos(ro),np.sin(ro); r,u=cr*r+sr*u,cr*u-sr*r
    v=np.array(X)-e; z=v@f; F=np.exp(lf); return np.stack([ctr[0]+F*(v@r)/z,ctr[1]-F*(v@u)/z],-1)
K=list(P1)
def res(p,full=False):
    c1,c2,q=p[:8],p[8:16],p[16:]; a=pts(q,-1); b=pts(q,1)
    r1=cam(c1,[a[k] for k in K],C1)-np.array([P1[k] for k in K]); r2=(cam(c2,[b[k] for k in K],C2)-np.array([P2[k] for k in K]))
    if full: return r1,r2
    pr=(q-np.array(X0))*np.array([8 if n=='xw' else 1 for n in N])/np.array([1]*len(q))*1.5
    return np.concatenate([r1.ravel()/6,r2.ravel()/6,pr,(c1[3:6]-[0,2,-1])*.3,(c2[3:6]-[0,2,-1])*.3,[c1[7]*20,c2[7]*20,(c1[6]-7.5)*1.,(c2[6]-7.9)*1.]])
best=None
for a1 in (-2.2,-2.6,-1.9):
    for a2 in (2.2,2.5,1.9):
        for D in (2.5,3.2):
            p0=np.concatenate([[a1,.0,D,0,2,-1,7.5,0],[a2,.05,D+.7,0,2,-1,8.,0],X0])
            s=least_squares(res,p0,loss='soft_l1',max_nfev=300)
            if best is None or s.cost<best.cost: best=s
s=best; print('cost',s.cost); r1,r2=res(s.x,True)
for i,k in enumerate(K): print(k,np.round(r1[i],1),np.round(r2[i],1))
print('cam',np.round(s.x[:16],2)); print({k:round(float(v),2) for k,v in zip(N,s.x[16:])})
np.save('osc.npy',s.x)
