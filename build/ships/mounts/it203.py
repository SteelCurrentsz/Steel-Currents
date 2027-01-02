"""203 mm/53 twin turret, Ansaldo 1927, of the Zara, Fiume, Gorizia and Pola, traced off photographs: the Pola's forward pair from below her bow with the guns raised, the Pola's pair trained abeam, seen from alongside, and the Zara's Turret II from her bridge. Three cameras, one house and the two turrets of the side view fitted together
(trace/zara.py): the long plain flank that leans in, the roof climbing straight aft, the face bowed from foot to roof, the round back that overhangs, the boxes of the rangefinder with their rounded corners, the black canvas at the guns, the layers' square ports under their brows. The guns' length, lift and recoil are published figures. The outside only."""
from frturret import dressed
from itturret import *
GX = (-.50, .50); L = 8.75; BOW = .29
SPEC = dict(name='203 mm/53 twin turret, Ansaldo 1927 (Zara class)', category='Main battery', caliber_mm=203, bore_length_m=10.76, barrel_count=2, spacing=1.0, trunnion=(0, .80, 1.45), muzzle=L, recoil=.55, elev=(-5, 45), traverse=(-150, 150),
            view=2.1, centre=(-.2, 1.0, 1.5), ortho=22, side=(0, .6, 1.1), hero=(-6.4, 7.6, 3.2), hero2=(6.2, 7.2, 3.7), rear=(-5.6, -8.0, 3.8), show=12, check_elev=True, clear_r=0, gap=.008, mz=1.9)
def secs():
    S = []; fx = lambda y: lerp(2.32, 2.59, (y+4.60)/7.37); rx = lambda y: lerp(2.11, 2.32, (y+5.21)/7.45); rz = lambda y: lerp(3.04, 2.21, (y+5.21)/7.45)
    for y, x in ((-6.56, .30), (-6.46, .62), (-6.26, .99), (-5.98, 1.36), (-5.66, 1.72), (-5.40, 1.98)): S.append((y+.61, .25, x*1.10, .90, x, 3.04+.05*(-5.21-y)/1.35, -.61))
    for y in (-4.60, -3.0, -1.0, 1.2): d = lerp(-.61, -.53, (y+4.6)/7.37); S.append((y, .25, fx(y), .90, rx(y+d), rz(y+d), d))
    return S
A = Raked(secs(), (2.77, .25, 2.59), (lerp(2.59, 2.32, .33), .90), (2.24, 2.21, 2.32), GX, .40, .74, 1.18, kn=1.0)
def bow(p, a=None):
    """The face is bowed from its foot to its roof: everything on it goes out with it, less and less going aft."""
    t = (p.z-A.toe[1])/(A.topp[1]-A.toe[1])
    if t <= 0 or t >= 1: return p
    w = (p.y-A.fy(p.z)+.95)/.90; return V((p.x, p.y+BOW*4*t*(1-t)*max(0, min(1, w)), p.z))
def slice_z(h, Z_):
    """Cuts the big plates at each height, so that the bow has edges to follow."""
    for z in Z_:
        new, mats, cut = [], [], {}
        for f, m in zip(h.f, h.m):
            zs = [h.v[i].z for i in f]
            if max(zs)-min(zs) < .30 or max(zs) < z+.01 or min(zs) > z-.01 or max(h.v[i].y for i in f) < 1.25: new.append(f); mats.append(m); continue
            lo, hi_ = [], []
            for i, j in zip(f, f[1:]+f[:1]):
                a, b = h.v[i], h.v[j]; (lo if a.z <= z else hi_).append(i)
                if (a.z <= z) != (b.z <= z):
                    k = (min(i, j), max(i, j))
                    if k not in cut: p, q = h.v[k[0]], h.v[k[1]]; cut[k] = len(h.v); h.v.append(p.lerp(q, (z-p.z)/(q.z-p.z)))
                    lo.append(cut[k]); hi_.append(cut[k])
            for g in (lo, hi_):
                if len(g) > 2: new.append(tuple(g)); mats.append(m)
        h.f, h.m = new, mats
def build():
    r = [(.270, .35), (.305, .45), (.305, 2.75), (.292, 2.80), (.255, 4.60), (.248, 4.64), (.200, 6.60), (.166, L-.42), (.164, L-.36), (.200, L-.30), (.200, L-.05), (.190, L)]
    W_ = italian(SPEC, A, GX, r, .1015, ((2.78, .298, .03, .006), (4.62, .250, .03, .006)),
        dict(ring=(2.66, .16), lip=1.0, cuff=(.55, 1.45, .315), drum=(.62, -84, 92), band=.05, bandw=.13, pitch=.30, boxes=(), peris=(), rf=None, ladder=None, lockers=(), jacks=(), skirt=(-3.9, 1.5), knee=False, joints=[], butts=(-1.0,),
             hatches=((1.05, -4.2),), vents=(), eyes=((1.95, .9), (1.75, -4.6)), seams=(-1.5,), ribs=(), cross=(), roofrail=(), domes=(), door=(.62, 1.30, 1.25),
             ports=(), faceports=(), box=(-3.24, 1.98, 3.36, .96, .39, .12, (.62, .74), False)))
    part = lambda n: next(p for p in W_['parts'] if p.name == n); h, c, g = part('Housing_Static'), part('BlastBag'), part('Elev_Group'); hi = not U.LOD; slice_z(h, [lerp(.25, 2.21, i/(10 if hi else 4)) for i in range(1, 10 if hi else 4)])
    for q in (-1, 1):                                                          # the layers' ports: a square hole set in the plate, its reveals, the curved brow
        F = F_(A.face(q*1.73, 1.72), A.nf, Z); M = lambda x, y, z: F @ Matrix.Translation(V((x, y, z))); h.box((.30, .33, .012), M(0, 0, .006), 'bore', c=0); h.box((.18, .15, .008), M(0, -.03, .016), 'glass', c=0); [h.box((.022, .37, .030), M(e*.160, 0, .010), c=0) for e in (-1, 1)]; h.box((.34, .022, .030), M(0, -.175, .010), c=0); h.tube([F @ V((.21*math.sin(a), .165+.050*math.cos(a*1.3), .05)) for a in [lerp(-1, 1, i/8) for i in range(9)]], .020, 6 if hi else 3)
    h.v[:] = [bow(p) for p in h.v]
    if h.riv: h.riv[:] = [(bow(V(t[0])), *t[1:]) for t in h.riv]
    for i, x in enumerate(GX): dressed(c, g, A, V(SPEC['trunnion']), x, (.455, .72, 2.02, 2.02, .385, 1.75, .375, 2.45, .322), i+2, 'bloomer')
    c.v[:] = [bow(p) if p.y < A.fy(p.z)+.25 else p for p in c.v]
    return W_
