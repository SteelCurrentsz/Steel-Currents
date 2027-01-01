"""Triple 25 mm Type 96 in the round blast shield: a riveted drum, its front cut away over a sill, shutters each side of three hooped slots.
Outside only. Proportions off the side view of the kit picture (width 233, height 87, sill 30), taken as 4.7 m across."""
from mountkit import *
import mountkit as U
from gunhouse127 import port, grab, cap, chain, post
SPEC = dict(name='IJN 25 mm Type 96 triple, blast shield', category='Light AA', caliber_mm=25, bore_length_m=1.5, barrel_count=3, spacing=.29, trunnion=(0, .10, 1.02), muzzle=1.78, recoil=.10, elev=(-8, 85), traverse=(-180, 180),
            clear_r=1.13, view=.76, centre=(0, 0, .95), ortho=6.2, hero=(-6.2, 10.2, 5.2), hero2=(6.6, 8.8, 5.6), rear=(-6.6, -8.0, 5.0), mz=.42, gap=.003)
S = SPEC; T0 = V(S['trunnion']); R, W, Rd, ZR, ZS = 1.0, .47, 2.34, 1.78, .60
PROF = [(1.16, ZS), (1.15, .80), (1.115, 1.05), (1.04, 1.28), (.92, 1.48), (.74, 1.64), (.5, 1.745), (.2, ZR)]
front = [V((0, p.x, p.y)) for p in [V((*q, 0)) for q in spline([(a, b, 0) for a, b in PROF], 2)]]
def fp(s):
    """Point and normal at s along the shoulder's front, from the sill up."""
    d = 0
    for a, b in zip(front, front[1:]):
        l = (b-a).length
        if d+l >= s or b is front[-1]: t = (b-a).normalized(); return a+t*(s-d), V((0, t.z, -t.y))
        d += l
