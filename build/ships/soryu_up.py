"""Steel Currents: Naval Battles. The Soryu over her hull, traced off the owner's five pictures of her (2 Jan 2027): every outline here was read through the cameras solved for them. Her
island first, then her flight deck and what carries it, her hangar's walls, her galleries, the air trunks down her side, her tubs, her two turned-down funnels, her wireless masts let
down level. What no picture shows (her starboard side under the deck) is as her port side is. Metres: x port, y over the water, z from her middle. `soryu.py` puts her together."""
from ijncv_up import *
from ijn import whole
from kriegsmarine import cradle
from soryu_form import L, sheer, PD, FC, QD
from stepform import lin
from repulse_up import picket, boat

FD = 13.5; ZF, ZA = 106.3, -116.5
def FDY(z): return FD
EPQ = [(ZF, 6.8), (105.2, 8.45), (98, 8.7), (88.6, 8.75), (77.6, 9.7), (66, 10.2), (57.5, 10.9), (55.5, 11.2), (55.4, 12.45), (52, 12.85), (37, 12.75), (13, 12.75), (5, 12.5), (-14, 12.4), (-60, 12.4), (-95, 12.5), (-105, 12.4), (ZA, 10.9)]
ESQ = EPQ[:8]+[(55.4, 12.45), (46, 13.0), (36, 13.3), (28, 13.3), (21, 12.5), (5, 12.3), (-14, 12.3), (-60, 12.4), (-95, 12.5), (-105, 12.4), (ZA, 10.9)]
EP, ES = lin(EPQ), lin(ESQ)
def E(s, z): return (EP if s > 0 else ES)(z)
KN = sorted({z for z, _ in EPQ+ESQ}); U = lambda z: FD-.5
LIFTS = [(0.0, 7.0, 33.45, 44.65), (-1.6, 5.9, -22.9, -11.3), (-1.0, 5.9, -80.5, -70.0)]                     # her lifts' middles and half-breadths, from and to
def uq(zs):
    o = []
    for z in sorted(zs):
        if not o or z-o[-1] > 1e-3: o.append(z)
    return o
GAL, LOWD = 11.45, 6.45                                                              # her gun gallery's floor, the low walks'

# her hangar's wall: its foot round from ahead (z, half breadth)
WQ = [(92.76, 0), (92.7, 1.2), (92.37, 3.09), (91.6, 4.6), (90.4, 5.9), (88.8, 6.65), (86.8, 7.0), (77.6, 7.85), (72, 8.4), (68.5, 8.7), (62, 9.35), (58, 9.7), (47, 9.8), (12.6, 9.8), (10.6, 10.85), (-30, 10.87), (-49.6, 11.0), (-49.75, 12.02), (-59.2, 11.68), (-59.6, 10.2), (-64, 9.5), (-68.3, 8.85), (-70.2, 9.1), (-71.85, 9.66), (-73.4, 10.28), (-74.5, 10.39), (-75.5, 10.15), (-76.3, 9.4), (-77.2, 8.25), (-83.3, 8.15), (-88.3, 8.36), (-89.4, 8.2), (-89.9, 7.7), (-90.05, 6.9), (-90.05, 0)]
WX = lin([(z-(.004*i if z < -90 else 0), x) for i, (z, x) in enumerate(WQ) if x > 1e-9]); HF, HB = 92.76, -90.05


# ---- her flight deck --------------------------------------------------------------------------------------------------------------------------------------
def flight_deck(out):
    D_ = P('Flight_Deck'); D_.solid = True; out.append(D_); Q = P('Deck_Girders'); out.append(Q)
    def sheet(p, y, mat, inset, grow, upw):
        fs = uq({ZA, ZF, *KN, *run(ZA, ZF, 5.0)}|{v for _, _, a, b in LIFTS for v in (a-grow, b+grow)})
        for a, b in zip(fs, fs[1:]):
            c = (a+b)/2; h = next(((x-w-grow, x+w+grow) for x, w, u, v in LIFTS if u-grow < c < v+grow), None)
            for lo, hi in ((-1, 1),) if h is None else ((-1, 'a'), ('b', 1)):
                X = lambda k, z: k*(E(k, z)-inset) if k in (-1, 1) else h[0] if k == 'a' else h[1]
                V = [(X(lo, a), y, a), (X(hi, a), y, a), (X(hi, b), y, b), (X(lo, b), y, b)]; p.add(V, [(0, 1, 2, 3)] if not upw else [(0, 3, 2, 1)], mat)
    sheet(D_, FD, 'deck', 0, 0, True); sheet(Q, U(0), 'dark', .2, .7, False); F = P('Deck_Edges'); out.append(F)
    for s in S_:
        zs = uq({ZA, ZF, *KN}|set(run(ZA, ZF, 3.0))); o = [(s*E(s, z), z) for z in zs][::-1]; q = o[::-1] if s > 0 else o
        F.wall(q, FD-.72, FD-.004, .07, 'grey'); F.tube([(x+s*.03, FD-.05, z) for x, z in o], .045, 6, 'grey'); F.tube([(x+s*.03, FD-.7, z) for x, z in o], .05, 5, 'grey')
        for z in run(ZA+3, ZF-3, 7.0): F.beam((s*(E(s, z)+.02), FD-.7, z), (s*(E(s, z)+.02), FD-.06, z), .05, .07, 'grey')
        for z in (17.15, 7.95, -1.7, -27.95, -40.1, -52.6): F.box(.34, .2, .5, s*(E(s, z)+.14), FD-.14, z, .03, 'dark')                      # the blocks her arrester wires run to
        for z in (70.5, 23.5, -66.5, -88.0): F.box(.16, .2, .9, s*(E(s, z)+.06), FD-.4, z, .03, 'grey')
    for z, d, R_ in ((ZF, 1, .17), (ZA, -1, .17)):                                            # a rounded lip at either end
        a, b = -E(-1, z), E(1, z); R = [(FD-R_*(1-math.cos(t))*1.5, z+d*R_*math.sin(t)) for t in [pi*.62*i/8 for i in range(9)]]; V = [(x, y, q) for y, q in R for x in (a, b)]; n = len(R); FF = [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(n-1)]
        F.add(V, FF+[k[::-1] for k in FF], 'grey'); F.cube(b-a, .5, .08, (a+b)/2, FD-.45, z-d*.02, 'grey'); F.tube([(a, R[-1][0], R[-1][1]), (b, R[-1][0], R[-1][1])], .07, 6, 'grey'); [F.tube([(x, y, q) for y, q in R], .05, 5, 'grey') for x in (a, b)]
    for f0, f1, m in ((HF+.8, ZF-.8, 1.9), (ZA+.8, HB-.8, 1.9)):
        for z in run(f0, f1, m): a, b = -E(-1, z)+.25, E(1, z)-.25; Q.slab(a, b, U(z)-.34, U(z)+.02, z-.05, z+.05, 'grey'); Q.slab(a, b, U(z)-.4, U(z)-.34, z-.11, z+.11, 'grey')
        for x in (-5.2, -1.8, 1.8, 5.2): Q.beam((x, U(0)-.25, f0), (x, U(0)-.25, f1), .1, .4, 'grey')
    for z, n in ((103.1, 10), (96.2, 10), (-98.8, 14), (-103.2, 14), (-108.6, 14), (-113.0, 12)): w = min(E(1, z), E(-1, z))-.35; truss(Q, -w, w, U(z)-.05, U(z)-.9, z, n)
    for s in S_:
        for z in run(HB+.9, HF-5.5, 2.4):                                                     # knees from her wall to her deck's edge
            w, e, u = WX(z), E(s, z)-.1, U(z)
            if e-w > .5 and not 46 < z < 64: Q.front([(s*(w-.05), u+.02), (s*e, u+.02), (s*e, u-.2), (s*(w-.05), u-.3-min(.9, (e-w)*.4))][::s], .07, z, mat='grey')
    W = P('Deck_Wings'); out.append(W)                                                      # the two wings folded out of her deck's edge right aft
    for s, x1 in ((1, 19.6), (-1, 20.3)):
        x0 = E(s, -103)-.05; W.cube(x1-x0, .3, 4.3, s*(x0+x1)/2, 13.05, -103.05, 'grey'); W.cube(x1-x0-.06, .012, 4.24, s*(x0+x1)/2, 13.206, -103.05, 'deck'); W.cube(x1-x0, .16, .26, s*(x0+x1)/2, 12.86, -101.1, 'grey'); W.cube(x1-x0, .16, .26, s*(x0+x1)/2, 12.86, -105.0, 'grey')
        [W.beam((s*x, 13.21, -100.95), (s*x, 13.21, -105.15), .03, .02, 'grey') for x in (lerp(x0, x1, .5),)]; [W.beam((s*x0, 13.21, z), (s*x1, 13.21, z), .03, .02, 'grey') for z in (-102.35, -103.75)]; W.tube([(s*(x0+.1), 12.95, -101.0), (s*(x0+.1), 12.95, -105.1)], .16, 9, 'grey')
    A = P('Side_Platforms'); out.append(A)                                                    # the broad light platform sloping out over her after tubs each side
    for s, x1 in ((1, 16.0), (-1, 15.4)):
        a, b, y0, y1 = -30.35, -54.0, 13.18, 12.72; e = lambda z: E(s, z)-.05; V = [(s*e(a), y0, a), (s*x1, y1, a), (s*x1, y1, b), (s*e(b), y0, b)]
        A.add(V+[(x, y-.12, z) for x, y, z in V], [f[::s] for f in ((0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0))], 'canvas'); A.tube([(s*x1, y1-.06, a), (s*x1, y1-.06, b)], .07, 6, 'grey')
        for z in run(a-.4, b+.4, 3.3): A.beam((s*e(z), y0-.2, z), (s*(x1-.1), y1-.2, z), .08, .16, 'grey'); A.beam((s*(WX(z)+.02), 11.9, z), (s*lerp(e(z), x1, .55), lerp(y0, y1, .55)-.24, z), .07, .1, 'grey')


