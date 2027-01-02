"""25 mm four-gun mounting, BL-120 (4M-120), designed for the Stalingrad and the battleships after her: laid out as the owner's two pictures of it have it, from ahead and from astern; its size over all is the plan's in the drawings of the
Stalingrad, and its guns, their sprung sleeves and mouths, are those of the 2M-3 mounting of the same gun, off a photograph.
A tub of armour plate leaning outward, flat before with a wide slot for the guns and two bent horns either side of each layer's port, high in its flanks, rounded and open behind; two pairs of guns one over the other, a fan of rounds
in to each upper gun from the ready box at its side, a ring sight for each layer. The outside only."""
from smallguns import *
from sovturret import *
GX = (-.25, .25, -.25, .25); GZ = (.17, .17, -.17, -.17); YT, ZT = .06, 1.14; L = 1.95; FL = .16
SPEC = dict(name='25 mm four-gun mounting, BL-120', category='Light AA', caliber_mm=25, bore_length_m=2.0, barrel_count=4, spacing=.50, trunnion=(0, YT, ZT), muzzle=L, recoil=.10, elev=(-5, 85), traverse=(-180, 180),
            view=1.15, centre=(0, .35, 1.0), ortho=8, side=(0, .4, 1.1), hero=(-2.3, 4.7, 4.05), hero2=(3.6, 4.6, 3.0), rear=(1.65, -5.5, 4.95), show=14, check_elev=True, clear_r=0, gap=.005, mz=1.6)
def lean_(z): return lerp(.92, 1.0, (z-FL)/1.45)
def P3(x, y, z): k = lean_(z); return V((x*k, y*k, z))
def skin(h, rows, t=.026, mat='paint', wrap=False, inn=None):
    """A bent sheet: rows of points, each the same count; thickened toward `inn` (the mounting's axis unless said)."""
    m = len(rows[0]); n = len(rows); inn = inn or (lambda p: V((-p.x, -p.y, 0)).normalized()); O = [p for r in rows for p in r]; I = [p+inn(p)*t for p in O]; N = n*m; F = []
    for j in range(n-1):
        for i in range(m-1): a = j*m+i; F += [(a, a+1, a+m+1, a+m), (N+a, N+a+m, N+a+m+1, N+a+1)]
    for i in range(m-1): F += [(i, N+i, N+i+1, i+1), ((n-1)*m+i, (n-1)*m+i+1, N+(n-1)*m+i+1, N+(n-1)*m+i)]
    for j in range(n-1): F += [(j*m, (j+1)*m, N+(j+1)*m, N+j*m), (j*m+m-1, N+j*m+m-1, N+(j+1)*m+m-1, (j+1)*m+m-1)]
    h.add(O+I, F, mat)
