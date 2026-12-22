import io,contextlib,numpy as np
import mer
from mer import *
p=np.load('mer.npy')
def ray(px):
    az,el,D,lx,ly,lz,lf,ro=p[:8]; e=eye(p); f=np.array([lx,ly,lz])-e; f/=np.linalg.norm(f); r=np.cross(f,[0,1,0]); r/=np.linalg.norm(r); u=np.cross(r,f); cr,sr=np.cos(ro),np.sin(ro); r,u=cr*r+sr*u,cr*u-sr*r
    F=np.exp(lf); return e,f+r*(px[0]-C[0])/F-u*(px[1]-C[1])/F
def at(px,ax,v): e,w=ray(px); return np.round(e+(v-e[ax])/w[ax]*w,3).tolist()
def cyl(px,rad):      # on a cylinder about the axle
    e,w=ray(px); a=w[1]**2+w[2]**2; b=2*(w[1]*(e[1]-R)+w[2]*e[2]); c=(e[1]-R)**2+e[2]**2-rad**2; D=b*b-4*a*c
    return np.round(e+(-b-np.sqrt(D))/2/a*w,3).tolist() if D>=0 else None
def sym(a,b):         # two pixels that are one another's mirror image: find z
    z=np.linspace(-1.2,2.2,1700); A=[at(a,2,t) for t in z]; B=[at(b,2,t) for t in z]; i=int(np.argmin([abs(x[0]+y[0])+abs(x[1]-y[1]) for x,y in zip(A,B)])); return A[i],B[i]
if __name__=='__main__':
    print('guard edge, x=-.85',[at(m1(*q),0,-.85) for q in ((455,40),(700,70),(800,250),(870,450),(945,655))])
    print('guard seam on r .74',[cyl(m1(*q),.74) for q in ((890,260),(960,300),(1000,400),(1060,620),(780,100),(630,40))])
    print('lower edge',sym(m1(1000,680),m2(1360,985)),sym(m2(385,1030),m2(850,1090)))
    print('crossbar ends',sym(m2(75,1255),m2(1455,1185)),'thick',sym(m2(170,1330),m2(1290,1250)))
    print('crossbar top pivots',sym(m2(268,1065),m2(1365,1025)),sym(m2(670,1062),m2(1050,1040)))
    print('step bars',sym(m2(525,1415),m2(1610,1290)),sym(m2(925,1348),m2(1310,1300)),sym(m2(565,1370),m2(1610,1295)))
    print('apron',sym((662,870),(1238,832)),sym((705,932),(1190,872)),'top',sym((690,725),(1178,690)))
    print('flapN',at((410,14),2,-.16),'flapF sight',[at(m2(*q),2,-.3) for q in ((400,300),(560,300),(660,430),(490,400))])
    print('sight slot',[at(m2(*q),2,.05) for q in ((580,515),(625,515),(635,590),(600,590))])
    print('hinge line z?',sym((445,207),(1136,224)),sym((745,217),(905,220)))
    print('handwheel',[at(m2(*q),2,1.1) for q in ((520,980),(515,1275),(425,1130),(620,1130),(690,1155))])
    print('cradle sides front',at(m2(1200,665),2,1.17),at(m2(1390,700),2,1.17),at(m2(1215,900),2,1.3),at(m2(1395,900),2,1.3),'nose',at(m2(1425,820),2,1.42),at(m2(1290,880),2,1.42))
    print('cradle lug',at(m2(885,895),0,-.14),at(m2(1215,940),0,-.12),'travel lock',at(m2(645,740),0,0),at(m2(640,1020),0,0))
    print('wheel hub r',at(m1(465,680),0,-.86),at(m1(465,1000),0,-.86),'felloe in',at(m1(460,190),0,-.851),'hub tip',at(m1(378,845),1,.65))
    print('trail',at(m1(0,985),0,-.25),at(m1(0,1125),0,-.25),at(m1(700,1100),0,-.3),at((0,700),0,-.25),at((0,775),0,-.25))
    print('grab',at(m1(960,275),2,.35),at(m1(1100,270),2,.45),at(m1(1100,410),2,.45),at(m1(1035,470),2,.45))
