# Where each ship's searchlights stand: real platforms on her own plating, big
# enough for the light and the man behind it, open to the sky, with a clear
# arc on their own side and nothing (guns least of all) in the way.
#   python3 build/bridges/seats.py <dir> <k>/<n> [ship ...]
# <dir> holds tris/ (dump.mjs), cls.json and rooms.json; writes <dir>/seats/<ship>.json
import numpy as np, json, sys, os
from scipy import ndimage as nd
D=sys.argv[1]; k,n=map(int,sys.argv[2].split('/')); cls=json.load(open(f'{D}/cls.json')); rooms=json.load(open(f'{D}/rooms.json'))
C,V=.15,.1
FLUSH=('hosho','ryujo')   # no island: her lights stand in the galleries down her sides
SIZE={'sl_us36':(.914,1.75),'sl_us24':(.61,1.42),'sl_us12':(.305,1.3),'sl_gb44':(1.118,1.95),'sl_gb20':(.508,1.4),'sl_ger150':(1.5,2.05),'sl_ger60':(.6,1.42),'sl_jpn110':(1.1,1.9),'sl_jpn60':(.6,1.45),'sl_eu120':(1.2,1.95),'sl_eu75':(.75,1.5),'sl_modern':(.32,1.35)}
NAT={'usa':('sl_us36','sl_us24','sl_us12'),'gbr':('sl_gb44','sl_gb20','sl_modern'),'ger':('sl_ger150','sl_ger60','sl_modern'),'jpn':('sl_jpn110','sl_jpn60','sl_modern')}
def bits(t,s,n=20000):   # the same, a stretch at a time: whole ships at once run out of memory
    for a in range(0,len(t),n): yield sample(t[a:a+n],s)
