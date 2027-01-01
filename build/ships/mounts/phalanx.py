"""The Phalanx, Mark 15, as the battleships and carriers of the eighties had it, and (phalanx1b.py) the later one with its camera and the
braced long barrels. Off some dozen photographs of mountings on deck and firing, scaled on the whole height of 4.7 m. The outside only,
for the game: drum, housings and cover are plain shut solids, the barrels plain rods."""
from mountkit import *
import mountkit as U
from bofors import cub, drum, pipe, X, Y, Z
from vls8 import loop, hexb
T0 = V((0, 0, 2.30)); ZT = 1.08; DY, DD, DR = .11, -.605, .295                                                                   # trunnions; the turntable's top; the drum's middle and radius
def spec(name, m, e): return dict(name=name, category='Close-in weapon', caliber_mm=20, bore_length_m=1.5, barrel_count=6, spacing=.06, trunnion=tuple(T0), muzzle=m, recoil=0, elev=e, traverse=(-180, 180),
            view=1.26, centre=(0, .12, 2.30), ortho=6.4, side=(0, .1, 2.3), hero=(-5.6, 9.2, 2.0), hero2=(6.4, 8.4, -.9), rear=(-6.6, -7.4, 2.4), show=8, check_elev=True, clear_r=.0, gap=.004, mz=2.3, train_check=True)
SPEC = spec('Phalanx, Mark 15', 1.62, (-10, 80))
at = lambda x, y, d: T0+V((x, y, d))
def bolt(p, o, n, r=.012, mat='paint'): U.LOD or p.rivet(V(o)+V(n).normalized()*.002, n, r*1.1)
def step(p, F, w=.24, d=.105, r=.0125, mat='paint', lean=.30):
    """A cast rung: two feet splayed to a bar."""
    L = [(-w/2, 0), (-w/2, .012), (-w*.5+w*lean*.45, d-.012), (-w*.5+w*lean*.62, d), (w*.5-w*lean*.62, d), (w*.5-w*lean*.45, d-.012), (w/2, .012), (w/2, 0)]; L = L if not U.LOD else [L[0], L[3], L[4], L[7]]
    p.tube([F @ V((a, 0, b)) for a, b in L], r, 6 if not U.LOD else 3, mat); U.LOD or [p.box((.052, .050, .009), F @ Matrix.Translation(V((s*w/2, 0, 0))), mat) for s in (-1, 1)]
def door(h, F, w, t, r=.05, upright=True, hinge=0, k=None):
    """A lid on a cheek: its plate, the screws round it, a handle, two hinges to one side."""
    P = [F @ V((x, y, .012)) for x, y in loop(-w/2, w/2, -t/2, t/2, r, 4 if not U.LOD else 1)]; n = F.to_3x3() @ Z; h.plate(P, n, .014)
    if U.LOD: return
    q = [F @ V((x, y, .012)) for x, y in loop(-w/2+.020, w/2-.020, -t/2+.020, t/2-.020, max(.01, r-.02), 4)]; h.rivets(q, n, .105, .0105, closed=True)
    step(h, F @ Matrix.Translation(V((w*.27 if upright else 0, 0, .012))) @ Matrix.Rotation(pi/2 if upright else 0, 4, 'Z'), .17, .045, .009, 'rail', .12)
    if hinge: [(h.box((.075, .045, .022), F @ Matrix.Translation(V((hinge*(w/2+.008), s*t*.33, .004))), c=.005), h.lathe([(0, -.032), (.012, -.032), (.012, .032), (0, .032)], F @ V((hinge*(w/2+.018), s*t*.33, .026)), F.to_3x3() @ Y, 8)) for s in (-1, 1)]
