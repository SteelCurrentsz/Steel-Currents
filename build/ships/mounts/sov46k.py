"""37 mm/67 four-barrel turret, 46-K, of the Sovetsky Soyuz and the Kronshtadt: traced off her published drawings of it (side, plan, ahead) and the perspective drawing of the finished mounting; the guns off the 70-K.
An upright armoured drum, its front sliced away in two slopes, a deep square notch let into it from the sill to the roof for the four guns: the outer pair long and low, the inner pair stepped up and back, a black cone on every muzzle; the layer's hooded sight on the slope to port, hooks round the drum, the ammunition scuttles under the sill. The outside only."""
from sovturret import *
import bmesh
GX = (-.385, -.16, .16, .385); DZ = (0, .155, .155, 0); YT, ZT = -.25, 1.17; L = 3.12; LI = 2.63; R_, ZR, ZS, NB, NW = 1.76, 2.06, .62, -.54, .58
SPEC = dict(name='37 mm/67 four-barrel turret, 46-K (Sovetsky Soyuz)', category='Anti-aircraft battery', caliber_mm=37, bore_length_m=2.5, barrel_count=4, spacing=.225, trunnion=(0, YT, ZT), muzzle=L, recoil=.15, elev=(-10, 85), traverse=(-180, 180),
            view=1.5, centre=(0, .6, 1.1), ortho=9, side=(0, .7, 1.3), hero=(-3.0, 3.7, 2.4), hero2=(2.9, 3.8, 2.5), rear=(-3.0, -3.4, 2.7), show=35, check_elev=True, clear_r=0, gap=.008, mz=1.7)
K1 = ((1.54, ZS), (1.35, 1.21)); K2 = ((1.35, 1.21), (.35, ZR))                # the two slopes, in side view: sill to knee, knee to roof
def nrm(a, b): d = V((0, b[0]-a[0], b[1]-a[1])).normalized(); return V((0, d.z, -d.y))
N1, N2 = nrm(*K1), nrm(*K2)
def block(h, cuts, seg, mat='paint'):
    """The drum, cut square by planes (a point, its outward facing) and shut again."""
    bm = bmesh.new(); k = seg; lo = [bm.verts.new((R_*math.cos(2*pi*(i+.5)/k), R_*math.sin(2*pi*(i+.5)/k), .07)) for i in range(k)]; up = [bm.verts.new((v.co.x, v.co.y, ZR)) for v in lo]; bm.faces.new(lo[::-1]); bm.faces.new(up); [bm.faces.new((lo[i], lo[(i+1) % k], up[(i+1) % k], up[i])) for i in range(k)]
    for p, n in cuts:
        r = bmesh.ops.bisect_plane(bm, geom=bm.verts[:]+bm.edges[:]+bm.faces[:], dist=1e-5, plane_co=p, plane_no=n, clear_outer=True); e = [g for g in r['geom_cut'] if isinstance(g, bmesh.types.BMEdge)]; e and bmesh.ops.holes_fill(bm, edges=e, sides=0)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.verts.index_update(); h.add([v.co.copy() for v in bm.verts], [tuple(v.index for v in f.verts) for f in bm.faces], mat); bm.free()
def slope(x, y, o=0):
    """A point on the sliced front."""
    a, b = (K1 if y > 1.35 else K2); return V((x, y, lerp(a[1], b[1], (y-a[0])/(b[0]-a[0]))))+(N1 if y > 1.35 else N2)*o
