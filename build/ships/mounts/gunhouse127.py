"""Twin 12.7 cm Type 89 in the closed smoke hood carriers gave the mounts down-wind of their funnel (A1 Mod 2).
Outside only. Measured off the side view Samantha sent: 5.6 mm a pixel, from 4.1 m trunnion to muzzle."""
from mountkit import *
import mountkit as U
SPEC = dict(name='IJN 12.7 cm Type 89 twin, smoke hood (A1 Mod 2)', category='Secondary / DP mount', caliber_mm=127, bore_length_m=5.08, barrel_count=2, spacing=.68,
            trunnion=(0, -.27, 1.24), muzzle=4.10, recoil=.45, elev=(-2, 90), traverse=(-150, 150), drum_r=1.90, drum_w=.80, rim=3.37, clear_r=2.12)
S = SPEC; T0 = V(S['trunnion']); R, W = S['drum_r'], S['drum_w']
PROF = [(3.7, .27), (3.2, .34), (2.6, .43), (2.0, .53), (1.6, .63), (1.32, .78), (1.12, .98), (.95, 1.22), (.80, 1.48), (.62, 1.75), (.38, 1.98), (.08, 2.17), (-.25, 2.29), (-.6, 2.34)]   # the front, from the rim up over the cheeks
front = [V((0, p.x, p.y)) for p in [V((*q, 0)) for q in spline([(a, b, 0) for a, b in PROF], 2)]]
def skirt(z): return 3.32-.13*(z-.17)
def on_front(s):
    """Point and outward normal at distance s along the front, measured from the top."""
    P = front[::-1]; d = 0
    for a, b in zip(P, P[1:]):
        l = (b-a).length
        if d+l >= s or b is P[-1]: t = (b-a).normalized(); return a+t*(s-d), V((0, -t.z, t.y))*(1 if -t.z >= 0 else -1) if False else V((0, -t.z, t.y))
        d += l
def nfix(n): return n if n.z >= 0 else -n
A1, A2 = .50, .56; az2 = math.radians(41)
PL = []                                     # flat side plates: (point, normal)
for q in (-1, 1):
    PL.append((V((q*3.28, -.1, .47)), V((q, -.03, A1)).normalized())); PL.append((V((q*3.29*math.cos(az2), -3.29*math.sin(az2), .37)), V((q*math.cos(az2), -math.sin(az2), A2)).normalized()))
def body():
    p = Part('b'); p.lathe([(0, .1), (skirt(.1), .1), (skirt(1.3), 1.3), (skirt(2.6), 2.6), (0, 2.6)], (0, 0, 0), (0, 0, 1), U.sg(64)); b = new_mesh('body', p.v, p.f); fix_normals(b)
    ln = [(f.y, f.z) for f in front]+[(-2.34, 2.34), (-3.14, 1.24), (-3.8, 1.18)]; n = len(ln); c = ln+[(-3.8, 4), (3.7, 4)]; m = len(c)
    vs = [(x, y, z) for x in (-4, 4) for y, z in c]; cut = new_mesh('cut', vs, [tuple(range(m)), tuple(range(m, 2*m))[::-1]]+[(k, m+k, m+(k+1) % m, (k+1) % m) for k in range(m)]); fix_normals(cut)
    o, k = [bpy.data.objects.new(x.name, x) for x in (b, cut)]; [bpy.context.collection.objects.link(x) for x in (o, k)]; md = o.modifiers.new('b', 'BOOLEAN'); md.operation = 'DIFFERENCE'; md.object = k; md.solver = 'EXACT'
    dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); [bpy.data.objects.remove(x) for x in (o, k)]
    bm = bmesh.new(); bm.from_mesh(me)
    for co, no in PL:
        bmesh.ops.bisect_plane(bm, geom=bm.verts[:]+bm.edges[:]+bm.faces[:], plane_co=co, plane_no=no, clear_outer=True, dist=1e-5); bmesh.ops.holes_fill(bm, edges=[e for e in bm.edges if e.is_boundary], sides=0)
    bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.normal.z < -.9], context='FACES'); bmesh.ops.dissolve_limit(bm, angle_limit=math.radians(1.2), verts=bm.verts, edges=bm.edges); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=.004)
    bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4]); bm.normal_update(); bm.to_mesh(me); bm.free(); return me
