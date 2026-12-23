import json,numpy as np
from PIL import Image,ImageDraw
R={}
for k in range(4): R.update(json.load(open(f'm/v{k}.json')))
json.dump(R,open('m/final.json','w')); print(len(R), sum(1 for r in R.values() if r['doors']), [i for i in R if not R[i]['doors']])
ids=sorted(R); W_,H_=200,170
for p in range(0,len(ids),80):
    im=Image.new('RGB',(W_*10,H_*8),'white'); d=ImageDraw.Draw(im)
    for n,i in enumerate(ids[p:p+80]):
        f=np.load(f'm/{i}_w.npz'); W,B,I=f['W'],f['B'],f['I']; a=np.full(W.shape+(3,),255,np.uint8); a[B]=[150]*3; a[I]=[255,215,130]; a[W]=[120,200,130]
        P=np.array(R[i]['poly']); r=R[i]
        for e,u in r['doors']:
            q=P[e]+(P[(e+1)%len(P)]-P[e])/np.hypot(*(P[(e+1)%len(P)]-P[e]))*u; ii,jj=int((q[0]-r['x0'])/.15),int((q[1]-r['z0'])/.15); a[jj-2:jj+3,ii-2:ii+3]=[255,0,0]
        t=Image.fromarray(a[::-1,::-1]); X,Y=n%10*W_,n//10*H_; im.paste(t.crop((0,0,W_,H_)),(X,Y)); d.rectangle([X,Y,X+W_,Y+H_],outline='gray'); d.text((X+3,Y+2),i,fill='blue')
    im.save(f'm/k{p//80}.png')
