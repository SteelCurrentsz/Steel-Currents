"""Build one aeroplane of the kit: python build/airkit/make.py <kind> <work dir> [--glb <file>] [--draft]
Needs Blender as a module (pip install bpy pillow). Leaves <kind>-pieces.json and <kind>-skin.jpg
in the work dir, which build/airkit-pack.mjs packs for the game. --draft skips the slow shading."""
import sys, os, time, json, importlib; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from geom import *
import parts, skin as sk
from PIL import Image
t0 = time.time(); KIND, OUT = sys.argv[1:3]; INSIDE = '--inside' in sys.argv; DRAFT = '--draft' in sys.argv
K = importlib.import_module('kinds.'+KIND)
if INSIDE: K = K.Inside; KIND += 'Inside'       # what a man walks through, on a skin of its own: her module's class Inside answers what a module does
other = lambda n: n[:-1]+'L' if n.endswith('R') else n       # wellXR -> wellXL
def mirror(H):
    M = Soup(); M.P = [H.P[:, ::-1]*[-1, 1, 1]]; M.N = [H.N[:, ::-1]*[-1, 1, 1]]; M.U = [H.U[:, ::-1]]; M.G = [H.G]; M.S = [np.array([other(s) for s in H.S], object)]; M.M = [H.M]; return M.done()
B = lambda P: P[..., [0, 2, 1]]*[1, -1, 1]
def mesh(name, P, N=None, U=None):
    me = bpy.data.meshes.new(name); n = len(P); me.from_pydata(B(P).reshape(-1, 3).tolist(), [], [(3*i, 3*i+1, 3*i+2) for i in range(n)])
    if U is not None: me.uv_layers.new(name='UVMap').data.foreach_set('uv', U.reshape(-1).astype('f4'))
    me.polygons.foreach_set('use_smooth', [True]*n)
    if N is not None: me.normals_split_custom_set(B(N).reshape(-1, 3).tolist())
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); return o
def fresh(): bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; s.render.engine = 'CYCLES'; s.cycles.device = 'CPU'; return s
def group(s):
    """What shades what: things that move apart are shaded apart."""
    return 1 if s.startswith(('prop', 'rotor')) else 2 if s.startswith('gear') else 3 if s == 'gun' else 4 if s.startswith(('store', 'fish', 'bombs')) else 5 if s.startswith('brake') else 6 if s.startswith('well') else 0
def corner_ao(sets):
    from mathutils.bvhtree import BVHTree
    from mathutils import Vector
    P = np.concatenate([s.P for s in sets]); g = np.array([group(x) for s in sets for x in s.S]); out = []; nd = 28; i = np.arange(nd)+.5; ph = i*PI*(1+5**.5); D = np.stack([np.sin(np.arccos(1-2*i/nd))*np.cos(ph), np.sin(np.arccos(1-2*i/nd))*np.sin(ph), 1-2*i/nd], -1)
    T = {k: BVHTree.FromPolygons(P[g == k].reshape(-1, 3).tolist(), [(3*j, 3*j+1, 3*j+2) for j in range((g == k).sum())]) for k in np.unique(g)}
    for s in sets[:2]:
        a = np.ones((len(s.P), 3)); memo = {}
        if not DRAFT:
            for f in np.nonzero([m.startswith('misc') for m in s.M])[0]:
                gg = group(s.S[f]); t = T[gg]; c = s.P[f].mean(0)
                for k in range(3):
                    n = s.N[f, k]; p = s.P[f, k]*.97+c*.03; key = (*np.round(s.P[f, k], 3), *np.round(n, 1), gg)
                    if key not in memo: d = D[D @ n > .12]; q = Vector((p+n*.004).tolist()); memo[key] = sum((dd @ n) for dd in d if t.ray_cast(q, Vector(dd.tolist()), .7)[0] is None)/max(1e-6, (d @ n).sum())
                    a[f, k] = memo[key]
        out.append(a)
    return out
