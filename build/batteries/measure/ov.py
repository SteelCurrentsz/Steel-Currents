import sys; sys.path.insert(0,'../bat')
import bpy,numpy as np,katyusha,kat
from osc_cam import cam
from PIL import Image,ImageDraw
P=katyusha.build()[0][0]; V=np.array([tuple(v) for v in P.V]); E={tuple(sorted((f[i],f[(i+1)%len(f)]))) for f in P.F for i in range(len(f))}
E=np.array([e for e in E if np.linalg.norm(V[e[0]]-V[e[1]])>.25])
p=np.load('kat.npy'); k=np.load('kl.npy'); C=kat.C
def ov(img,c,ctr,w,out):
    im=Image.open(img).convert('RGB'); im=im.resize((w,int(im.height*w/im.width))); q=cam(c,V,ctr); d=ImageDraw.Draw(im)
    for a,b in E: d.line([tuple(q[a]),tuple(q[b])],fill=(255,0,160))
    im.save(out); return im
import glob; g=sorted(glob.glob('../ref/katyusha/*2H1A*')); print(g,C)
A=[ov(g[0],p[:8],C[0],1800,'/dev/null.jpg' if 0 else '../out/o0.jpg'),ov(g[1],p[8:16],C[1],1800,'../out/o1.jpg'),ov('../out/r1.jpg',k[0],(900,600),1800,'../out/o2.jpg'),ov('../out/r2.jpg',k[1],(900,601),1800,'../out/o3.jpg')]
S=Image.new('RGB',(1920,1300)); [S.paste(a.resize((960,650)),((i%2)*960,(i//2)*650)) for i,a in enumerate(A)]; S.save('../out/z.jpg',quality=93)
