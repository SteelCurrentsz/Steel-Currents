"""python view.py [ship ...], in the work folder: from the wheel of every bridge, how far off the first of her own
plating stands, by bearing. Lists only those with something across their windows. Wants tris/ and planes.json."""
import numpy as np,json,sys
from multiprocessing import Pool
R=json.load(open('planes.json'))
def one(id):
    r=R[id]
    if r['k']=='sub': return id,None
    try: a=np.fromfile(f'tris/{id}.bin',dtype='<f4').reshape(-1,3,3).astype(float)
    except Exception: return id,'no'
    e=np.array([r['s']['x'],r['f']+1.68,min(r['s']['z'],r['fr']-.5)]); P=np.array(r['p'],float)
    a=a[(np.abs((a.min(1)+a.max(1))/2-e)-(a.max(1)-a.min(1))/2).max(1)<30]
    A=a[:,0]-e;E1=a[:,1]-a[:,0];E2=a[:,2]-a[:,0]; out=[]
    for el in (-3,0,3):
      row=[]
      for az in range(-60,61,10):
        z,b=np.radians([az,el]); d=np.array([np.sin(z)*np.cos(b),np.sin(b),np.cos(z)*np.cos(b)])
        h=np.cross(d,E2);det=(E1*h).sum(1);ok=np.abs(det)>1e-10;f=np.where(ok,1/np.where(ok,det,1),0);s=-A;u=f*(s*h).sum(1);q=np.cross(s,E1);v=f*(q@d);t=f*(E2*q).sum(1)
        t=t[ok&(u>=0)&(v>=0)&(u+v<=1)&(t>.05)]; p=e+t[:,None]*d; t=t[((p@P[:,:3].T+P[:,3])>0).any(1)]
        row.append(round(float(t.min()),1) if len(t) else 99)
      out.append(row)
    return id,np.max(out,0).tolist()
if __name__=='__main__':
    n=0
    with Pool(3) as p:
        for id,r in p.imap_unordered(one,sys.argv[1:] or list(R)):
            if r is None or r=='no': 
                if r: print(id,r)
                continue
            m=r[3:10]
            if sum(x<4 for x in m)>=3: n+=1; print(f'{id:14}',*(f'{x:5}' if x<99 else '    .' for x in r))
    print(n,'blocked')
