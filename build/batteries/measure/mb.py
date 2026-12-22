import numpy as np
from scipy.optimize import least_squares
from osc_cam import cam
from kl import Cam
C=(900,506); z1=lambda X,Y:(960+X/2,40+Y/2); z2=lambda X,Y:(960+X/2.4,440+Y/2.4)
L=dict( # known carriage points, front photo
 guardNo=(z2(175,440),(-.852,.862,.739),(.01,.02,.02)),guardNi=(z2(325,425),(-.695,.850,.750),(.01,.02,.02)),guardFo=(z2(1250,335),(.852,.862,.739),(.01,.02,.02)),guardFi=(z2(1165,330),(.695,.850,.750),(.01,.02,.02)),
 hub=((742,660),(-.86,.648,0),(.03,.005,.005)),hingeN=((787,303),(-.812,1.355,.0),(.02,.02,.02)),
 pvN1=(z2(375,470),(-.66,.815,.757),(.02,.02,.02)),pvN2=(z2(690,430),(-.228,.812,.757),(.02,.02,.02)),pvF1=(z2(985,395),(.228,.812,.757),(.02,.02,.02)),pvF2=(z2(1205,365),(.66,.815,.757),(.03,.03,.03)),
 grabNb=(z2(195,145),(-.712,.985,.66),(.02,.03,.03)),grabFb=(z2(1070,125),(.712,.985,.66),(.02,.03,.03)))
# near wheel's outer face, as points on a circle of .648 in the plane x=-.851 (angle free)
W=[(543,650),(585,850),(775,985),(690,340),(600,440)]
K=list(L); O=np.array([L[k][0] for k in K],float); P=np.array([L[k][1] for k in K]); S=np.array([L[k][2] for k in K]); W=np.array(W,float)
def ring(a): return np.stack([np.full(len(a),-.89),.648+.642*np.sin(a),.642*np.cos(a)],-1)
def res(p):
    X=p[8:8+3*len(K)].reshape(-1,3); a=p[8+3*len(K):]
    return np.concatenate([((cam(p[:8],X,C)-O)/3).ravel(),((X-P)/S).ravel(),((cam(p[:8],ring(a),C)-W)/6).ravel(),[p[7]*8,(p[6]-7.6)*.3]])
best=None
for az in (-.6,-.9,-.4):
  for D,f in ((1.6,7.4),(2.0,7.8)):
    s=least_squares(res,np.concatenate([[az,.0,D,0,.9,.3,f,0],P.ravel(),[3.14,3.9,4.8,1.9,2.6]]),loss='soft_l1',max_nfev=500); print(az,round(s.cost,1),np.round(s.x[:8],3))
    if best is None or s.cost<best.cost: best=s
p=best.x; X=p[8:8+3*len(K)].reshape(-1,3); print({k:np.round(cam(p[:8],X[i:i+1],C)[0]-O[i]).tolist() for i,k in enumerate(K)},np.round(cam(p[:8],ring(p[8+3*len(K):]),C)-W).tolist()); np.save('mb.npy',p[:8]); c=Cam(p[:8],C); at=c.at
print('BORE PLANE x=0'); 
for n,q in dict(muz=(1570,90),muzT=(1530,25),muzB=(1590,160),s1T=(1050,240),s1B=(1125,405),s2T=(915,320),s3T=(765,380),s4T=(600,480),capC=(1270,500),capT=(1180,440),capB=(1290,600),cradFrontBot=(1130,655),cradleRearBot=(300,1000),armT=(200,620),).items(): print(n,at(z1(*q),0,0).tolist())
print('flap top',[at(q,0,-.81).tolist() for q in ((735,133),)],[at((735,133),2,v).tolist() for v in (-.1,-.2,-.3,-.4)],[at(z1(350,320),2,v).tolist() for v in (-.1,-.2,-.3)],'join',[at(q,2,-.1).tolist() for q in ((1075,330),)])
print('sight window',[at(z1(*q),2,-.12).tolist() for q in ((195,415),(300,425),(355,580),(265,580))])
print('apron',[at(z2(*q),2,v).tolist() for q in ((110,950),(1010,765),(420,870)) for v in (.8,1.0)])
def sym(N,F):
    z=np.linspace(-1,3,4000); A=[at(N,2,t) for t in z]; B=[at(F,2,t) for t in z]; i=int(np.argmin([abs(x[0]+y[0]) for x,y in zip(A,B)])); return A[i].tolist(),B[i].tolist()
print('apron lip',sym(z2(125,935),z2(1015,765)),'steps',sym(z2(760,800),z2(1500,620)),sym(z2(815,710),z2(1550,550)),'props',sym(z2(670,95),z2(957,88)),sym(z2(640,230),z2(920,215)),sym(z2(620,380),z2(895,360)))
print('trail near x-.23',[at(q,0,-.23).tolist() for q in ((345,680),(340,740),(280,690),(195,655),(190,730),(550,680),(545,745))],'hub tip',at((695,663),1,.648).tolist(),'flange r',at((745,590),0,-.87).tolist())
