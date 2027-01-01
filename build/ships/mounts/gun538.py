"""5-inch/38 twin mount in its enclosed gun house, as American cruisers, carriers and battleships carried it (Marks 28 and 32): every
plate's corner off the dimensioned outline in Ordnance Pamphlet 1112, the rivets, hoods and dogs off John Roberts' drawing, the Bureau of
Ordnance's picture of the house from behind and a photograph aboard USS Valley Forge. The outside only: behind the plates there is nothing but
the round shields the guns stick out of."""
from mountkit import *
import mountkit as U
from bofors import bolt, bolts, cub, drum, pipe, hbar, X, Y, Z
from gunhouse127 import grab
I = .0254; W, R = 90.5*I, 108.5*I; ZB, ZT = 18.75*I, 143.5*I; T = .05
FK, FT, RB = (78.5*I, 63.2*I), (41.82*I, 126.8*I), (-41.95*I, ZT)            # side view: the knuckle over the upright front, the top of the raked face, where the roof goes level
SPEC = dict(name='5-inch/38 twin, enclosed (Mark 32)', category='DP / secondary', caliber_mm=127, bore_length_m=4.826, barrel_count=2, spacing=84*I, trunnion=(0, 17.5*I, 95*I), muzzle=174.5*I, recoil=15*I, elev=(-15, 85), traverse=(-180, 180),
            view=1.0, centre=(0, .55, 1.95), ortho=10.6, side=(0, .95, .25), hero=(-8.2, 10.6, 5.2), hero2=(8.4, 9.6, 5.6), rear=(-7.4, -9.6, 5.4), show=12, check_elev=True, clear_r=0, gap=.004, mz=1.5)
S = SPEC; T0 = V(S['trunnion']); GX = 42*I; SW = 8.5*I; RD = .848
def arcp(a, z, r=R): return V((r*math.sin(a), -r*math.cos(a), z))
A1 = math.asin(W/R)
def slot_pt(ang):
    """Where the line from the trunnions at that lift meets the raked face (before) or the sloping roof (after)."""
    d = V((0, math.cos(ang), math.sin(ang))); best = None
    for (y0, z0), (y1, z1) in ((FK, FT), (FT, RB)):
        e = V((0, y1-y0, z1-z0)); n = V((0, e.z, -e.y)).normalized(); k = (V((0, y0, z0))-V((0, T0.y, T0.z))).dot(n)/max(1e-6, d.dot(n))
        p = V((0, T0.y, T0.z))+d*k
        if -.001 <= (p-V((0, y0, z0))).dot(e)/e.length_squared <= 1.001 and k > 0: best = p
    return best
def rows(h, a, b, n, step=.15, r=.0135, off=()):
    h.rivets([V(a), V(b)], n, step, r)
def holds(h, p, n, up, w=.20): grab(h, frame(p, n, up), w, .055, .0095, 5)
def dog(h, p, n, d):
    """One of the lever clips that hold a watertight door."""
    n = V(n).normalized(); d = V(d).normalized(); h.lathe([(.020, 0), (.020, .022), (.013, .024), (.013, .046), (0, .048)], p, n, 8); h.bar([V(p)+n*.024-d*.03, V(p)+n*.030+d*.085], n, .022, .012)
