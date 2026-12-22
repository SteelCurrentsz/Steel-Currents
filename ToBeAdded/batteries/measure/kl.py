import numpy as np
from scipy.optimize import least_squares
from osc_cam import cam
A=dict( # 1800-wide photo px, model point, sigma
 hubF=((753,883),(-.865,.443,2.25),(.03,.02,.02)),hub1=((343,825),(-1.045,.443,-1.11),(.03,.02,.02)),hub2=((243,808),(-1.045,.443,-2.19),(.03,.02,.02)),
 wBn=((765,498),(-.66,1.55,1.02),(.05,.04,.04)),wBf=((1105,500),(.66,1.55,1.02),(.05,.04,.04)),wTn=((765,340),(-.66,1.95,1.02),(.05,.05,.04)),wTf=((1105,350),(.66,1.95,1.02),(.05,.05,.04)),
 dRB=((578,752),(-.70,.84,0),(.03,.06,.05)),dFB=((735,765),(-.70,.84,1.0),(.03,.06,.05)),radT=((1092,545),(0,1.505,2.40),(.03,.03,.05)),radL=((985,700),(-.325,1.1,2.42),(.02,.3,.05)),radR=((1188,700),(.325,1.1,2.42),(.02,.3,.05)),
 gN=((785,1043),(-.775,0,2.27),(.06,.01,.06)),gF=((1328,1062),(.775,0,2.27),(.06,.01,.06)),g1=((375,972),(-.955,0,-1.09),(.06,.01,.06)))
B=dict(hubF=((1122,1022),(-.88,.443,2.25),(.03,.02,.02)),hub1=((472,995),(-1.0,.443,-1.11),(.05,.02,.02)),hub2=((302,985),(-1.0,.443,-2.19),(.05,.02,.02)),
 wBn=((965,712),(-.68,1.55,1.02),(.05,.04,.04)),wBf=((1152,700),(.68,1.55,1.02),(.05,.04,.04)),wTn=((960,572),(-.68,1.95,1.02),(.05,.05,.04)),wTf=((1153,560),(.68,1.95,1.02),(.05,.05,.04)),
 dFB=((957,905),(-.70,.84,1.0),(.03,.06,.05)),radT=((1335,730),(0,1.505,2.40),(.03,.05,.06)),gN=((1140,1138),(-.775,0,2.25),(.06,.01,.06)),gF=((1448,1080),(.775,0,2.25),(.06,.01,.06)),g1=((490,1103),(-.955,0,-1.11),(.06,.01,.06)),g2=((312,1088),(-.955,0,-2.19),(.06,.01,.06)))
def solve(L,C,az):
    K=list(L); O=np.array([L[k][0] for k in K],float); P=np.array([L[k][1] for k in K]); S=np.array([L[k][2] for k in K])
    def res(p): X=p[8:].reshape(-1,3); return np.concatenate([((cam(p[:8],X,C)-O)/4).ravel(),((X-P)/S).ravel(),[p[7]*20,(p[6]-8)*.7,(p[3])*.5,(p[4]-1)*2,(p[5]-.5)*.5]])
    best=None
    for a in az:
        for D,f in ((2.2,7.6),(2.8,8.3)):
            s=least_squares(res,np.concatenate([[a,.08,D,0,1.,.5,f,0],P.ravel()]),loss='soft_l1',max_nfev=400)
            if best is None or s.cost<best.cost: best=s
    p=best.x; X=p[8:].reshape(-1,3); print('cost',round(best.cost,1),np.round(p[:8],3),{k:(np.round(X[i],2).tolist(),np.round(cam(p[:8],X[i:i+1],C)[0]-O[i]).tolist()) for i,k in enumerate(K)})
    return p[:8]
class Cam:
    def __init__(s,p,C):
        s.C=C; az,el,D,lx,ly,lz,lf,ro=p; d=np.array([np.sin(az)*np.cos(el),np.sin(el),np.cos(az)*np.cos(el)]); s.e=np.array([lx,ly,lz])+d*np.exp(D); s.f=-d; r=np.cross(s.f,[0,1,0]); r/=np.linalg.norm(r); u=np.cross(r,s.f); c,q=np.cos(ro),np.sin(ro); s.r,s.u=c*r+q*u,c*u-q*r; s.F=np.exp(lf)
    def ray(s,px): return s.f+s.r*(px[0]-s.C[0])/s.F-s.u*(px[1]-s.C[1])/s.F
    def at(s,px,ax,v): w=s.ray(px); return np.round(s.e+(v-s.e[ax])/w[ax]*w,3)
    def on(s,px,n,d): w=s.ray(px); n=np.array(n); return np.round(s.e+(d-s.e@n)/(w@n)*w,3)
if __name__=='__main__':
    pa=solve(A,(900,600),(-.45,-.6)); pb=solve(B,(900,601),(-1.0,-.8)); np.save('kl.npy',np.stack([pa,pb]))
    a=Cam(pa,(900,600)); b=Cam(pb,(900,601)); za=lambda X,Y:(90+X/1.5,80+Y/1.5); zb=lambda X,Y:(20+X/1.5,350+Y/1.5)
    for n,c,q,(N,F) in (('A',a,za,((822,28),(1828,68))),('A bottom',a,za,((828,112),(1832,152))),('B',b,zb,((1255,62),(1808,36))),('B bottom',b,zb,((1260,126),(1812,94)))):
        z=np.linspace(-1,5,1200); P=[c.at(q(*N),2,t) for t in z]; Q=[c.at(q(*F),2,t) for t in z]; i=int(np.argmin([abs(x[0]+y[0])+abs(x[1]-y[1])*.5 for x,y in zip(P,Q)])); print(n,P[i],Q[i])
        i=int(np.argmin([abs(x[1]-y[1]) for x,y in zip(P,Q)])); print('   level',P[i],Q[i])
