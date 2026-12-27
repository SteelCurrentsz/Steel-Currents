"""Every garment, hung on the body it is for: python3 dress.py <who> <garment>, kept in $OUT/<who>_<garment>.npz so that it is only done once."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from body import *; from cloth import *
OUT = os.environ.get('OUT', '.')
STAND = {'thigh_l': turn('Y', 4), 'thigh_r': turn('Y', -4), 'lowerarm_l': turn('X', 14) @ turn('Y', 4), 'lowerarm_r': turn('X', 14) @ turn('Y', -4)}
WHO = dict(
    soldier=dict(tall=1.78, muscle=.62, weight=.42, extra=[('head/head-square', .35), ('cheek/*-cheek-bones-incr', .3)]),
    airman=dict(tall=1.78, muscle=.55, weight=.45, extra=[('head/head-oval', .4), ('cheek/*-cheek-inner-decr', .3)]),
    man=dict(tall=1.76, muscle=.42, weight=.5, extra=[('head/head-rectangular', .3), ('head/head-age-incr', .6), ('head/head-fat-incr', .15)]),
    woman=dict(tall=1.65, sex='female', muscle=.4, weight=.45, extra=[('head/head-oval', .4)]))
def body(who): b = Body(**WHO[who]); return b.pose(STAND)
def limb(b, P, bone):
    """How far along a bone each point is, 0 at its head and 1 at its tail, and how far off its line."""
    h, t = (np.array(q) for q in b.bones[bone][:2]); d = t-h; L = np.linalg.norm(d); d /= L; k = (P-h) @ d; return k/L, np.linalg.norm(P-h-k[:, None]*d, axis=1)
def drop(o, ring, down, rows, flare, dz=0):
    """Carry the open edge below `ring` straight down as a skirt."""
    m = bmesh.new(); m.from_mesh(o.data); E = [e for e in m.edges if e.is_boundary and max(v.co.z for v in e.verts) < ring and all(abs(v.co.x) < .27 for v in e.verts)]
    c = sum((v.co for e in E for v in e.verts), Vector())/max(1, 2*len(E)); z0 = min(v.co.z for e in E for v in e.verts)
    for e in E:
        for v in e.verts: v.co.z = z0
    first = {}
    for r in range(1, rows+1):
        g = bmesh.ops.extrude_edge_only(m, edges=E)['geom']; V = [q for q in g if isinstance(q, bmesh.types.BMVert)]; E = [q for q in g if isinstance(q, bmesh.types.BMEdge) and all(v in set(V) for v in q.verts)]
        k = 1+(flare-1)/rows
        for v in V: v.co.z = z0-(z0-down)*r/rows; v.co.x = c.x+(v.co.x-c.x)*k; v.co.y = c.y+(v.co.y-c.y)*k
    bmesh.ops.recalc_face_normals(m, faces=m.faces); m.to_mesh(o.data); m.free(); return o
def cut(b, keep, n=2, smooth=8):
    o = b.mesh('g', ('helper-tights',), keep=keep); return o
def outward(o):
    P = pts(o); N = norms(o); c = P.mean(0)
    if ((P-c)*N).sum() < 0: o.data.flip_normals()
    return o

def trousers(b, who, z0=.10, top=1.075, wide=.018, long=1.10, cuff=False, **k):
    H = b.bones['calf_l'][1].z; o = outward(cut(b, lambda m, f: z0 < m[2] < top+.03 and not (abs(m[0]) > .23 and m[2] > .8))); fine(o, 2); relax(o, 10)
    P = pts(o); N = norms(o); z = P[:, 2]; leg = 1-step(z, .78, .95); low = 1-step(z, .1, .5)
    if cuff:                                                      # a civilian's leg hangs straight from the knee
        for s, n in ((1, 'l'), (-1, 'r')):
            a, r = limb(b, P, 'calf_'+n); i = (P[:, 0]*s > 0) & (z < .52); h, t = (np.array(q) for q in b.bones['calf_'+n][:2]); ax = h+(t-h)*a[:, None]; d = P-ax; w = np.linalg.norm(d, axis=1, keepdims=True); want = .076
            g = np.clip((.52-z)/.2, 0, 1)[:, None]; P = np.where(i[:, None], ax+d/np.maximum(w, .01)*(w+(np.maximum(w, want)-w)*g), P)
        setpts(o, P); N = norms(o)
    setpts(o, P+N*(.005+.014*leg)[:, None]); R = P+N*(.009+wide*2*leg)[:, None]; R[:, 2] = np.where(z < .9, .9-(.9-R[:, 2])*long, R[:, 2])
    pin = np.maximum(step(z, top-.03, top), 0 if cuff else 1-step(z, z0+.015, z0+.04))
    return hang(o, b.o, rest=R, pin=pin, **{**dict(frames=42, bend=4, stiff=15, mass=.4), **k})

def coat(b, who, hem=.90, waist=1.05, tight=.004, loose=.030, sleeve=.022, arm=1.09, neck=None, flare=1.04, rows=0, wrist=.93, bend=4, pinw=0, frames=42, cinch=.05, **k):
    """A jacket or a dress: body and sleeves; gathered where a belt is to go."""
    nz = neck or b.bones['neck_01'][0].z-.005; cz = b.bones['thigh_l'][0].z-.03; skirted = hem < cz-.03
    ua = np.array(b.bones['upperarm_l'][0]); keepz = cz if skirted else hem
    def keep(m, f):
        for n in 'lr':
            a, r = limb(b, m[None], 'lowerarm_'+n)
            if r[0] < .09 and a[0] > wrist and abs(m[0]) > .3: return False
            if a[0] > 1.0 and abs(m[0]) > .35: return False
        return abs(m[0]) > .24 or keepz < m[2] < nz+abs(m[0])*.05
    o = outward(cut(b, keep))
    if skirted: drop(o, cz+.12, hem, rows or round((cz-hem)/.035), flare); outward(o)
    fine(o, 2); relax(o, 10); P = pts(o); N = norms(o); z = P[:, 2]
    onarm = np.zeros(len(P)); la = np.zeros(len(P))
    for n in 'lr':
        i = P[:, 0]*(1 if n == 'l' else -1) > 0; a, r = limb(b, P, 'upperarm_'+n); c, q = limb(b, P, 'lowerarm_'+n); onarm = np.where(i, np.maximum(step(a, .12, .4)*(r < .13), (q < .13)*(c > -.1)), onarm); la = np.where(i, np.clip(c, 0, 2)*(q < .13), la)
    cin = np.exp(-((z-waist)/cinch)**2)*(1-onarm) if waist else 0
    top = step(z, nz-.10, nz-.02)*(1-onarm)
    e0 = .010*(1-onarm)+.008*onarm-.002*cin; ext = (loose*(1-cin)+tight*cin)*(1-top)*(1-onarm)+.008*top+sleeve*onarm*(1-.35*step(la, .8, .97))
    setpts(o, P+N*e0[:, None]); R = P+N*ext[:, None]
    for n in 'lr':                                                # the sleeve longer than the arm
        h, m_, t = np.array(b.bones['upperarm_'+n][0]), np.array(b.bones['upperarm_'+n][1]), np.array(b.bones['lowerarm_'+n][1]); d = (t-h)/np.linalg.norm(t-h); i = P[:, 0]*(1 if n == 'l' else -1) > 0
        s = np.clip((P-h) @ d-.05, 0, None); R += np.where(i, onarm*s*(arm-1), 0)[:, None]*d
    if waist: up = np.clip(z-waist, 0, .45)*(1-onarm); R[:, 2] += up*.012
    pin = np.maximum(step(z, nz-.045, nz-.015)*(1-onarm), step(la, wrist-.09, wrist-.04)*onarm)
    if waist: pin = np.maximum(pin, pinw*np.exp(-((z-waist)/.02)**2)*(1-onarm))
    return hang(o, b.o, rest=R, pin=pin, frames=frames, bend=bend, stiff=15, mass=.4, **k)

JOBS = dict(
    soldier=dict(trousers=lambda b: trousers(b, 'soldier', z0=.27, long=1.16, wide=.024), jacket=lambda b: coat(b, 'soldier', hem=.915, waist=1.045, loose=.034, sleeve=.024, arm=1.13, pinw=.8)),
    airman=dict(trousers=lambda b: trousers(b, 'airman', z0=.27, long=1.14, wide=.030, bend=6), jacket=lambda b: coat(b, 'airman', hem=.955, waist=.975, loose=.050, sleeve=.034, arm=1.13, bend=7, pinw=.8, cinch=.035)),
    man=dict(trousers=lambda b: trousers(b, 'man', z0=.06, long=1.015, wide=.015, cuff=True, bend=6), jacket=lambda b: coat(b, 'man', hem=.80, waist=None, loose=.026, sleeve=.020, arm=1.05, bend=9, flare=1.05)),
    woman=dict(coat=lambda b: coat(b, 'woman', hem=.47, waist=1.02, tight=.004, loose=.018, sleeve=.017, arm=1.05, bend=3, flare=1.45, pinw=.8, frames=48)))
def ease(b, o, amp=.0035, seed=0, sleeve=1.):
    """Take out the solver's fine pleats across the chest, and lay in the broad pulls that a worn garment keeps: from the armpits, over the belt, round the elbows."""
    from skin import fbm
    P = pts(o); z = P[:, 2]; arm = np.zeros(len(P)); el = np.zeros(len(P))
    for n in 'lr':
        i = P[:, 0]*(1 if n == 'l' else -1) > 0; a, q = limb(b, P, 'upperarm_'+n); c, w = limb(b, P, 'lowerarm_'+n); on = np.maximum((q < .12)*(a > .15), (w < .12)*(c > 0)); arm = np.where(i, on, arm); el = np.where(i & (on > 0), np.exp(-((a-1)/.38)**2)*(a < 1.1)+np.exp(-(c/.45)**2)*(c > .02), el)
    sh = b.bones['upperarm_l'][0].z; band = (arm < .5) & (z > sh-.26) & (z < sh+.01); relax(o, 70, .5, keep=~band); relax(o, 6, .5, keep=(arm > .5)); P = pts(o); N = norms(o); x = P[:, 0]
    d = np.where(x > 0, 1, -1); u = z*.8+x*d*.6; v = -z*.6+x*d*.8                       # diagonals that fall from the armpits to the middle
    t = np.abs(fbm(np.c_[u*9, v*34, P[:, 1]*14], 1, 2, seed)); fold = np.clip(1-t*5, 0, 1)**1.5; t2 = np.abs(fbm(np.c_[x*8, P[:, 1]*8, z*30], 1, 2, seed+5)); r2 = np.clip(1-t2*5, 0, 1)**1.5
    k = (1-arm)*(.55*fold*step(z, sh-.40, sh-.16)*(1-step(z, sh-.03, sh+.04))*step(np.abs(x), .03, .12)+.5*r2*(1-step(z, 1.05, 1.24)))
    e = 0
    if sleeve: q = np.where(x > 0, x*.75-z*.66, -x*.75-z*.66); r_ = np.where(x > 0, x*.66+z*.75, -x*.66+z*.75); t3 = np.abs(fbm(np.c_[q*36, r_*13, P[:, 1]*13], 1, 2, seed+9)); e = arm*(.35+.9*np.clip(el, 0, 1))*np.clip(1-t3*4.5, 0, 1)**1.5*sleeve
    setpts(o, P+N*((k+e)*amp*1.6)[:, None]); return relax(o, 1, .4)
