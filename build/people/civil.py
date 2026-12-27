"""Townspeople: a man in a jacket and cap, a woman in a belted coat and headscarf. Coat, trousers, cap and scarf are left in pale greys: each one's own colours
are laid on in the game (`zone`: 1 coat, 2 trousers or scarf, 3 skin)."""
from soldier import *
from scipy import ndimage as nd
PALE = dict(rough=.9, dirt=0)
MATS = dict(MATS, coat=dict(hexc=0xb4b4b4, weave=0, relief=90, soft=.35, wear=.12, **PALE), legs=dict(hexc=0xb0b0b0, weave=0, relief=90, soft=.3, wear=.12, **PALE), cap=dict(hexc=0x9a9a9a, relief=90, soft=.3, **PALE), scarf=dict(hexc=0xbdbdbd, relief=60, soft=.25, **PALE), shirt=dict(hexc=0xb9b2a0, rough=.9, weave=420, dirt=0),
    leather=dict(hexc=0x2a1a10, rough=.42, dirt=.12, wear=.4), hose=dict(hexc=0x9a7660, rough=.7, dirt=0), button=dict(hexc=0x2a221a, rough=.4, dirt=0), belt=dict(hexc=0x8f8f8f, relief=90, soft=.3, **PALE), sole=dict(hexc=0x15110e, rough=.8, dirt=.2))
ZONE = dict(coat=1, belt=1, legs=2, cap=2, scarf=2, flesh=3)
def dome(name, f, mat, sub=6):
    """A crown of cloth on even triangles, so it has no pole to pinch: `f(d)` is its point in the way d, or None past its rim."""
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub, radius=1); q = bpy.context.object; g = bmesh.new(); g.from_mesh(q.data); off = []
    for v in g.verts:
        p = f(v.co.normalized())
        if p is None: off.append(v)
        else: v.co = p
    bmesh.ops.delete(g, geom=off, context='VERTS'); me = bpy.data.meshes.new(name); g.to_mesh(me); g.free(); bpy.data.objects.remove(q)
    for p in me.polygons: p.use_smooth = True
    o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o); o['mat'] = mat; o['bone'] = 'head'; return o
def base(who, **f):
    b = body(who); fists(b, right=(18, 28, 20), left=(18, 28, 20), thumb=(8, 10)); b.o = b.mesh('skin', ('body',)); nz = b.bones['neck_01'][0].z; O = [flesh(b, 'head', lambda m, q: m[2] > nz-.055 and abs(m[0]) < .13, level=3, **f), eyes(b)]
    for s in 'lr': a, d = limbframe(b, 'lowerarm_'+s, .84); sg = 1 if s == 'l' else -1; O.append(give(flesh(b, 'hand_'+s, past(a, d, sg), level=2, **{**f, 'grime': 0}), 'flesh'))
    return b, O, nz
def finish(b, O, lo):
    O = [o for o in O if o is not None]; ground(O, lo); b.shift = -lo
    for n, q in b.bones.items(): q[0].z -= lo; q[1].z -= lo
    return b, O