# ---- her hangar's walls -------------------------------------------------------------------------------------------------------------------------------------
def foot(z): return 6.1 if z > 51.15 else sheer(z)-.08
def hangar(out):
    H = P('Hangar_Side'); H.crease = 30; out.append(H); q = []
    for (z0, x0), (z1, x1) in zip(WQ, WQ[1:]):
        m = max(1, round(abs(z0-z1)/4)); q += [(lerp(z0, z1, i/m), lerp(x0, x1, i/m)) for i in range(m)]
    q.append(WQ[-1]); Z = [z for z, _ in q]; cut = [v for v in (61.52, 61.45, 51.2) if 1]; q = sorted(q+[(v, WX(v)) for v in cut], key=lambda a: (-a[0], a[1] if a[0] > 0 else -a[1]))
    for s in S_:
        B = [[(s*x, foot(z), z), (s*x, 9.2, z), (s*x, 11.3, z), (s*x, U(z)+.04, z)] for z, x in q]; V = [v for c in B for v in c]; m = 4; H.add(V, [((i+1)*m+j, i*m+j, i*m+j+1, (i+1)*m+j+1)[::-s] for i in range(len(B)-1) for j in range(m-1)], 'grey')
        w = [(z, x) for z, x in q]
        for v, a, b in ((9.15, 93, -49), (11.0, 93, -49), (12.35, 93, -49), (9.3, -60, -91), (11.3, -60, -91)): H.tube([(s*(x+.008), v, z) for z, x in w if b < z < a], .024, 4, 'grey')
        H.tube([(s*(x+.02), foot(z)+.1, z) for z, x in w if z > 62.5 or z < -60], .06, 6, 'grey')
        def on(z, v, off=0.0): a = math.atan2(-(WX(z+.15)-WX(z-.15)), .3); return T(s*(WX(z)+off), v, z) @ RY(s*(pi/2-a) if s > 0 else -(pi/2-a))
        for z, v, l, h in ((91.2, 8.2, 1.0, 2.0), (84.6, 8.95, 1.15, 2.2), (68.5, 8.55, 1.15, 2.3), (-55.8+4.6, 10.0, 1.2, 2.4), (-82.28, 10.1, 1.1, 2.2)): float_(H, on(z, v+.1, .02), l, h)
        for z, y in ((77.5, FC+.1), (19.0, PD+.05), (-36.5, PD+.05), (-64.2, PD+.05), (-65.4, PD+.05)): H.push(on(z, y)); H.door(0, 0, 0, 'z+', .8, 1.75); H.pop()
        for z, y0 in ((86.8, FC+.1), (72.05, FC+.1), (-1.65, PD+.05), (-25.1, PD+.05), (-73.2, PD+.05)): H.push(on(z, 0)); H.rungs(0, y0, 13.0, 0, 'z+', .5, .33, .12); [H.tube([(e*.26, y0, .12), (e*.26, 13.0, .12)], .03, 5, 'rail') for e in S_]; H.pop()
        for z, v in [(8.6, 10.25), (5.3, 10.25), (2.3, 10.25), (1.0, 10.25), (-.3, 10.25), (-22.5, 10.3), (-23.8, 10.3), (-25.9, 10.3), (16.3, 10.9), (-61.3, 10.9), (-62.6, 10.9), (-66.9, 11.0), (-68.2, 11.0), (-71.0, 11.0), (-72.4, 11.0), (-74.3, 11.0), (-79.3, 11.1), (-84.3, 11.1), (-85.9, 11.1), (-87.2, 11.1)]: H.push(on(z, v)); H.port(0, 0, 0, 'z+', .17); H.pop()
        for z in (90.0, 88.0): H.push(on(z, 8.5, .03)); H.ring(.42, .1, 0, 0, 0, 'z', 22, 8, 'canvas'); H.pop()
        for z, v in ((80.9, 8.85), (79.7, 8.95)): H.push(on(z, v, .0)); H.box(.45, .4, .2, 0, 0, .08, .03, 'rail'); H.pop()
        H.push(on(74.8, 9.4)); [H.beam((e, -.5, .05), (e, .5, .05), .05, .07, 'rail') for e in run(-1.0, 1.0, .22)]; H.pop()                         # the hoses on their rack
        # the two pale trunks that go up her wall and over the rail
        for z, yt in ((65.05, 12.3), (63.2, 8.9)): x = WX(z); o = [(x-.1, z-.36), (x+.55, z-.36), (x+.55, z+.36), (x-.1, z+.36)]; H.prism(sd(o, s), FC-.1, yt-.35, 'rail'); H.prism(sd([(x-.1, z-.46), (x+.85, z-.46), (x+.85, z+.46), (x-.1, z+.46)], s), yt-.36, yt, 'rail'); xe = L.edge(z); H.prism(sd([(xe-.02, z-.3), (xe+.22, z-.3), (xe+.22, z+.3), (xe-.02, z+.3)], s), 4.75, 7.0, 'rail')
        # the house that stands out abreast her fore tub, its case of gear; her side carried up under it
        o = [(WX(62.6)-.05, 62.62), (10.45, 62.62), (10.72, 58.95), (WX(58.9)-.05, 58.9)]; H.prism(sd(o[::-1], s), 9.05, U(0)+.02, 'grey'); H.tube(at_(sd(o[::-1], s), 9.12), .06, 6, 'grey')
        H.push(T(s*10.6, 11.65, 60.9) @ RY(s*(pi/2+.07*s*0))); H.cube(2.2, 2.3, .08, 0, 0, .03, 'canvas'); [H.cube(.62, .8, .05, x, y, .09, 'dark') for x in (-.7, 0, .7) for y in (-.52, .5)]; [H.box(.3, .5, .1, x, y, .12, .03, 'rail') for x in (-.7, 0, .7) for y in (-.52, .5)]; H.pop()
        zs = run(61.5, 51.25, 1.7); top = lambda z: 9.1 if z > 58.6 else 9.02; r = [(s*(L.edge(z)-.01), sheer(z)-.1, z) for z in zs]+[(s*(L.edge(z)+.01), top(z), z) for z in zs]+[(s*(WX(z)-.05), top(z), z) for z in zs]; n = len(zs)
        H.add(r, [(k*n+i, k*n+i+1, (k+1)*n+i+1, (k+1)*n+i)[::s] for k in (0, 1) for i in range(n-1)], 'grey'); H.tube([(s*(L.edge(z)+.01), top(z), z) for z in zs], .05, 6, 'grey')
        for z, d in ((61.5, 1), (51.25, -1)): H.front([(s*(WX(z)-.05), FC-.2), (s*L.edge(z), FC-.2), (s*(L.edge(z)+.01), 9.06), (s*(WX(z)-.05), 9.06)][::s], .06, z-d*.03, mat='grey')
        for z in (60.5, 59.35, 58.2): scut_(H, L, s, z, 8.45) if False else H.port(s*(L.edge(z)+.01), 8.45, z, 'x+' if s > 0 else 'x-', .17)
        o = [(10.2, -59.2), (11.7, -59.2), (12.03, -49.75), (10.2, -49.75)]; H.prism(sd(o, s), LOWD-.02, PD, 'grey')
        # the louvred air port in the broad house abreast her after tubs
        louvred(H, s, WX(-55.6)+.16, 8.55, 10.65, -58.0, -53.35, 3); o = [(11.6, -58.05), (WX(-58)+.16, -58.05), (WX(-53.3)+.16, -53.3), (11.6, -53.3)]; H.prism(sd(o, s), 8.45, 8.55, 'rail'); H.prism(sd(o, s), 10.65, 10.78, 'rail')
        H.push(on(-87.35, 9.55, .05)); H.ring(.85, .16, 0, 0, .3, 'z', 28, 9, 'dark'); H.lathe([(.55, 0), (.55, .5), (.3, .62), (0, .62)], ax='z', seg=22, mat='dark'); [H.beam((.3*math.cos(a), .3*math.sin(a), .35), (.85*math.cos(a), .85*math.sin(a), .35), .07, .07, 'dark') for a in [pi/3*k for k in range(6)]]; H.tube([(.5, -.9, .1), (1.6, -1.0, .12), (2.6, -.75, .1)], .07, 6, 'dark'); H.pop()       # a hose on its reel


# ---- the trunks that bring her boilers and hangars their air, down her side ---------------------------------------------------------------------------------------------
def trunk(p, s, z0, z1, rows, r=.9, band=0):
    "rows (height, how far out her face stands) from the foot up; the fore and after corners rounded"
    R = []
    for y, x in rows:
        xi = min(L.half(z0, min(y, sheer(z0))), L.half(z1, min(y, sheer(z1)))); xi = min(xi, WX(z0), WX(z1))-.25 if y > PD-.1 else xi-.25; a, b = max(z0, z1), min(z0, z1); k = min(r, max(.06, (x-xi)*.8)); o = [(xi, a), (x-k, a)]+[(x-k+k*math.sin(t), a-r+r*math.cos(t)) for t in [pi/2*i/6 for i in range(1, 7)]]+[(x-k+k*math.cos(t), b+r-r*math.sin(t)) for t in [pi/2*i/6 for i in range(7)]]+[(xi, b)]; R.append([(s*u, y, v) for u, v in o])
    p.loft(R if s > 0 else [c[::-1] for c in R], 'grey'); [p.tube([(c[0]+s*.0, c[1], c[2]) for c in R[i][1:-1]], .05, 5, 'grey') for i in (0, -1)]
def trunks(out):
    B = P('Air_Trunks'); B.crease = 32; out.append(B)
    for s in S_:
        for z0, z1 in ((36.95, 30.2), (18.25, 11.2)):
            if s < 0 and z1 < 20: continue
            h = lambda y: L.half((z0+z1)/2, y); n = 9; rows = [(lerp(3.95, 8.0, i/n), h(3.95)+.08+(13.45-h(3.95)-.08)*math.sin(pi/2*min(1, i/n*1.05))**.75) for i in range(n+1)]; trunk(B, s, z0, z1, rows, 1.05)
            for t in (.13, .38, .66, .89): z = lerp(z0, z1, t); B.tube([(s*(x+.015), y, z) for y, x in rows], .05, 5, 'grey')
        for z0, z1, g in ((-2.3, -5.45, 1), (-11.05, -14.1, 1), (-17.95, -20.95, 1), (-26.9, -29.9, 0), (-32.3, -35.3, 0)):
            if s < 0 and z0 > -8: continue
            zc_ = (z0+z1)/2; f = lambda y: lerp(11.2, 12.55, min(1, max(0, (y-4.95)/4.3))**.9); rows = [(4.72, L.half(zc_, 4.7)+.04), (4.86, L.half(zc_, 4.8)+.1)]+[(y, f(y)) for y in run(5.2, 9.9, .9)]; trunk(B, s, z0, z1, rows, .75); trunk(B, s, z0+.12, z1-.12, [(9.9, 12.72), (10.9, 12.78), (10.95, 12.6)], .4)
            zc = (z0+z1)/2
            for y in (5.75, 6.3): B.push(T(s*(f(y)+.02), y, zc) @ RY(s*pi/2) @ RX(-.26)); B.box(.62, .26, .12, 0, 0, .05, .03, 'rail'); B.pop()