def cheek(h, q):
    """One of the two that stand either side: a facetted casting, doors on its flank, rungs up its front and back."""
    hi = not U.LOD; lv = [(1.475, .845, .275, .18, .845), (.415, 1.005, .470, .235, 1.005), (0, .745, .520, .215, .945)]; V_, F_ = [], []; n = 6          # height, the corner's x and y, the flat's half width and x
    for z, xa, ya, yb, xb in lv: V_ += [V((q*x, y, ZT-.004+z)) for x, y in ((.572, -ya if z else -.56), (xa, -ya), (xb, -yb), (xb, yb), (xa, ya), (.572, ya if z else .56))]
    F_ += [(j, (j+1) % n, n+(j+1) % n, n+j) for j in range(n)]+[(n+j, n+(j+1) % n, 2*n+(j+1) % n, 2*n+j) for j in (0, 2, 4, 5)]+[(n+1, n+2, 2*n+2), (n+1, 2*n+2, 2*n+1), (n+3, n+4, 2*n+3), (n+4, 2*n+4, 2*n+3)]                # folded from the knee's corner to the flat's foot
    h.add(V_, F_+[tuple(range(n)), tuple(range(2*n, 3*n))[::-1]])
    top, kn, lo = (V((q*.845, 0, ZT+1.471)), V((q*1.005, 0, ZT+.411)), V((q*.945, 0, ZT))); u = (top-kn).normalized(); nr = V((q*u.z, 0, -q*u.x)); nr = nr if nr.x*q > 0 else -nr; L = (top-kn).length
    E = lambda y, s: frame(kn+Y*y+u*s, nr, Z); s_ = q                                                                                                      # y of a door runs up; x across
    door(h, E(.0, L-.265), .47, .40, .07, True, 1); door(h, E(-.0, .285), .41, .46, .045, False); v = (kn-lo).normalized(); nl = V((v.z*q, 0, -v.x*q)); nl = nl if nl.x*q > 0 else -nl; door(h, frame(lo+v*.215, nl, Z), .40, .355, .045, True)
    for sy in (-1, 1):                                         # rungs up the sloping front and back
        a, b = V((0, sy*.275, 1.471+ZT)), V((0, sy*.470, ZT+.411)); w = (a-b).normalized(); nf = V((0, sy*w.z, -sy*w.y)); nf = nf if nf.y*sy > 0 else -nf
        for s, x in ((.24, .785), (.53, .765), (.82, .745)): step(h, frame(V((q*x, 0, 0))+b+w*s, nf, Z))
        c0, c1 = V((q*.66, sy*.545, ZT+.02)), V((q*.66, sy*.470, ZT+.411)); w = (c1-c0).normalized(); nf = V((0, sy*w.z, -sy*w.y)); nf = nf if nf.y*sy > 0 else -nf; step(h, frame(c0+w*.30+X*q*.02, nf, Z))
        h.plate([V((q*.605, sy*y, ZT+z)) for y, z in ((.50, -.003), (.905, -.003), (.895, .03), (.475, .66), (.46, .66))][::sy], X, .028)
        if hi:
            [bolt(h, V((.577 if q > 0 else -.605, sy*y, ZT+z)), -X*q, .012) for y, z in ((.80, .05), (.66, .05), (.56, .30))]
            e = E(sy*.285, .20 if sy > 0 else .30); h.box((.085, .105, .010), e, c=.003); [h.box((.016, .050, .046), e @ Matrix.Translation(V((d, 0, .010))), c=.004) for d in (-.016, .016)]; h.lathe([(0, -.030), (.008, -.030), (.008, .030), (0, .030)], e @ V((0, .008, .042)), e.to_3x3() @ X, 6, 'gun')
            k = V((q*.90, sy*.30, ZT+.10)); m = V((q*.80, sy*.42, ZT+.04)); h.plate([m+V((0, 0, a)) + V((q*b, sy*b*.55, 0)) for a, b in ((0, 0), (0, .17), (.05, .20), (.10, .17), (.15, .05), (.15, 0))], V((.55, -q*sy*1, 0)).normalized(), .020)
    cub(h, (q*.60, -.24, ZT+1.468), (q*.82, .24, ZT+1.476), c=.003)
    h.lathe([(0, .5635), (.20, .5635), (.20, .580), (0, .580)], (0, 0, T0.z), X*q, U.sg(24))                                                                                 # the bearing's face inside
