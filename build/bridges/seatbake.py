# Every ship's searchlight seats into shared/lampSeats.js:  python3 build/bridges/seatbake.py <dir>
import json, sys, os
D=sys.argv[1]; cls=json.load(open(f'{D}/cls.json')); fix={}
for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'seatfix.txt')):   # by hand, over what was measured
    l=l.split('#')[0].split()
    if l: fix.setdefault(l[0],[]).append(l[1:])
out={}
for id in sorted(cls):
    p=f'{D}/seats/{id}.json'; c=cls[id]
    q=[] if id in ('higgins','lcm','monsterone') else [r[:5] for r in json.load(open(p))] if os.path.exists(p) else None
    if id in fix: q=[[a[0],float(a[1]),float(a[2]),float(a[3]),int(a[4])] for a in fix[id] if a[0]!='-']
    if q is None: print('missing',id); continue
    o=[]
    for k,(kind,x,y,z,s) in enumerate(q):
        side={1:', port',-1:', starboard',0:''}[s]
        where='Island' if c['type']=='CV' else 'Conning tower' if c['type']=='SS' else 'Bridge' if len(q)<3 and z>0 or k<2 and len(q)>2 else 'Amidships' if z>-.08*c['L'] else 'After platform'
        if c['type']=='CV':   # an island's look out over the side she is on
            s=1 if x>0 else -1; other=q[1-k] if len(q)>1 else None
            side='' if not other else ', forward' if z>other[3] else ', after'
            if other and other[1]*x<0: where='Gallery' if y<max(r[2] for r in q) else 'Island'; side='' if where=='Island' else ', port' if s>0 else ', starboard'   # one on her island, one under her deck's edge across from it
            if id in ('hosho','ryujo'): where='Gallery'; side=', port' if s>0 else ', starboard'
        o.append([kind,round(x,2),round(y,2),round(z,2),s,where+side])
    out[id]=o
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../shared/lampSeats.js'),'w') as f:
    f.write("// Where each ship's searchlights stand, measured off her own model: which light, x\n// (port +), the plating it stands on, z, which side (+1 port, -1 starboard, 0 her\n// middle) and what it is called. Made by build/bridges/seats.py and seatbake.py; to\n// move one, put her in build/bridges/seatfix.txt.\nexport const LAMP_SEATS = {\n")
    for id,o in out.items(): f.write(f"  {id}: {json.dumps(o,separators=(',',':'),ensure_ascii=False)},\n".replace('"',"'"))
    f.write('};\n')
print(len(out),'ships',sum(map(len,out.values())),'lights')