def bake_ao(s, size0, prim, rest, size=1024):
    if DRAFT: return np.ones((size0, size0), 'f4')
    if '--inside' in sys.argv: size = size0       # an inside is looked at from a foot away
    img = bpy.data.images.new('ao', size, size, float_buffer=True); img.generated_color = (1, 1, 1, 1); mat = bpy.data.materials.new('ao'); mat.use_nodes = True; t = mat.node_tree.nodes.new('ShaderNodeTexImage'); t.image = img; mat.node_tree.nodes.active = t; w = bpy.data.worlds.new('w'); s.world = w; w.light_settings.distance = 1.1; s.cycles.samples = 40; s.render.bake.margin = 3; s.render.bake.use_clear = False; obs = []; gs = lambda S: np.array([group(x) for x in S.S])
    for S, UV, C in prim:
        for g in np.unique(gs(S)):
            f = (C != '') & (gs(S) == g); u = UV[f]/size0; u[..., 1] = 1-u[..., 1]
            if f.any(): o = mesh('p', S.P[f], S.N[f], u); o.data.materials.append(mat); obs.append((g, o, True))
            f = (C == '') & (gs(S) == g)
            if f.any(): obs.append((g, mesh('q', S.P[f], S.N[f]), False))
    for g in np.unique(gs(rest)): f = gs(rest) == g; obs.append((g, mesh('r', rest.P[f], rest.N[f]), False))
    for g in sorted({g for g, _, _ in obs}):
        for h, o, b in obs: o.hide_render = bool(h != g); o.select_set(bool(h == g and b))
        a = [o for h, o, b in obs if h == g and b]
        if a: bpy.context.view_layer.objects.active = a[0]; bpy.ops.object.bake(type='AO')
    a = np.array(img.pixels[:], 'f4').reshape(size, size, 4)[::-1, :, 0]
    if size == size0:       # no coarser than the paint: only its grain smoothed
        for x in (0, 1): a = a*.5+(np.roll(a, 1, x)+np.roll(a, -1, x))*.25
        return a
    k = np.arange(size0)/size0*size-.25; i = np.clip(np.floor(k).astype(int), 0, size-2); f = np.clip(k-i, 0, 1); X = a[:, i]*(1-f)+a[:, i+1]*f; return X[i]*(1-f)[:, None]+X[i+1]*f[:, None]

def build(lod):
    p = (getattr(K, 'PLANE', None) or getattr(K, 'Heavy', None) or parts.Plane)(lod); K.build(p); H, W = p.done()
    if not lod:
        for c, (ax, a, b) in getattr(K, 'OWN', {}).items():      # strips each side has to itself: cut clean along their ends
            f = H.M == c
            for at in (a, b): P, N, U, src = clip(H.P[f], H.N[f], H.U[f], ax, at); G_, S_, M_ = H.G[f][src], H.S[f][src], H.M[f][src]; H.P, H.N, H.U, H.G, H.S, H.M = (np.concatenate([x[~f], y]) for x, y in ((H.P, P), (H.N, N), (H.U, U), (H.G, G_), (H.S, S_), (H.M, M_))); f = H.M == c
    return p, H, W
def charts(S, mirrored=False):
    C = np.array([m if not m.startswith('misc') and m != 'none' else '' for m in S.M], object)
    if mirrored:
        for c, (ax, a, b) in getattr(K, 'OWN', {}).items(): q = S.P.mean(1)[:, ax]*(-1 if ax == 0 else 1); C[(C == c) & (q > a) & (q < b)] = c+'M'
    return C