def mattress(b, h):
    """What it stands on: the locker with its lids, the rubber feet, the scalloped bed, the ring that turns."""
    hi = not U.LOD; k = 1.03; cub(b, (-k, -k, .006), (k, k, .575), c=.018); cub(b, (-k-.03, -k-.03, .565), (k+.03, k+.03, .595), c=.008); cub(b, (-k-.045, -k-.045, 0), (k+.045, k+.045, .022), c=.006)
    for n in (X, -X, Y, -Y) if hi else ():
        t = Z.cross(n)
        for s in (-1, 1):
            F = frame(n*(k-.002)+t*s*.49+Z*.30, n, Z); b.plate([F @ V((x, y, .016)) for x, y in loop(-.455, .455, -.215, .215, .03, 3)], n, .016); b.rivets([F @ V((x, y, .016)) for x, y in loop(-.43, .43, -.19, .19, .02, 2)], n, .12, .011, closed=True); b.box((.30, .030, .006), F @ Matrix.Translation(V((0, .02, .016))), 'dark')
            for u in (-.28, .28): b.box((.055, .090, .030), F @ Matrix.Translation(V((u, .225, .012))), c=.006); b.box((.030, .050, .016), F @ Matrix.Translation(V((u, .245, .040))), 'gun', c=.004)
        [hexb(b, n*(k+.0)+t*s*(k-.045)+Z*z, n, .018, .016) for s in (-1, 1) for z in (.10, .30, .50)]
    for x in (-1, 1):
        for y in (-1, 1): c = V((x*.93, y*.93, .59)); b.lathe([(0, 0), (.115, 0), (.115, .018), (.085, .022), (.097, .050), (.085, .078), (.115, .082), (.115, .125), (0, .125)], c, Z, U.sg(18), 'dark'); hi and b.lathe([(0, 0), (.055, 0), (.055, .05), (.04, .06), (0, .06)], c+Z*.295, Z, 14, 'gun')
    O = []                                                     # the bed's outline: fuller at the corners, drawn in along the sides
    for j, n in enumerate((X, Y, -X, -Y)):
        t = Z.cross(n)
        for u in ([-.97, -.74, -.56, -.36, .36, .56, .74, .97] if hi else [-.97, -.6, .6, .97]): O.append(n*(1.11 if abs(u) > .7 else 1.075 if abs(u) > .5 else 1.035)+t*u)
    for z0, z1, d0, d1 in ((.700, .715, .02, 0), (.715, .860, 0, 0), (.860, .888, 0, .018), (.888, .894, .018, .045)): m = len(O); f = lambda d, z: [V((p.x*(1-d/1.1), p.y*(1-d/1.1), z)) for p in O]; b.add(f(d0, z0)+f(d1, z1), [(i, (i+1) % m, m+(i+1) % m, m+i) for i in range(m)])
    b.add([V((p.x*(1-.045/1.1), p.y*(1-.045/1.1), .894)) for p in O], [tuple(range(len(O)))]); b.add([V((p.x*(1-.02/1.1), p.y*(1-.02/1.1), .700)) for p in O], [tuple(range(len(O)))[::-1]])
    for n in (X, -X, Y, -Y) if hi else ():
        t = Z.cross(n); F = frame(n*1.033+Z*.79, n, Z); b.box((.17, .125, .010), F, c=.003); [bolt(b, F @ V((a, c, .010)), n, .009) for a in (-.07, .07) for c in (-.047, .047)]
        for s in (-1, 1): G = frame(n*1.108+t*s*.855+Z*.79, n, Z); b.box((.19, .110, .012), G, c=.004); [b.lathe([(0, -.002), (.020, -.002), (.020, .006), (.013, .006), (.013, .003), (0, .003)], G @ V((a, c, .011)), n, 10, 'dark') for a in (-.055, .055) for c in (-.026, .026)]; b.box((.05, .07, .02), frame(n*1.033+t*s*.25+Z*.775, n, Z), c=.005); b.tube([n*1.06+t*(s*.25-.02)+Z*.76, n*1.075+t*s*.25+Z*.715, n*1.06+t*(s*.25+.02)+Z*.76], .006, 5, 'gun')
    b.lathe([(0, .892), (1.075, .892), (1.075, .902), (1.055, .908), (0, .908)], (0, 0, 0), Z, U.sg(56)); hi and [hexb(b, V((1.064*math.cos(a), 1.064*math.sin(a), .903)), Z, .0, .0, False) for a in ()]
    h.lathe([(0, .914), (1.030, .914), (1.030, .936), (.992, .944), (.985, ZT-.016), (.972, ZT), (0, ZT)], (0, 0, 0), Z, U.sg(56)); hi and [bolt(h, V((1.011*math.cos(a), 1.011*math.sin(a), .940)), Z, .010) for a in [2*pi*(i+.5)/40 for i in range(40)]]
    if hi: h.lathe([(0, 0), (.13, 0), (.13, .006), (.11, .010), (0, .010)], (.12, .66, ZT-.001), Z, 20); [bolt(h, V((.12+.118*math.cos(a), .66+.118*math.sin(a), ZT+.007)), Z, .008) for a in [2*pi*i/8 for i in range(8)]]
