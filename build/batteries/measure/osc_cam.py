import numpy as np
def cam(c,X,ctr):          # az, el, dist, look(3), logf, roll
    az,el,D,lx,ly,lz,lf,ro=c; L=np.array([lx,ly,lz]); d=np.array([np.sin(az)*np.cos(el),np.sin(el),np.cos(az)*np.cos(el)]); e=L+d*np.exp(D)
    f=-d; r=np.cross(f,[0,1,0]); r/=np.linalg.norm(r); u=np.cross(r,f); cr,sr=np.cos(ro),np.sin(ro); r,u=cr*r+sr*u,cr*u-sr*r
    v=np.array(X)-e; z=v@f; F=np.exp(lf); return np.stack([ctr[0]+F*(v@r)/z,ctr[1]-F*(v@u)/z],-1)
