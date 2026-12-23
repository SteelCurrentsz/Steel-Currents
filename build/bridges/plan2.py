import json,numpy as np,glob,sys
from PIL import Image,ImageDraw
R={}
for k in range(4): R.update(json.load(open(f'm/w{k}.json')))
for f in glob.glob('m/q*.json'): R.update(json.load(open(f)))
json.dump(R,open('m/rooms.json','w'))
ids=sys.argv[2:] or sorted(R); s=2; W,H=150*s,115*s; per=36
for p in range(0,len(ids),per):
    im=Image.new('RGB',(W*6,H*6),'white'); d=ImageDraw.Draw(im)
    for n,i in enumerate(ids[p:p+per]):
        r=R[i]; f=np.load(f'm/{i}.npz'); g=f['g']; x=r['x']; fz=r['front']
        a=np.full(g.shape+(3,),255,np.uint8); a[g]=[120,120,120]
        jz=int(round((fz-r['Z0'])/.1)); ix=int(round((x-r['X0'])/.1)); a=np.pad(a,((60,60),(0,0),(0,0)),constant_values=255); jz+=60
        a=a[jz-85:jz+30, ix-75:ix+75][::-1,::-1]
        t=Image.fromarray(a).resize((W,H),0); X,Y=n%6*W,n//6*H
        im.paste(t,(X,Y)); d.rectangle([X,Y,X+W,Y+H],outline='gray')
        if 'poly' in r:
            q=[(X+W/2-(a-x)*20,Y+H-(b-fz+8.5)*20) for a,b in r['poly']]; d.line(q+[q[0]],fill='red',width=2)
        d.text((X+4,Y+4),f"{i} {r['floor']}/{r['roof']} fr {fz} n{len(r.get('poly',[]))}",fill='blue')
    im.save(f'm/{sys.argv[1]}{p//per}.png')