def drum_pt(x, a, r=R): return T0+V((x, r*math.cos(a), r*math.sin(a)))
def arc(x, a0, a1, n, r=R): return [drum_pt(x, lerp(a0, a1, k/n), r) for k in range(n+1)]
def port(h, p, n, r=.15, seg=None):
    """A round port: bolted ring, its lip, the dark glass set back."""
    seg = seg or U.sg(16); p, n = V(p), V(n).normalized(); h.lathe([(r+.055, -.01), (r+.055, .022), (r+.012, .03), (r+.008, .05), (r-.018, .05), (r-.022, .004)] if not U.LOD else [(r+.05, 0), (r+.01, .05), (r-.02, .05), (r-.022, .004)], p, n, seg); h.lathe([(r-.022, .004), (0, .004)], p, n, seg, 'glass')
    F = frame(p, n); [h.rivet(F @ V(((r+.036)*math.cos(2*pi*(k+.5)/10), (r+.036)*math.sin(2*pi*(k+.5)/10), .026)), n, .013) for k in range(10)]
def grab(h, F, w=.3, d=.09, r=.014, n=5): h.tube([F @ V(v) for v in ((-w/2, 0, -.01), (-w/2, 0, d), (w/2, 0, d), (w/2, 0, -.01))], r, 3, 'rail', cap=False) if U.LOD else h.tube([F @ V(v) for v in ((-w/2, 0, -.01), (-w/2, 0, d*.8), (-w/2+.03, 0, d), (w/2-.03, 0, d), (w/2, 0, d*.8), (w/2, 0, -.01))], r, n, 'rail')
def side_at(i, y, z):
    """The point on flat side plate i at a given y and height."""
    co, n = PL[i]; return V((co.x-((y-co.y)*n.y+(z-co.z)*n.z)/n.x, y, z)), n
def cap(h, p, r=.2): h.lathe([(r*.72, -.03), (r*.72, .07), (r, .085), (r*1.02, .115), (r*.86, .135), (r*.8, .12), (0, .15)] if not U.LOD else [(r*.72, 0), (r*.72, .07), (r, .085), (r*.86, .135), (0, .15)], p, (0, 0, 1), U.sg(16))
def chain(h, a, b, sag, r=.0095):
    """A hanging chain, link by link: long flat rings turned a quarter each time."""
    a, b = V(a), V(b); L = (b-a).length; n = max(3, round(L/.115))
    if U.LOD: h.tube([a.lerp(b, k/3)-V((0, 0, sag*4*(k/3)*(1-k/3))) for k in range(4)], .016, 3, 'rail', cap=False); return
    P = [a.lerp(b, k/n)-V((0, 0, sag*4*(k/n)*(1-k/n))) for k in range(n+1)]
    for k, (u, v) in enumerate(zip(P, P[1:])):
        t = (v-u).normalized(); s = t.cross(V((0, 0, 1))).normalized(); w = t.cross(s); s, w = (s, w) if k % 2 else (w, s); m = (u+v)/2; hl, hw = .073, .024
        h.tube([m+t*hl*x+s*hw*y for x, y in ((-1, 0), (-.55, 1), (.55, 1), (1, 0), (.55, -1), (-.55, -1))], r, 3, 'rail', closed=True)
