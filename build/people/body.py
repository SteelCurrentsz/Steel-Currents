"""The bodies everybody in the game is dressed on: MakeHuman's base mesh, shapes and skin weights (public domain, CC0), taken as data, never as a
finished figure. Which shapes are mixed, how he stands and how his hands are closed are set here.

    MH=<dir with mpfb2's 3dobjs, targets, rigs>     (python -m pip download anny==0.6.2 --no-deps, then unzip; the data in it is CC0)

Metres, as Blender has them while he is dressed: Z up, he looks down -Y, his left is +X. `game()` turns that to the game's: Y up, +Z ahead."""
import warnings; warnings.filterwarnings('ignore', message='loadtxt')
import bpy, os, gzip, json, math
import numpy as np
from mathutils import Matrix, Vector
MH = os.environ.get('MH', '')
SCALE = .1                                     # the mesh is in decimetres
_c = {}

def base():
    if 'V' in _c: return _c
    V, F, G, g = [], [], [], None
    UV, FT = [], []
    for l in open(f'{MH}/3dobjs/base.obj'):
        if l.startswith('v '): V.append([float(q) for q in l.split()[1:4]])
        elif l.startswith('vt '): UV.append([float(q) for q in l.split()[1:3]])
        elif l.startswith('g '): g = l.split()[1]
        elif l.startswith('f '):
            t = [q.split('/') for q in l.split()[1:]]; F.append([int(q[0])-1 for q in t]); FT.append([int(q[1])-1 for q in t]); G.append(g)
    _c.update(V=np.array(V), F=F, G=G, UV=np.array(UV), FT=FT)
    _c['W'] = json.load(open(f'{MH}/rigs/standard/weights.game_engine.json'))['weights']
    r = json.load(open(f'{MH}/rigs/standard/rig.game_engine.json')); _c['R'] = r.get('bones', r)
    return _c

def target(name):
    if name not in _c:
        d = np.loadtxt(gzip.open(f'{MH}/targets/{name}.target.gz', 'rt'), comments='#', ndmin=2)
        _c[name] = (d[:, 0].astype(int), d[:, 1:4]) if d.size else (np.zeros(0, int), np.zeros((0, 3)))
    return _c[name]

def shape(sex='male', race=(('caucasian', 1),), age='young', muscle=.6, weight=.45, extra=()):
    """Every point of the mesh for one mix. muscle, weight: 0 least, .5 middling, 1 most."""
    B = base(); V = B['V'].copy()
    def add(n, k):
        if k: i, d = target(n); V[i] += d*k
    for r, k in race: add(f'macrodetails/{r}-{sex}-{age}', k)
    def mix(v, a, b, c): return {a: max(0, 1-2*v), b: 1-abs(2*v-1), c: max(0, 2*v-1)}
    for m, a in mix(muscle, 'minmuscle', 'averagemuscle', 'maxmuscle').items():
        for w, b in mix(weight, 'minweight', 'averageweight', 'maxweight').items():
            add(f'macrodetails/universal-{sex}-{age}-{m}-{w}', a*b)
            if a*b: add(f'macrodetails/proportions/{sex}-{age}-{m}-{w}-idealproportions', a*b*.6)
    for n, k in extra:
        for q in ([n] if '*' not in n else [n.replace('*', s) for s in 'lr']): add(q, k)
    return V