def legs(b, o, amp=.004, seed=0):
    """The breaks behind and over the knee, and the pulls from the crotch."""
    from skin import fbm
    P = pts(o); N = norms(o); z = P[:, 2]; kn = b.bones['calf_l'][0].z; t = np.abs(fbm(np.c_[P[:, 0]*10, P[:, 1]*16, z*30+np.abs(P[:, 0])*14], 1, 2, seed)); f = np.clip(1-t*4.5, 0, 1)**1.5
    k = np.exp(-((z-kn)/.13)**2)+.8*np.exp(-((z-.36)/.10)**2)+.6*np.exp(-((z-.86)/.09)**2)*(np.abs(P[:, 0]) < .2)+.18; setpts(o, P+N*(k*f*amp*1.5)[:, None]); return relax(o, 1, .4)
def get(who, what, b):
    """The garment as it was kept."""
    d = np.load(f'{OUT}/{who}_{what}.npz'); me = bpy.data.meshes.new(what); q = d['F']; me.from_pydata([tuple(p) for p in d['P']], [], [[i for i in f if i >= 0] for f in q.tolist()]); me.update()
    for p in me.polygons: p.use_smooth = True
    o = bpy.data.objects.new(what, me); bpy.context.collection.objects.link(o); return o
if __name__ == '__main__':
    bpy.ops.wm.read_factory_settings(use_empty=True); who, what = sys.argv[1:3]; b = body(who); b.o = b.mesh('skin', ('body',))
    o = JOBS[who][what](b); F = [list(p.vertices)+[-1]*(4-len(p.vertices)) for p in o.data.polygons]; np.savez_compressed(f'{OUT}/{who}_{what}.npz', P=pts(o), F=np.array(F))
    from look import *
    fine(o, 1); clay(); z = b.o.dimensions.z*.5; shots(f'{OUT}/{who}_{what}_', [((0, -4.4, z), (0, 0, z), 85), ((3.1, -3.1, z+.2), (0, 0, z), 85)], w=480, h=760, samples=8); print('DONE', who, what, len(o.data.vertices))
