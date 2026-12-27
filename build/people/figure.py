"""One person, start to finish: python3 figure.py <soldier|airman|man|woman> <triangles> <picture side>
Builds him in full, thins every piece, takes off what no eye can reach, lays out one skin, bakes colour, relief and roughness off the full one, hangs it on the
bones the game moves, and writes $OUT/<who>.fig.json with <who>_{col,nrm}.png. build/prepare-people.mjs packs those."""
import sys, os, time, json; T0 = time.time()
who, N_, SIZE = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); sys.argv = sys.argv[:1]
import bpy, bmesh, math, random
import numpy as np
bpy.ops.wm.read_factory_settings(use_empty=True)
from mathutils import Vector
from mathutils.bvhtree import BVHTree
import soldier
from mend import mend
from cloth import *; from paint import material; from tailor import Under
if who == 'soldier': build, MATS, ZONE = soldier.build, soldier.MATS, {k: 1 for k in ('jacket', 'wool', 'shirt', 'web', 'webd', 'legging', 'helmet', 'blanket')}
elif who == 'arms': build, MATS, ZONE = soldier.arms, {**soldier.MATS, 'jacket': {**soldier.MATS['jacket'], 'relief': 90}}, {}
elif who == 'airman': import airman; build, MATS, ZONE = airman.build, airman.MATS, {}
else: import civil; build, MATS, ZONE = getattr(civil, who), civil.MATS, civil.ZONE
OUT = os.environ['OUT']; b, O = build(); body_ = b.o; print('BUILT', len(O), round(time.time()-T0))
for o in O:
    while o.data.uv_layers: o.data.uv_layers.remove(o.data.uv_layers[0])      # (Blender's own spheres bring one, and it was the one baked to)
def under(o, cover, by=.016):
    """His skull drawn in under what is pulled down over it, so none of it comes through once both are coarser: nothing at the rim, all of it 3 cm in."""
    t = Under(*cover); P, N = pts(o), norms(o); m = np.array([p[2] > b.eye[2]-.10 and t.cast(p-n*.012, n, .045)[0] is not None for p, n in zip(P, N)], float)
    E = np.empty(len(o.data.edges)*2, np.int32); o.data.edges.foreach_get('vertices', E); E = E.reshape(-1, 2); L_ = np.linalg.norm(P[E[:, 0]]-P[E[:, 1]], axis=1)
    d = np.where(m > 0, 9., 0.)                                           # how far each point is from the rim, along him
    for _ in range(60):
        e = d.copy(); np.minimum.at(e, E[:, 0], d[E[:, 1]]+L_); np.minimum.at(e, E[:, 1], d[E[:, 0]]+L_)
        if np.allclose(e, d): break
        d = e
    k = np.clip((d-.004)/.028, 0, 1); k = k*k*(3-2*k); setpts(o, P-N*(by*k)[:, None]); print('UNDER', o.name, int((k > 0).sum()), 'of', len(P))
cover = [o for o in O if o.name.startswith(('helmet', 'cap', 'scarf'))]
if who != 'soldier' and cover:
    for o in O:
        if o.name.startswith(('head', 'hair')): under(o, cover)
JOIN = [('pelvis', ('pelvis',)), ('torso', ('spine_*', 'clavicle_*')), ('head', ('head',)), ('uarmL', ('upperarm_l',)), ('uarmR', ('upperarm_r',)), ('farmL', ('lowerarm_l',)), ('farmR', ('lowerarm_r',)),
    ('handL', tuple(q+'_*' for q in ())+('hand_l', 'thumb_*l', 'index_*l', 'middle_*l', 'ring_*l', 'pinky_*l')), ('handR', ()), ('thighL', ('thigh_l',)), ('thighR', ('thigh_r',)), ('shinL', ('calf_l',)), ('shinR', ('calf_r',)), ('footL', ('foot_l', 'ball_l')), ('footR', ('foot_r', 'ball_r'))]