s = fresh(); p, H, W = build(False); M = mirror(H); ch, cm, cw = charts(H), charts(M, True), charts(W); K.INFO['wells'] = p.wells_; K.INFO.setdefault('hoodc', getattr(p, 'hoodc', 0)); pt = K.Paint(K.INFO); names = sorted({m[5:] for S in (H, W) for m in S.M if m.startswith('misc:')} | {'upper', 'lower'} | ({'pane'} if 'pane' in pt.sw else set()))
at = sk.Atlas([(H.P, H.U, ch), (W.P, W.U, cw), (M.P, M.U, cm)], fine={'blade': .8, 'bladeB': .8, 'flapI': .6, 'spinner': .8, 'well': .8, **getattr(K, 'FINE', {})}, size=getattr(K, 'SIZE', 2048)); Z = at.size
ah, aw = corner_ao([H, W, M]); one = lambda S: np.full(S.P.shape[:2], .85); uh, uw, um = at.place(H.U, ch, H.M, ah, names), at.place(W.U, cw, W.M, aw, names), at.place(M.U, cm, M.M, ah[:, ::-1], names); print(KIND, 'charts at', round(at.S0), 'px/m', round(time.time()-t0))
at.raster([(H.P, H.N, uh, ch), (W.P, W.N, uw, cw), (M.P, M.N, um, np.where([str(c).endswith('M') for c in cm], cm, ''))]); ao = bake_ao(s, Z, [(H, uh, ch), (W, uw, cw)], M)
for k in at.box:
    if k.endswith('M'):       # shaded as the side it is the mirror of
        o = k[:-1]; q, r = at.scale(o, at.S0), at.scale(k, at.S0); d = at.box[k][0]-at.box[o][0]; a, b = at.view(ao, o), at.view(ao, k)     # the two may be drawn at different sizes
        Y, X = (np.clip(((np.arange(n)+.5)/r+d[c])*q-.5, 0, a.shape[1-c]-1.001) for n, c in ((b.shape[0], 1), (b.shape[1], 0))); y, x = Y.astype(int), X.astype(int); v, u = (Y-y).reshape(-1, 1, *[1]*(a.ndim-2)), (X-x).reshape(1, -1, *[1]*(a.ndim-2)); g = lambda e, f: a[y+e][:, x+f]
        b[:] = (g(0, 0)*(1-u)+g(0, 1)*u)*(1-v)+(g(1, 0)*(1-u)+g(1, 1)*u)*v
img = at.paint(pt, ao, names); im = Image.fromarray((np.clip(img, 0, 1)*255+.5).astype('u1')); im.save(f'{OUT}/{KIND}-skin.png'); im.save(f'{OUT}/{KIND}-skin.jpg', quality=86, optimize=True); print('painted', round(time.time()-t0))

# ---- stood on her wheels, and handed over ----
def leant(*sets):
    """A nose that is not on her middle line: what lies near it moved over, by more the further forward."""
    if not getattr(K, 'LEAN', None): return
    za, zb, dx, wide = K.LEAN; f = lambda P: dx*np.clip((P[..., 2]-za)/(zb-za), 0, 1)**1.5*(np.abs(P[..., 0]) < wide)
    for S in sets: S.P = S.P+np.stack([f(S.P), 0*S.P[..., 0], 0*S.P[..., 0]], -1)
leant(H, W, M)
place = p.meta.pop('place', None); low = [(c, r) for c, r in p.meta.pop('stand', [((0, 1), 0), ((0, -1), 0)])]; (a, ra), (b, rb) = low[:2]        # (y, z) and radius of a main wheel, and of her tail's (or nose's)
f = lambda t: (a[0]*math.cos(t)+a[1]*math.sin(t)-ra)-(b[0]*math.cos(t)+b[1]*math.sin(t)-rb); lo, hi = -.4, .5
for _ in range(60): mi = (lo+hi)/2; lo, hi = (mi, hi) if f(mi)*f(lo) > 0 else (lo, mi)
TILT = lo; GROUND = a[0]*math.cos(TILT)+a[1]*math.sin(TILT)-ra; c_, k_ = math.cos(TILT), math.sin(TILT); turnz = lambda P: -P[..., 1]*k_+P[..., 2]*c_; 
if place: TILT, c_, k_, GROUND = 0., 1., 0., -place[0]
al = np.concatenate([H.P[~np.isin(H.S, ['x'])], W.P[W.S != 'store']]); zz = turnz(al); DZ = place[1] if place else p.meta.pop('mid', 0.)-(zz.min()+zz.max())/2
to = lambda P: np.stack([P[..., 0], P[..., 1]*c_+P[..., 2]*k_-GROUND, turnz(P)+DZ], -1); tn = lambda N: np.stack([N[..., 0], N[..., 1]*c_+N[..., 2]*k_, turnz(N)], -1); g = lambda q: [round(float(v), 4) for v in to(np.array(q, float))]
pieces, moves = {}, {}
for n, m in p.moves.items():
    for nm, sg in ((n, 1),)+(((other(n), -1),) if m.get('pair') else ()):
        q = dict(m); q.pop('pair', None); fl = A([sg, 1, 1.]); at_ = A(q.get('at', (0, 0, 0)), float)*fl; q['at'] = g(at_); lv = q.get('level')
        if 'axis' in q: x = A(q['axis'], float)*(A([1, sg, sg]) if sg < 0 else 1); q['axis'] = [round(float(v), 5) for v in (x if lv else tn(x))]
        if sg < 0 and q['kind'] in ('gear', 'door', 'flip') and abs(q['axis'][0]) < .5: q['axis'] = [round(float(v), 5) for v in ((A(m['axis'])*[-1, 1, 1]) if lv else tn(A(m['axis'])*[-1, 1, 1]))]
        for k in ('up', 'open', 'pre'):
            if k in q and sg < 0 and q['kind'] in ('gear', 'door', 'flip'): q[k] = -q[k] if abs(m['axis'][0]) < .5 else q[k]
        if sg < 0 and 'seg' in q: q['seg'] = other(q['seg'])
        if sg < 0 and 'slide' in q: q['slide'] = -q['slide']
        q['_at'] = at_; moves[nm] = q