def man(light=False):
    b, O, nz = base('man', beard=.45, grime=.10, tone=0xc09478, hair=0x3a3028); e = b.eye; k = e[0]/.032; lo = 0
    for s in 'lr': q, lo, _ = shoe(b, s, top=.12, swell=.005, sole=.012, heel=.012); O += q
    tr = give(legs(b, fine(get('man', 'trousers', b), 1), amp=.0035, seed=7), 'legs'); U = Under(tr); jk = give(ease(b, fine(get('man', 'jacket', b), 1), amp=.0035, seed=11), 'coat'); clear(jk, b.o, .005); P, N = pts(jk), norms(jk); z = P[:, 2]
    for i in np.flatnonzero((z < 1.12) & (np.abs(P[:, 0]) < .25)):
        h, n, _, d = U.near(P[i])
        if h is not None and d < .06 and (Vector(P[i])-h).dot(n) < .007: P[i] = h+n*.007
    setpts(jk, P); relax(jk, 2, .4); O += [tr, jk]; trunk = lambda c: c.z > 1.32 or abs(c.x) < .225; A = Under(); [A.add(q, trunk) for q in (tr, jk)]; AR = Under(jk); hem = pts(jk)[(np.abs(P[:, 0]) < .2), 2].min()+.012
    # shirt showing in the opening, its collar, lapels, buttons, pockets
    O.append(A.add(pad(A, 'front', (-.052, -.5, 1.27), (.104, 0, 0), (0, 0, nz-.035-1.27), (0, 1, 0), 13, 26, .0022, 'shirt', taut=8, shape=lambda a, c: (.5+(a-.5)*(.12+.88*c), c)))); O.append(collar(A, b, 'shirtcollar', 'shirt', lift=.001, open_=.22, fall=.030, stand=.024, th=.002, even=10)); A.add(O[-1]); O.append(collar(A, b, 'collar', 'coat', open_=.62, fall=.045, lift=.005, flare=.014, stand=.016, th=.003, even=12)); A.add(O[-1])
    for s in (1, -1):
        O.append(A.add(pad(A, f'lapel{s}', (s*.008, -.5, 1.262), (s*.10, 0, 0), (0, 0, nz-.050-1.262), (0, 1, 0), 12, 24, .003, 'coat', taut=6, shape=lambda a, c: ((.42*c+.0)+(a)*(.10+.62*min(1, c/.80))*(1 if c < .84 else .82), c))))
        O.append(A.add(pad(A, f'pocket{s}', (s*.058, -.5, .985), (s*.105, 0, .004), (0, 0, .040), (0, 1, 0), 12, 6, .003, 'coat', taut=8))); t = 'l' if s > 0 else 'r'; O.append(cuff(AR, b, 'lowerarm_'+t, .905, .010, .002, 'coat', f'cuff{s}', '', lift=0))
        O.append(cuff(Under(b.o), b, 'lowerarm_'+t, .955, .022, .002, 'shirt', f'shcuff{s}', '', lift=.003))
    O.append(A.add(pad(A, 'edge', (-.006, -.5, hem), (.016, 0, 0), (0, 0, 1.266-hem), (0, 1, 0), 4, 50, .003, 'coat', taut=8)))
    for i in range(3): O.append(button(A, f'b{i}', (-.022, -.4, 1.03+i*.095), (0, 1, 0), .0105, 'button'))
    # flat cap: a soft crown pulled forward over a stiff peak
    c = Vector((0, e[1]+.083, e[2]+.050*k))
    def crown(d):
        th, a = math.acos(max(-1, min(1, d.z))), math.atan2(d.x, -d.y)
        if th > 1.92: return None
        r, zz = math.sin(th)**.8, math.cos(th); t = th/1.92; return c+Vector((.101*r*math.sin(a), -.118*r*math.cos(a)-.012*r*max(0, math.cos(a)), .058*zz+.016*max(0, -math.cos(a))*(1-t)*min(1, r*3)-.012*max(0, math.cos(a))*(1-t)*min(1, r*3)+.004))
    cp = dome('cap', crown, 'cap'); P = pts(cp); setpts(cp, P+norms(cp)*step(np.hypot(P[:, 0], P[:, 1]-c.y), .012, .04)[:, None]*(fbm(P, 22, 3, 5)*.008-.0011*np.clip(1-np.abs(np.sin(np.arctan2(P[:, 0], -(P[:, 1]-c.y))*4))*3.5, 0, 1))[:, None]); g = bmesh.new(); g.from_mesh(cp.data); bmesh.ops.recalc_face_normals(g, faces=g.faces); g.to_mesh(cp.data); g.free(); O.append(give(cp, 'cap', 'head'))
    G, NN = [], []
    for j in range(7):
        t = j/6; G.append([c+Vector(((.092-.006*t*t)*math.sin(a), -(.108+.050*t*max(0, math.cos(a))**.5)*math.cos(a), -.012-.020*t*math.cos(a)-.016*(1-math.cos(a)))) for a in np.linspace(-1.15, 1.15, 28)]); NN.append([Vector((0, 0, 1))]*28)
    O.append(give(fine(slab('peak', G, NN, .005, 'cap', 'head'), 1), 'cap', 'head')); return finish(b, O, lo)
