import numpy as np
from kl import *
def refit(L,C,az):     # with the corrected truck: cab .60, radiator .31, windscreen face z 1.03
    L={k:(o,list(p),s) for k,(o,p,s) in L.items()}
    for k in L:
        o,p,s=L[k]
        if k[0]=='w' : p[0]=.585*np.sign(p[0]); L[k]=(o,p,(.03,.05,.03))
        if k in('dRB','dFB'): p[0]=-.60; L[k]=(o,p,(.06,.08,.05))
        if k in('radL','radR'): p[0]=.31*np.sign(p[0])
    return solve(L,C,az)
pa=refit(A,(900,600),(-.35,-.5)); pb=refit(B,(900,601),(-.8,-1.)); np.save('kl2.npy',np.stack([pa,pb]))
a=Cam(pa,(900,600)); b=Cam(pb,(900,601)); za=lambda X,Y:(90+X/1.5,80+Y/1.5); zb=lambda X,Y:(20+X/1.5,350+Y/1.5)
def sym(c,N,F):
    z=np.linspace(-3,5,3200); P=[c.at(N,2,t) for t in z]; Q=[c.at(F,2,t) for t in z]; i=int(np.argmin([abs(x[0]+y[0]) for x,y in zip(P,Q)])); return P[i].tolist(),Q[i].tolist()
print('A front top',sym(a,za(822,28),za(1828,68))); print('A front bot',sym(a,za(828,112),za(1832,152))); print('B front top',sym(b,zb(1255,62),zb(1808,36))); print('B front bot',sym(b,zb(1260,126),zb(1812,94)))
for n,c,q,W,pts in (('A',a,za,-1.06,dict(frontT=(822,28),frontB=(828,112),rearT=(88,178),rearB=(90,252),tube1=(180,200),tube2=(415,150),tube3=(690,95),slot0=(212,187),slotL=(815,72),strutF_top=(650,195),strutF_foot=(650,505),strutR_top=(370,285),strutR_foot=(418,640),diagTop=(625,250),diagFoot=(455,645),hinge=(420,690),spareC=(610,760))),
                    ('B',b,zb,-1.03,dict(frontT=(1255,62),frontB=(1260,126),rearT=(65,322),rearB=(68,385),tube1=(200,330),tube2=(565,250),tube3=(1085,130),strut1T=(735,275),strut1F=(815,600),strutRT=(360,380),strutRF=(505,600),dT=(670,335),dF=(515,590),d2T=(975,340),d2F=(840,600),frF=(1070,280),frT=(1265,170),hinge=(505,600),chordF=(825,610),brk=(525,690),noseL=(325,350),tailL=(95,395),noseU=(298,262),tailU=(65,308)))):
    print(n,W); [print('  ',k,c.at(q(*v),0,W).tolist()) for k,v in pts.items()]