def oval(w, z, k): return [((w/2)*math.cos(a), (z/2-w/2)*(1 if math.sin(a) >= 0 else -1)+(w/2)*math.sin(a)) for a in [2*pi*(i+.5)/k for i in range(k)]]
def door(h, F, w=.66, ht=1.25, hinge=1):
    """An oval door on frame F (x across, y up, z out): coaming, lid, six dogs, two hinges."""
    hi = not U.LOD; k = 28 if hi else 12; O = [F @ V((x, y, 0)) for x, y in oval(w, ht, k)]; n = F.to_3x3() @ Z
    h.plate([p+n*.030 for p in O], n, .040); h.tube([p+n*.030 for p in O], .011, 5 if hi else 3, closed=True) if hi else None; L = [F @ V((x, y, .040)) for x, y in oval(w-.10, ht-.10, k)]; h.plate(L, n, .014)
    if hi:
        for x, y in ((-hinge*(w/2-.03), .32), (-hinge*(w/2-.03), 0), (-hinge*(w/2-.03), -.32), (0, ht/2-.03), (0, -ht/2+.03)): dog(h, F @ V((x, y, .030)), n, F.to_3x3() @ V((hinge if y in (.32, 0, -.32) else 0, 0 if y in (.32, 0, -.32) else (-1 if y > 0 else 1), 0)))
        for y in (.26, -.26): h.box((.13, .06, .022), F @ Matrix.Translation(V((hinge*(w/2+.005), y, .012))), c=.005); h.lathe([(.0, -.045), (.016, -.045), (.016, .045), (0, .045)], F @ V((hinge*(w/2+.045), y, .034)), F.to_3x3() @ Y, 8)
        holds(h, F @ V((0, .12, .040)), n, F.to_3x3() @ X, .16)
def hood(h, q, y, z):
    """A sight hood on the side: the flanged egg-shaped trunk, its slanted window ahead, the two shutters swung open."""
    hi = not U.LOD; x0 = q*W; k = 22 if hi else 10; prof = []
    for i in range(k): a = 2*pi*i/k; prof.append((.30*math.cos(a)*(1 if math.cos(a) < 0 else .80), .27*math.sin(a)*(1.0 if math.sin(a) > 0 else .86)))
    b = lambda s, x, dy=0: [V((x0+q*x, y+u*s+dy, z+v*s)) for u, v in prof]
    h.plate(b(1.16, .022), (q, 0, 0), .026); hi and [h.rivet(p, (q, 0, 0), .011) for p in b(1.09, .022)[::1]]
    r = [b(1, .015), b(1, .22), b(.985, .30, -.01), b(.90, .365, -.03), b(.70, .395, -.06)]; vs = [p for l in r for p in l]; h.add(vs, [(j*k+i, j*k+(i+1) % k, j*k+k+(i+1) % k, j*k+k+i) for j in range(4) for i in range(k)]+[tuple(4*k+i for i in range(k)), tuple(range(k))[::-1]])
    # the window's box at the front of it, slanted back, dark inside, with a wiper; the shutters hinge out ahead of it
    yf = y+.215; c = [V((x0+q*x, yf+dy, z+dz)) for x, dy, dz in ((.045, .075, -.155), (.335, .045, -.155), (.335, -.005, .150), (.045, .025, .150))]; n = (c[1]-c[0]).cross(c[3]-c[0]).normalized(); n = n if n.y > 0 else -n; ins = [p+(sum(c, V())/4-p).normalized()*.030 for p in c]
    bk = [p-V((0, .16, 0)) for p in c]; h.add(c+bk, [(i, (i+1) % 4, 4+(i+1) % 4, 4+i) for i in range(4)]); h.plate(c, n, .012, holes=[ins]); h.plate([p-n*.030 for p in c], n, .004, 'dark'); g = [p-n*.018 for p in ins]; h.plate(g, n, .004, 'glass')
    for i, j, e in ((0, 3, -1), (1, 2, 1)):
        a, d = c[i], c[j]; o = V((q*e, .62, 0)).normalized()*.15; h.plate([a+n*.004, a+n*.004+o, d+n*.004+o, d+n*.004], o.cross(d-a).normalized(), .010); hi and [h.lathe([(0, -.022), (.010, -.022), (.010, .022), (0, .022)], a.lerp(d, t)+n*.006, d-a, 6) for t in (.2, .8)]
    h.bar([V((x0+q*.03, y+.27, z-.29)), V((x0+q*.33, y+.20, z-.235))], (0, 0, -1), .16, .012)
