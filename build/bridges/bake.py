import json,numpy as np
R=json.load(open('m/final.json')); out={}
PAIR=dict(spee='scheer',tirpitz='bismarck',maya='takao',type7c41='type7c')
# Her windows stand further out than the wall the plan was read off (a visor, a
# second screen before it): the front of the room goes out to them by so much;
# the Hosho's whole room does, to the after face of her forward screen.
AHEAD=dict(conde=.8,vanguard=.5,satsuma2=.75); SHIFT=dict(hosho=2.85)
for i,r in sorted(R.items()):
    a=AHEAD.get(i,0); b=SHIFT.get(i,0); fr=max(q[1] for q in r['poly'])
    if a:
        moved=[q[1]>fr-1.2 for q in r['poly']]; n=len(moved)
        r['doors']=[[e,round(u+(a if moved[e] and not moved[(e+1)%n] else 0),2)] for e,u in r['doors']]
        r['poly']=[[q[0],round(q[1]+(a if m else 0),2)] for q,m in zip(r['poly'],moved)]
    if b: r['poly']=[[q[0],round(q[1]+b,2)] for q in r['poly']]
    f=np.load(f'm/{i}_w.npz'); W=f['W']; H=f['H']
    # only what a door or an open side leads to
    o=dict(f=r['floor'],p=[v for q in r['poly'] for v in q])
    if r['roof']: o['r']=r['roof']
    if r['open']: o['o']=1
    if r['doors']: o['d']=r['doors']
    if (r['doors'] or r['open']) and W.any():
        jj,ii=np.nonzero(W); a,b,c,d=jj.min(),jj.max()+1,ii.min(),ii.max()+1
        V=np.where(W,np.round((H-r['floor'])*10)+6,0)[a:b,c:d].astype(int).clip(0,12)
        runs=[];p=V.ravel(); n=0
        s='';q=p[0];n=0
        for v in list(p)+[-1]:
            if v==q: n+=1
            else: s+=chr(97+q)+(np.base_repr(n,36).lower().rjust(0) if n>1 else '')+',' ; q=v;n=1
        o['w']=[round(r['x0']+c*.15,2),round(r['z0']+a*.15,2),int(d-c),int(b-a),s]
    out[i]=o
s="// Where every ship's bridge really is, read off her own model by build/bridges/.\n// f floor, r deckhead, p outline (x, z, ...) port side first, o open bridge,\n// d doors [edge, metres along it], w the wings a man can walk on: x, z, across, along, runs (0.15 m cells).\n// Made by build/bridges/bake.py: measure again if a ship's model changes.\nexport const BRIDGES = {\n"
s+=''.join(f"  {i}: {json.dumps(o,separators=(',',':'),default=float)},\n" for i,o in out.items())
s+='};\n/** Ships off one model stand their bridges in one place. */\nexport const SAME_BRIDGE = '+json.dumps(PAIR).replace('"',"'")+';\n'
open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'../../client/js/render/bridgeSpots.js'),'w').write(s); print(len(s))