def whites(g, L, r=.009):
    if L and not U.LOD: v, f = U.rivet_geo([(V(p)+V(n)*.001, V(n).normalized(), r) for p, n in L], 4); g.add(v, f, 'white')
def cover(g, camera):
    """The tall white cover: its slotted foot, the smooth front between two seams, the riveted back with its door, the dome."""
    hi = not U.LOD; sg = U.sg(48); c = at(0, -.03, 0); R = .462; r = lambda a, d, o=0: c+V(((R+o)*math.sin(a), (R+o)*math.cos(a), d)); n = lambda a: V((math.sin(a), math.cos(a), 0)); J = 1.50
    g.lathe([(0, .395), (.486, .395), (.486, .412), (.476, .416), (.476, .452), (.486, .456), (.486, .470), (R, .474), (R, J-.030), (R+.006, J-.026), (R+.006, J-.003), (R+.001, J), (R+.005, J+.003), (R+.005, 1.90)]+[((R+.005)*math.cos(a), 1.90+.475*math.sin(a)) for a in ([pi/2*i/10 for i in range(1, 10)] if hi else [.5, 1.05])]+[(0, 2.375)], c, Z, sg, 'white')
    if hi:
        for k in range(36): a = 2*pi*(k+.5)/36; g.box((.050, .024, .003), frame(r(a, .434, .0135), n(a), Z), 'dark')
        W = []; W += [(r(2*pi*k/28, J-.015, .006), n(2*pi*k/28)) for k in range(28)]; W += [(r(2*pi*(k+.5)/24, .463, .024), n(2*pi*(k+.5)/24)) for k in range(24)]
        for a in [math.radians(x) for x in (72, 88, 104, 128, 152, 168, 192, 208, 232, 256, 272, 288)]: W += [(r(a, .52+.0615*k), n(a)) for k in range(16)]
        for s in (-1, 1): a = s*math.radians(58); g.bar([r(a, .474), r(a, J-.03)], n(a), .008, .0015, 'dark'); W += [(r(a-s*.045, .52+.088*k), n(a)) for k in range(11)]
        whites(g, W)
        for a in (math.radians(140), math.radians(220)): g.bar([r(a, .50), r(a, J-.05)], n(a), .006, .0015, 'dark')
        for d in (.66, .98, 1.30): a = math.radians(140); g.box((.055, .080, .018), frame(r(a, d), n(a), Z), 'white', c=.005); g.lathe([(0, -.045), (.011, -.045), (.011, .045), (0, .045)], r(a, d, .020), Z, 7, 'white')
        for d in (.60, 1.40): a = math.radians(222); g.box((.045, .060, .016), frame(r(a, d), n(a), Z), 'white', c=.004); g.bar([r(a, d, .012), r(a+.06, d-.05, .03)], n(a), .018, .010, 'white')
        Q = [r(x, d) for x, d in [(math.radians(238+34*k/5), 1.30) for k in range(6)]+[(math.radians(272-34*k/5), .94) for k in range(6)]]; g.bar(Q+[Q[0]], lambda i: V((Q[i % 12].x-c.x, Q[i % 12].y-c.y, 0)), .005, .0012, 'dark', cap=False)
    H = [(78, 1.38), (78, 1.13), (98, .84), (78, .56), (156, 1.40), (156, .60), (180, .84), (204, 1.40), (262, .80), (282, 1.38), (282, 1.13), (282, .56)]
    if camera: H = [(a, d) for a, d in H if not (a > 250 and .7 < d < 1.45)]
    for a, d in H if hi else H[::3]: a = math.radians(a); step(g, frame(r(a, d), n(a), Z), .19, .075, .0095, 'white')
    for a in (25, 335, 115, 245) if hi else (): a = math.radians(a); g.tube([r(a-.18, J-.02, .004), r(a-.18, J-.05, .032), r(a-.13, J-.065, .036), r(a+.13, J-.065, .036), r(a+.18, J-.05, .032), r(a+.18, J-.02, .004)], .0075, 5, 'white')
    for a in (58, 302, 140, 220) if hi else (): a = math.radians(a); g.box((.040, .060, .022), frame(r(a, J+.002, .003), n(a), Z), 'gun', c=.005)
