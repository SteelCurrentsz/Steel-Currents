# every joined piece of her model, and whether its box comes near any other piece: what hangs on nothing is printed
import json,struct,sys
import numpy as np
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components as CC
b=open(sys.argv[1],'rb').read(); n=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+n]); B=b[28+n:]
def acc(i):
    a=j['accessors'][i]; v=j['bufferViews'][a['bufferView']]; d={5126:np.float32,5125:np.uint32,5123:np.uint16}[a['componentType']]; k={'SCALAR':1,'VEC3':3}[a['type']]
    return np.frombuffer(B,d,a['count']*k,v.get('byteOffset',0)+a.get('byteOffset',0)).reshape(-1,k)
V,T,N=[],[],[];o=0
W={}
def walk(i,t):
    nd=j['nodes'][i]; t=t+np.array(nd.get('translation',[0,0,0])); W[i]=t
    for c in nd.get('children',[]): walk(c,t)
for r in j['scenes'][0]['nodes']: walk(r,np.zeros(3))
for i,nd in enumerate(j['nodes']):
    if 'mesh' not in nd or any(k in nd for k in('rotation','matrix')): continue
    for p in j['meshes'][nd['mesh']]['primitives']:
        v=acc(p['attributes']['POSITION'])+W[i]; V.append(v); T.append(acc(p['indices']).reshape(-1,3).astype(int)+o); N+= [nd['name']]*len(v); o+=len(v)
V=np.concatenate(V).astype(float);T=np.concatenate(T); u,inv=np.unique(np.round(V/.002).astype(np.int64),axis=0,return_inverse=True); inv=inv.ravel(); F=inv[T]; m=len(u); P=u*.002
name=np.empty(m,object); name[inv]=np.array(N,object)
_,c=CC(coo_matrix((np.ones(len(F)*2),(np.r_[F[:,0],F[:,1]],np.r_[F[:,1],F[:,2]])),(m,m)),directed=False)
# her surfaces as points, thick enough that a fitting standing on a plate is seen to
q=P[F]; e=np.maximum(np.linalg.norm(q[:,1]-q[:,0],axis=1),np.linalg.norm(q[:,2]-q[:,0],axis=1)); pts=[q.mean(1)];own=[c[F[:,0]]]
rng=np.random.default_rng(1); ar=np.linalg.norm(np.cross(q[:,1]-q[:,0],q[:,2]-q[:,0]),axis=1)/2
k=np.minimum(np.ceil(ar/.02).astype(int),4000); r=np.repeat(np.arange(len(F)),k); a=rng.random((len(r),2)); s=a.sum(1)>1; a[s]=1-a[s]; pts.append(q[r,0]+(q[r,1]-q[r,0])*a[:,:1]+(q[r,2]-q[r,0])*a[:,1:]); own.append(c[F[r,0]]); pts.append(P); own.append(c)
# long thin edges
L=np.where(e>.3)[0]
for a_,b_ in((0,1),(1,2),(2,0)):
    d=np.linalg.norm(q[L,a_]-q[L,b_],axis=1); kk=np.minimum(np.ceil(d/.15).astype(int),400); rr=np.repeat(np.arange(len(L)),kk); w=np.concatenate([np.arange(x)/x for x in kk])[:,None]; pts.append(q[L][rr,a_]*(1-w)+q[L][rr,b_]*w); own.append(c[F[L[rr],0]])
pts=np.concatenate(pts);own=np.concatenate(own).astype(int); tr=cKDTree(pts); G=.16
# joined when they come within a hand: flood from the keel
pr=[]
for i in range(0,len(pts),400000):
    d,ii=tr.query(pts[i:i+400000],k=12,distance_upper_bound=G,workers=3); ok=np.isfinite(d); r=np.repeat(np.arange(i,i+len(d)),12)[ok.ravel()]; x=own[r]; y=own[ii.ravel()[ok.ravel()]]; z=x!=y; pr.append(np.unique(np.c_[x[z],y[z]],axis=0))
pr=np.concatenate(pr); nc=c.max()+1; _,g=CC(coo_matrix((np.ones(len(pr)),(pr[:,0],pr[:,1])),(nc,nc)),directed=False)
main=np.bincount(g[c]).argmax(); print(nc,'pieces',len(pts),'points'); 
for h in np.unique(g):
    if h==main: continue
    s=g[c]==h; print(sorted(set(name[s]))[:3],int(s.sum()),'points',P[s].min(0).round(2),P[s].max(0).round(2))
print('--- gaps of the bigger ones')
gm=g[own]; M=pts[gm==main]; tm=cKDTree(M); nm=name
for h in np.unique(g):
    if h==main: continue
    s=g[c]==h; 
    if np.ptp(P[s],axis=0).max()<.2: continue
    d,i=tm.query(pts[gm==h]); k=d.argmin(); print(sorted(set(name[s]))[:2],P[s].min(0).round(2),P[s].max(0).round(2),'gap',d[k].round(3),'at',pts[gm==h][k].round(2),'to',M[i[k]].round(2))
