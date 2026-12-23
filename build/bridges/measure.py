# floor, roof, outline of each ship's bridge, off her own plating
import numpy as np, json, sys, os
from scipy import ndimage as nd
S=os.path.dirname(os.path.abspath(__file__)); WD=os.getcwd(); C=.1   # S: these files; WD: the work folder it is run from
def tris(id):
    m=json.load(open(f'{WD}/tris/{id}.json')); a=np.fromfile(f'{WD}/tris/{id}.bin',dtype='<f4').reshape(-1,3,3)
    n=m['hull'] if isinstance(m['hull'],int) else m['hull']
    return a[:n]
def segs(t,y):
    d=t[:,:,1]-y; s=d>0; k=(s.any(1))&(~s.all(1)); t=t[k]; d=d[k]
    out=[]
    P=np.full((len(t),2,2),np.nan); c=np.zeros(len(t),int)
    for i in range(3):
        j=(i+1)%3; a,b=d[:,i],d[:,j]; q=(a>0)!=(b>0); u=np.where(q,a/np.where(a==b,1,a-b),0)[:,None]
        p=t[:,i]+(t[:,j]-t[:,i])*u; r=np.where(q)[0]; P[r,np.minimum(c[r],1)]=p[r][:,[0,2]]; c[r]+=1
    return P[~np.isnan(P).any((1,2))]
def raster(sg,x0,z0,w,h):
    g=np.zeros((h,w),bool)
    if not len(sg): return g
    L=np.linalg.norm(sg[:,1]-sg[:,0],axis=1); n=np.maximum(2,np.ceil(L/(C*.45)).astype(int)+1)
    for N in np.unique(n):
        s=sg[n==N]; u=np.linspace(0,1,N)[None,:,None]; p=(s[:,:1]*(1-u)+s[:,1:]*u).reshape(-1,2)
        i=np.floor((p[:,0]-x0)/C).astype(int); j=np.floor((p[:,1]-z0)/C).astype(int)
        k=(i>=0)&(j>=0)&(i<w)&(j<h); g[j[k],i[k]]=1
    return g
def flats(t,x,z,y0,y1,r=1.5):
    n=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]); A=np.linalg.norm(n,axis=1)+1e-9
    lo,hi=t.min(1),t.max(1); k=(abs(n[:,1])/A>.95)&(lo[:,1]>y0)&(hi[:,1]<y1)&(lo[:,0]<x+r)&(hi[:,0]>x-r)&(lo[:,2]<z+r)&(hi[:,2]>z-r)
    H=np.zeros(int((y1-y0)/.05)+1); 
    ex=np.minimum(hi[k],[x+r,9e9,z+r])-np.maximum(lo[k],[x-r,-9e9,z-r])
    np.add.at(H,((t[k][:,:,1].mean(1)-y0)/.05).astype(int),np.minimum(ex[:,0]*ex[:,2],A[k]/2))
    return H
def measure(id,fy,fz,x,T=None):
    t=tris(id) if T is None else T
    k=(t[:,:,2].max(1)>fz-22)&(t[:,:,2].min(1)<fz+6)&(abs(t[:,:,0]-x).min(1)<20)&(t[:,:,1].max(1)>fy-3)&(t[:,:,1].min(1)<fy+6); t=t[k]
    H=flats(t,x,fz-1.8,fy-1.3,fy+4.2); ys=fy-1.3+np.arange(len(H))*.05+.025
    lv=[(round(float(ys[i]),2),round(float(H[i]),2)) for i in range(len(H)) if H[i]>.6]
    f=[(-abs(y-fy)*1.2+min(a,5)*.25,y) for y,a in lv if abs(y-fy)<=1.25]
    floor=max(f)[1] if f else fy
    r=[y for y,a in lv if y>floor+1.85 and a>1.5]; roof=r[0] if r else None
    X0,Z0=x-14,fz-18; w,h=280,220
    g=np.zeros((h,w),bool)
    for dy in (.35,.7,1.05,1.4,1.75): g|=raster(segs(t,floor+dy),X0,Z0,w,h)
    best=None
    for close in (0,1,2,4):
        G=nd.binary_dilation(g,iterations=close) if close else g
        o,_=nd.label(~G); out=o[0,0]
        for q in np.unique(np.concatenate([o[0],o[-1],o[:,0],o[:,-1]])): 
            if q: o[o==q]=-1
        solid=(o!=-1)
        if close: solid=nd.binary_erosion(solid,iterations=close,border_value=1)
        lab,_=nd.label(nd.binary_opening(solid,iterations=2))
        # component nearest (x, fz-1.5)
        jj,ii=np.nonzero(lab); 
        if not len(jj): continue
        d=np.hypot((ii+.5)*C+X0-x,(jj+.5)*C+Z0-(fz-1.5)); q=d.argmin()
        if d[q]>1.6: continue
        M=lab==lab[jj[q],ii[q]]
        j=int((fz-1.5-Z0)/C); wd=M[j-10:j+5].sum(1).max()*C
        if M.sum()*C*C>6 and wd>1.8: best=(M,close); break
    return dict(id=id,floor=round(float(floor),2),roof=roof and round(float(roof),2),lv=lv,X0=X0,Z0=Z0),best,g
if __name__=='__main__':
    L=[l.split() for l in open(f'{S}/spots.txt') if l.strip()]
    k,n=map(int,sys.argv[1].split('/')); R={}
    for l in L[k::n]:
        id,fy,fz,ty=l[0],float(l[1]),float(l[2]),l[3]; x=float(l[4]) if len(l)>4 else 0
        try: m,b,g=measure(id,fy,fz,x)
        except Exception as e: print(id,'ERR',repr(e)); continue
        if b is None: print(id,'none floor',m['floor'],'roof',m['roof']); R[id]=dict(m,mask=None,want=[fy,fz,x,ty]); np.savez_compressed(f'{WD}/m/{id}.npz',M=g*0,g=g); continue
        M,c=b; jj,ii=np.nonzero(M); fr=(jj.max()+1)*C+m['Z0']
        j=int((fr-1.5-m['Z0'])/C); row=np.nonzero(M[j])[0]
        R[id]=dict(m,want=[fy,fz,x,ty],front=round(fr,2),half=[round(row.min()*C+m['X0'],1),round((row.max()+1)*C+m['X0'],1)],close=c)
        np.savez_compressed(f'{WD}/m/{id}.npz',M=M,g=g)
    json.dump(R,open(f'{WD}/m/r{k}.json','w'))