def wall_r(z): return Rd-.05*(z/ZR)
def body():
    p = Part('b'); r = wall_r(1.45); p.lathe([(0, .02), (Rd, .02), (r, 1.45), (r-.035, 1.58), (r-.12, 1.69), (r-.25, 1.75), (r-.42, ZR), (0, ZR)], (0, 0, 0), (0, 0, 1), U.sg(56)); b = new_mesh('body', p.v, p.f); fix_normals(b)
    ln = [(4, ZS-.03), (Rd, ZS-.03), (1.16, ZS)]+[(f.y, f.z) for f in front[1:]]+[(.0, ZR+.05)]; c = ln+[(.0, 4), (4, 4)]; m = len(c); cut = new_mesh('cut', [(x, y, z) for x in (-4, 4) for y, z in c], [tuple(range(m)), tuple(range(m, 2*m))[::-1]]+[(k, m+k, m+(k+1) % m, (k+1) % m) for k in range(m)]); fix_normals(cut)
    o, k = [bpy.data.objects.new(x.name, x) for x in (b, cut)]; [bpy.context.collection.objects.link(x) for x in (o, k)]; md = o.modifiers.new('b', 'BOOLEAN'); md.operation = 'DIFFERENCE'; md.object = k; md.solver = 'EXACT'
    dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); [bpy.data.objects.remove(x) for x in (o, k)]
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.normal.z < -.9], context='FACES'); bmesh.ops.dissolve_limit(bm, angle_limit=math.radians(1), verts=bm.verts, edges=bm.edges); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=.004); bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4]); bm.to_mesh(me); bm.free(); return me
def dp(x, a, r=R): return T0+V((x, r*math.cos(a), r*math.sin(a)))
def build():
    base = Part('Base_Static'); h = Part('Housing_Static'); el = Part('Elev_Group', T0); xs3 = [('L', -S['spacing']), ('C', 0), ('R', S['spacing'])]; bars = [Part('Barrel_Recoil_'+n, T0+V((x, 0, 0))) for n, x in xs3]
    base.lathe([(2.46, 0), (2.46, .03), (2.42, .04), (2.1, .04)], (0, 0, 0), (0, 0, 1), U.sg(56), 'hoop')
    h.lathe([(2.385, .035), (2.395, .04), (2.395, .10), (2.375, .11), (2.335, .115)] if not U.LOD else [(2.39, .035), (2.335, .115)], (0, 0, 0), (0, 0, 1), U.sg(56), 'hoop')
    me = body(); h.mesh_in(me); polar = lambda a, r, z: V((r*math.cos(a), r*math.sin(a), z)); az = lambda a: V((math.cos(a), math.sin(a), 0))
    opening = lambda p: abs(p.x) < 1.36 and p.y > .1
    sharp_rivets(h, me, 20, .05, .105, .0155, lambda e, p, n: p.z > .2 and not (opening(p) and n.z < .7) and not (abs(p.x) < 1.36 and .05 < p.y < 1.25))
    # rows round the wall and up it
    for z, r in ((.07, 2.395), (.17, None), (.48, None), (1.0, None), (1.42, None)):
        n = 118
        for k in range(n):
            a = 2*pi*(k+.5*(z == .17))/n; rr = r or wall_r(z); y = rr*math.sin(a)
            if z > ZS and y > 1.02: continue
            if z > ZS and abs((math.degrees(a)-222+180) % 360-180) < 11: continue
            h.rivet(polar(a, rr, z), az(a), .0145)
    for deg in (158, 192, 262, 300, 340, 20):
        a = math.radians(deg)
        for k in range(12): z = .2+.108*k; (h.rivet(polar(a, wall_r(z), z), az(a), .0145) if not (z > ZS and wall_r(z)*math.sin(a) > 1.0) else None)
    # shutters each side, slat by slat, sunk in a frame of angle
    FL = sum((b-a).length for a, b in zip(front, front[1:])); slat = .046 if not U.LOD else .13; X0, X1 = W+.05, 1.28
    for q in (-1, 1):
        xa, xb = sorted((q*X0, q*X1)); s = .03
        while s+slat < FL-.30: p, nn = fp(s); e, _ = fp(s+slat); c = (p+e)/2+nn*.026; h.add([(xa, p.y, p.z), (xb, p.y, p.z), (xb, c.y, c.z), (xa, c.y, c.z), (xb, e.y, e.z), (xa, e.y, e.z)], [(1, 0, 3, 2), (2, 3, 5, 4)], 'slat'); s += slat
        Q = [fp((FL-.26)*k/(14 if not U.LOD else 6)) for k in range(15 if not U.LOD else 7)]
        for x, w_, hh in ((q*X1, .05, .085), (q*(X1+.07), .04, .05), (q*(X0+.0), .035, .055), (q*(X0+X1)/2, .03, .045)): h.bar([(x, p.y, p.z) for p, _ in Q], lambda i: Q[i][1], w_, hh)
        for k in range(12): p, nn = fp(.08+.115*k); h.rivet((q*(X1+.14), p.y, p.z), nn, .0145)
        p, nn = fp(FL-.26); h.bar([(xa-.02, p.y, p.z), (xb+.02, p.y, p.z)], nn, .06, .085); h.bar([(xa-.02, p.y-.07, p.z+.025), (xb+.02, p.y-.07, p.z+.025)], (0, 0, 1), .05, .05)
        h.bar([(xa, 1.19, ZS-.01), (xb, 1.19, ZS-.01)], (0, 0, 1), .07, .03)
    # the casing between them and its three slots
    N = 24 if not U.LOD else 12; a0, a1 = math.radians(-26), math.radians(138); hw = .118
    for k in range(N):
        a, b = lerp(a0, a1, k/N), lerp(a0, a1, (k+1)/N); h.add([dp(-W, a), dp(W, a), dp(W, b), dp(-W, b)], [(0, 1, 2, 3)]); [h.add([(q*W, T0.y, T0.z), dp(q*W, a), dp(q*W, b)], [(0, 1, 2) if q > 0 else (2, 1, 0)]) for q in (-1, 1)]
    for _, cx in xs3:
        sa, sb = math.radians(-24), math.radians(104); n_ = 18 if not U.LOD else 8; e = lambda ac, s: [(cx-s*hw*math.cos(t), ac+s*.09*math.sin(t)) for t in ([pi*k/5 for k in range(1, 5)] if not U.LOD else [pi/2])]
        L_ = [(cx-hw, lerp(sa+.06, sb-.09, k/n_)) for k in range(n_+1)]; loop = L_+e(sb-.09, 1)+[(2*cx-x, a) for x, a in L_[::-1]]; m = len(loop); th = .014; inn = lambda x, a: (cx+(x-cx)*(1-th/hw), a)
        rr = lambda a: R+.085+(.10*max(0, (-a-.05)/.35) if a < -.05 else 0)                 # the flanges flare to a toe at the sill
        out, top = [dp(x, a, R-.01) for x, a in loop], [dp(x, a, rr(a)) for x, a in loop]; it, ib = [dp(*inn(x, a), rr(a)) for x, a in loop], [dp(*inn(x, a), R-.01) for x, a in loop]
        h.add(out+top+it+ib, [f for k in range(m-1) for j in [k+1] for f in ((k, j, m+j, m+k), (m+k, m+j, 2*m+j, 2*m+k), (2*m+k, 2*m+j, 3*m+j, 3*m+k))])
        for deg in ((-2, 22, 46, 70) if not U.LOD else ()): a = math.radians(deg); h.bar([dp(cx-hw+.014, a, R-.003), dp(cx+hw-.014, a, R-.003)], dp(0, a)-T0, .022, .010)
    for q in (-1, 1): [h.rivet(dp(q*(W-.018), lerp(-.35, 1.9, k/24)), dp(0, lerp(-.35, 1.9, k/24))-T0, .010) for k in range(25)]
    # the sill: its lap plate before the guns, and tread bars
    h.box((1.15, .34, .02), frame((0, 1.98, ZS-.02), (0, 0, 1), (0, 1, 0)), c=.008); [h.rivet((lerp(-.52, .52, k/9), y, ZS), (0, 0, 1), .0135) for k in range(10) for y in (1.85, 2.11)]
    # roof: two ventilators, a sight hood, seams
    for x, y, r in ((-.95, -.72, .17), (.62, -1.02, .19)): cap(h, (x, y, ZR+.01), r)
    for P in ([(-1.78, -.32), (1.78, -.32)], [(0, -.75), (0, -1.82)]): h.bar([V((x, y, ZR-.001)) for x, y in P], (0, 0, 1), .05, .008); [h.rivet(p+V((dx, dy, .001)), (0, 0, 1), .0135) for p in resample([V((x, y, ZR-.001)) for x, y in P], .115) for dx, dy in (((0, -.05), (0, .05)) if P[0][1] == P[1][1] else ((-.05, 0), (.05, 0)))]
    # the door in the port quarter behind, framed, on two hinges; the slot low in the back
    a = math.radians(222); F = frame(polar(a, wall_r(.9)-.035, .30), az(a)+V((0, 0, .03))); h.box((.72, 1.12, .06), F @ Matrix.Translation((0, .52, 0)), c=.03); h.box((.58, .98, .025), F @ Matrix.Translation((0, .52, .06)), c=.02)
    [h.box((.12, .05, .03), F @ Matrix.Translation((-.30, z, .075))) for z in (.18, .86)]; [h.tube([F @ V((x0, z, .08)), F @ V((x0, z, .12)), F @ V((x0-.12, z, .12))], .011, 5, 'rail') for x0 in (.23,) for z in (.24, .54, .84)]
    [h.rivet(F @ V((sx*.33, .06+.115*k, .06)), F.col[2].xyz, .012) for sx in (-1, 1) for k in range(9)]; h.bar([F @ V((-.42, 1.12, .05)), F @ V((.42, 1.12, .05))], F.col[2].xyz, .03, .07)
    a = math.radians(272); F = frame(polar(a, wall_r(.32)-.01, .32), az(a)); h.box((.34, .16, .04), F, c=.015); h.box((.24, .07, .006), F @ Matrix.Translation((0, 0, .04)), 'glass')
    for deg in (166, 14): a = math.radians(deg); port(h, polar(a, wall_r(1.2)-.004, 1.2), az(a), .085, 14 if not U.LOD else 8)
    # life line round the roof on its stanchions, and the chains before the opening
    A = [math.radians(d) for d in range(171, 372, 18)]; rp = [polar(a, 1.84, ZR) for a in A]
    for p in rp: post(h, p.x, p.y, ZR-.022, ZR+.27, .015)
    h.tube([p+V((0, 0, .25)) for p in resample(rp, n=24 if not U.LOD else 12)], .011, 5 if not U.LOD else 3, 'rail')
    fr = [V((-.62, 2.12, ZS-.02)), V((.62, 2.12, ZS-.02))]
    for p in fr: post(h, p.x, p.y, p.z, p.z+.43, .018)
    for u, s_ in ((.41, .95), (.20, .62)):
        chain(h, fr[0]+V((0, 0, u)), fr[1]+V((0, 0, u)), .035, .0065)
        for q, f in zip((-1, 1), fr): p, nn = fp(s_); chain(h, f+V((0, 0, u)), (q*(X1+.16), p.y+.01, p.z), .05, .0065)
    for q in (-1, 1): p, nn = fp(1.18); grab(h, frame((q*1.62, p.y, p.z), nn), .26, .07, .011); p, nn = fp(.62); grab(h, frame((q*1.62, p.y, p.z), nn), .26, .07, .011)
    # what lifts: a short curved plate with a boot for each barrel; the ribbed barrel and its flash cone
    for (n, cx), b in zip(xs3, bars):
        P = [math.radians(d) for d in (-9, -4.5, 0, 4.5, 9)]; el.add([dp(cx+s_*(hw-.02), a, R+.016) for a in P for s_ in (-1, 1)]+[dp(cx+s_*(hw-.02), a, R) for a in (P[0], P[-1]) for s_ in (-1, 1)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(4)]+[(1, 0, 10, 11), (8, 9, 13, 12)])
        o = V((cx, T0.y, T0.z)); el.lathe([(.088, R), (.088, R+.03), (.074, R+.036), (.066, R+.06), (.070, R+.075), (.058, R+.095), (.044, R+.10)] if not U.LOD else [(.088, R), (.07, R+.05), (.044, R+.1)], o, (0, 1, 0), U.sg(14), 'canvas'); [el.rivet(o+V((.080*math.cos(t), R+.031, .080*math.sin(t))), (0, 1, 0), .007) for t in [2*pi*(k+.5)/8 for k in range(8)]]
        m = S['muzzle']; rib = [(r, 1.08+.026*k+d) for k in range(7) for r, d in ((.040, 0), (.040, .013), (.031, .016))] if not U.LOD else []
        b.lathe([(0, .85), (.034, .85), (.034, 1.07)]+rib+[(.031, 1.29), (.027, 1.42), (.0225, m-.17), (.026, m-.155), (.0275, m-.12), (.0275, m-.10), (.047, m), (.043, m), (.0145, m-.09)], o, (0, 1, 0), U.sg(12), 'gun'); b.lathe([(.0145, m-.09), (.0125, m-.18), (0, m-.18)], o, (0, 1, 0), U.sg(12), 'bore')
    return dict(fold=1, parts=[base, h, el]+bars, spec=S, trunnion=T0, muzzles=[T0+V((cx, S['muzzle'], 0)) for _, cx in xs3], soot=(1.5, 1.78))