names = [j[0] for j in JOIN]; W = np.zeros((len(b.V), 15))
for k, n in enumerate(b.names):
    s = 'L' if n.endswith('_l') else 'R'; q = {'pelvis': 'pelvis', 'head': 'head', 'upperarm': 'uarm'+s, 'lowerarm': 'farm'+s, 'hand': 'hand'+s, 'thigh': 'thigh'+s, 'calf': 'shin'+s, 'foot': 'foot'+s, 'ball': 'foot'+s}.get(n.split('_')[0])
    if n == 'neck_01': W[:, 1] += b.W[:, k]*.5; W[:, 2] += b.W[:, k]*.5; continue
    if q is None: q = 'torso' if n.startswith(('spine', 'clav')) else 'hand'+s if n.split('_')[0] in ('thumb', 'index', 'middle', 'ring', 'pinky') else None
    if q is None: continue
    W[:, names.index(q)] += b.W[:, k]
me = body_.data; me.calc_loop_triangles(); ids = np.empty(len(me.vertices), np.int32); me.attributes['mh'].data.foreach_get('value', ids); tri = np.array([t.vertices[:] for t in me.loop_triangles]); BP = pts(body_)
def area(o): return sum(p.area for p in o.data.polygons)
# how fine each piece is kept
KEEP = dict(head=2600, eyes=220, hand_=520, helmet=900, jacket=1500, trousers=1000, coat=1900, shoe_=330, glove_=640, cap=700, scarf=800, hair=260, hose=260, pack=170, canteen=130, roll=130, collar=460, shirtcollar=320, shirtc=260, furcollar=330, vest=300, hemfur=150, legging=150, shaft=170, sole=52, welt=60, heel=30, belt=200, pouch=30, pflap=16, b=8, pbt=5, eye=4, lace=6, goggles=0)
if who == 'arms': KEEP = dict(hand_=3600, sleeves=3800, cuff=420, cb=60)
def want(o):
    for k in sorted(KEEP, key=len, reverse=True):
        if (o.name.startswith(k) if len(k) > 1 else o.name[:1] == k and o.name[1:2].isdigit()): return KEEP[k]
    return max(12, min(140, area(o)*9000))
wants = {o.name: want(o) for o in O}; full = sum(wants.values()); f = N_/full; print('WANT', round(full), 'x', round(f, 2))
bpy.data.objects.remove(body_); L = []
for o in O:
    m = bmesh.new(); m.from_mesh(o.data); bmesh.ops.triangulate(m, faces=m.faces); m.to_mesh(o.data); m.free()
    q = o.copy(); q.data = o.data.copy(); q.name = 'L_'+o.name; bpy.context.collection.objects.link(q); n = len(q.data.polygons); t = max(8, wants[o.name]*f)
    if t < n*.97: d = q.modifiers.new('d', 'DECIMATE'); d.ratio = t/n; d.use_collapse_triangulate = True; apply(q)
    q['src'] = o.name; q['thin'] = len(q.data.polygons)/n; L.append(q)
print('LOW', sum(len(o.data.polygons) for o in L), round(time.time()-T0))
# what cannot be seen from anywhere goes
V, F, own = [], [], []
for k, o in enumerate(L): n = len(V); V += [v.co.copy() for v in o.data.vertices]; F += [[i+n for i in p.vertices] for p in o.data.polygons]
t = BVHTree.FromPolygons(V, F); random.seed(4); D = []
while len(D) < 60:
    d = Vector((random.gauss(0, 1), random.gauss(0, 1), random.gauss(0, 1))).normalized(); D.append(d)
# a piece wound inside out is turned: more of it is seen from behind than from before
for o in L:
    m = bmesh.new(); m.from_mesh(o.data); m.faces.ensure_lookup_table(); left = set(m.faces); turn = []
    while left:
        st = [left.pop()]; isl = list(st)
        while st:
            for e in st.pop().edges:
                for q in e.link_faces:
                    if q in left: left.remove(q); st.append(q); isl.append(q)
        S_ = isl if len(isl) < 90 else random.sample(isl, 90); n = [0, 0]
        for p in S_:
            c = p.calc_center_median(); a_ = p.calc_area()
            for i, g in enumerate((1, -1)): n[i] += a_*sum(t.ray_cast(c+p.normal*g*.0012, d, .9)[0] is None for d in D if d.dot(p.normal)*g > .08)
        if n[1] > n[0]*1.3: turn += isl
    if turn: print('TURNED', o['src'], len(turn)); bmesh.ops.reverse_faces(m, faces=turn); m.to_mesh(o.data); o['turned'] = len(turn) == len(m.faces)
    m.free()
