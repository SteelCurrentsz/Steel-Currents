import numpy as np
from scipy.optimize import least_squares
from osc_cam import cam
import lon
p=np.load('lon.npy'); q=p[24:]; d=dict(zip(lon.P,q)); o=lon.pts(q)
CAM={'A':(p[:8],(480,325)),'C':(p[8:16],(480,320)),'G':(p[16:24],(480,720))}
ob={'ftR':(154,548),'slR':(202,216),'woR':(224,319),'wiR':(278,316)}
def r(c): 
    K=list(ob); e=cam(c,[o[k] for k in K],(480,320))-np.array([ob[k] for k in K]); return np.concatenate([e.ravel()/2,[(c[6]-6.6)*2,c[7]*20,(c[1]-.0)*2]])
best=None
for az in (1.6,1.9,2.2):
    s=least_squares(r,[az,.05,1.5,0,1.5,0,6.6,0],max_nfev=400); print('01',az,round(s.cost,2),np.round(s.x,2))
    if best is None or s.cost<best.cost: best=s
CAM['01']=(best.x,(480,320)); print(np.round(r(best.x)[:8]*2,1))
def back(ph,px,axis,val,pl=None):
    c,ctr=CAM[ph]; az,el,D,lx,ly,lz,lf,ro=c; L=np.array([lx,ly,lz]); dd=np.array([np.sin(az)*np.cos(el),np.sin(el),np.cos(az)*np.cos(el)]); e=L+dd*np.exp(D); f=-dd; rr=np.cross(f,[0,1,0]); rr/=np.linalg.norm(rr); u=np.cross(rr,f); cr,sr=np.cos(ro),np.sin(ro); rr,u=cr*rr+sr*u,cr*u-sr*rr
    F=np.exp(lf); v=f+rr*(px[0]-ctr[0])/F-u*(px[1]-ctr[1])/F
    if axis=='f': n=np.array([0,d['k'],1.]); t=((d['zf']+1.5*d['k'])-n@e)/(n@v)
    else: t=(val-e[axis])/v[axis]
    return np.round(e+t*v,3)
if __name__=='__main__':
    print('side rear top',back('C',(796,223),0,1.464),'rear bot',back('C',(796,417),0,1.458),'low',back('C',(816,397),0,1.458))
    for n,px in (('axis@port',(580,303)),('step top',(441,320)),('stepbot',(456,363)),('muzzle',(70,462))): print(n,back('C',px,0,0))
    print('front items (port side = right)'); 
    for n,px in dict(flapT=(500,196),flapT2=(606,196),flapB=(499,231),flapBr=(616,231),plateBox1=(505,247),plateBox2=(537,271),doorA=(557,315),doorB=(626,395),winInL=(500,241)).items(): print(n,back('A',px,'f',0),end=' ')
    print(); 
    for n,px in dict(stLid=(241,243),stLidb=(307,313),box=(325,245),boxb=(358,269),sl=(337,272),slb=(364,337),flap=(241,196),flap2=(370,196),flapb=(367,237),flapbl=(241,235)).items(): print(n,back('A',px,'f',0),end=' ')
    print('\nG upper apertures'); 
    for n,px in dict(tl=(581,468),bl=(583,522),tr1=(730,466),tr2=(752,490),step=(676,522),portbot=(425,700)).items(): print(n,back('G',px,'f',0),end=' ')
    print('\nroof block A (y 2.95 guess):'); 
    for y in (2.9,3.0): print(back('A',(325,176),1,y),back('A',(540,178),1,y),back('A',(311,189),1,2.821),back('A',(552,190),1,2.821), back('C',(586,182),1,y),back('C',(729,179),1,y),back('C',(545,205),1,2.821),back('C',(612,184),1,y),back('C',(673,183),1,y))
    print('side view, plane x=.45'); 
    for n,px in dict(trun=(432,325),trunR=(460,325),pedTopF=(395,345),pedTopB=(492,345),pedMidF=(380,435),pedMidB=(495,470),ringF=(368,520),ringT=(500,545),baseF=(380,600),footB=(500,625),breechBk=(892,320),breechTop=(660,110),breechBot=(700,410),elevW=(503,262),elevR=(533,262),armF=(340,250),arcEnd=(440,440),barrelT=(345,320),barrelB=(345,355)).items(): print(n,back('01',px,0,.45),end='\n' )
    print('roof peak',back('01',(530,87),0,0),back('01',(530,87),0,.6)); print('wheel at .75',back('01',(503,262),0,.75),back('01',(533,262),0,.75))