def housing(g):
    """The open-fronted box the gun lies in: four walls, their lipped ends, ribs on a plain dark back; brackets on its top."""
    hi = not U.LOD; w, y0, y1, d0, d1 = .525, -.60, .60, -.285, .400; t = .030
    k = .008; g.plate([at(x, y1, d) for x, d in ((-w+k, d0), (w-k, d0), (w, d0+k), (w, d1-k), (w-k, d1), (-w+k, d1), (-w, d1-k), (-w, d0+k))], Y, y1-y0, holes=[[at(x, y1, d) for x, d in ((-w+t, d0+t), (w-t, d0+t), (w-t, d1-t), (-w+t, d1-t))]]); cub(g, at(-w+t+.001, -.26, d0+t+.001), at(w-t-.001, .16, d1-t-.001), 'dark')
    for s, y in ((1, y1), (-1, y0)):                            # the lip round either end, a strip of rubber on it, its screws
        for a, b, c, d in ((-w+.001, w-.001, d1-.078, d1-.001), (-w+.001, w-.001, d0+.001, d0+.078), (-w+.001, -w+.078, d0+.078, d1-.078), (w-.078, w-.001, d0+.078, d1-.078)): cub(g, at(a, y-s*.012, c), at(b, y+s*.006, d), c=.002)
        Lp = [at(a, y+s*.006, d) for a, d in ((-w+.020, d1-.020), (w-.020, d1-.020), (w-.020, d0+.020), (-w+.020, d0+.020))]
        for i, (a, b) in enumerate(zip(Lp, Lp[1:]+Lp[:1])): e = (b-a).normalized(); g.bar([a-e*(.013-.026*(i % 2)), b+e*(.013-.026*(i % 2))], Y*s, .026, .005-.0004*(i % 2), 'dark')
        hi and g.rivets([p+Y*s*.005 for p in Lp], Y*s, .125, .009, closed=True)
        if hi:                                                  # what shows of the back: crossed ribs
            f = .16 if s > 0 else -.26; [g.bar([at(-w+.06+.19*k, f, d0+.04), at(-w+.06+.19*(k+1), f, d1-.04)], Y*s, .016, .030, 'paint') for k in range(5)]; [g.bar([at(-w+.06+.19*(k+1), f, d0+.04), at(-w+.06+.19*k, f, d1-.04)], Y*s, .016, .026, 'paint') for k in range(5)]
    for s in (-1, 1):
        g.lathe([(.235, .522), (.235, .540), (.19, .546), (.19, .5565), (0, .5565)], T0, X*s, U.sg(24)); [bolt(g, at(s*.540, .212*math.cos(a), .212*math.sin(a)), X*s, .010) for a in [2*pi*i/12 for i in range(12)]]
        g.plate([at(.515 if s > 0 else -.489, y, d) for y, d in ((-.20, .399), (.34, .399), (.34, .43), (.27, .485), (-.13, .485), (-.20, .43))], X, .026); g.bar([at(s*.47, .30, .400), at(s*.47, -.16, .400)], Z, .10, .010)
        for y in (-.42, .46) if hi else (): cub(g, at(s*.40, y-.035, .399), at(s*.48, y+.035, .412), c=.003); g.lathe([(0, 0), (.014, 0), (.014, .045), (0, .048)], at(s*.44, y, .41), Z, 8, 'gun')
        hi and [bolt(g, at(s*w, y, d), X*s, .010) for y in (-.56, .56) for d in (-.24, -.08, .08, .24, .36)]
