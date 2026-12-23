import sys; sys.path.insert(0,'../bat')
import bpy,numpy as np,merville,math
from osc_cam import cam
from PIL import Image,ImageDraw
P=merville.build()[0]; im=Image.open('../out/r0.jpg').convert('RGB'); d=ImageDraw.Draw(im); c=np.load('mb.npy'); e=math.radians(25.2); col=dict(mer_carriage=(255,0,160),mer_cradle=(0,255,255),mer_gun=(255,255,0))
for p in P:
    V=np.array([tuple(v) for v in p.V])
    if p.name!='mer_carriage': y,z=V[:,1].copy(),V[:,2].copy(); V[:,1]=merville.TY+y*math.cos(e)+z*math.sin(e); V[:,2]=merville.TZ+z*math.cos(e)-y*math.sin(e)
    V=np.array(V); N={}
    for f in p.F:
        a,b,g=(V[f[0]],V[f[1]],V[f[2]]); n=np.cross(b-a,g-a); n=n/(np.linalg.norm(n)+1e-12)
        for i in range(len(f)): N.setdefault(tuple(sorted((f[i],f[(i+1)%len(f)]))),[]).append(n)
    q=cam(c,V,(900,506))
    for (a,b),n in N.items():
        if (len(n)<2 or n[0]@n[1]<.8) and np.linalg.norm(V[a]-V[b])>.03: d.line([tuple(q[a]),tuple(q[b])],fill=col[p.name])
im.save('../out/z.jpg',quality=93)