def build():
    base = Part('Base_Static'); h = Part('Housing_Static'); g = Part('Elev_Group', T0); hi = not U.LOD; sg = U.sg; bars = []
    # --- the stand: deck ring, webs, roller path, all in the shadow of the house
    n = 56 if hi else 24; r1 = 76*I; base.lathe([(r1-.24, 0), (r1+.03, 0), (r1+.03, .024), (r1+.02, .032), (r1-.20, .034)], (0, 0, 0), Z, n); base.lathe([(r1-.13, .030), (r1-.17, .30)], (0, 0, 0), Z, n, 'dark'); base.lathe([(r1-.24, .29), (r1-.02, .29), (r1-.02, .325), (r1-.05, .332), (r1-.05, .352), (r1-.08, .358), (r1-.08, .392), (r1-.24, .392), (r1-.24, .29)], (0, 0, 0), Z, n)
    m = 32 if hi else 12
    for k in range(m):
        a = 2*pi*(k+.5)/m; d = V((math.cos(a), math.sin(a), 0)); t = V((-d.y, d.x, 0)); base.plate([d*(r1-.18)+t*.011+Z*.028, d*(r1+.01)+t*.011+Z*.028, d*(r1-.03)+t*.011+Z*.294, d*(r1-.18)+t*.011+Z*.294], t, .022)
        if hi: e = a+pi/m; d = V((math.cos(e), math.sin(e), 0)); bolt(base, d*(r1-.030)+Z*.028, Z, .021, .022)
    # --- the floor of the house and the lip that runs round under it
    m = 26 if hi else 10; AR = [lerp(-A1, A1, i/m) for i in range(m+1)]; yf = 78.5*I
    fl = [V((W+.03, yf+.03, 0)), V((-W-.03, yf+.03, 0))]+[arcp(a, 0, R+.03 if abs(a) < A1-.001 else R+.035) for a in AR]; zf = ZB+.012; h.plate([p+Z*(ZB-.003) for p in fl], Z, .042); h.lathe([(0, .398), (r1-.035, .398), (r1-.035, ZB-.03), (0, ZB-.03)], (0, 0, 0), Z, n)
    # --- the plates: sides, upright front, raked face and sloping roof (each let in for the two guns), level roof, the round back
    side = [(yf, ZB), FK, FT, RB, (-R*math.cos(A1), ZT), (-R*math.cos(A1), ZB)]
    for q in (-1, 1): h.plate([V((q*W, y, z)) for y, z in side], (q, 0, 0), T)
    wi = W-T-.0005; s0, s1 = slot_pt(math.radians(-23.5)), slot_pt(math.radians(97)); u = V((0, FT[0]-FK[0], FT[1]-FK[1])).normalized(); nf = V((0, u.z, -u.y)); v = V((0, RB[0]-FT[0], RB[1]-FT[1])).normalized(); nr = V((0, v.z, -v.y)); K, P, Q = V((0, *FK)), V((0, *FT)), V((0, *RB)); x_ = lambda p, x: V((x, p.y, p.z))
    h.plate([V((x, yf, z)) for x, z in ((-wi, ZB), (wi, ZB), (wi, FK[1]), (-wi, FK[1]))], Y, T)
    h.plate([x_(K, -wi), x_(K, wi), x_(P, wi)]+[x_(p, q*GX+e*SW) for q in (1, -1) for p, e in ((P, 1), (s0, 1), (s0, -1), (P, -1))]+[x_(P, -wi)], nf, T); h.plate([x_(Q, wi), x_(Q, -wi), x_(P, -wi)]+[x_(p, q*GX+e*SW) for q in (-1, 1) for p, e in ((P, -1), (s1, -1), (s1, 1), (P, 1))]+[x_(P, wi)], nr, T)
    Ri = R-T-.0005; Ai = math.asin(min(.999, wi/Ri)); h.plate([x_(Q, -wi), x_(Q, wi)]+[arcp(lerp(Ai, -Ai, i/m), ZT, Ri) for i in range(m+1)], Z, T)
    vs = [arcp(a, z, r) for r in (R, R-T) for z in (ZB, ZT) for a in AR]; k = m+1; ix = lambda ri, zi, i: (ri*2+zi)*k+i; h.add(vs, [(ix(0, 0, i), ix(0, 0, i+1), ix(0, 1, i+1), ix(0, 1, i)) for i in range(m)]+[(ix(1, 0, i+1), ix(1, 0, i), ix(1, 1, i), ix(1, 1, i+1)) for i in range(m)]+[(ix(0, 1, i), ix(0, 1, i+1), ix(1, 1, i+1), ix(1, 1, i)) for i in range(m)]+[(ix(0, 0, i+1), ix(0, 0, i), ix(1, 0, i), ix(1, 0, i+1)) for i in range(m)]+[(ix(0, 0, 0), ix(0, 1, 0), ix(1, 1, 0), ix(1, 0, 0)), (ix(0, 0, m), ix(1, 0, m), ix(1, 1, m), ix(0, 1, m))])
    # --- the frames round the gun slots, standing a little off the plates, and the stiffener down each side of them
    for q in (-1, 1):
        for e in (-1, 1):
            x = q*GX+e*(SW+.030); h.bar([x_(s0, x)-u*.05, x_(P, x)-u*.004], nf, .052, .016); h.bar([x_(P, x)+v*.004, x_(s1, x)+v*.05], nr, .052, .016)
            if hi: rows(h, x_(s0, x)+nf*.016, x_(P, x)-u*.04+nf*.016, nf, .085, .010); rows(h, x_(P, x)+v*.04+nr*.016, x_(s1, x)+nr*.016, nr, .085, .010)
        h.bar([x_(s0, q*GX-SW-.004)-u*.026, x_(s0, q*GX+SW+.004)-u*.026], nf, .050, .016); h.bar([x_(s1, q*GX-SW-.004)+v*.026, x_(s1, q*GX+SW+.004)+v*.026], nr, .050, .016)
        # what closes the slot behind the gun: the cheeks of a pocket, dark
        for e in (-1, 1): x = q*GX+e*(SW+.004); c = V((x, T0.y, T0.z)); L = [c+V((0, math.cos(a)*.60, math.sin(a)*.60)) for a in [math.radians(lerp(100, -30, i/8)) for i in range(9)]]; O = [x_(s0, x)-nf*T-u*.02, x_(P, x)-(nf+nr).normalized()*T*1.03, x_(s1, x)-nr*T+v*.02]; h.plate(O+L, (-e, 0, 0), .006, 'dark')
    # --- rivets along every seam
    if hi:
        o = .055
        for q in (-1, 1):
            x = q*W; n_ = (q, 0, 0); c = V((x, 0, sum(z for _, z in side)/6)); c.y = sum(y for y, _ in side)/6; L = [V((x, y, z)) for y, z in side]; s = 1 if (L[1]-L[0]).cross(L[2]-L[1]).x*q > 0 else -1
            for i in range(6):
                a, b = L[i], L[(i+1) % 6]; d = (b-a).normalized(); inn = V(n_).cross(d)*s*1; inn = inn if inn.dot(c-a) > 0 else -inn; h.rivets([a+d*.07+inn*o, b-d*.07+inn*o], n_, .15, .0135)
            for y in (RB[0]+.05, RB[0]-.05): rows(h, (x, y, ZB+.08), (x, y, ZT-.08), n_)
        for z in (ZB+o, FK[1]-o): rows(h, (-wi, yf, z), (wi, yf, z), Y)
        for x0, x1 in ((-wi+.03, -GX-SW-.09), (-GX+SW+.09, GX-SW-.09), (GX+SW+.09, wi-.03)):
            for p, w_, n_ in ((K, u*o, nf), (P, -u*o, nf), (P, v*o, nr), (Q, -v*o, nr)): rows(h, x_(p, x0)+w_, x_(p, x1)+w_, n_)
        for e in (-1, 1): rows(h, x_(K, e*(wi-.02))+u*.1, x_(P, e*(wi-.02))-u*.1, nf); rows(h, x_(P, e*(wi-.02))+v*.1, x_(Q, e*(wi-.02))-v*.1, nr); rows(h, x_(P, e*.045)+v*.1, x_(Q, e*.045)-v*.1, nr)
        rows(h, x_(Q, -wi+.05)-Y*o, x_(Q, wi-.05)-Y*o, Z); h.rivets([arcp(lerp(-Ai+.03, Ai-.03, i/m), ZT, R-.09) for i in range(m+1)], Z, .15, .0135)
        for z in (ZB+o, ZT-o): h.rivets([arcp(lerp(-A1+.03, A1-.03, i/m), z) for i in range(m+1)], lambda p: V((p.x, p.y, 0)), .15, .0135)
        for a in (-.40, -.36, .36, .40, -A1+.035, A1-.035): rows(h, arcp(a, ZB+.08), arcp(a, ZT-.08), (math.sin(a), -math.cos(a), 0))
        # the blocks of six bolts where the plates are made fast to the frames, low down
        for x in (-1.75, -.62, .62, 1.75): [bolt(h, (x+a, yf, ZB+.14+.085*b), Y, .016, .012) for a in (-.045, .045) for b in range(3)]
        for q in (-1, 1): [bolt(h, (q*W, y+a, ZB+.14+.085*b), (q, 0, 0), .016, .012) for y in (1.55, .35, -.85) for a in (-.045, .045) for b in range(3)]
        for a0 in (-.72, -.20, .20, .72): [bolt(h, arcp(a0+a, ZB+.14+.085*b), (math.sin(a0+a), -math.cos(a0+a), 0), .016, .012) for a in (-.016, .016) for b in range(3)]
    # --- the port hoods: pointer's and trainer's ahead on either side, the checker's behind the port one
    hood(h, -1, 46.5*I, 102.6*I); hood(h, -1, 13.5*I, 114.7*I); hood(h, 1, 46.5*I, 102.6*I)
    # --- doors: the two oval ones on the round back, a bolted plate low on each side, the spent cases' flaps, the hatch behind the captain's hood
    for q in (-1, 1):
        a = q*.62; door(h, frame(arcp(a, 78*I, R-.022), (math.sin(a), -math.cos(a), 0)), hinge=-q)
        L = [V((q*W, y, z)) for y, z in ((1.52, .78), (1.52, 1.36), (1.40, 1.66), (.92, 1.80), (.92, .78))]; h.plate([p+V((q*.012, 0, 0)) for p in L], (q, 0, 0), .014); hi and h.rivets([p+V((q*.012, 0, 0))+(sum(L, V())/5-p).normalized()*.04 for p in L], (q, 0, 0), .085, .010, closed=True); hi and holds(h, V((q*(W+.012), 1.12, 1.62)), (q, 0, 0), Y, .14)
        a = q*.27; F = frame(arcp(a, 36.5*I, R), (math.sin(a), -math.cos(a), 0)); h.box((.27, .50, .030), F, c=.008); h.box((.21, .40, .022), F @ Matrix.Translation(V((0, -.01, .030))), c=.006); hi and h.lathe([(0, -.13), (.014, -.13), (.014, .13), (0, .13)], F @ V((0, .225, .040)), F.to_3x3() @ X, 8); hi and [bolt(h, F @ V((e*.118, y, .030)), F.to_3x3() @ Z, .010, .008) for e in (-1, 1) for y in (-.2, -.07, .07, .2)]
    # the ladder up the starboard side, the rungs up the back
    for y in (-.42, -.82) if False else (): pass
    L0 = [V((W+.075, y, 0)) for y in (-.62, -.98)]
    for p in L0: h.bar([p+Z*.62, p+Z*(ZT-.12), p+Z*(ZT+.02)-X*.10], (1, 0, 0) if True else Z, .036, .010, 'rail'); [cub(h, p+V((-.078, -.018, z)), p+V((.0, .018, z+.03)), c=.003) for z in (.75, 1.55, 2.35, 3.15)]
    for k in range(9 if hi else 6): z = lerp(.80, ZT-.20, k/(8 if hi else 5)); h.tube([L0[0]+Z*z+X*.005, L0[1]+Z*z+X*.005], .0105, 6 if hi else 3, 'rail')
    for k in range(8 if hi else 4): z = lerp(.72, ZT-.35, k/(7 if hi else 3)); holds(h, arcp(0, z), (0, -1, 0), Z, .32)
    # hand holds, as the photograph has them scattered on front and sides
    if hi:
        for x, z in ((-1.95, .72), (-1.0, .72), (.0, .72), (1.0, .72), (1.95, .72)): holds(h, V((x, yf, z+.42)), Y, Z, .20)
        for x, s in ((-1.85, .18), (0, .18), (1.85, .18), (-1.85, .72), (1.85, .72)): holds(h, x_(K.lerp(P, s), x), nf, u, .20)
        for q in (-1, 1): [holds(h, V((q*W, y, z)), (q, 0, 0), Z, .20) for y, z in ((1.25, .70), (.45, .92), (.30, 1.72), (-.25, 2.35), (-.25, 1.35))]
        for a in (-.98, -.12, .98): holds(h, arcp(a, 3.25), (math.sin(a), -math.cos(a), 0), Z, .20)
    # --- on the roof: the captain's blast hood with its ribs, open ahead, his ring and post sight, a hatch, lifting eyes, vents
    yc = -100*I; hw = 17*I; zr = ZT; dp = 13*I; k = 12 if hi else 6; sec = lambda y, s=1.0: [V((-hw*s, y, zr)), V((-hw*s, y, zr+.36*s))]+[V((-hw*s*math.cos(a), y, zr+.36*s+.36*s*math.sin(a))) for a in [pi*i/k for i in range(1, k)]]+[V((hw*s, y, zr+.36*s)), V((hw*s, y, zr))]
    ou, i_ = sec(yc+dp), sec(yc+dp, .93); bk = sec(yc-dp*.62); bi = sec(yc-dp*.55, .93); n = len(ou); vs = ou+bk+i_+bi; h.add(vs, [(i, i+1, n+i+1, n+i) for i in range(n-1)]+[(2*n+i+1, 2*n+i, 3*n+i, 3*n+i+1) for i in range(n-1)]+[(i+1, i, 2*n+i, 2*n+i+1) for i in range(n-1)]+[tuple(range(n, 2*n)), tuple(range(3*n, 4*n))[::-1]])
    for y in (yc+dp-.03, yc+.06, yc-.12): q_ = sec(y, 1.0); h.bar(q_, lambda i, q_=q_: q_[i]-V((0, q_[i].y, zr+.25)), .030, .022)
    h.plate([p+V((0, 0, .0)) for p in (V((-hw*.86, yc-dp*.50, zr+.012)), V((hw*.86, yc-dp*.50, zr+.012)), V((hw*.86, yc+dp*.8, zr+.012)), V((-hw*.86, yc+dp*.8, zr+.012)))], Z, .012, 'dark'); ps = V((0, yc+dp+.24, zr)); h.lathe([(0, 0), (.07, 0), (.07, .012), (.025, .018), (.022, .30), (.034, .305), (.034, .335), (0, .335)], ps, Z, sg(12)); h.tube([ps+V((0, -.16, .32)), ps+V((0, .22, .32))], .012, 6, 'gun'); c = ps+V((0, .20, .42)); ng = 18 if hi else 8
    for r_ in (.085, .045) if hi else (.085,): h.tube([c+V((r_*math.cos(t), 0, r_*math.sin(t))) for t in [2*pi*i/ng for i in range(ng)]], .0045, 4 if hi else 3, 'gun', closed=True)
    for a in (0, pi/2): d = V((math.cos(a), 0, math.sin(a))); h.tube([c-d*(.10 if a else .085), c+d*.085], .003, 3, 'gun')
    h.tube([ps+V((0, -.15, .32)), ps+V((0, -.15, .41))], .006, 5, 'gun'); h.lathe([(0, .01), (.016, .01), (.016, -.01), (0, -.01)], ps+V((0, -.15, .42)), Y, 8, 'dark')
    for x, y in ((-1.45, -1.55), (1.45, -1.55)): h.lathe([(.11, 0), (.11, .05), (.16, .055), (.17, .085), (.13, .115), (0, .125)], (x, y, ZT), Z, sg(18)); bolts(h, (x, y, ZT), Z, .15, 8, .010, .010)
    for x, y in ((-1.75, -1.18), (1.75, -1.18), (-.95, -2.2), (.95, -2.2)): F = Matrix.Translation(V((x, y, ZT))); h.box((.12, .07, .014), F, c=.004); h.tube([V((x, y, ZT+.06))+V((.038*math.cos(t), 0, .042*math.sin(t))) for t in [2*pi*i/10 for i in range(10)]], .011, 5 if hi else 3, closed=True)
    for q in (-1, 1): p = x_(P.lerp(Q, .55), q*1.72); h.lathe([(.05, 0), (.05, .05), (.085, .055), (.085, .075), (.05, .10), (0, .105)], p, nr, sg(12))
    # --- what lifts: the round shield in each slot, the collar the barrel runs in; and the barrels
    for q, t in ((-1, 'L'), (1, 'R')):
        o = T0+V((q*GX, 0, 0)); w = SW-.006; k = 30 if hi else 14; AN = [math.radians(lerp(-108, 113, i/k)) for i in range(k+1)]; P1 = [V((0, RD*math.cos(a), RD*math.sin(a))) for a in AN]; P0 = [p*.80 for p in P1]; g.plate([o+p+X*w for p in P1+P0[::-1]], X, 2*w)
        if hi:                                                 # the straps bolted across it
            for a in (-60, -30, 30, 60, 88): a = math.radians(a); d = V((0, math.cos(a), math.sin(a))); [bolt(g, o+d*RD+X*x, d, .011, .009) for x in (-.17, -.06, .06, .17)] if abs(a) > .3 else None
        g.lathe([(.205, .80), (.205, .872), (.195, .885), (.176, .90), (.172, 1.235), (.166, 1.25), (.150, 1.25), (.150, .80)], o, Y, sg(26), 'gun'); hi and bolts(g, o+Y*.880, Y, .188, 12, .010, .010, mat='gun')
        b = Part('Barrel_Recoil_'+t, o); bars.append(b); mz = S['muzzle']
        b.lathe([(0, .55), (.146, .55), (.146, 1.872), (.142, 1.880), (.131, 1.884), (.1015, 4.19), (.1045, 4.196), (.1045, mz-.012), (.0985, mz), (.066, mz), (.0635, mz-.004), (.0635, mz-.02)], o, Y, sg(28), 'gun'); b.lathe([(.0635, mz-.02), (.0625, mz-.55), (0, mz-.55)], o, Y, sg(20), 'bore')
        if hi: b.lathe([(.1462, 1.52), (.1485, 1.524), (.1485, 1.536), (.1462, 1.54)], o, Y, 24, 'gun'); [bolt(b, o+V((math.cos(a)*.103, mz-.07, math.sin(a)*.103)), (math.cos(a), 0, math.sin(a)), .008, .006, 'gun') for a in (pi/2, 0, pi)]
    return dict(apart=1, parts=[base, h, g]+bars, spec=S, trunnion=T0, muzzles=[T0+V((q*GX, S['muzzle'], 0)) for q in (-1, 1)], soot=(4.0, 4.45))