def gun(g, late):
    """Six barrels in their clamps on the hub."""
    hi = not U.LOD; M = 2.02 if late else 1.62; o = at(0, 0, .03); rb = .0215 if late else .0175; rc = .058
    g.lathe([(0, .155), (.165, .155), (.165, .27), (.150, .275), (.150, .36), (.128, .37), (.128, .47), (.138, .475), (.138, .505), (.118, .510), (.118, .60), (.095, .615), (.095, .66), (0, .66)], o, Y, U.sg(24), 'gun'); hi and [hexb(g, o+V((.142*math.cos(a), .275, .142*math.sin(a)))+Y*0, Y, .008, .008, False) for a in [2*pi*i/10 for i in range(10)]]
    for k in range(6): a = 2*pi*(k+.5)/6; b = o+V((rc*math.cos(a), 0, rc*math.sin(a))); g.lathe([(0, .64), (rb+.004, .64), (rb+.004, .80), (rb, .83), (rb, M), (.0125, M)], b, Y, 10 if hi else 5, 'gun'); g.lathe([(.0125, M), (.0120, M-.05), (0, M-.05)], b, Y, 10 if hi else 5, 'bore')
    cl = lambda y, w, r: (g.lathe([(0, y-w/2), (r-.004, y-w/2), (r, y-w/2+.004), (r, y+w/2-.004), (r-.004, y+w/2), (0, y+w/2)], o, Y, U.sg(20), 'gun'))
    if late:
        cl(1.30, .040, .092); n = U.sg(24); g.lathe([(0, M-.34), (.094, M-.34), (.097, M-.335), (.097, M-.004), (.094, M), (.086, M), (.086, M-.015), (0, M-.015)], o, Y, n, 'gun')
        if hi: [g.lathe([(0, 0), (.0145, 0), (.0145, .0016), (0, .0016)], o+V((.0965*math.cos(a), M-.30+.062*j, .0965*math.sin(a))), (math.cos(a), 0, math.sin(a)), 8, 'bore') for j in range(5) for a in [2*pi*(i+.5*(j % 2))/10 for i in range(10)]]
    else: cl(1.02, .045, .088); cl(1.50, .050, .090); cl(M-.030, .036, .086); hi and [g.lathe([(0, -.03), (.008, -.03), (.008, .03), (0, .03)], o+V((.088*math.cos(a), y, .088*math.sin(a))), Y, 6, 'gun') for y in (1.02, 1.50) for a in (0, 2*pi/3, 4*pi/3)]
