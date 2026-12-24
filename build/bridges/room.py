# the room itself: her outline cut off fore and aft, and what can be walked on outside it
import numpy as np, json, sys
from scipy import ndimage as nd
from measure import *
def cfg():
    c={}
    for l in open(f'{S}/cfg.txt'):
        w=l.split(); d={}; i=1
        while i<len(w):
            if w[i]=='o': d['o']=1; i+=1
            else: d[w[i]]=float(w[i+1]); i+=2
        c[w[0]]=d
    return c
def rdp(p,e):
    if len(p)<3: return p
    a,b=p[0],p[-1]; d=b-a; L=np.hypot(*d) or 1e-9
    h=abs(d[0]*(p[:,1]-a[1])-d[1]*(p[:,0]-a[0]))/L if L>1e-6 else np.hypot(*(p-a).T)
    i=h.argmax()
    return np.vstack([rdp(p[:i+1],e)[:-1],rdp(p[i:],e)]) if h[i]>e else np.array([a,b])
def room(id,fy,fz,x,c):
    fy=c.get('F',fy); fz=c.get('Z',fz); x=c.get('X',x); D=c.get('D',4.5)
    t=tris(id); k=(t[:,:,2].max(1)>fz-22)&(t[:,:,2].min(1)<fz+6)&(abs(t[:,:,0]-x).min(1)<20)&(t[:,:,1].max(1)>fy-3)&(t[:,:,1].min(1)<fy+6); t=t[k]
    H=flats(t,x,fz-1.8,fy-1.3,fy+4.2); ys=fy-1.3+np.arange(len(H))*.05+.025
    lv=[(float(ys[i]),float(H[i])) for i in range(len(H)) if H[i]>.6]
    lim=.45 if 'F' in c else 1.25
    f=[(-abs(y-fy)*1.2+min(a,5)*.25,y) for y,a in lv if abs(y-fy)<=lim]
    floor=max(f)[1] if f else fy
    r=[y for y,a in lv if y>floor+1.85 and a>1.5]; roof=r[0] if r else None
    X0,Z0=x-14,fz-18; w,h=280,220
    g=np.zeros((h,w),bool)
    for dy in (.35,.7,1.05,1.4,1.75): g|=raster(segs(t,floor+dy),X0,Z0,w,h)
    # the front as found: first wall on her middle line near fz
    G=g.copy(); J=lambda z:int(round((z-Z0)/C)); I=lambda v:int(round((v-X0)/C))
    W=c.get('W',7.5)
    if 'Z' in c or 'o' in c: jf=J(fz+(.25 if 'Z' in c else .9))
    else: jf=J(fz+3.5)
    if 'o' in c or 'Z' in c or 1:
        G[max(0,jf):]=0; G[:,:max(0,I(x-W))]=0; G[:,I(x+W):]=0
        # front row: highest j with a wall near her middle
        jj=np.nonzero(G[:, I(x)-8:I(x)+8].any(1))[0]; jt=min(jf-1,jj.max()) if len(jj) else jf-1
        ja=jt-int(D/C)
        G[:ja]=0; G[ja,I(x-W):I(x+W)]=1
        if 'Z' in c: G[jt,:]|=g[jt-6:jt+3,:].any(0)
    best=None
    for close in (0,1,2,4,6):
        q=nd.binary_dilation(G,iterations=close) if close else G
        o,_=nd.label(~q); s=o!=o[0,0]
        s=nd.binary_fill_holes(s)
        if close: s=nd.binary_erosion(s,iterations=close)
        s=nd.binary_opening(s,iterations=3)
        s[:ja+1]=0
        lab,_=nd.label(s); jj,ii=np.nonzero(lab)
        if not len(jj): continue
        d=np.hypot(ii-I(x),jj-(jt-12)); a=d.argmin()
        if d[a]>12: continue
        M=lab==lab[jj[a],ii[a]]
        ar=M.sum()*C*C
        if ar>5: best=(M,close); 
        if ar>5 and M[jt-20:jt-8].sum(1).max()*C>2: break
    if best is None: return dict(floor=floor,roof=roof,bad=1,X0=X0,Z0=Z0,front=fz,x=x),g*0,g
    M,close=best
    # her outline, front to back each side, simplified
    jj=np.nonzero(M.any(1))[0]; L=[];R=[]
    for j in jj:
        i=np.nonzero(M[j])[0]; L.append((X0+i.min()*C,Z0+(j+.5)*C)); R.append((X0+(i.max()+1)*C,Z0+(j+.5)*C))
    L=np.array(L);R=np.array(R); 
    L[-1,1]+=C/2;R[-1,1]+=C/2;L[0,1]-=C/2;R[0,1]-=C/2
    if abs(x)<.1:   # she is alike both sides: the middling of the two
        v=(R[:,0]-L[:,0])/2; v=nd.median_filter(v,5) ; R[:,0]=v; L[:,0]=-v
    else: L[:,0]=nd.median_filter(L[:,0],5); R[:,0]=nd.median_filter(R[:,0],5)
    e=.13
    R=rdp(R,e); 
    L=np.stack([-R[:,0],R[:,1]],1) if abs(x)<.1 else rdp(L,e)
    poly=np.vstack([R,L[::-1]])
    return dict(floor=round(floor,2),roof=roof and round(roof,2),X0=X0,Z0=Z0,front=round(float(poly[:,1].max()),2),x=x,close=close,poly=np.round(poly,2).tolist()),M,g
if __name__=='__main__':
    c=cfg(); L=[l.split() for l in open(f'{S}/spots.txt') if l.strip()]
    if not any(l[0]=='frithjof' for l in L): L.append(['frithjof','12.4','36.2','c'])
    k,n=map(int,sys.argv[1].split('/')); only=sys.argv[2:]; R={}
    if only: L=[l for l in L if l[0] in only]
    for l in L[k::n]:
        try: m,M,g=room(l[0],float(l[1]),float(l[2]),float(l[4]) if len(l)>4 else 0,c.get(l[0],{}))
        except Exception as e: print(l[0],'ERR',repr(e)); continue
        m['type']=l[3]; R[l[0]]=m; np.savez_compressed(f'{WD}/m/{l[0]}.npz',M=M,g=g)
        if m.get('bad'): print('bad',l[0],m['floor'],m['roof'])
    json.dump(R,open(f'{WD}/m/{"q" if only else "w"}{k}.json','w'))
