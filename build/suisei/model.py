"""Build, unwrap, bake, paint, and hand over: python model.py <work dir> [--glb <file>].
Leaves suisei-pieces.json (what build/suisei-pack.mjs packs) and suisei-skin.png in the work dir."""
import sys, os, time, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from build import *
t0 = time.time()
MIR = {'wingInR': 'wingInL', 'wingOutR': 'wingOutL', 'bayStbd': 'bayPort', 'brakeR': 'brakeL', 'gearR': 'gearL', 'wellR': 'wellL'}
def mirror(H):
    M = Soup(); M.P = [H.P[:, ::-1]*[-1, 1, 1]]; M.N = [H.N[:, ::-1]*[-1, 1, 1]]; M.U = [H.U[:, ::-1]]; M.G = [H.G]; M.S = [np.array([MIR.get(s, s) for s in H.S], object)]; M.M = [H.M]; return M.done()
B = lambda P: P[..., [0, 2, 1]]*[1, -1, 1]          # the game's frame -> Blender's
def mesh(name, P, N=None, U=None):
    me = bpy.data.meshes.new(name); n = len(P); me.from_pydata(B(P).reshape(-1, 3).tolist(), [], [(3*i, 3*i+1, 3*i+2) for i in range(n)])
    if U is not None: me.uv_layers.new(name='UVMap').data.foreach_set('uv', U.reshape(-1).astype('f4'))
    me.polygons.foreach_set('use_smooth', [True]*n)
    if N is not None: me.normals_split_custom_set(B(N).reshape(-1, 3).tolist())
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); return o
def fresh(): bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; s.render.engine = 'CYCLES'; s.cycles.device = 'CPU'; return s

GROUP = lambda s: 1 if s == 'prop' else 2 if s.startswith(('gear', 'well')) else 3 if s == 'gun' else 4 if s == 'store' else 0
def corner_ao(sets):
    """How open to the sky each corner is, 0 to 1: rays off it into what moves with it."""
    from mathutils.bvhtree import BVHTree
    from mathutils import Vector
    P = np.concatenate([s.P for s in sets]); g = np.array([GROUP(x) for s in sets for x in s.S]); out = []; i = np.arange(28)+.5; ph = i*PI*(1+5**.5); D = np.stack([np.sin(np.arccos(1-2*i/28))*np.cos(ph), np.sin(np.arccos(1-2*i/28))*np.sin(ph), 1-2*i/28], -1)
    T = {k: BVHTree.FromPolygons(P[g == k].reshape(-1, 3).tolist(), [(3*j, 3*j+1, 3*j+2) for j in range((g == k).sum())]) for k in np.unique(g)}
    for s in sets:
        A = np.ones((len(s.P), 3)); memo = {}
        for f in np.nonzero([m.startswith('misc') for m in s.M])[0]:
            t = T[GROUP(s.S[f])]; c = s.P[f].mean(0)
            for k in range(3):
                p, n = s.P[f, k]*.97+c*.03, s.N[f, k]; key = (*np.round(s.P[f, k], 3), *np.round(n, 1), GROUP(s.S[f]))
                if key not in memo:
                    d = D[D @ n > .12]; q = Vector((p+n*.004).tolist()); memo[key] = sum((dd @ n) for dd in d if t.ray_cast(q, Vector(dd.tolist()), .7)[0] is None)/max(1e-6, (d @ n).sum())
                A[f, k] = memo[key]
        out.append(A)
    return out
def bake_ao(s, prim, rest, size=1024):
    """Cycles' own ambient occlusion of the big charts; what moves apart is shaded apart. Her
    supercharger's intake is on one side only, so it throws no shadow on the picture both sides share."""
    img = bpy.data.images.new('ao', size, size, float_buffer=True); img.generated_color = (1, 1, 1, 1); mat = bpy.data.materials.new('ao'); mat.use_nodes = True; t = mat.node_tree.nodes.new('ShaderNodeTexImage'); t.image = img; mat.node_tree.nodes.active = t; w = bpy.data.worlds.new('w'); s.world = w; w.light_settings.distance = 1.1; s.cycles.samples = 48; s.render.bake.margin = 3; s.render.bake.use_clear = False; obs = []
    for S, UV, C in prim:
        for g in range(5):
            f = (C != '') & (C != 'pipe') & np.array([GROUP(x) == g for x in S.S]); u = UV[f]/2048.; u[..., 1] = 1-u[..., 1]
            if f.any(): o = mesh('p', S.P[f], S.N[f], u); o.data.materials.append(mat); obs.append((g, o, True))
            f = (C == '') & np.array([GROUP(x) == g for x in S.S])
            if f.any(): obs.append((g, mesh('q', S.P[f], S.N[f]), False))
    for S, k in rest:
        for g in range(5):
            f = k & np.array([GROUP(x) == g for x in S.S])
            if f.any(): obs.append((g, mesh('r', S.P[f], S.N[f]), False))
    for g in range(3):
        for h, o, b in obs: o.hide_render = h != g; o.select_set(h == g and b)
        a = [o for h, o, b in obs if h == g and b]
        if a: bpy.context.view_layer.objects.active = a[0]; bpy.ops.object.bake(type='AO')
    A = np.array(img.pixels[:], 'f4').reshape(size, size, 4)[::-1, :, 0]; k = np.arange(2048)/2048*size-.25; i = np.clip(np.floor(k).astype(int), 0, size-2); f = np.clip(k-i, 0, 1); A = (A+np.roll(A, 1, 0)+np.roll(A, 1, 1)+np.roll(A, (1, 1), (0, 1)))/4 if False else A
    X = A[:, i]*(1-f)+A[:, i+1]*f; return X[i]*(1-f)[:, None]+X[i+1]*f[:, None]