for o in L:
    if o.get('turned'): q = bpy.data.objects[o['src']]; g = bmesh.new(); g.from_mesh(q.data); bmesh.ops.reverse_faces(g, faces=g.faces); g.to_mesh(q.data); g.free()
gone = 0
for o in L:
    if who == 'arms' and o['src'].startswith('hand_'): continue          # his own hands are seen from everywhere
    m = bmesh.new(); m.from_mesh(o.data); kill = []
    for p in m.faces:
        c = p.calc_center_median(); see = False; two = o['src'] in ('trousers', 'jacket', 'coat') or True
        for q in (c, *[c.lerp(v.co, .8) for v in p.verts]):
            for d in D:
                if d.dot(p.normal) < .08: continue
                if t.ray_cast(q+p.normal*.0012, d, .9)[0] is None: see = True; break
            if see: break
        if not see: kill.append(p)
    # what touches a face that is seen stays, or a crack shows at the edge of it
    shut = set(kill); keep = {v for f in m.faces if f not in shut for v in f.verts}; kill = [f for f in kill if not any(v in keep for v in f.verts)]
    gone += len(kill); bmesh.ops.delete(m, geom=kill, context='FACES'); m.to_mesh(o.data); m.free()
for o in [o for o in L if not len(o.data.polygons)]: L.remove(o); bpy.data.objects.remove(o)
print('HIDDEN', gone, 'LEFT', sum(len(o.data.polygons) for o in L), round(time.time()-T0))
# one skin: more of it for the face and hands
for o in O: o.select_set(False)
M = {}
for o in O:
    k = o['mat']; M.setdefault(k, material(k, **MATS[k])); o.data.materials.clear(); o.data.materials.append(M[k]); o.data.polygons.foreach_set('material_index', [0]*len(o.data.polygons))
bpy.ops.object.select_all(action='DESELECT')
for o in L:
    o.data.materials.clear(); o.data.materials.append(M[o['mat']]); o.data.polygons.foreach_set('material_index', [0]*len(o.data.polygons)); o.select_set(True); o.data.uv_layers.new(name='UV') if not o.data.uv_layers else None
bpy.context.view_layer.objects.active = L[0]; bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(66), island_margin=0, area_weight=.3); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.average_islands_scale(); bpy.ops.object.mode_set(mode='OBJECT')
MORE = dict(head=2.3, eyes=2.2, hand_=1.5, glove_=1.35, helmet=1.05, cap=1.2, collar=1.1, sole=.6, heel=.5, trousers=.85, legging=.85, hose=.7)
for o in L:
    k = next((v for q, v in MORE.items() if o['src'].startswith(q)), 1.); u = o.data.uv_layers[0].data; a = np.empty(len(u)*2, np.float32); u.foreach_get('uv', a); u.foreach_set('uv', a*k)
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.pack_islands(rotate=True, scale=True, margin_method='FRACTION', margin=(6 if SIZE < 2000 else 3)/SIZE, shape_method='CONCAVE' if len(L) < 0 else 'AABB'); bpy.ops.object.mode_set(mode='OBJECT')
print('UV', round(time.time()-T0))
# bake
sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.use_denoising = False; img = {}
for n in ('col', 'rgh', 'nrm'):
    i = bpy.data.images.new(n, SIZE, SIZE, float_buffer=False); i.colorspace_settings.name = 'sRGB' if n == 'col' else 'Non-Color'; i.generated_color = (.5, .5, 1, 1) if n == 'nrm' else (.3, .3, .3, 1); img[n] = i
