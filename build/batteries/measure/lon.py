import numpy as np
from scipy.optimize import least_squares
from osc_cam import cam
# name: (|x| param, y param) on the front plane z = zf - k*(y-ya); sides s
obs={'A':dict(c=(480,325),p={'ftL':(192.5,539.5),'ftR':(666,540.5),'slL':(213.5,233),'slR':(646,234),'suL':(263,190),'suR':(600,192),'ptC':(433,209),'pwL':(389.5,240),'pwR':(474.5,240),'woR':(616,312),'wiR':(561.5,311),'laR':(638,423),'lbR':(537,423.5),'lcR':(535.5,507.5),'ldR':(644,508),'laL':(219,421),'lbL':(328,421),'lcL':(326,506),'ldL':(214,506),'bL':(413.5,378),'bR':(485.5,378),'bT':(449.5,342),'bB':(449.5,417)}),
'C':dict(c=(480,320),p={'ftL':(429,431),'ftR':(698,472),'slL':(469,237),'slR':(736,240),'suL':(499,209),'suR':(710,208),'ptC':(596,221),'woR':(703,300),'wiR':(666,298),'laR':(698.4,387.7),'lbR':(625.7,380),'lcR':(620,440),'ldR':(689,447.5),'lbL':(507,365),'lcL':(498,420.5),'mC':(70,462)}),
'G':dict(c=(480,720),p={'ftL':(131.7,978),'ftR':(858,964),'slL':(156.7,518),'slR':(807.5,507),'suL':(230.4,457),'suR':(734.6,448),'ptC':(484.6,478),'woR':(767,621.7),'wiR':(683,622),'laR':(812,788),'ldR':(823,914),'lcL':(326,918),'ldL':(177,918),'bL':(393,1010),'bR':(618.8,1010),'bT':(505.4,906),'bB':(505.4,1125)})}
P=['xft','yft','xsl','ysl','xsu','ysu','ypt','xpw','ypw','xwo','ywo','xwi','xla','yla','xlb','ylc','k','zf','ym','zm','dx']
X0=[1.45,.6,1.3,2.1,1.0,2.35,2.25,.27,2.05,1.1,1.75,.8,1.2,1.2,.6,.75,.25,1.2,1.75,6.0,0]
R=.0755
def pts(q):
    d=dict(zip(P,q)); f=lambda x,y:(x,y,d['zf']-d['k']*(y-1.5)); o={}
    for s,t in ((-1,'L'),(1,'R')):
        o['ft'+t]=f(s*d['xft'],d['yft']); o['sl'+t]=f(s*d['xsl'],d['ysl']); o['su'+t]=f(s*d['xsu'],d['ysu']); o['pw'+t]=f(s*d['xpw'],d['ypw']); o['wo'+t]=f(s*d['xwo'],d['ywo']); o['wi'+t]=f(s*d['xwi'],d['ywo'])
        o['la'+t]=f(s*d['xla'],d['yla']); o['lb'+t]=f(s*d['xlb'],d['yla']); o['lc'+t]=f(s*d['xlb'],d['ylc']); o['ld'+t]=f(s*d['xla'],d['ylc']); o['b'+t]=(s*R,d['ym'],d['zm'])
    o['ptC']=f(0,d['ypt']); o['bT']=(0,d['ym']+R,d['zm']); o['bB']=(0,d['ym']-R,d['zm']); o['mC']=(0,d['ym'],d['zm']); return o
def res(p,full=False):
    q=p[24:]; o=pts(q); r=[]
    for i,n in enumerate('ACG'):
        K=list(obs[n]['p']); e=cam(p[8*i:8*i+8],[o[k] for k in K],obs[n]['c'])-np.array([obs[n]['p'][k] for k in K]); r.append((n,K,e))
    if full: return r
    return np.concatenate([(e/(2 if n!='G' else 3)).ravel() for n,K,e in r]+[(q-np.array(X0))*.25]+[[p[8*i+7]*15] for i in range(3)]+[[(p[8*i+6]-7.0)*.6] for i in range(3)]+[[(p[24+1]-X0[1])*3]])
if __name__=='__main__':
    best=None
    for ac in (.5,.8):
        for d in (2.0,2.4):
            p0=np.concatenate([[0,.05,d+.2,0,1.5,1,7,0],[ac,.1,d,0,1.5,1,6.6,0],[0,.1,2.1,0,1.5,3,6.8,0],X0]); s=least_squares(res,p0,loss='soft_l1',max_nfev=400)
            print(round(s.cost,1),end=' ')
            if best is None or s.cost<best.cost: best=s
    s=best; print(); np.save('lon.npy',s.x)
    for n,K,e in res(s.x,True): print(n,' '.join(f'{k}:{a:.0f},{b:.0f}' for k,(a,b) in zip(K,e)))
    print(np.round(s.x[:24].reshape(3,8),2)); print({k:round(float(v),3) for k,v in zip(P,s.x[24:])})
