import json,sys,numpy as np
from measure import *
R=json.load(open(f'{WD}/m/rooms.json'))
OPEN=[l.split()[0] for l in open(f'{S}/spots.txt') if l.split()[3:4]==['o']]+['pt','higgins','lcm','sboat']
for l in open(f'{S}/fix.txt'):
    w=l.split(); 
    if not w: continue
    i=4; x=0
    if ',' not in w[4]: x=float(w[4]); i=5
    f=float(w[3]); q=[tuple(map(float,p.split(','))) for p in w[i:]]
    P=[[a,f+b] for a,b in q] if x else [[-a,f+b] for a,b in q][::-1]+[[a,f+b] for a,b in q]
    R[w[0]]=dict(floor=float(w[1]),roof=float(w[2]) or None,front=f,x=x,poly=P)
from PIL import Image,ImageDraw
def area(P): return sum(P[i-1][0]*P[i][1]-P[i][0]*P[i-1][1] for i in range(len(P)))/2
c=.15
def run(id):
    r=R[id]; P=r['poly']
    # tidy: once round, port side first, no near-doubled corners
    if area(P)<0: P=P[::-1]
    T=[]
    for p in P:
        if not T or np.hypot(p[0]-T[-1][0],p[1]-T[-1][1])>.22: T.append(p)
    P=T; P=np.array(P); fl=r['floor']; zf=P[:,1].max(); zb=P[:,1].min(); x=r['x']
    x0,x1=P[:,0].min()-9,P[:,0].max()+9; z0,z1=zb-7,zf+3
    w=int((x1-x0)/c); h=int((z1-z0)/c)
    t=tris(id); lo,hi=t.min(1),t.max(1)
    k=(hi[:,0]>x0)&(lo[:,0]<x1)&(hi[:,2]>z0)&(lo[:,2]<z1)&(hi[:,1]>fl-.6)&(lo[:,1]<fl+2.2); t=t[k]
    n=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]); A=np.linalg.norm(n,axis=1)+1e-12; fy=abs(n[:,1])/A
    cy=t[:,:,1].mean(1); f=t[(fy>.97)&(abs(cy-fl)<.5)]
    H=np.full((h,w),-99.)
    gx=x0+(np.arange(w)+.5)*c; gz=z0+(np.arange(h)+.5)*c
    for q in f:
        a,b=q.min(0),q.max(0); i0,i1=max(0,int((a[0]-x0)/c)),min(w,int((b[0]-x0)/c)+2); j0,j1=max(0,int((a[2]-z0)/c)),min(h,int((b[2]-z0)/c)+2)
        if i1<=i0 or j1<=j0: continue
        X,Z=np.meshgrid(gx[i0:i1],gz[j0:j1]); d=np.zeros(X.shape,bool)
        s=[(q[(m+1)%3][0]-q[m][0])*(Z-q[m][2])-(q[(m+1)%3][2]-q[m][2])*(X-q[m][0]) for m in range(3)]
        d=((s[0]>=-1e-4)&(s[1]>=-1e-4)&(s[2]>=-1e-4))|((s[0]<=1e-4)&(s[1]<=1e-4)&(s[2]<=1e-4))
        H[j0:j1,i0:i1][d]=np.maximum(H[j0:j1,i0:i1][d],q[:,1].mean())
    global C
    B=np.zeros((h,w),bool); import measure as sl
    keep=sl.C; sl.C=c
    for dy in (.3,.5,.75,1.0,1.3,1.6): B|=sl.raster(segs(t,fl+dy),x0,z0,w,h)
    sl.C=keep
    B|=nd.binary_dilation(B)  # a man is not a line
    im=Image.new('1',(w,h)); ImageDraw.Draw(im).polygon([((a-x0)/c,(b-z0)/c) for a,b in P],fill=1); I=np.array(im)
    sl.C=c; hi=sl.raster(segs(t,fl+1.5),x0,z0,w,h)|sl.raster(segs(t,fl+1.75),x0,z0,w,h); sl.C=keep
    hi=nd.binary_dilation(hi)|I; o,_=nd.label(~hi); e=np.unique(np.concatenate([o[0],o[-1],o[:,0],o[:,-1]])); OUT=np.isin(o,e[e>0])
    ok=(H>-50)&OUT&~B&~nd.binary_dilation(I)
    ok=nd.binary_opening(ok,iterations=1,structure=np.ones((3,3)))
    lab,m=nd.label(ok); near=nd.binary_dilation(I,iterations=5)
    W=np.zeros_like(ok); 
    for q in np.unique(lab[near]):
        if q and (lab==q).sum()*c*c>1.2: W|=lab==q
    # doors: on her sides or her after end, against ground outside
    doors=[]
    for i in range(len(P)):
        a,b=P[i],P[(i+1)%len(P)]; d=b-a; L=np.hypot(*d); 
        if L<.95: continue
        d=d/L; o=np.array([d[1],-d[0]]); mid=(a+b)/2
        if o[1]>.55: continue   # not through her windows
        best=None
        for u in np.arange(.48,L-.47,.1):
            s=0
            for v in (-.25,0,.25):
              for e in (.35,.55,.75):
                p=a+d*(u+v)+o*e; ii,jj=int((p[0]-x0)/c),int((p[1]-z0)/c); s+=0<=ii<w and 0<=jj<h and W[jj,ii]
            if s>=6 and (best is None or abs(u-L*.35)<abs(best-L*.35)): best=u
        if best is not None: doors.append([i,round(float(best),2)])
    ds=[]
    for s in (1,-1):   # one a side at most, then one aft
        q=[e for e in doors if ((P[e[0]]+P[(e[0]+1)%len(P)])/2)[0]*1.0-P[:,0].mean()>.4*s*1 ] if s>0 else [e for e in doors if ((P[e[0]]+P[(e[0]+1)%len(P)])/2)[0]-P[:,0].mean()<-.4]
        if q: ds.append(q[0])
    if not ds: ds=[e for e in doors if P[e[0]][1]<zb+.3 and P[(e[0]+1)%len(P)][1]<zb+.3][:1]
    return dict(floor=fl,roof=r['roof'],poly=np.round(P,2).tolist(),open=id in OPEN,doors=ds,w=w,h=h,x0=round(float(x0),2),z0=round(float(z0),2)),W,H,B,I
if __name__=='__main__':
    k,n=map(int,sys.argv[1].split('/')); out={}
    for id in sorted(R)[k::n]:
        try: m,W,H,B,I=run(id)
        except Exception as e: print(id,repr(e)); continue
        out[id]=m; np.savez_compressed(f'{WD}/m/{id}_w.npz',W=W,H=H,B=B,I=I)
    json.dump(out,open(f'{WD}/m/v{k}.json','w'))