def build():
    base = Part('Base_Static'); h = Part('Housing_Static'); el = Part('Elev_Group', T0); bars = [Part('Barrel_Recoil_'+n, T0+V((x*S['spacing']/2, 0, 0))) for n, x in (('L', -1), ('R', 1))]
    # the fixed ring on deck, and the hood's own riveted foot
    base.lathe([(3.46, 0), (3.46, .035), (3.40, .05), (3.0, .05)], (0, 0, 0), (0, 0, 1), U.sg(64), 'hoop')
    h.lathe([(3.36, .045), (3.385, .05), (3.385, .10), (3.355, .108), (3.355, .165), (3.318, .175)] if not U.LOD else [(3.37, .05), (3.318, .175)], (0, 0, 0), (0, 0, 1), U.sg(64), 'hoop')
    for z, r, st in ((.076, 3.385, .15), (.138, 3.355, .15)): n = round(2*pi*r/st); [h.rivet((r*math.cos(a), r*math.sin(a), z), (math.cos(a), math.sin(a), 0), .017) for a in [2*pi*(k+(z > .1)*.5)/n for k in range(n)]]
    me = body(); h.mesh_in(me)
    in_drum = lambda p, m=.0: abs(p.x) < W+.06+m and (V((0, p.y, p.z))-V((0, T0.y, T0.z))).length < R+.05+m
    sh = lambda p: -W-.98 < p.x < -W and p.y > -.6 and p.y < 1.75 and p.z > .5
    sharp_rivets(h, me, 14, .06, .125, .023, lambda e, p, n: p.z > .3 and not in_drum(p) and not sh(p))
    # the row where skirt and apron lap, all round the front
    n = 40
    for k in range(n+1):
        a = lerp(math.radians(38), math.radians(142), k/n); z = .5; r = 3.2
        for _ in range(6): r = skirt(z); z = next((lerp(q.z, p.z, (r*math.sin(a)-q.y)/((p.y-q.y) or 1)) for p, q in zip(front, front[1:]) if q.y <= r*math.sin(a) <= p.y), z)
        if z < 1.0: h.rivet((r*math.cos(a), r*math.sin(a), z-.06), (math.cos(a), math.sin(a), 0), .018)
    fp = lambda s: (on_front(s)[0], nfix(on_front(s)[1])); FL = sum((b-a).length for a, b in zip(front, front[1:]))
    # rows down the cheeks and over the apron
    for x, s0, s1 in ((2.02, .3, 2.75), (W+.62, .1, 2.3), (1.05, 3.05, 4.75), (-1.05, 3.4, 4.75), (0, 3.6, 5.0)):
        for k in range(int((s1-s0)/.14)):
            p, nn = fp(s0+.14*k); q = V((x, p.y, p.z))
            if not in_drum(q) and (q.x**2+q.y**2)**.5 < skirt(q.z)-.05 and q.x < side_at(2, q.y, q.z)[0].x-.05: h.rivet(q, nn, .018)
    # the drum: its round face, its two flat walls with ribs, rivets round both edges
    a0, a1 = math.radians(-24), math.radians(172); N = 32 if not U.LOD else 16
    slots = [(-S['spacing']/2, .205), (S['spacing']/2, .205)]; xs = [-W, slots[0][0]-.205, slots[0][0]+.205, slots[1][0]-.205, slots[1][0]+.205, W]; sa, sb = math.radians(-17), math.radians(101)
    ang = sorted(set([round(lerp(a0, a1, k/N), 5) for k in range(N+1)]+[round(sa, 5), round(sb, 5)])); ang = [a for i, a in enumerate(ang) if i == 0 or a-ang[i-1] > .012 or a in (round(sa, 5), round(sb, 5))]
    for i, (u, v) in enumerate(zip(xs, xs[1:])):
        for a, b in zip(ang, ang[1:]):
            h.add([drum_pt(u, a), drum_pt(v, a), drum_pt(v, b), drum_pt(u, b)], [(0, 1, 2, 3)])
    for q in (-1, 1):
        for a, b in zip(ang, ang[1:]): f = [(q*W, T0.y, T0.z), drum_pt(q*W, a), drum_pt(q*W, b)]; h.add(f, [(0, 1, 2) if q > 0 else (2, 1, 0)])
        h.bar(arc(q*(W-.0), a0, a1, N, R-.006), lambda i: drum_pt(0, lerp(a0, a1, i/N))-T0, .05, .022)
        for x, rr, nn, st in ((q*(W-.075), R, None, .125), (q*W, R-.075, (q, 0, 0), .125)):
            m = round((a1-a0)*R/st)
            for k in range(m+1): a = lerp(a0, a1, k/m); p = drum_pt(x, a, rr); (h.rivet(p, nn or (p-V((x, T0.y, T0.z))), .018) if p.z > .62 or p.y > 1.2 else None)
        for deg in (12, 40, 68, 90, 108, 124, 138):                    # stiffeners on the wall, wide at the root like gussets
            a = math.radians(deg); d = V((0, math.cos(a), math.sin(a))); t = V((0, -math.sin(a), math.cos(a))); c = V((q*W, T0.y, T0.z)); r0 = .98 if deg < 100 else 1.0
            P = [c+d*r0, c+d*(R-.03), c+d*(R-.03)+V((q*.045, 0, 0)), c+d*(r0+.02)+V((q*.17, 0, 0))]; h.plate(P, t, .018)
            for k in range(5): h.rivet(c+d*lerp(r0+.15, R-.14, k/4)+t*.035, (q, 0, 0), .014)
    for x in (0,): [h.rivet(p, p-T0, .017) for p in arc(x, a0+.08, a1-.6, 34)]
    # the raised frame round each slot: two tall flanges joined by round ends; inside it the lapped shutters
    for cx, hw in slots:
        n_ = 26 if not U.LOD else 12; L_ = [(cx-hw, a) for a in [lerp(sa+.09, sb-.09, k/n_) for k in range(n_+1)]]; e = lambda ac, s: [(cx-s*hw*math.cos(t), ac+s*.09*math.sin(t)) for t in ([pi*k/6 for k in range(1, 6)] if not U.LOD else [pi/4, 3*pi/4])]
        loop = L_+e(sb-.09, 1)+[(2*cx-x, a) for x, a in L_[::-1]]+e(sa+.09, -1); m = len(loop); out = [drum_pt(x, a, R-.01) for x, a in loop]; top = [drum_pt(x, a, R+.105) for x, a in loop]; th = .02
        inn = lambda x, a: (cx+(x-cx)*(1-th/hw), a); it = [drum_pt(*inn(x, a), R+.105) for x, a in loop]; ib = [drum_pt(*inn(x, a), R-.01) for x, a in loop]
        h.add(out+top+it+ib, [f for k in range(m) for j in [(k+1) % m] for f in ((k, j, m+j, m+k), (m+k, m+j, 2*m+j, 2*m+k), (2*m+k, 2*m+j, 3*m+j, 3*m+k))])
        for deg in ((-6, 16, 38, 60, 82) if not U.LOD else ()): a = math.radians(deg); h.bar([drum_pt(cx-hw+.02, a, R-.004), drum_pt(cx+hw-.02, a, R-.004)], drum_pt(0, a)-T0, .03, .014)
    # the roller shutter to port of the guns, slat by slat, in its three guide straps, and its riveted edges
    x0, x1 = -W-.92, -W-.02; s = .42; slat = .062 if not U.LOD else .155
    while s < 2.95:
        p, nn = fp(s); q, n2 = fp(s+slat); c = (p+q)/2+nn*(.036 if not U.LOD else .03)
        h.add([(x0, p.y, p.z), (x1, p.y, p.z), (x1, c.y, c.z), (x0, c.y, c.z), (x1, q.y, q.z), (x0, q.y, q.z)], [(1, 0, 3, 2), (2, 3, 5, 4)], 'slat'); s += slat
    for x in (x0, (x0+x1)/2, x1-.03): Q = [fp(.36+(.13 if not U.LOD else .325)*k) for k in range(21 if not U.LOD else 9)]; h.bar([(x, p.y, p.z) for p, _ in Q], lambda i: Q[i][1], .05, .062)
    for k in range(19): p, nn = fp(.45+.135*k); h.rivet((x0-.07, p.y, p.z), nn, .018)
    # the ladder up the starboard cheek
    lx = (W+.13, W+.53); Q = [fp(.38+.155*k) for k in range(19)]
    for x in lx: h.bar([(x, Q[0][0].y, Q[0][0].z)]+[V((x, p.y, p.z))+nn*.10 for p, nn in Q[::3 if U.LOD else 1]]+[(x, Q[-1][0].y, Q[-1][0].z)], lambda i: (1, 0, 0), .055, .016, 'rail')
    for k in range(1, 19, 2): p, nn = Q[k]; c = p+nn*.10; h.tube([(lx[0], c.y, c.z), (lx[1], c.y, c.z)], .013, 5 if not U.LOD else 3, 'rail', cap=False)
    # ports and grabs in the side plates
    for i, q in ((0, -1), (2, 1)):
        p, nn = side_at(i, .25, 1.16); port(h, p, nn)
        for y, z in ((-.2, 1.82), (-.2, 1.42)): p, nn = side_at(i, y, z); grab(h, frame(p, nn), .34)
        for y in (-1.36, -2.40): p, nn = side_at(i+1, y, 1.16); port(h, p, nn)
    # the lookout's box on the port shoulder: a framed side with its three-cornered light, a frame round its open top
    X = -2.30; A, B, C = V((X, -.74, 2.32)), V((X, -1.92, 2.32)), V((X, -1.92, 1.08)); g = (A+B+C)/3
    def rnd(tri, cut=.12):
        o = []
        for i, p in enumerate(tri): a, b = tri[i-1], tri[(i+1) % 3]; o += [p+(a-p).normalized()*cut, p+((a-p).normalized()+(b-p).normalized())*cut*.30, p+(b-p).normalized()*cut]
        return o
    h.plate([A, B, C], (-1, 0, 0), .03, holes=[rnd([g+(p-g)*.60 for p in (A, B, C)])])
    top = [V((X, -.74, 2.34)), V((X, -1.92, 2.34)), V((-1.62, -1.92, 2.34)), V((-2.12, -.74, 2.34))]
    for a, b in ((0, 1), (1, 2), (0, 3)): h.bar([top[a], top[b]], (0, 0, 1), .06, .045)
    h.bar([(-1.98, -1.35, 2.34), (X, -1.35, 2.34)], (0, 0, 1), .05, .04); h.bar([B+V((.02, 0, 0)), C+V((.02, 0, -.05))], (-1, 0, 0), .07, .03); bp = side_at(1, -1.92, 2.2)[0]
    h.plate([(X, -1.92, 2.34), (-1.62, -1.92, 2.34), (-2.17, -1.92, 1.12), (X, -1.92, 1.08)], (0, -1, 0), .025, holes=[[(X+.09, -1.92, 2.22), (-1.80, -1.92, 2.22), (-2.05, -1.92, 1.62), (X+.09, -1.92, 1.62)]]); [h.rivet((X-.0, lerp(-.85, -1.86, k/8), 2.29), (-1, 0, 0), .013) for k in range(9)]
    # capped ventilators on the roof, irons up the back slope
    for x, y in ((1.22, -1.0), (1.55, -.42), (-1.05, -1.62)): cap(h, (x, y, 2.34), .2)
    bs = V((0, -.8, -1.1)).normalized(); bn = V((0, -1.1, .8)).normalized()
    for x in (-.5,):
        for t in (.22, .62, 1.02): grab(h, frame(V((x, -2.34, 2.34))+bs*t, bn), .36, .11)
    # doors in the wall behind, their straps and hinges, louvres between
    for x in (-1.15, 1.15):
        y = -math.sqrt(skirt(.7)**2-x*x)-.02; a = math.atan2(x, -y); F = frame((x, y-.0, .22), (math.sin(a), -math.cos(a), .13)); h.box((.62, .92, .05), F @ Matrix.Translation((0, .47, 0)), c=.03)
        [h.box((.1, .05, .03), F @ Matrix.Translation((-.34, z, .03))) for z in (.18, .76)]; [h.tube([F @ V((.24, z, .05)), F @ V((.24, z, .085)), F @ V((.1, z, .085))], .012, 5, 'rail') for z in (.3, .64)]
    for k in range(5): F = frame((0, -skirt(.7)-.0, .36+.13*k), (0, -1, .13)); h.box((.8, .05, .03), F, 'slat')
    # rails: pipe round the back of the roof, chain down the starboard cheek and round the rim
    rp = [V(p) for p in ((2.02, -.42, 0), (2.08, -.95, 0), (1.86, -1.55, 0), (1.35, -2.02, 0), (.7, -2.22, 0), (0, -2.27, 0), (-.7, -2.25, 0), (-1.42, -2.12, 0))]; rail = [V((math.copysign(min(abs(p.x), abs(side_at(3 if p.y < -.6 else 2, p.y, 2.34)[0].x)-.09), p.x), max(p.y, -2.25), 0)) for p in spline(rp, 3)]
    for z, r in ((3.0, .021), (2.69, .017)): h.tube([V((p.x, p.y, z)) for p in rail[::3 if U.LOD else 1]], r, 6 if not U.LOD else 3, 'rail')
    for i in (0, 4, 8, 11, 14, 17, 21): p = rail[i]; post(h, p.x, p.y, 2.33, 3.02)
    st = []
    for deg in (22, 38, 54, 72, 90, 101, 108, 120, 134, 148, 160):
        a = math.radians(deg); r = 3.12; x, y = r*math.cos(a), r*math.sin(a); z = next((lerp(q.z, p.z, (y-q.y)/((p.y-q.y) or 1)) for p, q in zip(front, front[1:]) if q.y <= y <= p.y), .4)
        for i in ((2,) if x > 0 else (0,)):
            sx = side_at(i, y, z)[0].x; 
            if abs(x) > abs(sx)-.06: x = math.copysign(abs(sx)-.06, x)
        st.append((x, y, z))
    for x, y, z in st: post(h, x, y, z-.02, z+.56)
    mid = (2.08, .42, 1.93); post(h, *mid[:2], mid[2]-.02, mid[2]+.66); pts = [(2.02, -.42, 2.33)]+[mid]+st
    for a, b in zip(pts, pts[1:]):
        if abs(a[0]-b[0]) < .65 and a[1] > 2.9 and b[1] > 2.9 and pts.index(a) == 7: continue                         # the way in
        for u in (.54, .29): L = (V(b)-V(a)).length; chain(h, (a[0], a[1], a[2]+u), (b[0], b[1], b[2]+u), .05*L)
    a = st[-1]; p, nn = fp(1.25); 
    for u, s_ in ((.54, 1.25), (.29, 1.75)): p, _ = fp(s_); chain(h, (a[0], a[1], a[2]+u), (-W-1.02, p.y+.03, p.z+.02), .06)
    # the low rail before the guns
    gr = [fp(FL-1.58)[0]+V((x, 0, 0)) for x in (-.55, 1.05)]; u = V((0, 0, .17)); h.tube([gr[0]-u*.2, gr[0]+u*.8, gr[0]+u+V((.05, 0, 0)), gr[1]+u-V((.05, 0, 0)), gr[1]+u*.8, gr[1]-u*.2], .018, 6, 'rail'); [h.tube([gr[0].lerp(gr[1], t)-u*.2, gr[0].lerp(gr[1], t)+u], .012, 5, 'rail') for t in (.33, .67)]
    # what lifts: the moving shutter plates, a collar on each; then each barrel on its own slide
    for (cx, hw), b in zip(slots, bars):
        P = [math.radians(d) for d in (-9, -6, -3, 0, 3, 6, 9)]; el.add([T0+V((cx+s_*(hw-.028), (R+.022)*math.cos(a), (R+.022)*math.sin(a))) for a in P for s_ in (-1, 1)]+[T0+V((cx+s_*(hw-.028), (R)*math.cos(a), (R)*math.sin(a))) for a in (P[0], P[-1]) for s_ in (-1, 1)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(len(P)-1)]+[(1, 0, 14, 15), (12, 13, 17, 16)])
        o = V((cx, T0.y, T0.z)); el.lathe([(.165, R+.0), (.165, R+.045), (.155, R+.055), (.140, R+.06), (.140, R+.135), (.133, R+.15), (.122, R+.15)] if not U.LOD else [(.16, R), (.14, R+.06), (.122, R+.15)], o, (0, 1, 0), U.sg(18))
        [el.rivet(o+V((.151*math.cos(t), R+.056, .151*math.sin(t))), (0, 1, 0), .009) for t in [2*pi*(k+.5)/10 for k in range(10)]]
        m = S['muzzle']; b.lathe([(0, 1.25), (.125, 1.25), (.125, 2.42), (.119, 2.50), (.106, 3.3), (.0965, m-.24), (.0975, m-.2), (.1085, m-.13), (.110, m-.035), (.106, m), (.0665, m), (.0635, m-.02)], o, (0, 1, 0), U.sg(18), 'gun'); b.lathe([(.0635, m-.02), (.0635, m-.42), (0, m-.42)], o, (0, 1, 0), U.sg(18), 'bore')
    return dict(fold=1, parts=[base, h, el]+bars, spec=S, trunnion=T0, muzzles=[T0+V((cx, S['muzzle'], 0)) for cx, _ in slots])
def post(h, x, y, z0, z1, r=.024):
    h.tube([(x, y, z0), (x, y, z1)], r, 6 if not U.LOD else 3, 'rail', cap=not U.LOD)
    if U.LOD: return
    h.lathe([(.05, 0), (.045, .03), (.028, .035)], (x, y, z0+.02), (0, 0, 1), 8, 'rail'); h.lathe([(0, -.03), (.032, -.015), (.032, .015), (0, .03)], (x, y, z1-.0), (0, 0, 1), 6, 'rail')