def magazine(g):
    """The drum slung beneath, its ribbed ends, the two heads that work its belts, the linked chutes round it."""
    hi = not U.LOD; o = at(0, DY, DD); ya, yb = -.56, .62; sg = U.sg(36)
    g.lathe([(0, ya), (.20, ya), (.255, ya+.03), (DR, ya+.035), (DR, ya+.13), (DR+.012, ya+.135), (DR+.012, ya+.165), (DR, ya+.17), (DR, yb-.30), (DR+.012, yb-.295), (DR+.012, yb-.265), (DR, yb-.26), (DR, yb-.17), (DR+.010, yb-.165), (DR+.010, yb-.02), (DR-.006, yb), (DR-.03, yb), (DR-.035, yb-.018), (.085, yb-.018), (.080, yb+.016), (0, yb+.016)] if hi else [(0, ya), (.25, ya), (DR, ya+.05), (DR, yb), (0, yb)], o, Y, sg)
    for s in (-1, 1): g.plate([at(s*.262, DY+y, d) for y, d in ((-.22, -.284), (.22, -.284), (.14, DD+.16), (-.14, DD+.16))], X, .022); hi and [bolt(g, at(s*.262+(0 if s > 0 else -.022), DY+y, -.32), X*s, .010) for y in (-.14, 0, .14)]
    if hi:
        for k in range(8): a = 2*pi*(k+.5)/8; d = V((math.cos(a), 0, math.sin(a))); g.bar([o+Y*(yb-.019)+d*.08, o+Y*(yb-.019)+d*.255], Y, .012, .014)
        g.rivets([o+Y*(yb-.28)+V((math.cos(t), 0, math.sin(t)))*(DR+.012) for t in [2*pi*i/40 for i in range(41)]], lambda p: V((p.x-o.x, 0, p.z-o.z)), .085, .008)
    # the working head in front: a three-cornered plate with its studs over a deep casing
    c = at(-.155, DY+yb+.02, DD+.145); A = Matrix.Translation(c) @ Matrix.Rotation(math.radians(38), 4, 'Y') @ Matrix.Scale(1.22, 4); g.box((.23, .20, .15), A @ Matrix.Rotation(-pi/2, 4, 'X'), c=.02); g.plate([A @ V((x, .168, z)) for x, z in ((-.16, .10), (-.13, .135), (.11, .135), (.145, .10), (.06, -.13), (-.02, -.15), (-.07, -.12))], A.to_3x3() @ Y, .022)
    hi and [g.lathe([(0, 0), (.021, 0), (.021, .010), (.011, .012), (.011, .022), (0, .022)], A @ V((x, .168, z)), A.to_3x3() @ Y, 10, 'brass' if (x, z) != (0, .0) else 'dark') for x, z in ((-.10, .085), (.09, .085), (.01, -.085), (0, .0))]; pipe(g, [A @ V((.05, .14, .10)), A @ V((.16, .18, .10)), A @ V((.27, .10, .03)), A @ V((.34, -.04, -.06))], .009); hi and g.tube([A @ V((-.16, .15, .08)), A @ V((-.21, .15, .02)), A @ V((-.17, .15, -.04))], .006, 5, 'gun')
    # the chutes: links on a path round the drum's underside, one from the front head, one to the back
    def belt(a0, a1, y0, y1, r0, lead, tail):
        n = 34 if hi else 9; P = [o+V((r0*math.cos(a), lerp(y0, y1, t), r0*math.sin(a))) for t, a in [(k/n, math.radians(lerp(a0, a1, k/n))) for k in range(n+1)]]; P = [V(p) for p in lead]+P+[V(p) for p in tail]; P = U.resample(P, .034 if hi else .12); N = len(P)
        up = lambda p: (V((p.x-o.x, 0, p.z-o.z))).normalized()
        g.tube([p for p in P], .034, 4, 'dark')
        if hi:
            for i in range(0, N-1): t = (P[min(i+1, N-1)]-P[max(i-1, 0)]).normalized(); g.box((.118, .020, .044), frame(P[i]-up(P[i])*.022, up(P[i]), t), 'gun' if i % 2 else 'dark')
    belt(152, 300, yb+.045, -.05, DR+.047, [], [at(.17, DY-.12, DD-.30), ] if False else []); belt(330, 205, ya-.05, .10, DR+.047, [], [])
    # behind: the drive's motor under the box's sill, its shaft to the drum, three geared wheels
    c = at(.09, DY+ya-.03, DD+.12); g.box((.20, .24, .05), frame(c, -Y, Z), c=.02); hi and [g.lathe([(0, 0), (r, 0), (r, .030), (r*.55, .034), (r*.5, .05), (0, .05)], c+V((x, -.05, z)), -Y, 16, 'gun') for x, z, r in ((-.04, -.06, .042), (.05, -.02, .050), (-.01, .065, .038))]
    m = at(-.02, -.50, -.13); g.lathe([(0, -.14), (.050, -.14), (.060, -.13), (.060, .05), (.046, .055), (.046, .14), (0, .14)], m, X, U.sg(14)); pipe(g, [m+X*.14, m+V((.22, -.06, -.06)), at(.20, -.56, -.30), at(.14, DY+ya-.06, DD+.20)], .020, 'dark', 7, 5)