# ---- her gun gallery, its lobes round the 25 mm, the director's tubs, the walks below -----------------------------------------------------------------------------------------
GP = [(13.15, 47.0), (13.2, 45.3), (14.7, 44.3), (15.45, 42.9), (15.3, 41.1), (13.25, 40.1), (13.3, 36.8), (14.85, 35.85), (15.55, 34.5), (15.45, 32.75), (13.2, 31.75), (13.25, 28.6), (14.95, 27.85), (15.65, 26.15), (14.55, 24.85), (12.95, 23.85), (12.95, 22.4), (13.45, 22.0), (13.45, 20.2), (12.95, 19.7), (12.95, 17.1), (13.0, 9.0), (13.25, 8.6), (13.25, 4.65), (12.95, 3.8), (12.95, -1.65), (14.3, -2.05), (15.15, -3.05), (15.05, -4.6), (14.35, -6.05), (12.95, -6.85), (12.95, -7.4), (14.05, -7.55), (14.25, -8.4), (13.95, -9.3), (12.95, -9.9), (12.95, -10.45), (14.25, -10.5), (15.25, -12.35), (14.95, -14.1), (14.0, -14.95), (12.95, -15.6), (12.95, -18.35), (14.45, -18.75), (15.3, -20.75), (14.75, -22.25), (12.95, -23.5), (12.95, -36.3)]
GS = [(13.35, 51.0), (14.9, 50.3), (15.4, 48.6), (15.0, 46.9), (13.45, 46.0), (13.45, 27.6), (15.0, 26.6), (15.55, 24.9), (15.1, 23.2), (13.0, 22.2), (13.0, 19.6)], [(12.95, -7.6), (12.95, -21.0), (14.6, -22.2), (15.3, -24.0), (14.8, -25.9), (12.95, -26.8), (12.95, -36.3)], [(12.95, -77.4), (14.6, -78.4), (15.5, -80.2), (15.0, -82.0), (15.9, -83.0), (15.9, -84.4), (14.9, -85.6), (15.5, -87.2), (14.8, -89.0), (12.95, -89.8)]
G25 = {1: [(14.0, 42.7), (14.1, 34.1), (14.15, 26.1), (13.75, -4.0), (13.85, -12.7), (13.85, -20.9)], -1: [(13.95, 48.6), (14.05, 24.9), (13.85, -24.0), (14.05, -80.2), (14.05, -87.2)]}
def gallery(p, s, q, y=GAL, inner=None, ends=(1, 1), th=.16):
    w = inner or (lambda z: WX(z)-.06); z0, z1 = q[0][1], q[-1][1]; i_ = [(w(z), z) for z in sorted({z1, z0}|{z for z, _ in WQ if z1 < z < z0}|set(run(z1, z0, 3)))]; f = sd(q+i_, s); a = sum(u[0]*v[1]-v[0]*u[1] for u, v in zip(f, f[1:]+f[:1])); f = f if (a < 0) == False else f
    p.prism(f, y-th, y-.004, 'grey', top=False); p.prism(f, y-.005, y, 'deck', bottom=False); o = [(s*x, z) for x, z in q]; p.tube(at_(o, y-th/2), .09, 6, 'grey'); r = ([(s*(w(z0)+.1), z0)] if ends[0] else [])+[(s*(x-.06), z) for x, z in q]+([(s*(w(z1)+.1), z1)] if ends[1] else []); lines_on(p, r, y, h=1.0, wires=3, every=1.3)
    for z in run(z0-.6, z1+.6, 2.6): x = lin([(b, a) for a, b in q])(z); p.beam((s*(w(z)+.05), y-th-.1, z), (s*(x-.1), y-th-.05, z), .08, .16, 'grey'); p.beam((s*(w(z)+.05), y-1.0, z), (s*lerp(w(z), x, .75), y-th-.1, z), .06, .1, 'grey')
def tubsight(p, s, x, z, y0, yr, yt, r=1.05):
    "her high-angle director: a drum with a lid in a skirt of plate, its finder's arms fore and aft"
    p.lathe([(r, 0), (r, yt-y0-.14), (r*.97, yt-y0-.05), (0, yt-y0)], s*x, y0, z, 'y', 40, 'grey'); p.lathe([(r*1.03, 0), (r*1.03, .1), (r, .12)], s*x, yt-.28, z, 'y', 40, 'grey'); [p.lathe([(.18, r*.9), (.18, r+.45), (.13, r+.5), (.13, r+.95), (.17, r+1.0), (.17, r+1.2), (0, r+1.2)], s*x, yt-1.0, z, d, 14, 'rail') for d in ('z', '-z')]
    for a in (-.7, 0, .7): p.push(T(s*x, yt-.75, z) @ RY(s*pi/2+a) @ T(0, 0, r)); p.cube(.28, .3, .03, 0, 0, .012, 'black'); p.pop()
def galleries(out):
    G = P('Gun_Galleries'); out.append(G); W = P('Low_Walks'); out.append(W)
    gallery(G, 1, GP); gallery(G, -1, GS[0]); gallery(G, -1, GS[1]); gallery(G, -1, GS[2])
    for s in S_:
        for x, z in G25[s]:
            G.lathe([(1.15, 0), (1.15, .035), (0, .035)], s*x, GAL, z, 'y', 34, 'grey'); strut(G, (s*(x+.15), GAL-.2, z), (s*(WX(z-1.6)-.02), 9.35, z-1.6), .2)
            [G.box(.5, 1.05, .36, s*(x-1.75), GAL+.53, z+d, .03, 'canvas') for d in (-1.05, 1.05)]
        for z in (39.0, 30.2, 20.0, 15.4, -8.8, -16.9)[:: 1 if s > 0 else 2]: G.box(.6, .6, 1.1, s*(WX(z)+.42), GAL+.31, z, .03, 'rail')
        for z in (-31.0,): G.rungs(s*(WX(z)+.02), GAL, 13.0, z, 'x+' if s > 0 else 'x-', .5, .33, .1)
        if s > 0: G.stairs((12.4, PD+.1, -40.0), (12.4, GAL, -36.4), .8)
        # the low walks on her hull's side
        xo = lambda z: 13.6
        fw = [(13.55, 51.6), (13.9, 45.3)] if s > 0 else []; lw = [(12.95, 43.1), (13.75, 40.0), (13.85, 23.8), (13.45, 23.2), (13.5, 6.4), (12.3, 5.3)] if s > 0 else [(13.3, 44), (13.5, 40), (13.5, 21)]
        edge = lambda z: L.edge(z)-.06
        if s > 0:
            q = fw+[(13.75, 44.9)]; gallery(W, s, q, LOWD, lambda z: L.half(z, LOWD)-.05, (1, 0)); W.stairs((13.2, LOWD, 45.0), (12.95, PD+.02, 42.9), 1.0)
        gallery(W, s, lw, PD+.02, edge, (0, 1))
        zs = run(5.0, -40, 3) if s > 0 else run(-8, -40, 3); lines_on(W, [(s*(L.edge(z)-.12), z) for z in zs], lambda x, z: sheer(z), h=.9, every=1.8) if False else None
        # between her after tubs, a stage lower, and the walk past them to her quarterdeck
        gallery(W, s, [(13.05, -46.2), (13.3, -48.5), (13.3, -58.9), (13.0, -60.4)], LOWD, lambda z: L.half(z, LOWD)-.05)
        gallery(W, s, [(12.6, -49.2), (12.6, -52.6)], PD+.02, edge, (0, 1))
        gallery(W, s, [(11.95, -68.3), (11.85, -70.5), (11.2, -71.0), (11.3, -75), (11.6, -81.4), (11.65, -87), (11.55, -89.6), (11.3, -93.1)], PD+.025, lambda z: min(WX(max(z, -89.8)), L.edge(z)-.9), (0, 0))
        gallery(W, s, [(12.5, -67.6), (12.85, -69.2), (12.85, -71.6), (12.1, -72.7), (10.9, -72.9)], LOWD, lambda z: L.half(z, LOWD)-.05, (1, 0))
        for z in (-77.0, -81.9, -86.7): xh = L.half(z, 5.3)-.2; W.prism(sd([(xh, z-.34), (11.5, z-.34), (11.5, z+.34), (xh, z+.34)], s), 5.1, 7.5, 'rail'); W.cube(.5, .22, .86, s*11.4, 7.4, z, 'rail')
    # to port: the director's tub on the box over her second trunk, the one between her after guns, the square house under her second 25 mm, a case of rafts
    B = P('Side_Houses'); B.crease = 32; out.append(B); q = [(9.9, 17.0), (12.3, 16.7), (14.3, 16.35), (15.2, 15.75), (15.45, 14.8), (15.3, 13.9), (14.5, 13.2), (12.3, 12.95), (9.9, 12.7)]
    B.prism(smooth(q, 1), 8.3, 10.9, 'grey'); plate_(B, q[1:-1], 10.85, 11.55, th=.05); B.tube(at_(q[1:-1], 11.55), .06, 6, 'grey'); B.loft([[(lerp(11, x, k), y, lerp(14.8, z, k)) for x, z in q] for y, k in ((7.0, .72), (8.32, 1.0))], 'grey'); tubsight(B, 1, 14.15, 14.85, 10.85, 11.5, 13.35, 1.2); [B.tube([(lerp(11, x, 1.0)+.01, 8.35, z), (x+.01, 11.5, z)], .04, 5, 'grey') for x, z in q[2:-2:2]]
    for s, x, z, y in ((1, 13.1, -8.5, 10.35), (-1, 14.5, -83.7, 10.4)): plate_(B, sd([(WX(z)-.1, z+1.35), (x+.55, z+1.35), (x+1.15, z+.6), (x+1.15, z-.7), (x+.7, z-1.35), (WX(z)-.1, z-1.35)], s), y, GAL+.05, th=.05); B.prism(sd([(WX(z)-.1, z+1.35), (x+.55, z+1.35), (x+1.15, z+.6), (x+1.15, z-.7), (x+.7, z-1.35), (WX(z)-.1, z-1.35)], s), y-.06, y, 'grey'); tubsight(B, s, x, z, y, 11, 13.35 if s > 0 else 12.95, 1.0)
    q = [(9.7, 35.95), (17.2, 35.85), (17.05, 30.9), (14.0, 28.7), (9.7, 28.6)]; B.prism(q, 9.05, 11.24, 'grey'); [B.tube(at_(q, y), .05, 6, 'grey', closed=True) for y in (9.08, 11.2)]; [B.beam((17.14, 9.05, z), (17.14, 11.2, z), .05, .08, 'grey') for z in (33.4,)]; B.loft([[(lerp(10.5, x, k), y, lerp(33, z, .95)) for x, z in q] for y, k in ((7.9, .5), (9.07, .8))], 'grey')
    for s in S_:
        q = [(9.7, 51.45), (13.2, 51.45), (13.25, 46.5), (9.7, 46.5)]; B.prism(sd(q, s), 9.7, 12.5, 'canvas')
        for z in (50.25, 47.75): x = s*13.23; B.tube([(x, 10.2, z-1.05), (x, 10.2, z+1.05), (x, 11.75, z+1.05), (x, 11.75, z-1.05)], .06, 6, 'rail', closed=True); B.cube(.03, 1.5, 2.0, x+s*.01, 10.97, z, 'grey'); [B.cube(.06, .34, .3, x+s*.03, 10.75+(i % 2)*.45, z-.75+.3*i, 'rail') for i in range(6)]
        # railed stages high on her wall forward
        for z0, z1, y in ((79.5, 75.7, 11.35), (71.55, 68.1, 11.4)): stage(B, s, lambda z: WX(z), z0, z1, y, 1.75); [B.box(.5, .5, .5, s*(WX(z)+.28), y+.9, z, .04, 'rail') for z in run(z0-.7, z1+.6, 1.0)]
        q = [(7.05, 85.9), (9.0, 85.6), (9.35, 84.7), (9.0, 83.2), (8.5, 82.5), (7.3, 82.3)]; gallery(B, s, q, 10.0, None, (0, 0)); strut(B, (s*8.9, 9.8, 84.2), (s*7.1, 7.9, 82.6), .2)
        # the deep trough of plate along her fore hangar's shoulder, its stays
        q = [(5.0, 97.05), (8.75, 96.75), (8.65, 89.4), (6.9, 89.1)]; wl = lambda z: max(4.9, lin([(97.1, 5.0), (92.4, 5.0), (90.4, 5.9), (88.8, 6.65)])(z)); zs = run(97.0, 89.2, 1.95); f = [(5.0, 97.0), (8.75, 96.75), (8.65, 89.25), (6.55, 89.1), (5.8, 90.45), (5.0, 91.9)]; B.prism(sd(f[::-1], s), 11.75, 11.85, 'grey'); plate_(B, sd(f[:4][::-1], s), 11.75, 12.75, th=.06); B.tube(at_(sd(f[:4][::-1], s), 12.75), .06, 6, 'grey'); [B.beam((s*(8.74-.01*(97-z)), 11.8, z), (s*(8.74-.01*(97-z)), 12.72, z), .07, .09, 'grey') for z in zs[1:-1]]; [B.front([(s*5.0, 11.8), (s*8.6, 11.8), (s*8.6, 12.7), (s*5.0, 12.95)][::s], .05, z, mat='grey') for z in (94.6, 92.3)]
        for z in (96.8, 94.4, 92.2): B.rod((s*5.05, 11.8, z), (s*5.05, 12.98, z), .07, 6, 'grey')
    # the balcony round her hangar's fore end, its stair down to her forecastle
    o = [(6.95, 88.6), (6.6, 90.4), (5.35, 92.2), (4.5, 94.1), (2.4, 94.15), (0, 94.2)]; o = o+[(-x, z) for x, z in o[-2::-1]]; i_ = [(lin(sorted((x, z) for z, x in WQ[:7]))(x), x) for x in run(-6.5, 6.5, .9)]
    i_ = []
    for x in run(-6.5, 6.5, 1.0): i_.append((x, lin(sorted((a, b) for b, a in WQ[:7]))(abs(x))-.1))
    f = o+i_; B.prism(f, 9.45, 9.596, 'grey', top=False); B.prism(f, 9.595, 9.6, 'deck', bottom=False); B.tube(at_(o, 9.52), .08, 6, 'grey'); lines_on(B, o, 9.6, h=1.0, wires=3, every=1.3); B.stairs((-1.4, L.deck(1, 96.2)+.02, 96.4), (-1.4, 9.6, 94.25), .85); [B.rod((x, L.deck(x, 93.6), 93.6), (x, 9.46, 93.6), .08, 8, 'grey') for x in (-3.4, 3.4)]