def build():
    hi, T0, base, h, c, g = start(SPEC); sg = U.sg; kk = 6 if hi else 3; S1, S2 = (V((0, *K1[0])), N1), (V((0, *K2[0])), N2); seg = sg(72)
    base.lathe([(.9, 0), (1.90, 0), (1.90, .045), (1.84, .055), (1.84, .07), (.9, .07)], (0, 0, 0), Z, sg(80)); hi and bolts(base, (0, 0, .045), Z, 1.87, 40, .014, .013)
    h.lathe([(1.2, .07), (1.87, .07), (1.89, .09), (1.89, .125), (1.86, .145), (R_-.01, .15)], (0, 0, 0), Z, sg(80))
    for q in (-1, 1): block(h, [(V((q*NW, 0, 0)), X*-q), S1, S2], seg)
    block(h, [(V((-NW, 0, 0)), -X), (V((NW, 0, 0)), X), (V((0, NB, 0)), Y)], seg); block(h, [(V((-NW, 0, 0)), -X), (V((NW, 0, 0)), X), (V((0, NB, 0)), -Y), (V((0, 0, ZS)), Z), S1], seg)
    arc = lambda x: math.sqrt(R_**2-x*x); E1 = [V((x, arc(x), ZS)) for x in ()]
    def rim(y): p = slope(0, y); return V((math.sqrt(max(0, R_**2-p.y**2)), p.y, p.z))
    h.plate([V((e*(NW-.004), NB+.006, z)) for e, z in ((-1, ZS), (1, ZS), (1, ZR-.05), (-1, ZR-.05))], Y, .006, 'dark')
    for q in (-1, 1):                                                                 # a bead round every cut edge, the rivets behind it
        m = lambda p: V((q*p.x, p.y, p.z)); P = [rim(lerp(1.54, .35, i/(16 if hi else 6))) for i in range((17 if hi else 7))]; h.tube([m(p) for p in P], .016, kk); h.tube([V((q*NW, 1.54, ZS)), V((q*NW, 1.35, 1.21)), V((q*NW, .35, ZR)), V((q*NW, NB, ZR))], .014, kk); h.tube([V((q*NW, 1.35, 1.21)), m(rim(1.35))], .012, kk); h.tube([V((q*NW, .35, ZR)), m(rim(.35))], .012, kk)
        if hi: h.rivets([m(p)+V((-q*.07, 0, 0))+N2*.002 for p in P[5:]], N2, .10, .010); [h.rivets([slope(q*(NW+.05), y, .002) for y in ys], n, .10, .010) for ys, n in (((1.50, 1.38), N1), ((1.30, .40), N2))]
        h.rivets([V((q*NW-q*.002, lerp(1.2, NB, i/8), ZS+.06)) for i in range(9)], X*-q, .12, .010) if hi else None
        for a in (-72, -38): t = math.radians(a); p = V((q*R_*math.cos(t), R_*math.sin(t), 0)); n = V((p.x, p.y, 0)).normalized(); seam(h, p+Z*.17, p+Z*(ZR-.02), n, .009); s = Z.cross(n); hi and [h.rivets([p+s*e+Z*.20, p+s*e+Z*(ZR-.05)], n, .14, .010) for e in (-.05, .05)]
        for a, z in ((22, 1.10), (-20, 1.45)): t = math.radians(a); p = V((q*R_*math.cos(t), R_*math.sin(t), z)); n = V((p.x, p.y, 0)).normalized(); h.box((.13, .17, .03), F_(p, n, Z), c=.008 if hi else 0); h.tube([p+Z*.03, p+n*.10+Z*.03, p+n*.13-Z*.03, p+n*.10-Z*.08, p+n*.05-Z*.07], .018, kk)                    # lifting hooks round the drum
        for a in (-52,):
            for i in range(6): t = [math.radians(a+e) for e in (-5.5, 5.5)]; z = .32+.29*i; c0, c1 = [V((q*R_*math.cos(u), R_*math.sin(u), z)) for u in t]; n = V((c0.x+c1.x, c0.y+c1.y, 0)).normalized(); h.tube([c0, c0+n*.09, c1+n*.09, c1], .011, kk, 'rail')
        cowl(h, V((q*.95, -.95, ZR)), .11, .18); eye(h, V((q*1.25, -.45, ZR)), Z, Y, .045)
    hi and h.tube([V((R_*math.cos(t), R_*math.sin(t), ZR)) for t in [lerp(math.asin(.35/R_), -pi-math.asin(.35/R_), i/48) for i in range(49)]], .014, 6); hi and h.rivets([V((1.70*math.cos(t), 1.70*math.sin(t), ZR)) for t in [lerp(.18, -pi-.18, i/40) for i in range(41)]], Z, .12, .010)
    h.tube([V((-.86, 1.54, ZS)), V((.86, 1.54, ZS))], .014, kk); h.tube([V((-NW, NB, ZR)), V((NW, NB, ZR))], .014, kk)
    # the front skirt: the row of scuttles, four round and four small above, in a bolted frame
    F = lambda x, z: V((x, 1.54+(ZS-z)*.19/.59, z)); ns = lambda x: N1
    for i in range(4):
        x = (i-1.5)*.20; h.lathe([(.078, -.01), (.078, .018), (.060, .026), (.056, .004), (0, .004)], F(x, .30), ns(x), sg(20)); h.lathe([(0, .005), (.055, .005), (.055, .0055), (0, .0056)], F(x, .30), ns(x), sg(18), 'dark'); xx = x+.08; h.lathe([(.046, -.01), (.046, .020), (.030, .024), (0, .024)], F(xx, .44), ns(xx), sg(14)); hi and hexb(h, F(xx, .44)+ns(xx)*.022, ns(xx), .014, .012, False)
    hi and [h.rivets([F(x, z) for x in [lerp(-.55, .55, i/10) for i in range(11)]], N1, .11, .010) for z in (.19, .55)]
    # the layer's sight on the port slope: its bracket, a round-backed hood with two dark windows
    o = V((-1.02, .62, ZR-.03)); h.box((.50, .30, .06), F_(slope(-1.02, .66), N2, V((0, K2[1][0]-K2[0][0], K2[1][1]-K2[0][1])).normalized()), c=.012 if hi else 0); k = 9 if hi else 4; pr = [(.20, -.10), (.22, .0), (.19, .12)]+[(.05+.13*math.cos(t), .12+.11*math.sin(t)) for t in [lerp(.1, pi*.95, i/k) for i in range(k+1)]]+[(-.22, .08), (-.24, -.10)]; loft(h, [[o+V((x, y, z)) for y, z in pr] for x in (-.31, .31)]); F2 = F_(o+V((0, .212, .03)), (0, 1, .12), Z); [h.box((.25, .17, .012), F2 @ Matrix.Translation(V((e*.145, .02, 0))), 'bore', c=0) for e in (-1, 1)]; [h.box((.21, .13, .016), F2 @ Matrix.Translation(V((e*.145, .02, 0))), 'glass', c=0) for e in (-1, 1)]; h.box((.66, .03, .17), F2 @ Matrix.Translation(V((0, -.10, 0))), c=.006 if hi else 0); [h.bar([o+V((x, y, z+.0)) for y, z in pr[2:-2]], lambda i: (0, pr[2+i][0]-.05, pr[2+i][1]-.05), .05, .010) for x in (-.29, 0, .29)]; [h.lathe([(0, 0), (.05, 0), (.05, .05), (.03, .07), (0, .07)], o+V((e*.31, .05, .10)), X*e, sg(16)) for e in (-1, 1)]
    hatch(h, V((.95, -.10, ZR)), .60, .60, Z); h.lathe([(.30, 0), (.30, .03), (.27, .045), (0, .05)], V((0, -1.14, ZR)), Z, sg(30)); hi and bolts(h, V((0, -1.14, ZR+.03)), Z, .285, 12, .010, .009); grab(h, F_(V((0, -1.14, ZR+.05)), Z, X), .22, .05, .010)
    h.box((.78, 1.24, .07), F_(V((0, -R_+.03, .86)), -Y, Z), c=.02 if hi else 0); h.box((.66, 1.12, .12), F_(V((0, -R_+.03, .86)), -Y, Z), c=.03 if hi else 0); [h.lathe([(0, -.08), (.024, -.08), (.024, .08), (0, .08)], V((.38, -R_-.06, z)), Z, sg(12)) for z in (.46, .86, 1.26)]; h.tube([V((-.22, -R_-.09, .74)), V((-.22, -R_-.14, .74)), V((-.22, -R_-.14, .98)), V((-.22, -R_-.09, .98))], .012, kk, 'rail'); [h.tube([V((x, -R_-.09, z)), V((x+.16, -R_-.10, z-.03))], .012, kk, 'rail') for x in (-.30,) for z in (.45, 1.30)]
    # --- what lifts: the curved mantlet shut at either end, its slots' collars, the four guns' jackets
    M = lambda x, s, z: T0+V((x, s, z)); RM = .66; W = NW-.022; n_ = 16 if hi else 6; A = [math.radians(lerp(-32, 24, i/n_)) for i in range(n_+1)]; loft(g, [[M(x, RM*math.cos(a), RM*math.sin(a)) for a in A]+[M(x, .05, .12), M(x, .05, -.10)] for x in (-W, W)]); [g.tube([M(e*(W-.01), RM*math.cos(a), RM*math.sin(a)) for a in A], .012, kk) for e in (-1, 1)]; g.lathe([(0, -W), (.10, -W), (.10, W), (0, W)], T0, X, sg(22)); bars = []
    if hi: [g.rivets([M(x, RM*math.cos(a), RM*math.sin(a)) for x in (-W+.05, W-.05)], V((0, math.cos(a), math.sin(a))), .11, .010) for a in (A[1], A[-2])]
    for i, (x, dz) in enumerate(zip(GX, DZ)):
        o = T0+V((x, 0, dz)); Le = L if dz == 0 else LI; s0 = math.sqrt(RM*RM-dz*dz)-.02; g.lathe([(.040, s0-.06), (.092, s0-.06), (.092, s0+.05), (.080, s0+.065), (.080, s0+.30), (.066, s0+.33), (.040, s0+.33)], o, Y, sg(24)); hi and bolts(g, o+Y*(s0+.052), Y, .084, 8, .007, .006)
        b = Part('Barrel_Recoil_0%d' % (i+1), o); bars.append(b); m = Le-.98
        b.lathe([(0, s0+.10), (.050, s0+.10), (.050, m-.10), (.058, m-.09), (.058, m), (.044, m+.02), (.036, m+.04)], o, Y, sg(24), 'paint'); b.lathe([(.036, m+.03), (.030, Le-.34), (.038, Le-.335), (.038, Le-.28), (.032, Le-.27), (.068, Le-.03), (.068, Le), (.056, Le), (.0185, Le-.24)], o, Y, sg(22), 'gun'); b.lathe([(.0185, Le-.24), (.018, Le-.36), (0, Le-.36)], o, Y, sg(14), 'bore')
    h.dome = base.dome = 4
    return dict(apart=1, parts=[base, h, g]+bars, spec=SPEC, trunnion=T0, muzzles=[T0+V((x, L if dz == 0 else LI, dz)) for x, dz in zip(GX, DZ)], soot=(LI-.34, L-.01))