def camera(g):
    """The later mounting's eye, on the port side of the cover: bracket, turning head, the glazed barrel above, the long box below."""
    hi = not U.LOD; x = -.735; c = at(x, .0, 1.11); sg = U.sg(20)
    cub(g, at(-.44, -.14, .99), at(-.56, .16, 1.24), 'white', c=.02); cub(g, at(-.55, -.09, 1.03), at(x+.06, .09, 1.17), 'white', c=.02); [g.tube([at(-.45, y, d), at(-.60, y*.5, 1.10)], .016, 7 if hi else 4, 'white') for y, d in ((-.20, .90), (.20, .90), (-.20, 1.34))]
    g.lathe([(0, -.095), (.085, -.095), (.085, -.080), (.145, -.075), (.145, -.030), (.130, -.025), (.130, .035), (.145, .040), (.145, .070), (.10, .080), (.10, .115), (0, .115)], c, Z, sg, 'white'); whites(g, [(c+V((.146*math.cos(a), .146*math.sin(a), .055)), V((math.cos(a), math.sin(a), 0))) for a in [2*pi*i/14 for i in range(14)]])
    b = c-Z*.095; L = [(-.36, 0), (.24, 0), (.30, -.045), (.325, -.11), (.30, -.175), (.24, -.22), (-.36, -.22)]; g.plate([b+V((.115, y, z)) for y, z in L], X, .23, 'white')
    f = c+Z*.215; g.lathe([(0, -.28), (.085, -.28), (.095, -.27), (.095, -.05), (.105, -.045), (.105, -.020), (.112, -.015), (.112, .20), (.120, .205), (.120, .245), (.104, .247), (.104, .215), (0, .215)], f, Y, sg, 'white'); g.lathe([(0, .2165), (.1035, .2165), (.1035, .2155)], f, Y, sg, 'glass')
    if hi:
        g.box((.16, .20, .020), frame(f+V((-.100, -.14, 0)), -X, Z), 'white', c=.006); g.box((.075, .055, .003), frame(f+V((-.112, .06, .02)), -X, Z), 'dark'); g.box((.12, .09, .05), frame(f+V((.0, .10, .100)), Z, Y), 'white', c=.012)
        whites(g, [(f+V((.1055*math.cos(a), -.032, .1055*math.sin(a))), V((math.cos(a), 0, math.sin(a)))) for a in [2*pi*i/12 for i in range(12)]]); pipe(g, [f+V((-.02, -.27, .03)), f+V((-.04, -.36, .02)), f+V((.02, -.38, -.10)), f+V((.10, -.30, -.18)), at(-.50, -.16, 1.10)], .014, n=7, k=4); g.box((.10, .09, .12), frame(at(-.47, -.22, .98), (-.9, -.45, 0), Z), 'cover', c=.015)
def brace(g):
    """The latticed hood that steadies the later gun's long barrels."""
    hi = not U.LOD; C = [at(a, .608, d) for a, d in ((-.50, .375), (.50, .375), (.50, -.26), (-.50, -.26))]; E_ = [at(a, 1.04, .03+d) for a, d in ((-.125, .115), (.125, .115), (.125, -.115), (-.125, -.115))]; m = at(0, .8, .03)
    for i in range(4):
        j = (i+1) % 4; n = (C[j]-C[i]).cross(E_[i]-C[i]).normalized(); n = n if n.dot((C[i]+C[j])/2-m) > 0 else -n; I = lambda u, v: (C[i].lerp(C[j], u)).lerp(E_[i].lerp(E_[j], u), v)
        for a, b, w, k in ((I(.03, 0), I(.06, 1), .060, 0), (I(.97, 0), I(.94, 1), .060, 0), (I(.03, .05), I(.97, .05), .060, 1), (I(.05, .93), I(.95, .93), .060, 1), (I(.06, .06), I(.90, .92), .042, 2), (I(.94, .06), I(.10, .92), .042, 3)): g.bar([a-n*(.016+.0015*k), b-n*(.016+.0015*k)], n, w, .016)
    o = at(0, 0, .03); g.lathe([(.100, 1.00), (.155, 1.00), (.155, 1.045), (.140, 1.050), (.140, 1.075), (.100, 1.075)], o, Y, U.sg(24), closed=True); hi and [hexb(g, o+V((.148*math.cos(a), 1.046, .148*math.sin(a))), Y, .009, .012, False) for a in [2*pi*i/12 for i in range(12)]]
def mount(late, S):
    b = Part('Base_Static'); h = Part('Housing_Static'); g = Part('Elev_Group', T0); mattress(b, h); [cheek(h, q) for q in (-1, 1)]; housing(g); cover(g, late); gun(g, late); magazine(g)
    if late: camera(g); brace(g)
    b.dome = h.dome = g.dome = 4; M_ = at(0, S['muzzle'], .03); return dict(apart=1, parts=[b, h, g], spec=S, trunnion=T0, muzzles=[M_], tips=[('Muzzle_Tip_01', M_, 'Elev_Group')], soot=(1.2, 1.9))
def build(): return mount(False, SPEC)
