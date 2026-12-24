"""python run.py <tank> clay [views]   a grey look, wrong-way faces in magenta
   python run.py <tank> bake [size]    paint, bake, write OUT/<tank>.glb and .json
   python run.py <tank> shots [views]  photograph what was baked"""
import bpy, sys, os, math, json, time, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tankkit as K, tankfinish as TF, kit
from mathutils import Matrix, Vector
F = TF.F; name, mode = sys.argv[1], sys.argv[2]; arg = sys.argv[3] if len(sys.argv) > 3 else None; t0 = time.time(); mod = importlib.import_module(name)
def dress(obs, info):
    """Wheels at every seat, links all round, for a picture."""
    C = bpy.context.scene.collection; B = K.G2B
    def put(o, M, i):
        q = o if i == 0 else o.copy()
        if i: C.objects.link(q)
        q.matrix_world = B @ M @ B.inverted(); return q
    for n, S in info['seats'].items():
        for i, (x, y, z, f) in enumerate(S): put(obs[n], K.T(x, y, z) @ (K.RY(math.pi) if f else Matrix.Identity(4)), i)
    tr = info['track']; cnt = {}
    for s in (1, -1):
        for k, M in K.seats(tr, s*tr['x'], tr['links']): cnt[k] = cnt.get(k, -1)+1; put(obs[k], M, cnt[k])
def shots(tag, spp, w, h):
    F.stage(**mod.INFO.get('stage', {}))
    for i, (e, l, fl) in enumerate(mod.VIEWS):
        if arg and str(i) not in arg: continue
        F.shoot(f'{F.OUT}/{tag}{i}.jpg', e, l, fl, w, h, spp)
if mode == 'shots':
    bpy.ops.wm.open_mainfile(filepath=f'{F.OUT}/{name}.blend'); s = bpy.context.scene; s.render.engine = 'CYCLES'; s.cycles.device = 'CPU'
    info = json.load(open(f'{F.OUT}/{name}.json')); dress(bpy.data.objects, info); shots(name, 20, 1600, 1000)
else:
    F.reset(); parts, info = mod.build(); T_ = kit.tris(parts); print('TRIS', sum(T_.values()), T_)
    if mode == 'clay':
        kit.settle = lambda p: 'skipped'
        obs = kit.realise(parts, {m: bpy.data.materials.new(m) for p in parts for m in p.mats}); F.clay(obs); dress(obs, info); shots(name+'_c', 8, 1200, 750)
    else:
        obs = kit.realise(parts, mod.paints(TF)); print('BUILT', round(time.time()-t0))
        TF.bake(obs, name, int(arg or 4096)); F.export(obs, name); json.dump(info, open(f'{F.OUT}/{name}.json', 'w')); bpy.ops.wm.save_as_mainfile(filepath=f'{F.OUT}/{name}.blend')
print('TIME', round(time.time()-t0))