# ---- the tubs of her 12.7 cm ------------------------------------------------------------------------------------------------------------------------------------
HA = [(12.95, 54.55, 9.68), (13.35, -44.6, 8.02), (13.2, -63.15, 8.02)]
def tubs(out):
    C = P('High_Angle_Tubs'); C.crease = 34; out.append(C)
    for s in S_:
        for i, (x, z, y) in enumerate(HA):
            w = (lambda q: L.half(q, 8.9)-.25) if i == 0 else (lambda q: L.edge(q)-.25)
            q = [(w(z+4.1), z+4.25), (14.5, z+3.75), (15.85, z+2.3), (15.95, z-2.2), (14.85, z-3.75), (w(z-4.1), z-4.3)] if i else [(w(z+3.5), z+3.75), (13.6, z+3.6), (15.2, z+2.2), (15.35, z-2.0), (14.0, z-3.45), (w(z-3.5), z-3.6)]
            o = [(max(u, w(v)), v) for u, v in q]; f = sd(o, s); ins = [(w(v)-.1, v) for v in run(q[-1][1], q[0][1], 2)]; fl = sd(o+ins, s); C.prism(fl, y-.14, y-.02, 'grey', top=False); C.prism(fl, y-.021, y, 'deck', bottom=False); plate_(C, f, y-.14, y+1.08, th=.05); C.tube(at_(f, y+1.08), .06, 6, 'grey'); C.tube(at_(f, y-.1), .06, 6, 'grey'); [C.beam((s*(u+.03), y-.1, v), (s*(u+.03), y+1.05, v), .05, .08, 'grey') for u, v in [(lerp(a[0], b[0], t), lerp(a[1], b[1], t)) for a, b in zip(o, o[1:]) for t in (0, .5)][1:]]
            [C.beam((s*(WX(v) if i else 11.6), y-.3, v), (s*(x+1.9), y-.2, v), .1, .22, 'grey') for v in (z-2.4, z, z+2.4)]
            zc = z+.75 if i else z-.2; yt, yb = (5.6, 2.35) if i else (7.05, 3.7); hx = L.half(zc, yt); k = 3.0 if i else 2.9
            R = []
            for t in run(0, 1, .12): yy = lerp(yb, yt, t); a, b = lerp(.5, 1.75, t**.8), lerp(.35, k, t**.72); xi = L.half(zc, yy); R.append([(s*(xi-.25+max(0, b+.25)*math.sin(c)), yy, zc+a*math.cos(c)) for c in [pi*j/18 for j in range(19)]])
            C.loft(R if s > 0 else [r[::-1] for r in R], 'grey'); C.tube(R[-1], .06, 6, 'grey'); C.prism([(q_[0], q_[2]) for q_ in (R[-1] if s < 0 else R[-1][::-1])], yt-.02, yt+.01, 'deck', bottom=False)
            C.lathe([(1.5, 0), (1.5, .08), (1.3, .2), (1.3, y-yt-.35), (1.55, y-yt-.13), (0, y-yt-.13)], s*(x-.1), yt, zc-.35, 'y', 36, 'grey'); [C.lathe([(1.33, 0), (1.33, .05)], s*(x-.1), yt+e, zc-.35, 'y', 36, 'grey') for e in (.8,)]
            C.lathe([(2.1, 0), (2.1, .035), (0, .035)], s*x, y, z, 'y', 44, 'grey')


# ---- her two funnels, turned out of her starboard side and down, standing a little over her deck ------------------------------------------------------------------------------
def funnels(out):
    A = P('Funnels'); A.crease = 34; out.append(A)
    for zc, hl in ((14.0, 4.15), (-1.95, 3.95)):
        path = [(10.6, 9.6, .96), (12.3, 11.1, .97), (13.4, 12.35, .98), (14.55, 13.35, .99), (15.95, 13.75, 1), (17.3, 13.35, 1), (18.35, 12.3, 1), (18.95, 10.9, 1), (19.3, 9.3, 1)]; P2 = smooth([(a, b) for a, b, _ in path], 4); n = 44; hw = 1.28; R = []; m = len(P2)
        for i, (x, y) in enumerate(P2):
            a, b = P2[max(0, i-1)], P2[min(m-1, i+1)]; tx, ty = b[0]-a[0], b[1]-a[1]; l = math.hypot(tx, ty); nx, ny = -ty/l, tx/l; k = lerp(.95, 1, min(1, i/12)); c = .72                # a long box in section, its corners cut and eased
            sec = [(hw, hl-c), (hw*.82, hl-.28), (hw*.35, hl), (-hw*.55, hl), (-hw, hl-.45), (-hw, -hl+.45), (-hw*.55, -hl), (hw*.35, -hl), (hw*.82, -hl+.28), (hw, -hl+c)]; R.append([(-(x+nx*u*k), y+ny*u*k, zc+v*k) for u, v in sec])
        A.loft(R, 'grey', caps=False); e, d = P2[-1], (P2[-1][0]-P2[-2][0], P2[-1][1]-P2[-2][1]); l = math.hypot(*d); d = (d[0]/l, d[1]/l); g = lambda t, k: [(q[0]-d[0]*t*1.0+(-(e[0]))*0+( -e[0]-q[0])*(1-k), q[1]+d[1]*t+(e[1]-q[1])*(1-k), zc+(q[2]-zc)*k) for q in R[-1]]
        M = [g(-.02, 1.04), g(.3, 1.05), g(.45, 1.0), g(.45, .9), g(-.6, .88), g(-1.7, .86)]; A.loft(M, 'black', caps=False); A.add(M[-1], [tuple(range(10)), tuple(range(10))[::-1]], 'black'); A.tube(M[2], .07, 6, 'black', closed=True)
        for z in run(zc-hl+.9, zc+hl-.9, 1.05): A.beam((-(e[0]+d[0]*.1-1.1*d[1]*-1*0-1.05*abs(d[1])), e[1]+d[1]*.1, z), (-(e[0]+d[0]*.1+1.05*abs(d[1])), e[1]+d[1]*.1, z), .05, .2, 'dark')
        for i in (6, 11, 16, 21, 26): A.tube([tuple(Vector(q)) for q in R[i]], .05, 5, 'grey', closed=True)
        for z in (zc-hl*.62, zc, zc+hl*.62): A.tube([(-(x+(-(P2[min(m-1, i+1)][1]-P2[max(0, i-1)][1]))/max(1e-6, math.hypot(P2[min(m-1, i+1)][0]-P2[max(0, i-1)][0], P2[min(m-1, i+1)][1]-P2[max(0, i-1)][1]))*(hw+.01)), y+(P2[min(m-1, i+1)][0]-P2[max(0, i-1)][0])/max(1e-6, math.hypot(P2[min(m-1, i+1)][0]-P2[max(0, i-1)][0], P2[min(m-1, i+1)][1]-P2[max(0, i-1)][1]))*(hw+.01), z) for i, (x, y) in enumerate(P2)], .04, 5, 'grey')
        for z in (zc-hl*.7, zc, zc+hl*.7): A.front([(-10.6, PD-.1), (-11.3, PD-.1), (-17.2, 11.2), (-16.4, 11.9), (-10.6, 10.2)], .1, z, mat='grey')
        A.prism([(-12.0, zc-hl-.5), (-10.5, zc-hl-.5), (-10.5, zc+hl+.5), (-12.0, zc+hl+.5)], PD-.05, 9.4, 'grey')