def give(name, P, N, U, Gt, Kn):
    m = moves.get(name)
    if m and m.get('level'): P = P-m['_at']
    else:
        P, N = to(P), tn(N)
        if m and m['kind'] not in ('well',): P = P-to(m['_at'])
        if m and m.get('pre'): Q = rot(m['axis'], m['pre']); P, N = P @ Q.T, N @ Q.T       # a door cut out of her skin, standing open
    pieces[name] = dict(P=np.round(P.reshape(-1, 3), 5).tolist(), N=np.round(N.reshape(-1, 3), 4).tolist(), U=np.round(U.reshape(-1, 2)/Z, 6).tolist(), G=np.repeat(Gt, 3).tolist(), K=np.repeat(Kn, 3).tolist())
def gather(L, pick): q = [(S.P[f], S.N[f], u[f], S.G[f], np.where(S.M[f] == 'none', 255, 0)) for S, u in L for f in [np.array([pick(x) for x in S.S], bool)] if f.any()]; return [np.concatenate(x) for x in zip(*q)] if q else None
FULL = [(H, uh), (M, um), (W, uw)]; have = sorted(set(H.S) | set(M.S) | set(W.S))
for n in have: give(n, *gather(FULL, lambda x: x == n))
pl, Hl, Wl = (None, H, W) if INSIDE else build(True); Ml = M if INSIDE else mirror(Hl); INSIDE or leant(Hl, Ml, Wl); LL = [] if INSIDE else [(S, at.place(S.U, charts(S, mm), S.M, one(S), names)) for S, mm in ((Hl, False), (Ml, True), (Wl, False))]; off = lambda x: x.startswith(('store', 'fish', 'bombs', 'crew'))
AIR = getattr(getattr(K, 'PLANE', None), '__name__', '') == 'Jet'       # hers afar in the air: her coarse self less her legs and what turns, those apart
if AIR:
    turns = [n for n in have if moves.get(n, {}).get('kind') == 'prop']; legs = lambda x: x.startswith('gear') or moves.get(x, {}).get('kind') == 'gear'; off_ = off; off = lambda x: off_(x) or x in turns or legs(x)
    for n, f in [('lodGear', legs)]+[('lod_'+n, lambda x, n=n: x == n) for n in turns]:
        q = gather(LL, f)
        if q: give(n, *q)
HEAVY = getattr(p, 'clear', False)
if HEAVY and not INSIDE: turns = [n for n in have if moves.get(n, {}).get('kind') == 'prop']; off0 = off; off = lambda x: off0(x) or x in turns
if INSIDE: pass
elif p.meta.get('fold'):
    for n in ('wingOutL', 'wingOutR'): give('lod'+n[4:], *gather(LL, lambda x: x == n or (moves.get(x, {}).get('seg') == n and not off(x)))); 
    give('lod', *gather(LL, lambda x: not off(x) and not x.startswith('wingOut') and not str(moves.get(x, {}).get('seg')).startswith('wingOut')))
else: give('lod', *gather(LL, lambda x: not off(x)))
meta = p.meta; gm = lambda q: g(q)
if meta.get('crew'): meta['crew'] = [{**q, 'at': gm(q['at'])} for q in meta['crew']]
if meta.get('walk'):
    w_ = meta['walk']; w_['start'] = gm(w_['start']); w_['z0'] += place[1]; w_['z1'] += place[1]
    for k, dy in (('floor', place[0]), ('ceil', place[0]), ('half', 0), ('walls', None), ('things', None), ('humps', None)): w_[k] = [[round(float(v), 4) for v in ((q[0]+place[1], q[1]+dy) if dy is not None else (q[0], q[1]+place[1], q[2]) if k == 'things' else (q[0]+place[1], *q[1:]))] for q in w_[k]]
