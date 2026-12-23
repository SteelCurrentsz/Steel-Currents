"""python build/bridges/make.py [--draft]: builds the bridge kit in Blender (pip install bpy) and packs it
into client/js/render/bridgeKit.data.js. Every corner carries a slot (whose colour the navy sets) and how much it is shaded."""
import sys, os, json, base64, math, time; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:] = [q for q in sys.path if os.path.abspath(q or '.') != HERE]+[HERE]
import bpy, numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
import fittings, lights
from shapes import SLOTS
t0 = time.time(); nd = 40; i = np.arange(nd)+.5; ph = i*math.pi*(1+5**.5); th = np.arccos(1-2*i/nd); D = np.stack([np.sin(th)*np.cos(ph), np.sin(th)*np.sin(ph), 1-2*i/nd], -1)
def pack(names, file, says):
 OUT = {}; blob = []; at = 0; total = 0
 for name in names:
    p = fittings.P[name]
    parts = {n: q for n, q in p.parts.items() if q.P}
    Q = []; own = {}
    for n, q in parts.items(): a = np.array(q.P)+np.array(q.at); own[n] = a; Q.append(a)
    A = np.concatenate(Q); T = BVHTree.FromPolygons(A.tolist(), [(3*k, 3*k+1, 3*k+2) for k in range(len(A)//3)]); floor = not name.startswith(('gauges', 'clock', 'baro', 'screens', 'clearview', 'lamp', 'depth', 'gland', 'mast'))
    out = {}
    for n, q in parts.items():
        X = own[n]; N = np.array(q.N); S = np.repeat(np.array(q.S), 3); key = np.concatenate([np.round(np.array(q.P), 4), np.round(N, 2), S[:, None]], 1); u, first, inv = np.unique(key, axis=0, return_index=True, return_inverse=True); inv = inv.reshape(-1); ao = np.ones(len(first))
        if '--draft' not in sys.argv:
            for k, f in enumerate(first):
                nn = N[f]; c = X[f//3*3:f//3*3+3].mean(0); o = X[f]*.96+c*.04+nn*.0025; d = D[D@nn > .08]; w = d@nn; hit = 0
                for dd, ww in zip(d, w):
                    if T.ray_cast(Vector(o.tolist()), Vector(dd.tolist()), .45)[0] is not None or (floor and dd[1] < 0 and o[1] < -dd[1]*.45): hit += ww
                ao[k] = 1-.85*hit/w.sum()
        P_ = np.array(q.P)[first]; assert abs(P_).max() < 8, name; v = len(first); assert v < 65536
        raw = np.round(P_*4000).astype('<i2').tobytes()+np.round(N[first]*127).astype('i1').tobytes()+S[first].astype('u1').tobytes()+np.round(ao*255).astype('u1').tobytes(); raw += b'\0'*(-len(raw) % 2); raw += inv.astype('<u2').tobytes()
        out[n] = [at, v, len(inv)]+([round(float(z), 4) for z in q.at] if any(q.at) else []); blob.append(raw); at += len(raw); total += len(inv)//3
    fc = [{k: ([round(float(z), 4) for z in v] if isinstance(v, (list, tuple)) else v) for k, v in f.items() if not (k == 'p' and v == 'body')} for f in p.faces]
    for f in fc:
        q = np.array(f['n']); f['n'] = [round(float(z), 4) for z in q/np.linalg.norm(q)]
    OUT[name] = dict(parts=out, faces=fc, **({'size': p.size} if p.size else {})); print(name, sum(x[2]//3 for x in out.values()), end='; ')
 b = b''.join(blob); s = '// '+says+' Modelled in Blender\n// by build/bridges/ (README there); made by build/bridges/make.py. Do not edit.\nexport const SLOTS = '+json.dumps(SLOTS)+';\nexport const KIT = '+json.dumps(OUT, separators=(',', ':'))+';\nexport const B64 = "'+base64.b64encode(b).decode()+'";\n'
 open(os.path.join(HERE, '../../client/js/render/'+file), 'w').write(s); print('\n', file, total, 'triangles', len(s)//1024, 'KB', round(time.time()-t0), 's')
lamps = [n for n in fittings.P if n.startswith('sl_')]
pack([n for n in fittings.P if n not in lamps], 'bridgeKit.data.js', 'What stands on a bridge, and her periscopes.')
pack(lamps, 'lampKit.data.js', 'Her searchlights.')