# ---- her wireless masts let down level, the wires between them ----------------------------------------------------------------------------------------------------------
def masts(out):
    M_ = P('Wireless_Masts'); out.append(M_); W = P('Aerials'); out.append(W)
    for s in S_:
        Q = []
        for z in (-44.5, -71.95):
            x0 = E(s, z)-.1; M_.tube([(s*x0, 12.3, z), (s*18, 12.38, z), (s*24.2, 12.45, z)], .17, 12, 'rail'); M_.tube([(s*x0, 12.3, z), (s*16.6, 12.36, z)], .24, 12, 'rail'); M_.ring(.5, .07, s*20.2, 12.42, z, 'x', 22, 7, 'rail'); M_.lathe([(.26, -.2), (.26, .2), (0, .2)], s*20.2, 12.42, z, 'x' if s > 0 else '-x', 14, 'rail'); M_.box(.9, .9, 1.1, s*(x0+.15), 12.25, z, .08, 'grey'); [M_.front([(s*(WX(z)-.05), 12.98), (s*(x0+.5), 12.75), (s*(x0+.5), 12.0), (s*(WX(z)-.05), 10.9)][::s], .09, z+d, mat='grey') for d in (-.5, .5)]
            a, b, t = (s*21.5, 15.1, z), (s*21.7, 10.3, z), (s*24.2, 12.45, z); M_.tube([a, b], .07, 7, 'rail'); [M_.rod(t, q, .035, 5, 'rail') for q in (a, b)]; M_.rod((s*16.5, 12.5, z), a, .025, 5, 'rail'); M_.rod((s*16.5, 12.2, z), b, .025, 5, 'rail'); Q.append((a, b, t))
            for q in (a, t): W.rod(q, (s*(E(s, z)+.05), 13.1, z+(9.5 if z > -50 else -9.5)), .02, 4, 'rail')
        for u, v in zip(Q[0], Q[1]): W.rod(u, v, .024, 4, 'rail')


# ---- her side boat and its davits -----------------------------------------------------------------------------------------------------------------------------------
def side_boats(out):
    B = P('Side_Boats'); out.append(B)
    for s in S_:
        if s < 0: continue
        boat(B, 15.3, PD-.35, 21.3, 8.2, 2.1, 1.15, 0); [davit_r(B, 1, 13.35, PD+.02, z, 3.0, 1.9, .1) for z in (24.0, 18.7)]; [B.rod((15.25, PD+2.9, z), (15.3, PD+.55, 21.3+(z-21.3)*1.1), .02, 4, 'rail') for z in (24.0, 18.7)]; [B.beam((13.4, PD-.1, z), (16.0, PD-.42, z), .12, .14, 'grey') for z in (23.0, 19.6)]
        B.box(1.0, .5, 2.6, 15.3, PD+.62, 21.5, .2, 'canvas')


# ---- her forecastle, the gun platform at her deck's fore end, the pillars ------------------------------------------------------------------------------------------------------
BY = 10.95; BOW = [(-3.3, 105.3), (0.0, 105.3), (3.3, 105.3)]
def forecastle(out):
    F = P('Forecastle'); F.crease = 34; out.append(F); u = lambda x, z: L.deck(x, z)
    F.tube([(0, y, L.stem(y)+.02) for y in (-5.5, -3, -1, 1, 3, 4.6, 6.2, 7.6, 8.4)], .1, 8, 'hull')
    zc = L.stem(5.4)+.06; F.lathe([(.6, -.12), (.6, .05), (.48, .09), (.19, .12), (0, .13)], 0, 5.5, zc, 'z', 32, 'brass'); [F.beam((.23*math.cos(a), 5.5+.23*math.sin(a), zc+.1), (.54*math.cos(a), 5.5+.54*math.sin(a), zc+.07), .085, .03, 'brass') for a in [2*pi*i/16 for i in range(16)]]
    F.tube([(0, 8.35, 112.8), (0, 12.7, 113.2)], .05, 8, 'rail')
    o = [(5.0, 99.0), (5.0, 106.6), (4.4, 107.75), (3.4, 108.3), (1.5, 108.45), (0, 108.45)]; o = o+[(-x, z) for x, z in o[-2::-1]]; F.prism(o, BY-.16, BY-.004, 'grey', top=False); F.prism(o, BY-.005, BY, 'deck', bottom=False); F.tube(at_(o, BY-.08), .09, 6, 'grey'); r = smooth(o, 1); lines_on(F, [(x*.985, z-.03) for x, z in r if z > 99.1], BY, h=1.0, wires=3, every=1.25)
    [F.beam((-4.9, BY-.3, z), (4.9, BY-.3, z), .12, .28, 'grey') for z in (99.4, 101.6, 103.6, 105.6, 107.4)]; [F.beam((x, BY-.3, 99.2), (x, BY-.3, 107.8), .1, .24, 'grey') for x in (-3.6, 0, 3.6)]
    F.lathe([(1.5, 0), (1.5, .1), (1.42, .18), (1.42, 1.15), (1.5, 1.2), (1.5, 1.32), (1.28, 1.36), (1.28, 2.55), (1.22, 2.68), (.8, 2.85), (0, 2.9)], 0, 9.95, 108.9, 'y', 44, 'grey'); [F.lathe([(.17, 1.2), (.17, 1.65), (.12, 1.7), (.12, 2.1), (.17, 2.15), (.17, 2.35), (0, 2.35)], 0, 12.0, 108.9, d, 14, 'rail') for d in ('x', '-x')]; [F.beam((e*1.0, 10.5, 107.9), (e*1.0, 10.5, 108.6), .14, .4, 'grey') for e in S_]
    for s in S_:
        for x, z, yt in ((1.15, 109.3, 9.98), (2.7, 107.3, BY-.15)): F.cube(.44, yt-u(x, z)+.1, .44, s*x, (yt+u(x, z)-.05)/2, z, 'grey'); F.box(.7, .1, .7, s*x, u(x, z)+.04, z, .02, 'grey')
        F.beam((s*1.15, 9.0, 109.3), (s*2.7, 9.0, 107.3), .1, .16, 'grey')
        pillar_(F, (s*4.35, sheer(102.1)+.0, 102.15), (s*7.5, U(0)-.05, 103.05), .46, .62, .56, .72, 24, .3); F.box(1.5, .1, 1.6, s*4.35, u(4.35, 102.1)+.04, 102.1, .03, 'grey')
        F.beam((s*4.95, BY-.2, 102.6), (s*6.5, BY-.15, 102.85), .12, .26, 'grey')
        F.stairs((s*5.0, u(5, 97.0)+.02, 97.1), (s*4.55, BY, 99.1), .8)
        F.box(1.1, 2.9, 1.5, s*3.0, u(3, 102.9)+1.47, 102.9, .05, 'grey'); F.cube(.03, 2.3, 1.1, s*3.57, u(3, 102.9)+1.4, 102.9, 'dark'); [F.box(.2, .3, .3, s*3.6, u(3, 102.9)+h, 102.9+d, .04, 'rail') for h, d in ((.6, .2), (1.3, -.2), (2.0, .2))]           # the case of her cable's gear
        lines_on(F, [(s*max(.05, L.edge(z)-.1), z) for z in [112.95, 112.3, 111.5]+run(110.4, 62.0, 2.0)], lambda x, z: sheer(z), h=1.05, wires=3, every=1.7); F.tube([(s*(L.edge(z)+.015), sheer(z)-.01, z) for z in [113.1, 112.6, 111.8]+run(110.6, 61.9, 1.5)], .06, 6, 'grey')
        pz = [(s*2.0, 109.0), (s*1.7, 105.5), (s*1.6, 102.8), (s*1.9, 99.6)]; q = [(x, u(x, z)+.07, z) for x, z in pz]
        for a, b in zip(q, q[1:]):
            n = round(math.dist(a, b)/.42)
            for i in range(n): t = (i+.5)/n; c = [lerp(a[k], b[k], t) for k in range(3)]; F.ring(.14, .045, *c, 'y' if i % 2 else 'x', 10, 5, 'dark')
        F.lathe([(.75, 0), (.75, .1), (.45, .2), (.4, .5), (.62, .7), (.62, .85), (0, .92)], s*1.9, u(1.9, 99.0), 99.0, 'y', 26, 'rail'); bitts_(F, s*4.9, u(4.9, 106.2), 106.2, s*.3) if False else bitts_(F, s*3.5, u(3.5, 110.0), 110.0, s*.5); bitts_(F, s*6.1, u(6.1, 98.2), 98.2, s*.2); vent_(F, s*6.2, u(6.2, 94.6), 94.6, .22, .7); vent_(F, s*5.4, u(5.4, 95.0), 95.0, .22, .7)
        with F.at(T(s*(L.half(91.5, 6.5)-.75), u(7, 90.8), 90.9)): F.lathe([(.42, -.95), (.42, .95), (0, .95)], 0, .62, 0, 'z', 18, 'dark'); [F.ring(.5, .07, 0, .62, d, 'z', 20, 7, 'rail') for d in (-.95, .95)]; [F.beam((-.4, 0, d), (-.2, .5, d), .08, .08, 'rail') or F.beam((.4, 0, d), (.2, .5, d), .08, .08, 'rail') for d in (-.95, .95)]; F.lathe([(0, -.95), (.42, -.95)], 0, .62, 0, 'z', 18, 'dark')
        v, za = 5.35, 108.6; a = math.atan2(-(L.half(za+.5, v)-L.half(za-.5, v)), 1.0); b = math.atan2(L.half(za, v+.4)-L.half(za, v-.4), .8)
        with F.at(T(s*(L.half(za, v)+.05), v, za) @ RY(s*(pi/2-a) if s > 0 else -(pi/2-a)) @ RX(b)): F.ring(.42, .1, 0, .35, 0, 'z', 20, 8, 'grey'); F.cube(.7, .6, .04, 0, .35, -.03, 'black'); F.beam((0, .5, .16), (0, -1.15, .16), .24, .22, 'dark'); [F.tube([(0, -1.2, .18), (e*.55, -.95, .2), (e*.95, -.25, .16)], .13, 8, 'dark') for e in S_]; F.beam((-.65, .45, .12), (.65, .45, .12), .15, .15, 'dark')
    # the raised strake along her side: it steps down where her side is thicker, and up again
    K = [(109.0, 6.2), (105.2, 5.75), (104, 5.55), (95.8, 5.4), (88.6, 4.94), (73.3, 4.39), (71.3, 4.19), (68.5, 1.85), (61, 1.5), (50.9, .95), (48.7, 2.31), (34.6, 2.27), (32.6, .74), (17.3, .7), (15.3, 2.22), (-42.6, 2.15), (-44.6, .58), (-63.4, .78), (-65.2, 2.38), (-83.2, 2.75), (-85.2, 1.65), (-96.3, 2.05), (-101.6, 4.75), (-106.2, 4.95), (-111.0, 5.0)]
    for s in S_:
        q = []
        for (a, h), (b, k) in zip(K, K[1:]): m = max(1, round((a-b)/2.0)); q += [(lerp(a, b, i/m), lerp(h, k, i/m)) for i in range(m)]
        q.append(K[-1]); F.tube([(s*(L.half(z, v)+.0), v, z) for z, v in q], .075, 6, 'grey')
        for z, v in SCUT: scut_(F, L, s, z, v)
    F.stairs((0, 0, 0), (0, 0, .001), .01) if False else None