if 'rack' in meta: meta['rack'] = [gm(q) for q in meta['rack']]
if meta.get('weapon'): meta['weapon']['at'] = gm(meta['weapon']['at'])
if meta.get('bay') and place: b_ = meta['bay']; b_['z0'] += place[1]; b_['z1'] += place[1]
if INSIDE: meta.update(tip=(1, 0, 0), cuts=dict(root=1, clip=2, tail=-1, y=0, z=0, ty=0), nose=(0, 0, 1))
for k in ('guns', 'exhaust'): meta[k] = [gm(q) for q in meta.get(k, [])]
tips = meta.pop('tip'); meta['tips'] = [gm((sx*tips[0], tips[1], tips[2])) for sx in (1, -1)]; br = meta.pop('cuts'); X = lambda x: gm((x, br['y'], br['z'])); r = br['root']; o = br['clip']; meta['breaks'] = dict(tail=gm((0, br['ty'], br['tail'])), wingInL=X(-r), wingInR=X(r), wingOutL=X(-o), wingOutR=X(o), prop=gm(next((p.moves[k]['at'] for k in ('prop', 'propR') if k in p.moves), meta['nose']))); meta['nose'] = gm(meta['nose']); meta['reach'] = br.get('reach', .5)
if meta.get('fold'): F = meta['fold']; F['at'] = gm(F['at']); F['axis'] = [round(float(v), 5) for v in tn(unit(A(F['axis'], float)))]
if meta.get('eye'): meta['eye'] = gm(meta['eye'])
meta.update(kind=KIND, tilt=round(TILT, 5), cy=round(float(to(A([0, br['ty'], br['z']]))[1]), 3), parts=[{k: v for k, v in dict(name=n, **m).items() if k not in ('_at', 'level', 'body', 'pre') and v is not None} | ({'level': 1} if m.get('level') else {}) for n, m in moves.items() if n in pieces]); meta.pop('twheel', None)
json.dump(dict(meta=meta, pieces=pieces), open(f'{OUT}/{KIND}-pieces.json', 'w'), default=float); T = sum(len(v['P'])//3 for k, v in pieces.items() if not k.startswith('lod')); P_ = to(al); print('tilt', round(math.degrees(TILT), 2), 'box', P_.min((0, 1)).round(2), P_.max((0, 1)).round(2), 'triangles', T, 'lod', sum(len(v['P'])//3 for k, v in pieces.items() if k.startswith('lod')), {k: len(v['P'])//3 for k, v in pieces.items()}, round(time.time()-t0))
if '--glb' in sys.argv:
    s = fresh(); im = bpy.data.images.load(f'{OUT}/{KIND}-skin.png'); mt = bpy.data.materials.new('skin'); mt.use_nodes = True; nt = mt.node_tree; t = nt.nodes.new('ShaderNodeTexImage'); t.image = im; b_ = nt.nodes['Principled BSDF']; b_.inputs['Roughness'].default_value = .5; nt.links.new(t.outputs[0], b_.inputs[0]); fl = {}
    for tag, col in ((20, (.15, .19, .05)), (21, (.35, .36, .37)), (22, (.01, .01, .012)), (23, (.09, .095, .10)), (24, (.02, .02, .02))): m = bpy.data.materials.new(f'inside{tag}'); m.use_nodes = True; m.node_tree.nodes['Principled BSDF'].inputs[0].default_value = (*col, 1); fl[tag] = m
    for name in have:
        P, N, U, Gt, Kn = gather(FULL, lambda x: x == name); Gt = np.where(Kn == 255, Gt, 0); u = U/Z; u[..., 1] = 1-u[..., 1]; o = mesh(name, P, N, u); mats = [0]+sorted(set(Gt[Gt >= 20]))
        for m in mats: o.data.materials.append(mt if m == 0 else fl[m])
        o.data.polygons.foreach_set('material_index', [mats.index(t) if t >= 20 else 0 for t in Gt]); o.data.update()
    bpy.ops.export_scene.gltf(filepath=sys.argv[sys.argv.index('--glb')+1], export_format='GLB', export_image_format='JPEG', export_image_quality=88, export_draco_mesh_compression_enable=False)
