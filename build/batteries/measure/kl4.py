from kl3 import *
print('=========')
def w2(n,c,q,P,X=.58): [print('  ',n,k,c.at(q(*p),0,-X).tolist(),c.at(q(*p),0,X).tolist()) for k,p in P.items()]
# z-crop coords for B: zoom of (180,560)-(700,860) x3 -> r2 px
zz=lambda X,Y:(180+X/3,560+Y/3); zy=lambda X,Y:(300+X/3,180+(Y-900)/3)
w2('B',b,zz,dict(H=(540,570),F=(1165,590),rearT=(265,170),rearFoot=(485,500),midA=(870,40),midB=(980,20),F_midB=(1150,560),F_frontlow=(1215,560),F_front=(1480,90),gussetR=(620,440),gussetF=(1170,460),brkBot=(560,770),rearpad=(230,120),foot=(700,690),jackrod=(275,480),jackfoot=(278,770)))
w2('B front',b,zb,dict(colT=(1330,190),colB=(1310,265),nose=(1545,150),nosefoot=(1350,250),nr=(1265,170),nrf=(1070,285)))
w2('A',a,zy,dict(rearT=(110,1190),rearF=(195,1760),midA=(625,1120),midAf=(330,1770),midB=(685,1000),midBf=(700,1600),cross=(180,1360),crossR=(880,1390),low=(230,1750)))
w2('A hinge',a,za,dict(H=(420,690),Hr=(560,697),box=(500,740)))