SCUT = [(96.9, .9), (96.8, 3.27), (94.7, 3.03), (94.2, 5.85), (93.2, 5.77), (92.7, 2.76), (90.3, 2.65), (90.2, 5.52), (89.2, 5.46), (88.6, 2.61), (88.1, 5.44), (86.2, 2.56), (86.0, 5.45), (84.9, 5.4), (84.0, 2.57), (83.5, 5.43), (81.7, 2.54), (80.5, 5.42), (79.5, 5.41), (78.6, 2.57), (77.9, 5.34), (76.7, 5.38), (75.8, 2.52), (75.5, 5.36), (73.8, 5.34), (73.4, 2.47), (72.7, 5.34), (71.4, 5.38), (69.5, 5.35), (68.4, 5.36), (67.3, 5.35), (58.3, 2.59), (57.2, 2.48), (56.0, 2.36), (54.0, 2.26), (52.9, 2.2), (51.7, 2.19), (47.9, 4.97), (43.0, 1.28), (41.1, 1.35), (40.7, 4.83), (40.0, 1.32), (39.6, 4.83), (38.8, 1.31), (38.0, 4.85), (36.8, 1.32), (35.7, 1.34), (34.5, 1.3), (31.4, 1.39), (30.3, 1.39), (28.6, 1.38), (27.5, 1.38), (26.3, 1.37), (24.4, 1.36), (23.2, 1.36), (22.1, 1.37), (20.1, 1.36), (19.0, 1.35), (17.8, 1.35), (14.5, 1.29), (13.4, 1.36), (11.6, 1.37), (10.5, 1.35), (9.3, 1.39), (7.4, 1.37), (6.3, 1.37), (5.6, 4.95), (5.1, 1.38), (3.1, 1.37), (2.7, 4.96), (2.0, 1.37), (.8, 1.38), (.4, 4.95), (-4.2, 1.39), (-5.6, 1.36), (-6.7, 1.36), (-7.9, 1.36), (-9.4, 1.36), (-8.3, 4.99), (-9.4, 4.99), (-10.5, 1.36), (-11.8, 1.36), (-14.0, 1.36), (-15.2, 1.36), (-17.2, 1.35), (-18.2, 1.36), (-19.5, 1.33), (-21.4, 1.35), (-22.1, 5.04), (-22.6, 1.34), (-23.8, 1.33), (-24.4, 5.04), (-28.8, 1.34), (-30.2, 1.31), (-31.3, 1.34), (-32.5, 1.32), (-34.0, 1.3), (-35.1, 1.3), (-36.4, 1.26), (-39.3, 1.25), (-37.0, 4.99), (-39.4, 5.0), (-41.6, 1.28), (-46.8, 1.28), (-47.9, 1.29), (-49.6, 1.25), (-50.7, 1.32), (-51.9, 1.34), (-53.8, 1.39), (-54.9, 1.44), (-56.1, 1.47), (-58.1, 1.45), (-59.2, 1.51), (-60.4, 1.52), (-66.8, 1.7), (-67.9, 1.7), (-69.1, 1.69), (-70.7, 1.65), (-71.8, 1.68), (-73.0, 1.72), (-74.8, 1.76), (-75.9, 1.82), (-78.3, 1.86), (-81.8, 1.98), (-82.9, 2.04), (-84.2, 2.01), (-87.2, 2.1), (-88.5, 2.13), (-90.4, 2.27), (-91.7, 2.23), (-92.7, 2.23), (-96.0, 2.6), (-97.3, 2.7), (-98.6, 2.8), (-99.9, 2.9)]


# ---- her quarterdeck, the boats stowed over it, the pillars under her deck's after end ------------------------------------------------------------------------------------------
def quarterdeck(out):
    F = P('Quarterdeck'); F.crease = 34; out.append(F); u = lambda x, z: L.deck(x, z)
    F.front([(-L.edge(-93.2)+.02, QD-.1), (L.edge(-93.2)-.02, QD-.1), (L.edge(-93.2)-.02, 7.5), (-L.edge(-93.2)+.02, 7.5)], .1, -93.52, mat='grey')
    with F.at(T(0, 0, -93.58) @ RY(pi)): [F.door(x, QD+.12, 0, 'z+', .78, 1.7) for x in (-5.4, 5.4, -1.0)]; [F.port(x, QD+1.45, 0, 'z+', .17) for x in (-7.4, -3.4, 2.2, 3.4, 7.4)]
    with F.at(T(0, 0, HB-.02) @ RY(pi)): [F.door(x, PD+.1, 0, 'z+', .78, 1.75) for x in (-4.6, 4.6)]; [F.port(x, 10.3, 0, 'z+', .17) for x in (-6.0, -3.0, -1.0, 1.0, 3.0, 6.0)]
    for s in S_:
        lines_on(F, [(s*(L.edge(z)-.09), z) for z in run(-94.1, -111.9, 1.6)+[-112.7]]+[(s*.25, -113.05)], lambda x, z: sheer(z), h=1.0, wires=3, every=1.5); F.tube([(s*(L.edge(z)+.015), sheer(z)-.01, z) for z in run(-93.9, -113.1, 1.1)], .06, 6, 'grey'); F.tube([(s*(L.edge(z)+.01), sheer(z)-.02, z) for z in run(51.0, -93.2, 2.0)], .05, 6, 'grey')
        F.stairs((s*4.3, QD+.05, -96.0), (s*4.3, 7.55, -93.6), .85); lines_on(F, [(x*s, -93.2) for x in (6.5, 3.5, .1)], 7.52, h=1.0, wires=3, every=1.5)
        for x, z in ((4.35, -106.3), (1.5, -111.5), (4.95, -105.3)): F.lathe([(.16, 0), (.16, .7), (.4, .78), (.42, .88), (.2, .98), (0, 1.0)], s*x, u(x, z), z, 'y', 18, 'rail')
        bitts_(F, s*5.9, u(5.9, -102.0), -102.0, -s*.2); bitts_(F, s*2.6, u(2.6, -110.0), -110.0, -s*.4); F.box(1.0, .5, 1.6, s*1.3, u(1, -108.6)+.2, -108.6, .12, 'rail')
        for (x0, z0), (x1, z1), a in (((4.35, -97.3), (4.6, -96.9), .3), ((4.35, -99.3), (4.6, -99.6), .3), ((3.2, -101.7), (5.6, -103.2), .5)): pillar_(F, (s*x0, u(x0, z0)-.02, z0), (s*x1, U(0)-.05, z1), a, a*1.1, a*1.15, a*1.25, 24, .3); F.box(a*3, .1, a*3, s*x0, u(x0, z0)+.03, z0, .03, 'grey')
    F.tube([(0, 6.1, -112.9), (0, 9.6, -113.2)], .05, 8, 'rail'); F.lathe([(.5, 0), (.5, .2), (.3, .3), (.28, .8), (.45, .9), (0, 1.0)], 0, u(0, -105.6), -105.6, 'y', 22, 'rail')
    B = P('Boats'); out.append(B); y = 8.25                                                    # two motor boats and two cutters on cradles under her deck
    for x, z, l, w in ((2.45, -98.6, 10.8, 2.5), (-2.45, -98.6, 10.8, 2.5)): cradle(B, x, u(x, z), z+.2, l-3.0, y-u(x, z)-.05); picket(B, x, y, z, l, w, 1.2, pi)
    for s in S_: boat(B, s*6.3, 7.75, -99.8, 11.6, 2.5, 1.5, pi); cradle(B, s*6.1, u(6, -98), -99.0, 5.6, 7.75-u(6, -98)-.03)