def to_game(P):
    c, k = math.cos(TILT), math.sin(TILT); return np.stack([P[..., 0], P[..., 1]*c+P[..., 2]*k-GROUND, -P[..., 1]*k+P[..., 2]*c+DZ], -1)
def turn(N): c, k = math.cos(TILT), math.sin(TILT); return np.stack([N[..., 0], N[..., 1]*c+N[..., 2]*k, -N[..., 1]*k+N[..., 2]*c], -1)

if __name__ == '__main__':
    import paint as pt
    from PIL import Image
    OUT = sys.argv[1]; s = fresh(); H, W = build(); M = mirror(H); ah, aw = corner_ao([H, W, M])[:2]; print('corners', time.time()-t0)
    uh, ch = pt.charts(H, ao=ah); um, cm = pt.charts(M, True, ah[:, ::-1]); uw, cw = pt.charts(W, ao=aw)
    own = np.isin(cm.astype(str), ['finM', 'doorM']); cmo = np.where(own, cm, ''); print('unwrapped', time.time()-t0)
    pos, nrm, cid = pt.raster([(H.P, H.N, uh, ch), (W.P, W.N, uw, cw), (M.P, M.N, um, cmo)]); print('raster', time.time()-t0, 'filled', (cid >= 0).mean())
    ao = bake_ao(s, [(H, uh, ch), (W, uw, cw), ], [(M, np.ones(len(M.P), bool))]); print('baked', time.time()-t0)
    ao2 = ao.copy()
    for k in ('fin', 'door'): (x, y, r), (X, Y, R) = pt.AT[k], pt.AT[k+'M']; w, h, q = pt.CH[k]; a, b = int(w*q), int(h*q); p = ao[y:y+(a if r else b), x:x+(b if r else a)]; p = (p[:, ::-1].T if r else p); p = p.T[:, ::-1] if R else p; ao2[Y:Y+p.shape[0], X:X+p.shape[1]] = p
    YY, XX = np.mgrid[0:2048, 0:2048]+.5; uvm = np.zeros((2048, 2048, 2))
    for i, (k, (w, h, q)) in enumerate(pt.CH.items()): m = cid == i; x, y, r = pt.AT[k]; a, b = XX[m]-x, YY[m]-y; uvm[m] = np.stack([b, h*q-a] if r else [a, b], -1)/q
    img = pt.paint(pos, nrm, cid, uvm, ao2); im = Image.fromarray((img*255+.5).astype('u1')); im.save(f'{OUT}/suisei-skin.png'); im.save(f'{OUT}/suisei-skin.jpg', quality=87, optimize=True); print('painted', time.time()-t0)
    # the pieces
    Hl, Wl = build(True); Ml = mirror(Hl); one = lambda S: np.full(S.P.shape[:2], .85); LL = []
    for S, mm in ((Hl, False), (Ml, True), (Wl, False)): u, c = pt.charts(S, mm, one(S)); LL.append((S, u, c))
    LEVEL = {'prop', 'bayPort', 'bayStbd', 'store', 'gun'}; hinge = {'prop': PROP, 'store': STORE, 'gun': GUN, 'gearT': THINGE}
    for sg, d, l in ((1, 'bayStbd', 'R'), (-1, 'bayPort', 'L')): hinge[d] = (sg*BAY[0], float(low_y(.2, BAY[0])), .2); hinge['gear'+l] = (sg*LEG[0], LEG[1], LEG[2]); hinge['brake'+l] = (sg*2.05, wing_at(2.05, hinge_z(2.05)+.20, -1)-.003, hinge_z(2.05)+.20)
    pieces = {}
    def put(name, P, N, U, G, K):
        at = hinge.get(name)
        if name in LEVEL: P = P-np.array(at)
        else:
            P, N = to_game(P), turn(N)
            if at is not None and not name.startswith('brake'): P = P-to_game(np.array(at))
        pieces[name] = dict(P=np.round(P.reshape(-1, 3), 5).tolist(), N=np.round(N.reshape(-1, 3), 4).tolist(), U=np.round(U.reshape(-1, 2)/2048, 6).tolist(), G=np.repeat(G, 3).tolist(), K=np.repeat(K, 3).tolist())
    def gather(L, pick):
        q = [(S.P[f], S.N[f], u[f], S.G[f], np.where(S.M[f] == 'none', 255, 0)) for S, u, c in L for f in [np.array([pick(x) for x in S.S])] if f.any()]; return [np.concatenate(a) for a in zip(*q)]
    FULL = [(H, uh, ch), (M, um, cm), (W, uw, cw)]
    for name in sorted(set(H.S) | set(M.S) | set(W.S)): put(name, *gather(FULL, lambda x: x == name))
    put('lod', *gather(LL, lambda x: x != 'store'))
    g = lambda p: [round(float(v), 4) for v in to_game(np.array(p, float))]; X = lambda x, c: [x, wing_at(abs(x), .7, 0), .7]; ax = lambda sg: [round(float(v), 4) for v in unit(turn(np.array([1., sg*(wing_at(2.6, hinge_z(2.6), -1)-wing_at(1.5, hinge_z(1.5), -1))/1.1, sg*.155])))]
    fold = [round(float(v), 4) for v in unit(turn(np.array([0, .142, 1.])))]          # her wheels swing in and a hand aft, into the wells
    meta = dict(span=11.5, tilt=TILT, ground=GROUND, dz=DZ, cy=1.62, prop=g(PROP), propR=PROP_R, gearL=dict(at=g(hinge['gearL']), axis='z', dir=fold, up=1.52), gearR=dict(at=g(hinge['gearR']), axis='z', dir=fold, up=-1.52), gearT=dict(at=g(hinge['gearT']), axis='x', dir=[1, 0, 0], up=-1.75),
        bayPort=dict(at=g(hinge['bayPort']), axis='z', open=-1.5), bayStbd=dict(at=g(hinge['bayStbd']), axis='z', open=1.5), store=dict(at=g(STORE), len=1.85, r=.19), gun=dict(at=g(GUN), muzzle=[0, .008, -.87]), guns=[g((sx*.185, float(BODY(2.98)[0])-.01, 3.0)) for sx in (1, -1)],
        breaks=dict(tail=g((0, 0, TAIL)), wingInL=g(X(-ROOT, 0)), wingInR=g(X(ROOT, 0)), wingOutL=g(X(-CLIP, 0)), wingOutR=g(X(CLIP, 0)), prop=g((0, THRUST, 3.45))), exhaust=[g((sx*.50, .03, 2.05)) for sx in (1, -1)], tips=[g((sx*5.74, wing_at(5.7, .93, 0), .93)) for sx in (1, -1)],
        brakeL=dict(at=g(hinge['brakeL']), axis=ax(-1), open=-1.4), brakeR=dict(at=g(hinge['brakeR']), axis=ax(1), open=-1.4))
    json.dump(dict(meta=meta, pieces=pieces), open(f'{OUT}/suisei-pieces.json', 'w')); print('pieces', {k: len(v['P'])//3 for k, v in pieces.items()}, time.time()-t0)
    if '--glb' in sys.argv:
        s = fresh(); im = bpy.data.images.load(f'{OUT}/suisei-skin.png'); mt = bpy.data.materials.new('skin'); mt.use_nodes = True; nt = mt.node_tree; t = nt.nodes.new('ShaderNodeTexImage'); t.image = im; b = nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = .5; nt.links.new(t.outputs[0], b.inputs[0]); fl = {}
        for tag, col in ((20, (.15, .19, .05)), (21, (.35, .36, .37)), (22, (.01, .01, .012)), (24, (.02, .02, .02))): m = bpy.data.materials.new(f'inside{tag}'); m.use_nodes = True; m.node_tree.nodes['Principled BSDF'].inputs[0].default_value = (*col, 1); fl[tag] = m
        for name in sorted(set(H.S) | set(M.S) | set(W.S)):
            P, N, U, Gt, K = gather(FULL, lambda x: x == name); u = U/2048.; u[..., 1] = 1-u[..., 1]; o = mesh(name, P, N, u); mats = [0]+sorted(set(Gt[Gt >= 20]))
            for m in mats: o.data.materials.append(mt if m == 0 else fl[m])
            o.data.polygons.foreach_set('material_index', [mats.index(t) if t >= 20 else 0 for t in Gt]); o.data.update()
        bpy.ops.export_scene.gltf(filepath=sys.argv[sys.argv.index('--glb')+1], export_format='GLB', export_image_format='JPEG', export_image_quality=88, export_draco_mesh_compression_enable=False); print('glb', time.time()-t0)