def build():
    hi, T0, base, h, c, g = start(SPEC); sg = U.sg; kk = 6 if hi else 3; A_ = 9 if hi else 4
    base.lathe([(.4, 0), (1.00, 0), (1.00, .035), (.93, .045), (.93, .09), (.89, .10), (.89, .12), (.4, .12)], (0, 0, 0), Z, sg(72)); hi and bolts(base, (0, 0, .035), Z, .965, 36, .012, .011)
    # the tub: her plan at the height of a man's chest, half of it; flat before, a corner, the flank, the round of her stern to the opening
    YF = 1.06; arc = [(1.12*math.cos(a), -.32-.96*math.sin(a)) for a in [lerp(0, 1.16, i/A_) for i in range(A_+1)]]; plan = [(0, YF), (.37, YF), (.86, YF), (1.12, .74), (1.12, .12)]+arc; n = len(plan)
    full = plan+[(-x, y) for x, y in reversed(plan[1:])]; lo = [P3(x, y, FL) for x, y in full]; bd = [P3(x, y, .46) for x, y in full]
    h.add([p+Z*.0 for p in lo]+[p+Z*.03 for p in lo], [tuple(range(len(lo)))[::-1], tuple(range(len(lo), 2*len(lo)))]+[(i, (i+1) % len(lo), len(lo)+(i+1) % len(lo), len(lo)+i) for i in range(len(lo))], 'paint'); h.plate([V((p.x*.95, p.y*.95, FL+.031)) for p in lo], Z, .004, 'tread') if hi else None
    h.tube([p*1.0+V((p.x, p.y, 0)).normalized()*.012+Z*.03 for p in lo], .020, kk, closed=True)                                     # the bead round her foot
    i0 = len(plan); R_ = [(x, y) for x, y in full]; rg = [(-x, y) for x, y in reversed(plan[1:])]+plan; skin(h, [[P3(x, y, z) for x, y in rg] for z in (FL+.02, .46)]); e0 = plan[-1]; skin(h, [[P3(x, e0[1], z) for x in (e0[0], -e0[0])] for z in (FL+.02, .25)])      # the low belt, ahead under the slot; astern only a sill
    for q in (-1, 1):
        S = lambda x, y, z: (lambda p: V((q*p.x, p.y, p.z)))(P3(x, y, z)); rn = lambda p: V((-p.x, -p.y, 0)).normalized()
        W = lambda pts, zt: skin(h, [[S(x, y, lerp(.46, z, f)) for (x, y), z in zip(pts, zt)] for f in (0, .5, 1)])
        skin(h, [[S(x, YF, z) for x in (.37, .86)] for z in (.46, 1.10)]); skin(h, [[S(.86, YF, z), S(1.12, .74, z)] for z in (.46, 1.10)])       # the breast plate and her corner
        back = lambda z: YF-(z-1.10)*.42
        for a, b, d in ((.37, .575, .0), (.715, .86, .02)):                                                                            # the horns either side of the layer's port: up, then bent aft
            skin(h, [[S(x, YF, 1.10) for x in (a, b)], [S(x, YF, 1.28) for x in (a, b)], [S(x, YF, 1.28)+V((0, -.17, .30)) for x in (a+.015, b)], [S(x, YF, 1.28)+V((0, -.185, .34)) for x in (a+.03, b-.02)]], .024, inn=lambda p: -Y)
        skin(h, [[S(.86, YF, 1.10), S(1.12, .74, 1.10)], [S(.86, YF, 1.28), S(1.12, .74, 1.34)], [S(.86, YF, 1.28)+V((0, -.17, .30)), S(1.12, .66, 1.58)]], .024)
        W([(1.12, .74), (1.12, .60), (1.12, .12), (1.12, -.32)], [1.62, 1.70, 1.92, 1.92]) if 0 else skin(h, [[S(1.12, y, lerp(.46, z, f)) for y, z in ((.66, 1.58), (.52, 1.66), (.10, 1.82), (-.32, 1.82))] for f in (0, .5, 1)])      # the flank, high where the layers' heads are
        top = [1.94]+[lerp(1.72, 1.36, min(1, i/2)) for i in range(0, A_-1)]+[1.36]; e_ = [(x, y) for x, y in arc]; k_ = len(e_)-1; zt = [1.82, 1.60]+[1.38]*(k_-3)+[1.44, 1.34] if hi else [1.82, 1.5, 1.38, 1.44, 1.34]
        W(e_, zt); edge = [S(.86, YF, .46)]+[S(x, y, .46) for x, y in plan[3:]]
        h.tube([p-rn(p)*.010 for p in edge], .010, kk); E = [S(1.12, .66, 1.58), S(1.12, .52, 1.66), S(1.12, .10, 1.82), S(1.12, -.32, 1.82)]+[S(x, y, z) for (x, y), z in zip(e_[1:], zt[1:])]; skin(h, [[S(1.12, y, z) for y in (.74, .655)] for z in (.46, 1.0, 1.34)]); h.tube([p+rn(p)*.013 for p in E], .018, kk)      # the beads along her edges
        for (x, y), z in (((1.12, .12), 1.82), ((1.12, -.32), 1.82), (e_[k_//2], 1.38), (e_[-2], 1.44)): hi and h.bar([S(x, y, FL+.06)-rn(S(x, y, 1))*.006, S(x, y, .46)-rn(S(x, y, 1))*.006, S(x, y, z-.03)-rn(S(x, y, 1))*.006], rn(S(x, y, 1)).cross(Z), .05, .010)      # the butt straps
        # the door in the flank and the leaf at the stern: hinges, irons, a grab either side; the steps up her side
        o = S(1.12, -.10, 1.05); u = (S(1.12, -.10, 1.10)-S(1.12, -.10, .60)).normalized(); F = F_(o+X*q*.004, (X*q).cross(u).cross(u)*-1 if 0 else (Y.cross(u)*(1 if (Y.cross(u)).x*q > 0 else -1)), u)
        h.box((.40, 1.20, .016), F @ Matrix.Translation(V((0, .07, .004))), c=.015 if hi else 0); [h.lathe([(0, -.06), (.016, -.06), (.016, .06), (0, .06)], F @ V((-.215*q, e, .018)), u, 10 if hi else 5) for e in (-.38, .12, .62)]
        h.tube([F @ V((q*.13, .10, .012)), F @ V((q*.13, .10, .06)), F @ V((q*.03, .08, .075)), F @ V((-q*.03, .075, .075))], .012, kk, 'rail'); h.tube([F @ V((q*.13, .10, -.03)), F @ V((q*.13, .10, -.08)), F @ V((-q*.03, .08, -.085))], .012, kk, 'rail')
        for z in (.34, .62): a, b = S(1.12, .28, z), S(1.12, .52, z); h.tube([a, a+X*q*.07, b+X*q*.07, b], .012, kk, 'rail')
        m = k_-2 if hi else 2; d0, d1 = S(*e_[m], .95), S(*e_[m+1], .95); m_ = (d0+d1)/2; nb = -rn(m_); h.tube([m_+nb*.0, m_+nb*.05, m_+nb*.06+(d1-d0).normalized()*-.12], .012, kk, 'rail'); [h.tube([S(*e_[2], z)+rn(S(*e_[2], z))*-.012-Z*.06, S(*e_[2], z)+rn(S(*e_[2], z))*-.012+Z*.06], .018, kk) for z in (.45, .85, 1.2)]
        w = [S(*e_[i], 1.16)+rn(S(*e_[i], 1.16))*.05 for i in range(1, k_)]; h.tube([w[0]-rn(w[0])*.04]+w+[w[-1]-rn(w[-1])*.04], .011, kk, 'rail')     # the grab rail within her stern
        # the ready box at the gun's side, its lid, catches; the fixed half of the fan of rounds that leads in from it
        h.box((.40, .60, .99), F_(V((q*.832, .00, FL+.03)), Z, Y), c=.02 if hi else 0); h.box((.415, .62, .03), F_(V((q*.832, .00, 1.18)), Z, Y), c=.012 if hi else 0); [h.box((.02, .05, .09), F_(V((q*.630, y, 1.11)), Z, Y)) for y in (-.18, .18)]
        fan(h, q, pi*.06, pi*.300, hi); h.bar([V((q*.78, -.30, 1.15)), V((q*.78, -.40, 1.262))], X, .10, .02); h.bar([V((q*.69, -.30, 1.15)), V((q*.69, -.44, 1.262))], X, .05, .02)
        # the layer's place: seat, its drum, the drive before it with two cranks, the foot board; his ring sight on its bent arm
        h.lathe([(0, FL+.03), (.10, FL+.03), (.075, FL+.10), (.07, .55), (.11, .60), (0, .60)], (q*.72, .50, 0), Z, sg(20)); h.lathe([(0, .60), (.14, .60), (.165, .625), (.155, .645), (.09, .635), (0, .63)], (q*.72, .50, 0), Z, sg(28), 'dark')
        h.box((.16, .12, .18), F_(V((q*.70, .86, .92)), Z, Y), 'dark', c=.02 if hi else 0); h.bar([V((q*.70, .86, FL+.03)), V((q*.70, .86, .94))], Y, .07, .05); [h.lathe([(0, 0), (.055, 0), (.055, .018), (0, .018)], V((q*.70+e*.085, .84, 1.02)), X*e, sg(16), 'dark') for e in (-1, 1)]; [h.tube([V((q*.70+e*.10, .84, 1.02)), V((q*.70+e*.11, .80, 1.06*(1)+e*.03)), V((q*.70+e*.17, .80, 1.06+e*.03))], .011, kk, 'dark') for e in (-1, 1)]
        h.plate([V((q*.46, y, z)) for y, z in ((.44, FL+.03), (.78, FL+.03), (.60, 1.10), (.42, 1.42), (.34, 1.42), (.40, 1.05))], X*q, .020)      # the inner cheek by the slot, leaning aft
        h.plate([V((q*.455, y, z)) for y, z in ((-.05, FL+.03), (.40, FL+.03), (.18, 1.23), (.12, 1.28), (.00, 1.28), (-.04, 1.23))], X*q, .045); h.lathe([(0, 0), (.095, 0), (.095, .022), (.045, .032), (0, .032)], V((q*.502, YT, ZT)), X*q, sg(24)); hi and bolts(h, V((q*.524, YT, ZT)), X*q, .072, 8, .009, .008)
        o = V((q*.66, .52, 1.77)); h.tube([V((q*.475, .39, 1.40)), V((q*.52, .42, 1.50)), V((q*.56, .46, 1.485)), V((q*.62, .50, 1.53)), o-Z*.207], .013, kk, 'dark'); h.box((.05, .05, .07), F_(V((q*.475, .38, 1.36)), Z, Y), 'dark', c=.008 if hi else 0); h.box((.06, .035, .05), F_(o-Z*.235, Z, Y), 'dark', c=.008 if hi else 0)
        N_ = 32 if hi else 12; [h.tube([o+V((r*math.cos(a), 0, r*math.sin(a))) for a in [2*pi*i/N_ for i in range(N_)]], .0062, 4, 'rail', closed=True) for r in (.05, .125, .20)]; [h.tube([o+V((.006*math.cos(a), 0, .006*math.sin(a))), o+V((.20*math.cos(a), 0, .20*math.sin(a)))], .0038, 3, 'rail') for a in [pi/4*k for k in range(8)]]
        hi and h.rivets([S(x, YF, .30)+Y*.002 for x in (.06, .84)], Y, .13, .012); hi and h.rivets([S(.42, YF, .52)+Y*.002, S(.84, YF, .52)+Y*.002], Y, .10, .011); hi and h.rivets([S(.43, YF, .56)+Y*.002, S(.43, YF, 1.06)+Y*.002], Y, .10, .010); hi and h.rivets([S(1.12, .70, .30)-rn(S(1.12, .2, 1))*.002, S(1.12, -.30, .30)-rn(S(1.12, .2, 1))*.002], X*q, .13, .012)
        # the empties' chutes, down behind the breeches and out through her floor: two dark ones close together, a ribbed one outboard of each
        C = [V((q*.065, -.72, .98)), V((q*.065, -.735, .80)), V((q*.065, -.765, .58)), V((q*.065, -.72, .38)), V((q*.065, -.60, FL+.02))]; h.bar(C, X, .115, .035, 'dark') if 0 else ribbon(h, C, .115, .034, 'dark')
        C = [V((q*.25, -.60, .74)), V((q*.25, -.66, .60)), V((q*.245, -.66, .42)), V((q*.235, -.58, FL+.02))]; ribbon(h, C, .13, .026, 'rail'); hi and [h.tube([p+V((e*.045, -.016, 0)) for p in C], .006, 4, 'rail') for e in (-1, 0, 1)]
    a = P3(.47, 0, 1).x; p = [V((q*.44, -1.19*.97, .82)) for q in (-1, 1)]; h.tube([p[0], V((-.30, -1.185, .775)), V((0, -1.19, .76)), V((.30, -1.185, .775)), p[1]], .012, kk, 'rail')      # the chain across the opening
    # --- what lifts: the axle, the block between, four guns, the moving halves of the fans
    g.lathe([(0, -.402), (.055, -.402), (.055, .402), (0, .402)], T0, X, sg(20)); g.box((.36, .36, .085), F_(T0+V((0, -.02, .16)), Z, Y), 'dark', c=.015 if hi else 0); g.box((.36, .30, .07), F_(T0+V((0, -.02, -.20)), Z, Y), 'dark', c=.015 if hi else 0); [carve(g, (q*.10-.03, YT-.10, ZT-.20), (q*.10+.03, YT+.10, ZT+.18), [], 'dark', c=.006) if 0 else g.box((.06, .18, .34), F_(T0+V((q*.10, 0, -.15)), Z, Y), 'dark') for q in (-1, 1)]; bars = []
    for i, (x, z) in enumerate(zip(GX, GZ)):
        o = T0+V((x, 0, z)); q = 1 if x > 0 else -1
        g.box((.105, .56, .115), F_(o+V((0, -.16, -.055)), Z, Y), 'dark', c=.010 if hi else 0); g.box((.085, .26, .030), F_(o+V((0, -.10, .058)), Z, Y), 'dark', c=.008 if hi else 0); g.box((.075, .12, .085), F_(o+V((0, -.495, -.045)), Z, Y), 'dark', c=.012 if hi else 0); g.box((.10, .16, .018), F_(o+V((0, -.49, -.075)), Z, Y), 'dark')
        g.box((.055, .20, .15), F_(o+V((-q*.085, -.34, -.085)), Z, Y), 'dark', c=.018 if hi else 0); g.lathe([(.03, .12), (.052, .12), (.052, .26), (.03, .26)], o, Y, sg(20), 'dark')
        r = V((q*.066, 0, .052)); g.tube([o+r+Y*-.16, o+r+Y*.34], .008, kk, 'dark'); [g.box((.022, .03, .03), F_(o+V((q*.060, y, .036)), Z, Y), 'dark') for y in (-.14, .10)]; hi and [hexb(g, o+V((q*.053, y, e)), X*q, .008, .006, False) for y in (-.38, -.22, -.04, .08) for e in (-.03, .03)]
        b = Part('Barrel_Recoil_0%d' % (i+1), o); bars.append(b); k = 11 if hi else 5; sp = [p for j in range(k) for p in ((.030, .30+.32*j/k), (.041, .30+.32*(j+.25)/k), (.041, .30+.32*(j+.6)/k), (.030, .30+.32*(j+.85)/k))]
        b.lathe([(.02, .24), (.030, .24)]+sp+[(.036, .625), (.036, .645), (.02, .645)], o, Y, sg(22), 'gun'); b.lathe([(.02, .640), (.0285, .640), (.0285, .86), (.02, .86)], o, Y, sg(22), 'slat'); b.lathe([(.02, .855), (.026, .855), (.0235, L-.24), (.0285, L-.235), (.0285, L-.19), (.0255, L-.185), (.0265, L-.15), (.0335, L-.012), (.0335, L), (.025, L), (.0125, L-.05)], o, Y, sg(22), 'gun'); b.lathe([(.0125, L-.05), (.0125, L-.2), (0, L-.2)], o, Y, sg(14), 'bore')
        if z > 0: fan(g, q, pi*.330, pi*.60, hi)
        else: g.box((.10, .14, .10), F_(o+V((q*.09, -.30, -.045)), Z, Y), 'dark', c=.012 if hi else 0)
    h.dome = base.dome = 4
    return dict(apart=1, parts=[base, h, g]+bars, spec=SPEC, trunnion=T0, muzzles=[T0+V((x, L, z)) for x, z in zip(GX, GZ)], soot=(L-.25, L-.005))
def ribbon(h, C, w, t, mat):
    """A flat trough bent along the line C, w across the ship, t thick."""
    D = [(C[min(i+1, len(C)-1)]-C[max(i-1, 0)]).normalized() for i in range(len(C))]; P = [p+X*(a*w/2)+X.cross(d)*(b*t/2) for p, d in zip(C, D) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; m = len(C)
    h.add(P, [(j*4+i, j*4+(i+1) % 4, j*4+4+(i+1) % 4, j*4+4+i) for j in range(m-1) for i in range(4)]+[(3, 2, 1, 0), tuple(4*(m-1)+i for i in range(4))], mat)
CF = (.38, -.20); RI, RO = .15, .46; ZF = ZT+.17
def fan(h, q, a0, a1, hi):
    """Part of the curved tray of rounds between the ready box and an upper gun's side: a dark trough, its rounds fanned in it with their noses to the inside."""
    W = lambda r, a, z: V((q*(CF[0]+r*math.cos(a)), CF[1]-r*math.sin(a), z)); n = max(3, round((a1-a0)/(pi*.05))); A = [lerp(a0, a1, i/n) for i in range(n+1)]
    for r0, r1, z0, z1 in ((RI, RO, ZF-.050, ZF-.030), (RI, RI+.016, ZF-.050, ZF+.028), (RO-.016, RO, ZF-.050, ZF+.028)):
        P = [W(r, a, z) for a in A for r, z in ((r0, z0), (r1, z0), (r1, z1), (r0, z1))]; h.add(P, [(j*4+i, j*4+(i+1) % 4, j*4+4+(i+1) % 4, j*4+4+i) for j in range(n) for i in range(4)]+[(3, 2, 1, 0), tuple(4*n+i for i in range(4))], 'dark')
    for a in (a0, a1): h.add([W(r, a+e, z) for e in (-.010, .010) for r, z in ((RI, ZF-.05), (RO, ZF-.05), (RO, ZF+.028), (RI, ZF+.028))], [(0, 1, 2, 3), (7, 6, 5, 4)]+[(i, 4+i, 4+(i+1) % 4, (i+1) % 4) for i in range(4)], 'dark')
    k = max(3, int((a1-a0)*(RI+RO)/2/.036*(1 if hi else .5)))
    for i in range(k): a = lerp(a0, a1, (i+.5)/k); d = W(1, a, 0)-W(0, a, 0); h.lathe([(0, .0), (.0195, .0), (.0195, .150), (.0128, .175), (.0125, .225), (.005, .255), (0, .255)], W(RO-.018, a, ZF-.008), -d.normalized(), 9 if hi else 5, 'brass')