SETS = [('head', 'hand_', 'shoe_', 'pack', 'canteen'), ('eyes', 'jacket', 'coat', 'helmet', 'cap', 'scarf', 'legging', 'shaft', 'hose', 'glove_', 'sleeves'), ('trousers', 'collar', 'furcollar', 'meat', 'peak', 'cuff'), ('roll', 'shirtc', 'vest1', 'hair', 'bootfur', 'hemfur'), ('vest-1',)]
def which(n): return next((i for i, g in enumerate(SETS) if any(n.startswith(q) for q in g)), None)
big = [o for o in L if which(o['src']) is not None and not o['src'].startswith('shcuff') and (o['thin'] < .7 or o['src'].startswith(('head', 'eyes', 'hand_')))]; small = [o for o in L if o not in big]; hide = lambda S, h: [setattr(o, 'hide_render', h) for o in S]
sets = []                                  # pieces that never touch are baked together
for g in range(len(SETS)):
    q = [o for o in big if which(o['src']) == g]
    if not q: continue
    c = []
    for o in q: k = o.copy(); k.data = o.data.copy(); bpy.context.collection.objects.link(k); c.append(k)
    sets.append((join('set%d' % g, c) if len(c) > 1 else c[0], [bpy.data.objects[o['src']] for o in q]))
c = []
for o in small: k = o.copy(); k.data = o.data.copy(); bpy.context.collection.objects.link(k); c.append(k)
alone = join('alone', c)
print('PAIRS', len(big), 'ALONE', len(small))
for m in M.values():
    N, K = m.node_tree.nodes, m.node_tree.links; e = N.new('ShaderNodeEmission'); e.name = 'EM'; B = N['B']; out = next(n for n in N if n.type == 'OUTPUT_MATERIAL'); m['x'] = 1
    im = N.new('ShaderNodeTexImage'); im.name = 'IMG'; N.active = im
def wire(ch):
    for m in M.values():
        N, K = m.node_tree.nodes, m.node_tree.links; B, e = N['B'], N['EM']; out = next(n for n in N if n.type == 'OUTPUT_MATERIAL'); N['IMG'].image = img[ch]; N.active = N['IMG']
        if ch == 'nrm': K.new(B.outputs[0], out.inputs[0])
        else: q = B.inputs['Base Color' if ch == 'col' else 'Roughness']; K.new(q.links[0].from_socket, e.inputs[0]); K.new(e.outputs[0], out.inputs[0])
hide(O, False); hide(L, True); hide([o for o, _ in sets], True); alone.hide_render = True
for ch in ('col', 'rgh', 'nrm'):
    wire(ch); sc.cycles.samples = {'col': 7, 'rgh': 1, 'nrm': 3}[ch]; ty = 'NORMAL' if ch == 'nrm' else 'EMIT'; first = True
    kw = dict(type=ty, margin=0)      # Blender's own margin runs over the pieces baked before: mend() carries the edges out
    # small pieces: themselves
    bpy.ops.object.select_all(action='DESELECT')
    for o in small: bpy.data.objects[o['src']].hide_render = True
    alone.hide_render = False; alone.select_set(True); bpy.context.view_layer.objects.active = alone; bpy.ops.object.bake(use_clear=True, **kw)
    alone.hide_render = True
    for o in small: bpy.data.objects[o['src']].hide_render = False
    for o, H in sets:
        bpy.ops.object.select_all(action='DESELECT'); [h.select_set(True) for h in H]; o.select_set(True); o.hide_render = False; bpy.context.view_layer.objects.active = o; e = .013 if any('helmet' in h.name or h.name.startswith('cap') for h in H) else .006     # a round crown in few faces lies further under the real one
        bpy.ops.object.bake(use_clear=False, use_selected_to_active=True, cage_extrusion=e, max_ray_distance=e*2.4, **kw); o.hide_render = True
    print('BAKED', ch, round(time.time()-T0), flush=True)