def sample(t,s):
    e=np.stack([np.linalg.norm(t[:,(i+1)%3]-t[:,i],axis=1) for i in range(3)],1).max(1); m=np.maximum(1,np.ceil(e/s)).astype(int); out=[]
    for N in np.unique(m):
        q=t[m==N]; i,j=np.meshgrid(np.arange(N+1),np.arange(N+1)); u=np.stack([i,j],-1).reshape(-1,2); u=u[u.sum(1)<=N]/N
        B=max(1,3000000//len(u))
        for a in range(0,len(q),B): p=q[a:a+B]; out.append((p[:,:1]+(p[:,1:2]-p[:,:1])*u[None,:,:1]+(p[:,2:]-p[:,:1])*u[None,:,1:]).reshape(-1,3))
    return np.concatenate(out) if out else np.zeros((0,3))
def run(id,over=1.7):
    c=cls[id]; r=rooms.get(id)
    if not r: return None
    m=json.load(open(f'{D}/tris/{id}.json')); a=np.fromfile(f'{D}/tris/{id}.bin',dtype='<f4').reshape(-1,3,3); H,G=a[:m['hull']],a[m['hull']:]
    P=np.array(r['p']).reshape(-1,2); front,xm,f=P[:,1].max(),(P[:,0].min()+P[:,0].max())/2,r['f']
    cv=c['type']=='CV'; ss=c['type']=='SS'; L=c['L']
    z0,z1=(-.4*L,.4*L) if id in FLUSH else (front-42,front+9) if cv else (max(-.42*L,front-(.62*L if not ss else 12)),front+10)
    x0,x1=(xm-14,xm+14) if cv and id not in FLUSH else (-c['B']/2-1.5,c['B']/2+1.5); y0,y1=(f-4 if id in FLUSH else f-9 if cv else (c['fb'] or 3)*.5+1),f+20
    lo=np.array([x0,y0,z0]); nx,ny,nz=int((x1-x0)/C)+1,int((y1-y0)/V)+1,int((z1-z0)/C)+1
    def near(t): return t[(t[:,:,2].max(1)>z0)&(t[:,:,2].min(1)<z1)&(t[:,:,1].max(1)>y0)&(t[:,:,0].max(1)>x0)&(t[:,:,0].min(1)<x1)]
    H,G=near(H),near(G); occ=np.zeros((nz,nx,ny),bool); F=np.zeros((nz,nx,ny),bool)
    def fill(A,p):
        q=((p-lo)/[C,V,C]).astype(int); ok=((p>=lo).all(1))&(q[:,0]<nx)&(q[:,1]<ny)&(q[:,2]<nz); q=q[ok]; A[q[:,2],q[:,0],q[:,1]]=1; return p[ok],q
    nn=np.cross(H[:,1]-H[:,0],H[:,2]-H[:,0]); ar=np.linalg.norm(nn,axis=1)+1e-12; flat=(abs(nn[:,1])/ar>.985)
    for q in bits(H[~flat],.09): fill(occ,q)
    ys=np.full((nz,nx,ny),-1e9,np.float32)
    for q in bits(H[flat],.09): fp,fq=fill(F,q); np.maximum.at(ys,(fq[:,2],fq[:,0],fq[:,1]),fp[:,1].astype(np.float32))
    occ|=F
    for q in bits(G,.12): fill(occ,q)
    # what trains sweeps a circle: no light inside it
    sweeps=[]
    if len(G):
        g=np.zeros((nz,nx),bool); gp=np.concatenate([q.astype(np.float32) for q in bits(G,.12)]); gi=((gp-lo)/[C,V,C]).astype(int); ok=(gi[:,0]>=0)&(gi[:,0]<nx)&(gi[:,2]>=0)&(gi[:,2]<nz)&(gp[:,1]>y0)&(gi[:,1]<ny); gp,gi=gp[ok],gi[ok]; g[gi[:,2],gi[:,0]]=1
        lab,N=nd.label(g,np.ones((3,3))); l=lab[gi[:,2],gi[:,0]]
        for i in range(1,N+1):
            q=gp[l==i]
            if len(q)<20: continue
            b0,b1=q.min(0),q.max(0); w=b1-b0; low=q[q[:,1]<=b0[1]+.5*w[1]+.01]; cc=(low.min(0)+low.max(0))/2
            sweeps.append((cc[0],cc[2],min(9 if w[2]>9 else 4.5,np.hypot(q[:,0]-cc[0],q[:,2]-cc[2]).max()),b0[1],b1[1]))
    I=np.zeros((nz+1,nx+1,ny+1),np.int32); I[1:,1:,1:]=occ; [np.cumsum(I,axis=ax,out=I) for ax in range(3)]
    J=np.zeros((nz+1,nx+1,ny+1),np.int32); f2=F[:,:,:].copy(); f2[:,:,1:]|=F[:,:,:-1]; f2[:,:,:-1]|=F[:,:,1:]; J[1:,1:,1:]=f2; [np.cumsum(J,axis=ax,out=J) for ax in range(3)]
    def box(T,j,i,h,r,h0,h1):   # how much of T within r cells round, between levels
        a,b=np.clip(j-r,0,nz),np.clip(j+r+1,0,nz); e,g=np.clip(i-r,0,nx),np.clip(i+r+1,0,nx); u,w=np.clip(h+h0,0,ny),np.clip(h+h1,0,ny)
        return T[b,g,w]-T[a,g,w]-T[b,e,w]-T[b,g,u]+T[a,e,w]+T[a,g,u]+T[b,e,u]-T[a,e,u]
    J0=np.argwhere(F)
    def cands(kind,easy):
        dia,hh=SIZE[kind]; big=dia>.8; foot=.42 if dia>1 else .36 if big else .24; q=J0; j,i,h=q[:,0],q[:,1],q[:,2]
        rf=max(1,round(foot/C)); A=box(J,j,i,h,rf,0,1); ok=A>=(.85 if easy else .97)*(2*rf+1)**2; j,i,h=j[ok],i[ok],h[ok]
        rm=rf+2; ok=box(J,j,i,h,rm,0,1)>=(.4 if easy else .62)*(2*rm+1)**2; j,i,h=j[ok],i[ok],h[ok]
        R=dia*.62; rb=int(np.ceil((dia*.72+.1)/C)); hb=int((hh-R-.12)/V); ht=int((hh+R+.35)/V)
        ok=(box(I,j,i,h,rf,3,hb)==0)&(box(I,j,i,h,rb,hb,ht)==0)&(box(I,j,i,h,1,ht,ht+25)==0); j,i,h=j[ok],i[ok],h[ok]
        x,z=x0+(i+.5)*C,z0+(j+.5)*C; y=ys[j,i,h]; ok=np.ones(len(x),bool)
        for sx,sz,sr,a,b in sweeps: ok&=~((np.hypot(x-sx,z-sz)<sr+dia*.7+.15)&(y+hh+R>a-.1)&(y<b+.4))
        for e,u in r.get('d',[]):
            p,q2=P[e],P[(e+1)%len(P)]; d=(q2-p)/np.linalg.norm(q2-p); w=p+d*u; ok&=~((np.hypot(x-w[0],z-w[1])<1.5)&(abs(y-f)<1.6))
        ok&=y<cap
        jj,ii=np.clip(((z-z0)/C).astype(int),0,nz-1),np.clip(((x-x0)/C).astype(int),0,nx-1)
        if fly.any(): ok&=~(fly[jj,ii]&(abs(y-FH[jj,ii])<.7))
        if L>=45: ok&=y>wd[jj]+over
        for u in c.get('fun',[]):   # nor a funnel's rim or grating
            ok&=~((np.hypot(x-u[0],(z-u[1])*.75)<(3.8 if L>150 else 2.4))&(y>u[2]-2.4))
        for bx in BAN: ok&=~((x>bx[0])&(x<bx[1])&(z>bx[2])&(z<bx[3]))
        x,y,z=x[ok],y[ok],z[ok]
        if len(x)>9000: s=np.random.default_rng(1).choice(len(x),9000,False); x,y,z=x[s],y[s],z[s]
        # the arc its beam has clear, round its own side
        out={}
        for side in (1,-1):
            tot=np.zeros(len(x)); mid=np.ones(len(x),bool)
            for az in np.radians(np.arange(-105,106,15)):
                dx,dz=side*np.cos(az),np.sin(az); cl=np.ones(len(x),bool)
                for d in np.arange(dia*.8+.3,18,.25):
                    a,b,e=((x+dx*d-x0)/C).astype(int),((y+hh+d*.01-y0)/V).astype(int),((z+dz*d-z0)/C).astype(int); w=(a>=0)&(a<nx)&(b>=0)&(b<ny)&(e>=0)&(e<nz)
                    cl&=~(w&occ[np.clip(e,0,nz-1),np.clip(a,0,nx-1),np.clip(b,0,ny-1)])
                tot+=cl; mid&=cl|(abs(az)>.8)
            out[side]=(tot/15,mid)
        return x,y,z,out
    deck=c['fb'] or 4
    # A flight deck, or an aircraft deck aft: aeroplanes run there, and no light stands on it.
    HT=np.where(F.any(2),y0+(ny-1-F[:,:,::-1].argmax(2))*V,-99.); fly=np.zeros((nz,nx),bool)
    if cv or id=='aki':
        # joined to its neighbour wherever the two lie within a hand of each other, so a deck with sheer is one deck
        from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components as cc_
        ix=np.arange(nz*nx).reshape(nz,nx); e=[]
        for A_,B_,h,g in ((ix[1:],ix[:-1],HT[1:],HT[:-1]),(ix[:,1:],ix[:,:-1],HT[:,1:],HT[:,:-1])): m_=(abs(h-g)<.16)&(h>-90); e.append((A_[m_],B_[m_]))
        r_,c_=np.concatenate([q[0] for q in e]),np.concatenate([q[1] for q in e]); lab=cc_(coo_matrix((np.ones(len(r_)),(r_,c_)),(nz*nx,nz*nx)),False)[1].reshape(nz,nx)
        ct=np.bincount(lab.ravel(),HT.ravel()>-90); big_=np.where(ct*C*C>220)[0]; q=np.isin(lab,big_); fly=nd.binary_dilation(nd.binary_closing(np.pad(q,20),iterations=12)[20:-20,20:-20],iterations=4)
        FH=np.where(q,HT,np.nan); FH=np.where(np.isnan(FH),np.nanmedian(FH) if q.any() else -99,FH)
    # her weather deck: what lies along her side at each station
    wd=np.full(nz,-99.); X=x0+(np.arange(nx)+.5)*C
    if not cv and not ss and L>=45:
        for j in range(nz):
            w=np.where(HT[j]>-90)[0]
            if len(w): hb=min(abs(X[w[0]]),abs(X[w[-1]])); e=w[(abs(X[w])>hb-1.8)&(abs(X[w])<hb-.3)]; wd[j]=np.median(HT[j][e]) if len(e) else -99.
        wd=nd.percentile_filter(wd,35,size=60)
    BAN=[[float(v) for v in l.split('#')[0].split()[1:]] for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'seatban.txt')) if l.split()[:1]==[id]]
    cap={'enterprise':30.4,'hornet':29.6,'implacable':26,'illustrious':26,'bearn':26,'midwaycv':32,'shinano':30}.get(id,1e9)   # her funnel's top is no platform
    memo={}
    def get(kd,easy=False):
        if (kd,easy) not in memo: memo[kd,easy]=cands(kd,easy)
        return memo[kd,easy]
    lim=lambda kd:max(1.25,SIZE[kd][0]*.9+.55)
    def pair(kinds,zone,want,avoid):
        for kd,need,easy in [(kd,q,e) for e in (False,True) for kd,q in [(kd,q) for kd in kinds for q in (.85,.65)]+[(kd,.45) for kd in kinds]]:
          if 1:
            x,y,z,o=get(kd,easy); 
            if not len(x): continue
            ok=zone(x,y,z)
            for q in avoid: ok&=np.hypot(np.hypot(x-q[1],z-q[3]),(y-q[2])*.6)>2.6
            sc=want(x,y,z); best=None
            p=np.where(ok&(x>lim(kd))&(o[1][0]>=need)&(o[1][1]|(need<.5)))[0]; s=np.where(ok&(x<-lim(kd))&(o[-1][0]>=need)&(o[-1][1]|(need<.5)))[0]
            if not len(p) or not len(s): continue
            p=p[np.argsort(-(sc[p]+o[1][0][p]*2))[:900]]; d=np.abs(x[p][:,None]+x[s][None])+np.abs(z[p][:,None]-z[s][None])*1+3*np.abs(y[p][:,None]-y[s][None])
            t=sc[p][:,None]+sc[s][None]+2*o[1][0][p][:,None]+2*o[-1][0][s][None]-4*d; t[d>1]=-1e9; w=np.unravel_index(t.argmax(),t.shape)
            if t[w]<-1e8: continue
            a,b=p[w[0]],s[w[1]]; return [[kd,x[a],y[a],z[a],1,o[1][0][a]],[kd,x[b],y[b],z[b],-1,o[-1][0][b]]]
        return []
    def one(kinds,zone,want,avoid,side=None):
        for kd,need,easy in [(kd,q,e) for e in (False,True) for kd,q in [(kd,q) for kd in kinds for q in (.85,.6)]+[(kd,.35) for kd in kinds]]:
          if 1:
            x,y,z,o=get(kd,easy)
            if not len(x): continue
            for sd in ([side] if side else [1,-1]):
                ok=zone(x,y,z)&(o[sd][0]>=need)
                for q in avoid: ok&=np.hypot(np.hypot(x-q[1],z-q[3]),(y-q[2])*.6)>2.6
                if ok.any(): t=np.where(ok,want(x,y,z)+2*o[sd][0],-1e9); a=t.argmax(); return [[kd,x[a],y[a],z[a],sd if side else 0,o[sd][0][a]]]
        return []
    K=NAT.get(c['nation'],('sl_eu120','sl_eu75','sl_modern'))
    if c['modern'] and id not in('chapayev','vanguard'): K=('sl_us12','sl_modern') if c['nation']=='usa' else ('sl_modern',)
    small=K[1:] if len(K)>2 else K
    hi=lambda x,y,z:np.minimum(y,f+4)*.2-np.maximum(0,y-f-5)*.15+np.minimum(abs(x),c['B']*.4)*.12
    if ss: return one((K[2],) if len(K)>2 else K,lambda x,y,z:(y>f+(1.7 if over>1 else -.4))&(z<front+4)&(abs(x)<2.2),lambda x,y,z:y*.2-abs(x),[])
    if cv:
        w=lambda x,y,z:np.minimum(y,f+6)*.12+np.minimum(abs(x),16)*.06; o=[]
        for sd in (1,-1): o+=one(K,lambda x,y,z:(y>f-(3 if id in FLUSH else 7))&(y<f+12),w,o,sd)
        return o
    if L<45: return one(('sl_us12',) if c['nation']=='usa' else ('sl_modern',),lambda x,y,z:(z<front+4)&(z>front-9)&(y>f-1.5),lambda x,y,z:y*.1-abs(z-front)*.05,[])
    light=c['type'] in('DD','DE','AK','AP') or L<140
    Z=min(14,.13*L)
    A=pair(small if light else K,lambda x,y,z:(z>front-Z)&(z<front+4)&(y>f-6.5)&(y<f+10),hi,[])
    if light: B=one(K,lambda x,y,z:(z<front-Z*.8)&(abs(x)<1.6)&(y>deck+3.2)&(y<f+7),lambda x,y,z:y*.12-abs(x)*2,A) or pair(K,lambda x,y,z:(z<front-Z*.8)&(y>deck+2.6)&(y<f+7),hi,A)
    else: B=pair(K,lambda x,y,z:(z<front-Z)&(y>deck+4)&(y<f+9),hi,A) or pair(small,lambda x,y,z:(z<front-Z*.7)&(y>deck+2.6)&(y<f+9),hi,A)
    if not A: A=pair(small,lambda x,y,z:(z>front-Z-8)&(y>f-8)&(y<f+12),hi,B)
    if not B: B=one(small,lambda x,y,z:(z<front-Z*.7)&(y>deck+2.4)&(y<f+9),lambda x,y,z:y*.12-abs(x)*.3,A)
    return A+B
if __name__=='__main__':
    os.makedirs(f'{D}/seats',exist_ok=True); ids=sys.argv[3:] or sorted(cls)
    for id in ids[k::n]:
        if not os.path.exists(f'{D}/tris/{id}.bin') or cls[id].get('spots') is not None: continue
        o=run(id)
        if o==[]: o=run(id,.9) or run(id,.3)
        if o is None: print(id,'no room'); continue
        json.dump([[q[0]]+[round(float(v),2) for v in q[1:4]]+[int(q[4]),round(float(q[5]),2)] for q in o],open(f'{D}/seats/{id}.json','w'))
        print(id,len(o),' '.join(f'{q[0][3:]}({q[1]:.1f},{q[2]:.1f},{q[3]:.1f}|{q[5]:.2f})' for q in o),flush=True)