def woman(light=False):
    b, O, nz = base('woman', female=True, grime=0, tone=0xcaa48a, lips=0x9c4c46, brow=0x3a2a1e); e = b.eye; k = e[0]/.032; lo = 0
    for s in 'lr': q, lo, _ = shoe(b, s, top=.075, swell=.0045, sole=.010, heel=.026); O += q
    lg = b.mesh('hose', ('body',), keep=lambda m, f: .045 < m[2] < .60 and abs(m[0]) < .3); fine(lg, 1); P = pts(lg); setpts(lg, P-norms(lg)*(.016*step(P[:, 2], .47, .56))[:, None]); O.append(give(lg, 'hose'))      # (drawn in under her skirt, which swings a little less than her knee does)
    ct = give(ease(b, fine(get('woman', 'coat', b), 1), amp=.0030, seed=2, sleeve=1.), 'coat'); clear(ct, b.o, .005); relax(ct, 8, .5, keep=(pts(ct)[:, 2] > .54) & ((pts(ct)[:, 2] < .75) | (np.abs(pts(ct)[:, 0]) > .22))); O.append(ct); trunk = lambda c: c.z > 1.24 or abs(c.x) < .225; A = Under(); A.add(ct, trunk); AR = Under(ct); wz = 1.02
    O.append(A.add(pad(A, 'front', (-.045, -.5, 1.205), (.090, 0, 0), (0, 0, nz-.030-1.205), (0, 1, 0), 12, 22, .002, 'shirt', taut=8, shape=lambda a, c: (.5+(a-.5)*(.12+.88*c), c)))); O.append(collar(A, b, 'collar', 'coat', open_=.55, fall=.045, lift=.005, flare=.014, stand=.016, th=.003, even=12)); A.add(O[-1])
    hem = .50
    for s in (1, -1):
        O.append(A.add(pad(A, f'lapel{s}', (s*.006, -.5, 1.20), (s*.092, 0, 0), (0, 0, nz-.045-1.20), (0, 1, 0), 12, 22, .003, 'coat', taut=6, shape=lambda a, c: ((.42*c)+(a)*(.10+.62*min(1, c/.80))*(1 if c < .84 else .82), c)))); t = 'l' if s > 0 else 'r'; O.append(cuff(AR, b, 'lowerarm_'+t, .85, .050, .003, 'coat', f'cuff{s}', '')); O.append(A.add(pad(A, f'pocket{s}', (s*.065, -.5, .86), (s*.095, 0, .004), (0, 0, .034), (0, 1, 0), 11, 6, .003, 'coat', taut=8)))
    O.append(A.add(pad(A, 'edge', (-.026, -.5, hem+.02), (.018, 0, 0), (0, 0, 1.20-hem-.02), (0, 1, 0), 4, 50, .003, 'coat', taut=10))); O.append(A.add(belt(A, 'belt', wz, .040, .0034, 'belt', '', taut=10))); O.append(pad(A, 'buckle', (-.020, -.5, wz-.024), (.040, 0, 0), (0, 0, .048), (0, 1, 0), 6, 6, .004, 'button', taut=6))
    for i in (0, 1, 2, 4): O.append(button(A, f'b{i}', (.012, -.4, 1.16-i*.095), (0, 1, 0), .012, 'button'))
    # hair at the brow and temples, then a headscarf tied under the chin
    h = hairs(b, 'hair', thick=.011, colour=0x4a3220, seed=5); O.append(h); T = Under(b.o); T.add(h); cc = Vector((0, e[1]+.080*k, e[2]+.012*k)); nt, ns = 144, 80; top = 2.75
    # its cloth stands off her as far as the most of her under each hand's breadth of it, so it hangs smooth over ears and hair
    R = np.array([[(lambda q: (q[0]-cc).length if q[0] is not None else .12)(b_.cast(cc, Vector((math.sin(th)*math.sin(a), -math.sin(th)*math.cos(a), math.cos(th))), .3)) for a in np.linspace(0, 2*math.pi, nt, endpoint=False)] for b_ in (Under(b.o),) for th in np.linspace(0, top, ns)]); R = np.minimum(R, .150*k)
    skin_, TH, AZ = nd.gaussian_filter(R, (1, 1), mode=('nearest', 'wrap')), *np.meshgrid(np.linspace(0, top, ns), np.linspace(0, 2*math.pi, nt, endpoint=False), indexing='ij')
    R = nd.maximum_filter(R, (9, 15), mode=('nearest', 'wrap')); R = nd.gaussian_filter(R, (4, 6), mode=('nearest', 'wrap'))+.013
    # and lies close on her round her face and under her chin
    q = (np.array(cc)+np.stack([np.sin(TH)*np.sin(AZ), -np.sin(TH)*np.cos(AZ), np.cos(TH)], -1)*skin_[..., None]-np.array(e))/k
    rim = np.where(q[..., 1] < .10, (np.hypot(q[..., 0]/.074, (q[..., 2]+.018)/.086)-1)*.07, .05); w = np.maximum(1-step(rim, .004, .034), step(-q[..., 2], .055, .095)*(1-step(q[..., 1], .06, .12)))
    w = nd.gaussian_filter(w, (1.5, 1.5), mode=('nearest', 'wrap')); R = R*(1-w)+(skin_+.012)*w
    def cloth(d):
        th, a = math.acos(max(-1, min(1, d.z))), math.atan2(d.x, -d.y) % (2*math.pi)
        return cc+d*float(nd.map_coordinates(R, [[th/top*(ns-1)], [a/(2*math.pi)*nt]], order=1, mode='grid-wrap')[0]) if th < top else None
    o = dome('scarf', cloth, 'scarf', 7)
    P = pts(o); N = norms(o); y, z = (P[:, 1]-e[1])/k, (P[:, 2]-e[2])/k; x = np.abs(P[:, 0])/k
    face = np.where(y < .078, (np.hypot(x/.074, (z+.018)/.086)-1)*.07, .05); neck = P[:, 2]-(nz+.032-.02*step(y, .08, .16)); sd = np.minimum(face, neck); fold = np.sin(face*420+fbm(P, 20, 2, 6)*4)*.0014*np.exp(-face/.02)+np.clip(1-np.abs(fbm(np.c_[x*30, y*30, z*12], 1, 2, 8))*5, 0, 1)*.0022; back = step(y, .05, .14)*step(z, -.02, .05)
    setpts(o, P+N*(.004*back+fold-.011*(1-step(sd, 0, .007)))[:, None]); g = bmesh.new(); g.from_mesh(o.data); g.verts.ensure_lookup_table(); bmesh.ops.delete(g, geom=[g.verts[i] for i in np.flatnonzero(sd < -.004)], context='VERTS'); g.to_mesh(o.data); g.free(); relax(o, 8); O.append(give(o, 'scarf', 'head'))
    H = Under(o); kn = Vector((0, e[1]+.030, e[2]-.122*k)); 
    for s in (1, -1): O.append(strap(Under(b.o), f'tie{s}', [(s*.066*k, e[1]+.080*k, e[2]-.062*k), (s*.054*k, e[1]+.062*k, e[2]-.092*k), (s*.030*k, e[1]+.040*k, e[2]-.112*k), (s*.004, kn.y, kn.z)], .030, .005, 'scarf', 'head', n=26, taut=3, lift=.004))
    for s in (1, -1): V = [kn+Vector((s*(.004+.018*t+.010*math.sin(a)*(1+1.2*t)), -.010-.012*t+.006*math.cos(a), -.004-.060*t)) for t in np.linspace(0, 1, 8) for a in np.linspace(0, 2*math.pi, 12, endpoint=False)]; F = [[j*12+i, j*12+(i+1) % 12, (j+1)*12+(i+1) % 12, (j+1)*12+i] for j in range(7) for i in range(12)]+[[i for i in range(12)], [84+i for i in range(12)]]; q = make(f'tail{s}', V, F, 'scarf', 'head'); g = bmesh.new(); g.from_mesh(q.data); bmesh.ops.recalc_face_normals(g, faces=g.faces); g.to_mesh(q.data); g.free(); O.append(give(fine(q, 1), 'scarf', 'head'))
    bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=10, radius=.014, location=kn+Vector((0, -.012, 0))); q = bpy.context.object; q.scale = (1.15, .8, 1); bpy.ops.object.transform_apply(); q.data.shade_smooth(); q.name = 'knot'; O.append(give(q, 'scarf', 'head')); return finish(b, O, lo)
if __name__ == '__main__': n = sys.argv.pop(1); look_at(n, dict(man=man, woman=woman)[n], MATS)
