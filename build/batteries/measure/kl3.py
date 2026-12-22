import numpy as np
from kl import Cam
k=np.load('kl2.npy'); a=Cam(k[0],(900,600)); b=Cam(k[1],(900,601)); za=lambda X,Y:(90+X/1.5,80+Y/1.5); zb=lambda X,Y:(20+X/1.5,350+Y/1.5)
def sym(c,N,F):
    z=np.linspace(-3.5,5,3400); P=[c.at(N,2,t) for t in z]; Q=[c.at(F,2,t) for t in z]; i=int(np.argmin([abs(x[0]+y[0]) for x,y in zip(P,Q)])); return P[i].tolist(),Q[i].tolist()
print('A diag top',sym(a,za(948,155),za(1500,180))); print('A diag foot',sym(a,za(800,275),za(1348,298))); print('A front column top',sym(a,za(820,170),za(1362,195))); print('A inner uprights',sym(a,za(1020,180),za(1165,215)),sym(a,za(1020,290),za(1200,300)))
w=lambda n,c,q,P: [print('  ',n,p,'x-.75',c.at(q(*p),0,-.75).tolist(),'x.75',c.at(q(*p),0,.75).tolist()) for p in P]
w('B far strut',b,zb,((655,400),(690,560),(660,430),(880,440),(945,560),(780,400),(1000,410),(700,600),(1330,190),(1350,240),(1280,265),(1540,155),(1470,180),(1265,170),(1070,285)))
w('A',a,za,((400,375),(750,385),(410,385),(585,540),(690,360),(715,500),(450,690),(545,690),(480,580),(565,580),(650,195),(650,505),(625,250),(455,645),(370,285),(418,640)))
print('tyre spare',[a.at(za(*p),0,-.88).tolist() for p in ((612,585),(555,700),(745,700),(650,505))],[b.at(zb(*p),0,-.95).tolist() for p in ((840,740),(1100,740),(960,605),(945,790))])
print('fender rear',[a.at(p,0,-1.08).tolist() for p in ((182,810),(225,640),(345,645),(395,825),(600,833))],[b.at(p,0,-1.08).tolist() for p in ((190,948),(235,820),(500,820),(540,1000))])
print('widths of rails tops A',[a.at(za(X,Y),2,1.28).tolist() for X,Y in ((822,28),(957,35),(1114,38),(1248,45),(1410,52),(1537,58),(1700,65),(1828,68))])
print('B',[b.at(zb(X,Y),2,1.05).tolist() for X,Y in ((1255,62),(1335,60),(1437,60),(1507,57),(1578,53),(1645,48),(1740,42),(1808,36))])
print('flange',a.at(za(800,22),2,1.28),a.at(za(848,35),2,1.28),a.at(za(866,116),2,1.28))