# ---- her island ------------------------------------------------------------------------------------------------------------------------------------------------
I_ = lambda q: sd([(a, z) for a, z in q], -1)                                                  # outlines given outboard (to starboard) positive, from ahead aft
def ring_(q): o = [(-a, z) for a, z in q]; return o if sum(u[0]*v[1]-v[0]*u[1] for u, v in zip(o, o[1:]+o[:1])) > 0 else o[::-1]
def line_(q): return [(-a, z) for a, z in q]
DR = (10.8, 36.75, 1.6)
def island(out):
    B = P('Island'); B.crease = 30; out.append(B); ca, cz, r = DR
    lo = [(9.05, 36.5), (9.05, 40.95), (9.3, 41.75), (10.3, 42.5), (11.2, 42.9), (12.6, 42.7), (13.2, 41.7), (13.3, 36.5), (12.9, 35.5), (12.0, 34.95), (10.8, 34.8), (9.7, 35.2)]; B.prism(ring_(lo), FD-.03, 17.46, 'grey', bottom=False); [B.tube(at_(ring_(lo), y), w, 6, 'grey', closed=True) for y, w in ((FD+.05, .06), (15.75, .025))]
    le = [(8.85, 36.9), (8.85, 40.9), (9.1, 42.1), (9.6, 42.75), (10.4, 43.55), (12.7, 43.55), (13.6, 42.7), (13.6, 37), (13.2, 36.0), (12.6, 35.4), (10.8, 34.85), (9.5, 35.6)]; B.prism(ring_(le), 17.45, 17.64, 'grey'); B.prism(ring_(le), 17.64, 17.65, 'deck', bottom=False); B.tube(at_(ring_(le), 17.55), .07, 6, 'grey', closed=True)
    [B.side([(43.5, 17.45), (42.75, 17.45), (42.75, 16.9)], .1, -a, mat='grey') for a in (10.6, 11.4, 12.2)]; B.front([(-13.28, 17.45), (-13.28, 16.9), (-13.58, 17.45)], .1, 41.0, mat='grey'); B.front([(-13.28, 17.45), (-13.28, 16.9), (-13.58, 17.45)], .1, 38.6, mat='grey')
    B.door(-9.05, FD+.14, 39.87, 'x+', .95, 2.3)
    for v, zs in ((16.78, (40.25, 37.2)), (14.9, (38.3, 36.9))): [B.port(-9.05, v, z, 'x+', .17) for z in zs]
    for v in (16.78, 14.95): B.push(T(-9.75, v, 42.1) @ RY(.62)); B.port(0, 0, 0, 'z+', .17); B.pop(); [B.port(-13.28, v, z, 'x-', .17) for z in (40.6, 38.4)]; B.push(T(-11.9, v, 42.81) @ RY(-.14)); B.port(0, 0, 0, 'z+', .17); B.pop()
    # the drum of her director, from the deck house up through her bridge: its lid, the finder's arms out of it
    B.lathe([(r, 0), (r, 23.2-17.6)], -ca, 17.6, cz, 'y', 56, 'grey'); B.lathe([(r+.06, -.08), (r+.06, .1), (r-.02, .14), (r-.1, .1), (0, .18)], -ca, 23.22, cz, 'y', 56, 'grey'); [B.cube(.06, .05, .06, -ca+(r-.14)*math.cos(t), 23.36, cz+(r-.14)*math.sin(t), 'grey') for t in [2*pi*i/24 for i in range(24)]]; [B.tube([(-ca+(r+.012)*math.cos(t), v, cz+(r+.012)*math.sin(t)) for t in [2*pi*i/48 for i in range(48)]], .025, 4, 'grey', closed=True) for v in (21.5, 22.9)]
    for d, X in ((1, 'x'), (-1, '-x')): B.lathe([(.36, r-.15), (.36, r+.16), (.25, r+.2), (.25, r+.95), (.3, r+1.0), (.3, r+1.35), (.25, r+1.4), (.19, r+1.45), (.19, r+1.56), (0, r+1.56)], -ca, 22.33, cz+.05, X, 22, 'rail')
    # the sloping roof abaft her bridge: a box platform at the drum's after side, a rolled raft under it
    B.cube(1.5, .9, .95, -11.55, 22.0, 34.95, 'grey'); B.cube(1.6, .07, 1.05, -11.55, 22.48, 34.95, 'grey'); B.beam((-11.0, 21.55, 35.0), (-10.9, 20.7, 35.4), .1, .12, 'grey'); B.beam((-12.1, 21.55, 35.0), (-11.9, 20.7, 35.6), .1, .12, 'grey'); B.lathe([(.28, -.85), (.34, -.7), (.34, .7), (.28, .85), (0, .88)], -10.9, 19.75, 34.85, 'x', 18, 'rail'); B.lathe([(0, -.88), (.28, -.85)], -10.9, 19.75, 34.85, 'x', 18, 'rail'); [B.beam((-10.9+e, 19.4, 34.8), (-10.9+e, 19.4, 35.4), .1, .1, 'grey') for e in (-.5, .5)]
    # the pole on its two pairs of struts, the small yard on it
    px, pz = -8.87, 33.9; B.tube([(px, 21.1, pz), (px, 24.6, pz), (px, 26.45, pz)], .09, 10, 'rail'); [B.lathe([(.15, 0), (.15, .12), (0, .12)], px, y, pz, 'y', 12, 'rail') for y in (25.35, 25.75, 26.35)]; B.tube([(px, 25.5, pz-.35), (px, 25.5, pz+1.2)], .05, 7, 'rail')
    for y0, y1 in ((21.3, 21.55), (22.5, 22.6)): [B.rod((px, y0, pz), (-ca+(r-.05)*math.cos(t), y1, cz+(r-.05)*math.sin(t)), .06, 7, 'rail') for t in (-.28, -1.9)]
    B.rod((px, 21.3, pz), (px, 22.5, pz), .05, 6, 'rail')
    # the after platform, one deck down, on its own house; the stairs up to it and on up to the ledge
    h = [(9.05, 36.5), (9.05, 33.2), (9.5, 32.4), (10.5, 32), (12.3, 32), (13.1, 33), (13.2, 36)]; B.prism(ring_(h), FD-.03, 15.76, 'grey', bottom=False); B.tube(at_(line_(h), FD+.05), .06, 6, 'grey')
    f = [(9.0, 36.5), (9.0, 32.05), (9.45, 31.5), (11.6, 31.4), (12.6, 32.06), (13.0, 33.35), (13.25, 36.2)]; B.prism(ring_(f), 15.73, 15.845, 'grey', top=False); B.prism(ring_(f), 15.845, 15.85, 'deck', bottom=False); q = line_(f)
    B.wall([(-9.0, 36.9), (-9.0, 32.05)], 15.75, 16.7, .05); [B.beam((-8.95, 15.76, 32.15+.53*k), (-8.95, 16.68, 32.15+.53*k), .05, .07, 'grey') for k in range(10)]; B.wall([(-9.3, 31.7), (-9.45, 31.5), (-11.6, 31.4), (-12.6, 32.06), (-13.0, 33.35), (-13.25, 36.2)], 15.75, 16.7, .05); [B.tube([(x, 16.7, z) for x, z in w], .05, 6, 'grey') for w in ([(-9.0, 36.9), (-9.0, 32.05)], [(-9.3, 31.7), (-9.45, 31.5), (-11.6, 31.4), (-12.6, 32.06), (-13.0, 33.35), (-13.25, 36.2)])]
    for v, zs in ((14.95, (35.2, 33.6)),): [B.port(-9.05, v, z, 'x+', .17) for z in zs]
    B.stairs((-9.5, FD+.01, 29.9), (-9.45, 15.85, 31.75), .66); B.stairs((-9.5, 15.85, 33.0), (-9.9, 17.64, 34.95), .7); B.box(.7, .8, .5, -12.4, 16.26, 34.6, .04, 'grey')
    # floats lashed along its foot
    for q_ in ([(-9.0, 39.15), (-8.72, 38.6), (-8.66, 36.2), (-8.7, 33.9), (-9.0, 33.35)], [(-8.85, 40.75), (-8.72, 41.3), (-9.05, 42.2), (-9.85, 42.95), (-10.5, 43.25)]): c = smooth(q_, 5); m = len(c); B.loft([[(x+math.cos(t)*k*math.cos(h_), FD+.02+.42*(1+math.sin(t)*k/.42), z+math.cos(t)*k*math.sin(h_)) for t in [2*pi*j/18 for j in range(18)]] for (x, z), k, h_ in [((c[i][0], c[i][1]), .43*min(1, math.sin(pi/2*min(1, (min(i, m-1-i)+.25)/5))), math.atan2(-(c[min(m-1, i+1)][0]-c[max(0, i-1)][0]), c[min(m-1, i+1)][1]-c[max(0, i-1)][1])) for i in range(m)]], 'rail'); None