def px(i): a = np.empty(SIZE*SIZE*4, np.float32); i.pixels.foreach_get(a); return a.reshape(SIZE, SIZE, 4)
c, n, r = px(img['col']), px(img['nrm']), px(img['rgh']); n[..., 2] = r[..., 0]; mend(c, n); img['col'].pixels.foreach_set(c.ravel()); img['col'].update(); img['nrm'].pixels.foreach_set(n.ravel()); img['nrm'].update()       # its blue is worked out from the other two: roughness goes there
for ch in ('col', 'nrm'): i = img[ch]; i.filepath_raw = f'{OUT}/{who}_{ch}.png'; i.file_format = 'PNG'; i.save()
# the bones
off = b.shift; BV = [Vector(p)+Vector((0, 0, off)) for p in b.V]; faces = [f for f, g in zip(b.B['F'], b.B['G']) if g == 'body']; bt = BVHTree.FromPolygons(BV, faces); BVa = np.array(BV)
P, NN, UV, WW, ZZ, IDX, at = [], [], [], [], [], [], {}
for o in L:
    m = o.data; u = m.uv_layers[0].data; z = ZONE.get(o['mat'], 0); bone = o['bone']; bone = {'foot_l': 'footL', 'foot_r': 'footR'}.get(bone, bone); cn = m.corner_normals; wv = []
    # what is stiff -- a pouch, a buckle, a button -- moves as one with what it is on
    q_ = pts(o); stiff = None
    if not bone and np.ptp(q_, axis=0).max() < .17 and not o['src'].startswith(('hand_', 'eyes', 'collar', 'shirtcollar', 'cuff', 'shcuff', 'epaulette')):
        h, _, fi, d = bt.find_nearest(Vector(q_.mean(0))); f = faces[fi]; stiff = W[f].mean(0)
    for v in m.vertices:
        if stiff is not None: w = stiff
        elif bone: w = np.zeros(15); w[names.index(bone)] = 1
        else:
            h, _, fi, d = bt.find_nearest(v.co); f = faces[fi]; dd = 1/(np.linalg.norm(BVa[f]-np.array(h), axis=1)+1e-4)**1.5; w = (W[f]*dd[:, None]).sum(0)
            if o['mat'] in ('web', 'webd', 'brass') : w = w**1
        if o['mat'] == 'coat' and who == 'woman' and v.co.z < b.bones['thigh_l'][0].z+.06:
            q = float(step(np.array(v.co.x), -.11, .11)); dn = float(step(np.array(b.bones['thigh_l'][0].z+.06-v.co.z), 0, .30)); lg = np.zeros(15); lg[names.index('thighL')] = q; lg[names.index('thighR')] = 1-q; pv = np.zeros(15); pv[0] = 1; w = w*(1-step(np.array(b.bones['thigh_l'][0].z+.06-v.co.z), 0, .10))/max(w.sum(), 1e-9)+(pv*(1-dn*.93)+lg*dn*.93)*step(np.array(b.bones['thigh_l'][0].z+.06-v.co.z), 0, .10)
        i = np.argsort(-w)[:4]; q = w[i]; q /= q.sum(); wv.append((i, q))
    for p in m.polygons:
        for l in p.loop_indices:
            vi = m.loops[l].vertex_index; nn = cn[l].vector; k = (o.name, vi, round(u[l].uv[0]*8192), round(u[l].uv[1]*8192), round(nn[0]*24), round(nn[1]*24), round(nn[2]*24))
            if k not in at:
                at[k] = len(P); c_ = m.vertices[vi].co; P.append([c_[0], c_[2], -c_[1]]); NN.append([nn[0], nn[2], -nn[1]]); UV.append([u[l].uv[0], u[l].uv[1]]); WW.append(wv[vi]); ZZ.append(z)
            IDX.append(at[k])
g = lambda p: [round(q, 5) for q in (p[0], p[2], -p[1])]; J = {n: g(q[0]) for n, q in b.bones.items()}; J['head_top'] = g(b.bones['head'][1])
json.dump(dict(bones=names, joints=J, pos=np.round(P, 5).ravel().tolist(), nrm=np.round(NN, 4).ravel().tolist(), uv=np.round(UV, 5).ravel().tolist(), bi=[int(q) for w in WW for q in w[0]], bw=[round(float(q), 4) for w in WW for q in w[1]], zone=ZZ, idx=IDX), open(f'{OUT}/{who}.fig.json', 'w'))
print('DONE', who, 'verts', len(P), 'tris', len(IDX)//3, round(time.time()-T0))