class Body:
    def __init__(s, tall=1.78, **mix):
        B = base(); V = shape(**mix); s.B = B
        s.body = sorted({i for f, g in zip(B['F'], B['G']) if g == 'body' for i in f})
        lo = V[s.body, 1].min(); hi = V[s.body, 1].max(); k = tall/(hi-lo)
        V = (V-[0, lo, 0])*k; s.V = np.stack([V[:, 0], -V[:, 2], V[:, 1]], 1)       # Blender's axes
        s.bones = {}
        for n, b in B['R'].items():
            def at(e): return Vector(s.V[[i for f, g in zip(B['F'], B['G']) if g == e['cube_name'] for i in f]].mean(0)) if e['strategy'] == 'CUBE' else Vector(s.V[e['vertex_indices']].mean(0))
            s.bones[n] = [at(b['head']), at(b['tail']), b['parent']]
        i = [i for f, g in zip(B['F'], B['G']) if g == 'joint-l-eye' for i in f]; s.eyeids = i; N = len(s.V); names = [n for n in s.bones if B['W'].get(n)]; s.names = names
        W = np.zeros((N, len(names)))
        for k_, n in enumerate(names):
            for i, w in B['W'][n]: W[i, k_] = w
        t = W.sum(1, keepdims=True); s.W = np.divide(W, t, out=np.zeros_like(W), where=t > 0)
    @property
    def eye(s): return s.V[s.eyeids].mean(0)
    def order(s):
        out = []
        def go(p):
            for n, b in s.bones.items():
                if b[2] == p: out.append(n); go(n)
        go(''); return out
    def pose(s, turns):
        """Bend him: {bone: rotation matrix (world axes, about its head)}. Points, joints and all; dual quaternions keep a bent limb's girth."""
        M = {}
        for n in s.order():
            h, t, p = s.bones[n]; P = M.get(p, Matrix.Identity(4)); R = turns.get(n)
            M[n] = P @ (Matrix.Translation(h) @ R.to_4x4() @ Matrix.Translation(-h)) if R else P
        Q = np.zeros((len(s.names), 8))
        for i, n in enumerate(s.names):
            q = M[n].to_quaternion(); t = M[n].translation
            d = .5*np.array([-t.x*q.x-t.y*q.y-t.z*q.z, t.x*q.w+t.y*q.z-t.z*q.y, -t.x*q.z+t.y*q.w+t.z*q.x, t.x*q.y-t.y*q.x+t.z*q.w])
            Q[i] = [q.w, q.x, q.y, q.z, *d]
        k = s.W.argmax(1); sg = np.sign((Q[k][:, None, :4]*Q[None, :, :4]).sum(2)); sg[sg == 0] = 1
        D = ((s.W*sg)[:, :, None]*Q[None]).sum(1); n = np.linalg.norm(D[:, :4], axis=1, keepdims=True); n[n == 0] = 1; D /= n
        w, r, dw, dr = D[:, :1], D[:, 1:4], D[:, 4:5], D[:, 5:]
        V = s.V; s.V = np.where(s.W.sum(1, keepdims=True) > 0, V+2*np.cross(r, np.cross(r, V)+w*V)+2*(w*dr-dw*r+np.cross(r, dr)), V)
        for n, b in s.bones.items(): b[0], b[1] = M[n] @ b[0], M[n] @ b[1]
        s.last = M
        return s
    def mesh(s, name, groups=('body',), keep=None, uv=False):
        """An object of the faces of these groups (`keep(face middle, points)` picks among them), with its points' own numbers in the attribute 'mh'."""
        F = [f for f, g in zip(s.B['F'], s.B['G']) if any(g == q or (q.endswith('*') and g.startswith(q[:-1])) for q in groups)]
        if keep: F = [f for f in F if keep(s.V[f].mean(0), f)]
        ids = sorted({i for f in F for i in f}); at = {i: k for k, i in enumerate(ids)}
        me = bpy.data.meshes.new(name); me.from_pydata([tuple(s.V[i]) for i in ids], [], [[at[i] for i in f] for f in F]); me.update()
        a = me.attributes.new('mh', 'INT', 'POINT'); a.data.foreach_set('value', ids)
        for p in me.polygons: p.use_smooth = True
        o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o); return o
    def w(s, i, *names):
        return s.W[i][:, [k for k, n in enumerate(s.names) if any(n == q or (q.endswith('*') and n.startswith(q[:-1])) for q in names)]].sum(1)

def turn(axis, deg): return Matrix.Rotation(math.radians(deg), 3, axis)
def game(p): return (p[0], p[2], -p[1])