BF = 19.8                                                                               # her bridge's open top
def bridge(out):
    B = P('Bridge'); B.crease = 28; out.append(B); ca, cz, r = DR; w = [(9.26, 36.95), (9.0, 37.3), (9.0, 41.85), (9.25, 42.3), (10.5, 43.4), (12.5, 43.4), (13.4, 42.6), (13.4, 37.5), (12.3, 36.95)]; W = line_(w)
    y0, y1, a, b = 17.6, BF, 18.87, 19.7
    segs = list(zip(W, W[1:])); wins = None
    B.wall(W, y0, a, .06); B.wall(W, b, y1, .06); [B.tube(at_(W, y), .035, 5, 'grey') for y in (17.72, a-.04, b+.03)]
    for i, (p, q) in enumerate(segs):
        l = math.dist(p, q); at = lambda t: (lerp(p[0], q[0], t/l), lerp(p[1], q[1], t/l)); yaw = math.atan2(-(q[1]-p[1]), q[0]-p[0])
        open_ = {1: [(.22, 1.13), (2.0, 2.95), (3.55, 4.45)], 3: [(.2, 1.45)], 4: [(.14, .92), (1.08, 1.86)], 5: [(.2, 1.0)], 6: [(.5, 1.4), (2.3, 3.2), (4.0, 4.9)]}.get(i, [])
        t = 0
        for u, v in open_+[(l, l)]:
            if u-t > .01: B.wall([at(t), at(u)], a-.01, b+.01, .06)
            if v > u: m = at((u+v)/2); g = at(u), at(v); V = [(g[0][0], a, g[0][1]), (g[1][0], a, g[1][1]), (g[1][0], b, g[1][1]), (g[0][0], b, g[0][1])]; B.add(V, [(0, 1, 2, 3)], 'glass'); B.add(V, [(3, 2, 1, 0)], 'glass'); B.tube(V, .035, 5, 'grey', closed=True)
            t = v
    B.prism(ring_([(9.0, 37.3), (9.25, 36.9), (12.9, 36.9), (13.4, 37.5), *[(-x, z) for x, z in W[::-1][1:-1]]]) if False else ring_(w), y0+.05, y0+.06, 'deck', bottom=False)
    # the open bridge over it: its floor, the bulwark stepped out over her face, the ribbed lookouts' box at its port bow
    fl = [(13.5, 37.5), (13.5, 42.5), (12.75, 43.7), (12.75, 44.3), (10.8, 44.3), (10.87, 42.95), (8.65, 41.45), (8.55, 39.2), (9.14, 37.65), (9.6, 36.9), (12.6, 36.9)]; B.prism(ring_(fl), BF-.06, BF+.095, 'grey', top=False); B.prism(ring_(fl), BF+.095, BF+.1, 'deck', bottom=False)
    bw = line_([(13.35, 37.3)]+fl[0:5]); bp = line_([(10.87, 42.95), (8.65, 41.45), (8.55, 39.2), (9.14, 37.65), (9.4, 37.35)]); [B.wall(q, BF-.05, 21.1, .05) or B.tube(at_(q, 21.1), .055, 6, 'grey') or B.tube(at_(q, BF-.03), .045, 6, 'grey') for q in (bw, bp)]
    lk = line_([(10.8, 44.33), (9.15, 44.33), (8.57, 43.4), (8.72, 42.4), (8.36, 42.16), (8.26, 41.76), (8.58, 41.43)]); f = ring_([(10.8, 44.33), (9.15, 44.33), (8.57, 43.4), (8.72, 42.4), (8.36, 42.16), (8.26, 41.76), (8.58, 41.43), (10.87, 42.95)]); B.prism(f, 19.62, 19.755, 'grey', top=False); B.prism(f, 19.755, 19.76, 'deck', bottom=False); B.wall(lk, 19.65, 20.8, .05); B.tube(at_(lk, 20.8), .05, 6, 'grey'); B.tube(at_(lk, 19.68), .05, 6, 'grey')
    for p, q in zip(lk, lk[1:]): n = max(1, round(math.dist(p, q)/.42)); [B.beam((lerp(p[0], q[0], i/n), 19.68, lerp(p[1], q[1], i/n)), (lerp(p[0], q[0], i/n), 20.78, lerp(p[1], q[1], i/n)), .05, .09, 'grey') for i in range(n+1)]
    B.beam((-11.3, 19.0, 43.4), (-11.3, 19.72, 44.25), .06, .1, 'grey'); B.beam((-12.4, 19.0, 43.4), (-12.4, 19.72, 44.25), .06, .1, 'grey'); B.beam((-9.6, 18.9, 42.5), (-9.0, 19.65, 43.6), .06, .1, 'grey')
    B.push(T(-8.52, 20.55, 39.9) @ RY(pi/2)); B.lathe([(.28, 0), (.28, .16), (.2, .2), (.2, .3), (0, .3)], ax='z', seg=6, mat='rail'); B.pop()
def bridge_gear(out):
    B = P('Bridge_Gear'); out.append(B); y = BF+.1
    def stand_(x, z, h, t=.42): B.lathe([(.2, 0), (.2, .06), (.09, .14), (.08, h-.08), (.14, h), (0, h)], x, y, z, 'y', 12, 'grey'); B.box(t, .12, t*.9, x, y+h+.04, z, .03, 'dark')
    for x, z, h in ((-10.0, 41.4, 1.35), (-10.9, 42.3, 1.45), (-12.3, 42.6, 1.35), (-9.5, 39.6, 1.2), (-12.7, 40.0, 1.25)): stand_(x, z, h)
    B.lathe([(.22, 0), (.2, .1), (.05, .75), (.02, .8), (.02, 2.0), (0, 2.0)], -9.25, 19.76, 43.5, 'y', 12, 'grey')
    B.box(.6, .95, .5, -11.0, y+.48, 39.3, .05, 'grey'); B.lathe([(.3, 0), (.3, .1), (.16, .2), (.14, .8), (.24, .95), (.22, 1.1), (.1, 1.2), (0, 1.2)], -10.9, y, 41.0, 'y', 18, 'grey')                # her standard compass, a chart box
    # the lattice aerial on its post: a plate half way, the frame at its head
    px, pz = -12.3, 41.0; B.tube([(px, y, pz), (px, 22.57, pz)], .11, 10, 'grey'); B.lathe([(.3, 0), (.3, .07), (0, .07)], px, y, pz, 'y', 14, 'grey'); B.box(.75, .1, .75, px, 22.57, pz, .03, 'grey'); B.lathe([(.18, 0), (.14, .3), (0, .3)], px, 22.6, pz, 'y', 12, 'grey'); B.tube([(px, 22.6, pz), (px, 24.95, pz)], .055, 8, 'grey')
    with B.at(T(px, 25.25, pz) @ RY(1.25)): B.tube([(-.52, -.45, 0), (.52, -.45, 0), (.52, .45, 0), (-.52, .45, 0)], .035, 5, 'dark', closed=True); [B.rod((-.52+.26*i, -.45, 0), (-.52+.26*i, .45, 0), .02, 4, 'dark') for i in (1, 2, 3)]; [B.rod((-.52, v, 0), (.52, v, 0), .02, 4, 'dark') for v in (-.15, .15)]; [B.rod((e*.3, v, -.0), (e*.3, v, .28), .03, 4, 'dark') for e in S_ for v in (-.3, 0, .3)]; B.rod((0, -.45, 0), (0, .45, 0), .04, 5, 'dark')
    # a signal lamp at her starboard bow
    x, z = -12.45, 43.75; B.lathe([(.14, 0), (.14, .05), (.07, .1), (.07, 1.1), (0, 1.1)], x, y, z, 'y', 12, 'grey'); B.push(T(x, y+1.35, z) @ RY(-.5)); B.box(.56, .62, .5, 0, 0, 0, .06, 'grey'); B.lathe([(.25, .325), (0, .33)], ax='z', seg=20, mat='glass'); B.tube([(-.3, 0, 0), (-.3, -.25, 0), (.3, -.25, 0), (.3, 0, 0)], .03, 5, 'grey'); B.pop()
def signal_mast(out):
    M_ = P('Signal_Mast'); out.append(M_); Y = .05; a, b, t = Vector((-13.94, 12.6, 29.1)), Vector((-14.21, 12.6, 29.5)), Vector((-13.62, 26.66, 29.25))
    c = Vector((-13.6, 20.33, 29.3)); d = [(-14.05, 28.85), (-14.05, 29.7), (-13.2, 29.3)]; [M_.tube([(x, 12.7, z), tuple(c+(Vector((x, 20.3, z))-c)*.35)], .09, 9, 'grey') for x, z in d]
    for i in range(7):
        k = (i+.5)/8; y = lerp(12.7, 20.3, k); g = lambda q: tuple(Vector((lerp(q[0], lerp(c.x, q[0], .35), k), y, lerp(q[1], lerp(c.z, q[1], .35), k)))); [M_.rod(g(d[j]), g(d[(j+1) % 3]), .035, 4, 'grey') for j in range(3)]
    q = [(-13.6, 30.35), (-12.6, 29.3), (-13.6, 28.25), (-14.6, 29.3)]; M_.prism(q if sum(u[0]*v[1]-v[0]*u[1] for u, v in zip(q, q[1:]+q[:1])) > 0 else q[::-1], 20.28, 20.4, 'grey'); M_.tube(at_(q, 20.34), .05, 5, 'grey', closed=True); M_.lathe([(.16, 0), (.12, .4), (0, .4)], c.x, 20.4, c.z, 'y', 12, 'grey'); M_.tube([(c.x, 20.3, c.z), (c.x, 24, c.z), tuple(t)], .07, 9, 'grey')
    u, v = Vector((-14.77, 25.2, 29.46)), Vector((-12.43, 25.2, 29.1)); M_.tube([tuple(u), tuple(v)], .05, 7, 'grey'); [M_.rod(tuple(e), (c.x, 26.5, c.z), .014, 4, 'rail') for e in (u, v)]; M_.front([(-13.3, 12.4), (-14.4, 12.4), (-14.4, 12.7), (-13.1, 12.7)][::-1], 1.1, 29.3, mat='grey')
    lx, lz = -12.35, 30.6; M_.box(.55, 1.3, 1.1, lx, FD+.64, lz, .03, 'grey'); [M_.cube(.03, .22, .2, lx+.28, FD+.35+.28*j, lz-.38+.25*i, 'dark') for i in range(4) for j in range(4)]                                     # her flags in their locker, the halyards down to it
    for i in range(8): s = (i+.5)/8; M_.rod(tuple(u.lerp(v, s)), (lx-.05, FD+1.28, lz-.45+.9*s), .012, 3, 'rail')
    for i in range(4): M_.rod((-13.45, 21.0, 42.4-i*.2), (-13.3-.1*i, FD-.05, 47.2-.35*i), .012, 3, 'rail')
    # a mushroom-headed vent at her deck's edge before her island, the rails abaft it
    M_.lathe([(.34, 0), (.34, 2.2), (.55, 2.35)], -15.1, 12.2, 45.1, 'y', 20, 'grey'); M_.lathe([(.56, 0), (.56, 1.1), (.5, 1.2), (0, 1.25)], -15.1, 14.55, 45.1, 'y', 8, 'grey'); M_.lathe([(0, -.01), (.56, 0)], -15.1, 14.55, 45.1, 'y', 8, 'grey'); M_.beam((-12.9, 12.5, 45.1), (-15.1, 12.4, 45.1), .5, .5, 'grey')
    f = [(-13.2, 28.6), (-14.35, 28.6), (-14.4, 25.9), (-13.4, 24.9)]; M_.prism([(-13.0, 28.6), (-13.0, 24.8), (-13.4, 24.8), (-14.45, 25.85), (-14.45, 28.65)], 12.85, 13.0, 'grey'); lines_on(M_, f[1:], 13.0, h=1.05, wires=3, every=1.1); M_.prism([(-12.3, 24.4), (-12.3, 20.6), (-12.55, 20.6), (-13.3, 24.4)], 12.85, 13.0, 'grey'); lines_on(M_, [(-13.15, 24.2), (-12.5, 20.8)], 13.0, h=1.05, wires=3, every=1.1)
    for z in (24.0, 20.2): x = -(E(-1, z)+.75); M_.tube([(x, 11.6, z), (x, 13.9, z)]+[(x-.55*(1-math.cos(t)), 13.9+.55*math.sin(t), z) for t in [pi*i/8 for i in range(1, 9)]], .07, 8, 'rail'); M_.beam((x+.9, 11.7, z), (x, 11.7, z), .1, .12, 'grey')
PARTS = [flight_deck, hangar, trunks, galleries, tubs, funnels, masts, side_boats, forecastle, quarterdeck, island, bridge, bridge_gear, signal_mast]
