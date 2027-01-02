"""Steel Currents: Naval Battles. The Akagi over her hull, traced off the owner's five pictures of her (2 Jan 2027): every outline here was read through the cameras solved for them. Her
island first, then her flight deck and what carries it, her hangar's sides, her galleries and tubs, the boat deck under her after end, her two lattice masts a side. What the pictures
do not show, her funnels under the starboard edge, is worked out as she had it. Metres: x port, y over the water, z from her middle. `akagi.py` puts her together."""
from ijncv_up import *
import ijn as jn
from kriegsmarine import cradle
from ijn import whole
from akagi_form import L, sheer, PD, LD, QD
from repulse_up import picket, boat

FD = 19.4
FDY = table([(-128.1, 16.0), (-124, 16.68), (-118.7, 17.35), (-112, 18.02), (-104, 18.5), (-92, 18.88), (-78, 19.18), (-60, FD), (-30, FD), (100, FD), (112, FD), (116, 19.25), (119.5, 18.95), (121.5, 18.45), (123.2, 17.9)])
EPQ = [(123.2, 9.55), (121.4, 10.0), (111, 10.9), (99, 11.7), (91, 12.5), (84, 13.1), (70, 13.9), (60, 14.35), (50, 14.7), (36, 15.15), (18.6, 15.55), (.3, 15.95), (-.6, 15.2), (-5.2, 15.2), (-6.3, 15.65), (-13.8, 15.7), (-14.8, 15.0), (-21.5, 15.15), (-23.4, 15.4), (-45.5, 15.6), (-46.7, 16.35), (-59, 16.3), (-87, 16.4), (-92, 16.3), (-104, 15.6), (-115, 14.6), (-118.7, 14.2), (-124, 13.3), (-128.1, 12.55)]
ESQ = [q for q in EPQ if q[0] > 55]+[(50, 14.8), (36, 15.1), (7.6, 15.1), (2, 15.0), (.7, 14.1), (-1, 13.9), (-9.8, 14.8), (-12.4, 14.15), (-24, 13.7), (-45, 13.8), (-46.2, 14.6), (-67, 14.9), (-88, 15.0), (-92, 15.1)]+[q for q in EPQ if q[0] < -100]
from stepform import lin
EP, ES = lin(EPQ), lin(ESQ); ZF, ZA = 123.2, -128.1
def E(s, z): return (EP if s > 0 else ES)(z)
KN = sorted({z for z, _ in EPQ+ESQ}|{116, 119.5, 112, -112, -60})
U = lambda z: FDY(z)-.5
LIFTS = [(7.9, 41.3, 52.7), (6.0, -17.3, -5.2), (4.25, -83.0, -70.5)]
def uq(zs):
    o = []
    for z in sorted(zs):
        if not o or z-o[-1] > 1e-3: o.append(z)
    return o
def stations(a, b, step, more=()): a, b = min(a, b), max(a, b); return uq({round(z, 4) for z in run(a, b, step)}|{z for z in KN if a < z < b}|{z for z in more if a < z < b})


# ---- her flight deck -------------------------------------------------------------------------------------------------------------------------
def flight_deck(out):
    D_ = P('Flight_Deck'); D_.solid = True; out.append(D_); Q = P('Deck_Girders'); out.append(Q)
    def sheet(p, y_, mat, inset, grow, upw):
        fs = sorted({ZA, ZF, *KN, *run(ZA, ZF, 4.0)}|{v for _, a, b in LIFTS for v in (a-grow, b+grow)})
        for a, b in zip(fs, fs[1:]):
            if b-a < 1e-6: continue
            c = (a+b)/2; hole = next((h for h, u, v in LIFTS if u-grow < c < v+grow), None)
            for lo, hi in ((-1, 1),) if hole is None else ((-1, 'a'), ('b', 1)):
                X = lambda k, z: k*(E(k, z)-inset) if k in (-1, 1) else -(hole+grow) if k == 'a' else hole+grow
                V = [(X(lo, a), y_(a), a), (X(hi, a), y_(a), a), (X(hi, b), y_(b), b), (X(lo, b), y_(b), b)]; p.add(V, [(0, 3, 2, 1)[::-1] if not upw else (0, 3, 2, 1)], mat)
    sheet(D_, FDY, 'deck', 0, 0, True); sheet(Q, U, 'dark', .2, .7, False)
    F = P('Deck_Edges'); out.append(F)
    for s in S_:
        zs = uq({ZA, ZF, *KN}|set(run(ZA, ZF, 3.0))); o = [(s*E(s, z), z) for z in zs][::-1]; q = o[::-1] if s > 0 else o
        F.wall(q, lambda x, z: U(z)-.18, lambda x, z: FDY(z)-.004, .07, 'grey'); F.tube([(x+s*.05, FDY(z)-.07, z) for x, z in o], .075, 6, 'rail'); F.tube([(x+s*.02, U(z)-.16, z) for x, z in o], .05, 5, 'grey')
        for z in (107.5, 92.6, 73.5, 59.4, 20.5, 11.6, -50.5, -66.5, -79.5, -104.6, -113.5, -126.3):       # the small pale lamps along her edge
            x = s*(E(s, z)+.16); F.lathe([(.2, -.1), (.2, .05), (.12, .1), (.16, .2), (.16, .4), (.08, .48), (0, .5)], x, FDY(z)-.1, z, 'y', 12, 'rail')
        for z in (84, 64, 34, 22, -28, -56, -73, -95): x = s*E(s, z); F.box(.42, .3, .7, x+s*.2, U(z)-.02, z, .03, 'grey')             # the sheaves of her wires
    for z, d, R_ in ((ZF, 1, .16), (ZA, -1, .2)):                                     # a rounded lip at either end
        y0 = FDY(z); g = -.3*d if d > 0 else 0; a, b = -E(-1, z), E(1, z); R = [(y0-R_*(1-math.cos(t))*1.3, z+d*R_*math.sin(t)) for t in [pi*.62*i/8 for i in range(9)]]; V = [(x, y, q) for y, q in R for x in (a, b)]; n = len(R); FF = [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(n-1)]
        F.add(V, FF+[k[::-1] for k in FF], 'grey'); F.tube([(a, R[-1][0], R[-1][1]), (b, R[-1][0], R[-1][1])], .07, 6, 'rail'); [F.tube([(x, y, q) for y, q in R], .05, 5, 'rail') for x in (a, b)]
    # what carries it forward of her hangar and abaft it: trussed girders across, more of them along her, their ties
    for f0, f1, m in ((HF+1.3, ZF-1.0, 1.9), (ZA+1.0, HB-1.0, 1.9)):
        for z in run(f0, f1, m): a, b = -E(-1, z)+.25, E(1, z)-.25; Q.slab(a, b, U(z)-.36, U(z)+.02, z-.05, z+.05, 'grey'); Q.slab(a, b, U(z)-.42, U(z)-.36, z-.12, z+.12, 'grey')
    for z, n in ((121.4, 12), (118.0, 12), (113.4, 12), (109.0, 12), (-92.5, 14), (-99, 14), (-106.4, 14), (-113, 14), (-118.8, 14), (-124.5, 12)): w = min(E(1, z), E(-1, z))-.35; truss(Q, -w, w, U(z)-.05, U(z)-(1.15 if z > -124 and z < 120 else .7), z, n)
    for s in S_:
        truss_z(Q, lambda z: s*(E(s, z)-.5), lambda z: U(z)-.05, .95, HF, 121.4, 9); truss_z(Q, s*4.5, lambda z: U(z)-.05, .95, HF, 121.4, 9); truss_z(Q, lambda z: s*(E(s, z)-.5), lambda z: U(z)-.05, .95, -124.5, HB, 20); truss_z(Q, s*5.0, lambda z: U(z)-.05, .95, -124.5, HB, 20)
        for z in run(HB+.8, HF-.6, 2.4):                                              # knees from her side to her deck's edge, where no gallery runs
            w, e, u = WU(s, z), E(s, z)-.1, U(z)
            if e-w > .5 and z > 50.5: Q.front([(s*(w-.05), u), (s*e, u), (s*e, u-.22), (s*(w-.05), u-.35-min(1.2, (e-w)*.6))][::s], .07, z, mat='grey')


C20 = [(10.35, -72.2), (9.55, -81.8), (9.15, -87.1)]                                       # her 20 cm on the shelf, the wall let back round each


# ---- her hangar: one long shell, its fore end round, the gallery her after wall steps in over -----------------------------------------------------------------------
HF, HB = 104.9, -86.9
XL = table([(-34.6, 13.5), (-19, 13.35), (10, 13.15), (32, 12.7), (50, 12.25), (60, 11.75), (68, 10.95), (80, 9.95), (88, 9.1), (92, 8.5), (95, 8.0)])
NOSE = [(95, 7.95), (98, 7.55), (100, 7.1), (101.6, 6.5), (102.9, 5.6), (103.9, 4.4), (104.55, 2.9), (104.85, 1.45), (104.95, 0)]
XI = table(sorted([(-32.5, 16.24), (-34.5, 16.1), (-37.5, 15.1), (-40.3, 14.3), (-43, 14.05), (-47.5, 13.75), (-53.5, 13.1), (-59.3, 12.28), (-66.7, 11.39), (-73.7, 10.46), (-78.1, 10.04), (-84.6, 9.55), (-89.7, 9.1), (-98, 8.6), (-103.5, 8.0), (-106, 7.6)]))    # her lower wall at the shelf
RIM = table(sorted([(-32.5, 16.26), (-34.5, 16.2), (-38.7, 15.8), (-42, 15.35), (-46, 14.9), (-50, 14.45), (-55, 13.8), (-61, 13.1), (-66.7, 12.45), (-72.2, 11.7), (-76, 11.2), (-85, 10.2), (-92, 9.85), (-98, 9.5), (-106, 8.5)]))                                                             # and at the head of it
XU_ = table(sorted([(-34.6, 13.5), (-41, 13.3), (-57, 12.0), (-69, 10.95), (-74, 10.72), (-78, 10.9), (-82, 10.45), (-88, 10.0)]))
GY = lin([(-32.5, PD+.02), (-43.5, 10.15), (-78.5, 10.15), (-82, 9.0), (-110, 8.92)])                    # the gallery's floor, up a slope from her promenade deck
ZG = -78.6
NR = 2.15
def niche(z): return max([1.25+math.sqrt(max(0, NR*NR-(z-c)**2))*.5 if abs(z-c) <= NR+1e-6 else 0 for _, c in C20])
def WL_(z): return XL(z) if z > -34.6 else XU_(z)
def WU(s, z):
    "her side close under her flight deck"
    if z > 51: return WL_(z)+.05 if z < 95 else lin(NOSE)(z)
    e = E(s, z)-.85; t = max(0, min(1, (51-z)/5)); return lerp(WL_(z)+.05, max(e, WL_(z)+.1), t)
def hangar(out):
    H = P('Hangar_Side'); H.crease = 32; out.append(H); zs = [z for z in stations(HB, 95, 3.0, (-34.6, -43.5, ZG, 51, 46)) if z <= 95]
    for s in S_:
        B = []                                                                       # from her foot up: the wall, a soft crease at 15, the wall close under her deck
        for z in zs:
            y0 = 9.2 if z > 62 else sheer(z)-.1 if z > -33.4 else GY(z)-.06; x, u = WL_(z), WU(s, z); k = 1 if z < 51 else 0
            B.append([(s*x, y0, z), (s*x, 11.6, z), (s*x, 14.5, z), (s*lerp(x, u, .9*k+.02), 15.75, z), (s*lerp(x, u, 1), 16.2, z), (s*u, U(z)+.04, z)])
        for (z, x) in NOSE[1:]: B.append([(s*x, 9.2, z), (s*x, 11.6, z), (s*x, 14.5, z), (s*x, 15.75, z), (s*x, 16.2, z), (s*x, U(z)+.04, z)])
        m = 6; V = [v for c in B for v in c]; H.add(V, [((i+1)*m+j, i*m+j, i*m+j+1, (i+1)*m+j+1)[::-s] for i in range(len(B)-1) for j in range(m-1)], 'grey')
        for v, a in ((17.75, -84), (13.2, 46), (10.9, -33)):                                   # the long laps of her plating
            q = [(s*((WU(s, z) if v > 16 else WL_(z))+.012), v, z) for z in stations(a, 95, 3.0)]+([(s*(x+.012), v, z) for x, z in [(x, z) for z, x in []]]); H.tube(q, .035, 5, 'grey')
        for v in (17.6, 15.35, 13.2, 10.9): H.tube([(s*(x+.01), v, z) for x, z in [(b, a) for a, b in NOSE]], .035, 5, 'grey')
        # the head of her lower wall on the shelf, the gallery's floor behind it, its rails
        zz = stations(HB-.01, -32.5, 2.4, (-34.5, -37.5, -43.5, ZG)+tuple(c+NR*math.cos(pi*k/12) for _, c in C20 for k in range(13) if c+NR*math.cos(pi*k/12) > HB)); n = len(zz)
        my = lambda z: max(7.1, sheer(z)); mx = lambda z: lerp(XI(z), RIM(z), (my(z)-sheer(z))/(GY(z)-sheer(z)+1e-6) if my(z) < GY(z) else 1); rows = [[(s*(XI(z)-niche(z)), sheer(z)-.05, z) for z in zz], [(s*(mx(z)-niche(z)), my(z)-.02, z) for z in zz], [(s*mx(z), my(z), z) for z in zz], [(s*RIM(z), GY(z), z) for z in zz]]
        H.add([v for w in rows for v in w], [(k*n+i, k*n+i+1, k*n+n+i+1, k*n+n+i)[::s] for k in range(3) for i in range(n-1)], 'grey')
        V = [(s*(XU_(z)-.1), GY(z)-.005, z) for z in zz]+[(s*RIM(z), GY(z), z) for z in zz]; H.add(V, [(i, n+i, n+i+1, i+1)[::-s] for i in range(n-1)], 'deck'); H.tube([(s*RIM(z), GY(z)-.03, z) for z in zz], .07, 6, 'grey')
        lines_on(H, [(s*(RIM(z)-.08), z) for z in zz if z > -77.5], lambda x, z: GY(z), every=1.7); H.tube([(s*(lerp(XI(z), RIM(z), (7.1-sheer(z))/(GY(z)-sheer(z)))+.03), 7.1, z) for z in stations(-91, -64, 2.5)], .05, 5, 'grey')
        # her promenade deck's rail, the ramp of its after end
        zp = [z for z in run(59.2, -33.8, 1.9)]; lines_on(H, [(s*(L.edge(z)-.1), z) for z in zp], PD, every=1.75); H.tube([(s*(L.edge(z)+.02), PD-.02, z) for z in zp], .07, 6, 'grey')
        lines_on(H, [(s*(RIM(z)-.06), z) for z in (-35.0, -38, -41)], lambda x, z: GY(z), every=1.5)
        # the walk high on her side forward, its stair down to the balcony round her hangar's end
        zk = run(101.0, 47.0, 2.2); xk = lambda z: (WL_(z) if z < 95 else lin(NOSE)(z)); o = [(xk(z)-.1, z) for z in zk]+[(xk(z)+.95, z) for z in zk[::-1]]; H.prism(sd(o, s), 15.72, 15.9, 'grey', top=False); H.prism(sd(o, s), 15.89, 15.9, 'deck', bottom=False); H.tube([(s*(xk(z)+.95), 15.8, z) for z in zk], .09, 6, 'grey')
        lines_on(H, [(s*(xk(z)+.9), z) for z in zk], 15.9, every=1.7); [H.beam((s*(xk(z)+.9), 15.72, z), (s*xk(z), 14.9, z), .07, .1, 'grey') for z in zk[1::2]]
        H.stairs((s*(xk(102.6)+.75), 12.92, 102.7), (s*(xk(101)+.5), 15.9, 100.9), .75)
        # scuttles in her walls
        for z, v in ((91.5, 14.0), (87.5, 14.1), (82, 14.3), (73, 14.5), (89.5, 12.2), (84, 12.2), (77.3, 12.2), (74.5, 12.3), (71.2, 12.4), (66.2, 12.6), (57, 12.8), (30.5, 11.9), (22, 11.9), (-28, 12.2), (-31.5, 12.2)): H.push(T(s*(WL_(z)+.0), v, z) @ RY(s*(pi/2-math.atan2(WL_(z-1)-WL_(z+1), 2)))); H.port(0, 0, 0, 'z+', .17); H.pop()
        for z in (-39.4, -40.8, -46.7, -50.2, -51.7, -56.6, -59.1, -62.0, -63.7): b = math.atan2(RIM(z)-XI(z), GY(z)-sheer(z)); H.push(T(s*(lerp(XI(z), RIM(z), .17)+.005), 5.6, z) @ RY(s*(pi/2-math.atan2(XI(z-1)-XI(z+1), 2)*-1 if False else s*0+pi/2)) @ RX(b)); H.port(0, 0, 0, 'z+', .17); H.pop()
    # the floor of it, over her forecastle, and the house under that
    o = whole([(0, 104.95)][0:0]+[(x, z) for z, x in NOSE[::-1][1:]]+[(XL(z), z) for z in run(92, 60.5, 3)]); H.prism(o, 9.15, 9.22, 'grey', top=False); H.tube([(x, 9.22, z) for x, z in o], .06, 6, 'grey')
    Xh = lin([(93.5, 4.4), (91, 5.4), (85, 6.9), (80.6, 8.7), (76.7, 10.0), (72, 10.45), (60.5, 11.6)]); o = whole([(0, 93.6)][0:0]+[(4.4, 93.6)]+[(Xh(z), z) for z in (91, 85, 80.6, 76.7, 72, 66, 60.5)]); H.prism(o, 6.7, 9.2, 'grey', bottom=False, top=False)
    H.wall([(-15, 60.0), (15, 60.0)][::-1], 6.7, 9.3, .1) if False else None
    # balconies round her hangar's fore end, the ways down between them
    for y, a in ((12.9, 97.2), (10.2, 99.2)):
        n0 = [(x, z) for z, x in NOSE if z > a]; n0 = [(lin(NOSE)(a), a)]+n0; r = [(x+.95*min(1, x/4.5), z+1.05*(1-min(1, x/8.5)**2)) for x, z in n0]; w = lambda q: [(-x, z) for x, z in q[::-1]]; In, Out = n0+[], r+[]; I = w(n0[:-1]) if False else [(-x, z) for x, z in n0[:-1]]+n0[::-1]; O = [(-x, z) for x, z in r[:-1]]+r[::-1]
        o = O+[(x, z-.05) for x, z in I[::-1]]; H.prism(o, y-.16, y-.004, 'grey', top=False); H.prism(o, y-.005, y, 'deck', bottom=False); H.tube([(x, y-.08, z) for x, z in O], .08, 6, 'grey'); lines_on(H, [O[0]] and [(x*.985, z-.05) for x, z in O], y, every=1.5); [H.beam((x*.97, y-.16, z-.1), (x*.84, y-.95, z-.85), .07, .1, 'grey') for x, z in O[1:-1:2]]
    for x, y0, y1 in ((2.6, 6.95, 10.2), (-2.6, 6.95, 10.2), (4.9, 10.2, 12.9), (-4.9, 10.2, 12.9), (3.1, 12.9, 18.6), (-3.1, 12.9, 18.6)): z = 105.85 if y0 < 7 else 104.3+.0 if abs(x) > 4 else 105.0; H.rungs(x, y0, y1+.1, z, 'z+', .5, .33, .1); [H.tube([(x+e*.25, y0, z+.1), (x+e*.25, y1+.9, z+.1)], .03, 5, 'rail') for e in S_]
    for x, z in ((1.9, 104.4), (-1.9, 104.4), (5.3, 101.3), (-5.3, 101.3), (7.3, 92.2), (-7.3, 92.2)): H.lathe([(1.14, 0), (1.14, .08), (1.0, .2), (1.0, 2.4), (0, 2.4)], x, 6.84, z, 'y', 34, 'grey')
    # its after bulkhead, a door and scuttles in it; the cheeks that run on past it
    a, b = WU(1, HB), WU(-1, HB); c = lambda k, u: lerp(XU_(HB), u, .92) if k else XU_(HB); q = [(a, U(HB)+.05), (a, 16.2), (c(1, a), 15.75), (XU_(HB), 14.5), (XU_(HB), 8.0)]; H.front([(-b, U(HB)+.05), (-b, 16.2), (-c(1, b), 15.75), (-XU_(HB), 14.5), (-XU_(HB), 8.0)]+q[::-1], .1, HB+.05, mat='grey')
    with H.at(T(0, 0, HB) @ RY(pi)):
        for x in (-7.6, 7.6, -3.1, 3.1): H.door(x, 8.25, 0, 'z+', .78, 1.7)
        for x in (-8.9, -6.2, -4.6, -1.5, 1.5, 4.6, 6.2, 8.9): H.port(x, 10.2, 0, 'z+', .17); H.port(x, 13.4, 0, 'z+', .17)
    for s in S_: H.prism(sd([(7.0, HB-.05), (9.8, HB-.05), (9.8, HB-.15), (7.0, HB-.15)], s), 8.2, 8.3, 'grey'); H.side([(HB+.1, 15.9), (HB-1.1, 15.2), (HB-1.35, 13.2), (HB-1.7, 11.2), (HB-2.6, 9.6), (HB-3.8, 8.9), (HB+.1, 8.9)][::-1], .07, s*(XU_(HB)-.04), mat='grey')


# ---- her boat deck under the after end of her flight deck, the wall that holds it up, the posts about it -----------------------------------------------------------------
BD = 8.1
def boat_deck(out):
    B = P('Boat_Deck'); out.append(B); zz = run(HB, -100.3, 1.9); kx = [(-101.3, 8.45), (-102.1, 7.9), (-103.1, 7.1), (-104.4, 6.45), (-105.3, 6.2)]; top = [(RIM(z), 8.9, z) for z in zz]+[(lerp(XI(z), RIM(z), (h-sheer(z))/(8.9-sheer(z)) if h < 8.8 else 1), h, z) for z, h in kx]
    o = [(RIM(z)-.25, z) for z in zz]+[(RIM(-101.3)-.3, -102.0)]; f = [(x, z) for x, z in o]+[(-x, z) for x, z in o[::-1]]; B.prism(f, BD-.12, BD-.01, 'grey', top=False); B.prism(f, BD-.01, BD, 'lino', bottom=False)
    for s in S_:
        lo = [(XI(z), sheer(z)-.06, z) for _, _, z in top]; n = len(top)
        zt = sorted([z for _, _, z in top]+[c+NR*math.cos(pi*k/12) for _, c in C20 for k in range(13) if c+NR*math.cos(pi*k/12) < HB], reverse=True); tx, ty = table(sorted((z, x) for x, _, z in top)), lin([(z, y) for _, y, z in top]); n = len(zt); my = lambda z: min(7.1, ty(z)-.05) if z > -100 else lerp(sheer(z), ty(z), .55); mx = lambda z: lerp(XI(z), tx(z), (my(z)-sheer(z))/(ty(z)-sheer(z)))
        for d in (0, .07):
            rows = [[(s*(XI(z)-niche(z)-d), sheer(z)-.06, z) for z in zt], [(s*(mx(z)-niche(z)-d), my(z)-.02, z) for z in zt], [(s*(mx(z)-d), my(z), z) for z in zt], [(s*(tx(z)-d), ty(z), z) for z in zt]]; B.add([v for w in rows for v in w], [(k*n+i, k*n+i+1, k*n+n+i+1, k*n+n+i)[::s if not d else -s] for k in range(3) for i in range(n-1)], 'grey')
        B.tube([(s*(x-.03), y, z) for x, y, z in top], .07, 6, 'grey')
        q = [(XI(z)+.95, z) for z in (-89.6, -93, -96, -98.5)]; h = [6.95, 6.7, 6.3, 5.75]; B.add([(s*x, LD, z) for x, z in q]+[(s*(x+.1), y, z) for (x, z), y in zip(q, h)], [(i, i+1, 5+i, 4+i)[::s] for i in range(3)], 'grey'); B.add([(s*(x-.05), LD, z) for x, z in q]+[(s*(x+.05), y, z) for (x, z), y in zip(q, h)], [(i, i+1, 5+i, 4+i)[::-s] for i in range(3)], 'grey'); B.tube([(s*(x+.08), y, z) for (x, z), y in zip(q, h)], .05, 5, 'grey')
        B.prism(sd([(XI(-89.6), -89.58), (XI(-89.6)+1.02, -89.58), (XI(-89.6)+1.02, -89.66), (XI(-89.6), -89.66)], s), LD, 6.95, 'grey')
        for z in (-88.3, -90.9, -94.0, -96.6):                                              # two pairs of lattice posts a side, drawn out to her deck's edge
            a, b = Vector((s*7.35, BD, z)), Vector((s*10.9, U(z)-.9, z)); c = lambda t, i: a.lerp(b, t)+Vector(((-1, 1, 1, -1)[i]*.55, 0, (-1, -1, 1, 1)[i]*.5)); m = 7
            for i in range(4): B.tube([tuple(c(0, i)), tuple(c(1, i))], .075, 6, 'grey')
            for k in range(m):
                for i in range(4): j = (i+1) % 4; t0, t1 = k/m, (k+1)/m; B.rod(tuple(c(t1, i)), tuple(c(t1, j)), .045, 4, 'grey'); B.rod(tuple(c(t0, i)), tuple(c(t1, j)), .04, 4, 'grey'); B.rod(tuple(c(t0, j)), tuple(c(t1, i)), .04, 4, 'grey')
            B.box(1.3, .12, 1.2, s*7.35, BD+.05, z, .03, 'grey')
        for (z0, y0), (z1, y1) in (((-87.6, 15.0), (-94.2, 8.3)), ((-94.0, 15.0), (-87.4, 8.3)), ((-96.0, 15.4), (-104.2, 6.0)), ((-103.6, 15.4), (-96.6, 8.3))): B.rod((s*lerp(7.7, 12.9, (y0-8)/8), y0, z0), (s*7.75, y1, z1), .1, 8, 'rail')
        # the white walk under her deck's edge, its ladder
        stage(B, s, lambda z: E(s, z)-.35, -106.2, -96.6, 16.15, .95); B.rungs(s*(E(s, -101)+.1), 16.2, 19.2, -101, 'x+' if s > 0 else 'x-', .5, .33, .05)
        for z in run(-88.6, -101, 2.45): B.box(2*0+.07, .016, .07, s*8.0, BD+.004, z, .002, 'brass') if False else None
        for i, z in enumerate(run(-88.0, -103, 2.5)): B.beam((s*.2, BD+.006, z), (s*(RIM(min(-87, max(z, -101.3)))-.35), BD+.006, z), .1, .014, 'brass') if z > -101.9 else None
        # her boats: four motor boats, two open ones
        for x, z, l in ((5.9, -99.0, 9.6), (5.3, -109.6, 9.6), (2.3, -99.6, 9.0), (2.2, -109.9, 9.0)):
            y = BD if z > -102 else QD+.05; yy = BD+.95 if z > -106 else QD+.95; cradle(B, s*x, y, z+.4, l-2.0, yy-y-.05); picket(B, s*x, yy, z, l, 2.45, 1.1, pi)
        for x, z in ((6.6, -91.3),): boat(B, s*x, BD+.55, z, 7.6, 2.0, .95, 0); cradle(B, s*x, BD, z, 4.6, .6)
    # the crane in the middle of her quarterdeck, its jib laid forward under her deck
    zc = -115.3; B.lathe([(.55, 0), (.55, .1), (.36, .3), (.3, .8), (.3, 9.0), (.22, 9.1), (0, 9.1)], 0, QD+.05, zc, 'y', 24, 'rail'); B.lathe([(.55, 0), (.55, .5), (0, .5)], 0, 11.0, zc, 'y', 20, 'rail'); a = [Vector((e, 14.5, zc+.3)) for e in (-.4, .4)]; b = [Vector((e, 14.1, -106.2)) for e in (-.2, .2)]; a2 = [Vector((e, 11.3, zc+.3)) for e in (-.4, .4)]; b2 = [Vector((e, 13.5, -106.2)) for e in (-.2, .2)]; m = 6
    for u, v, u2, v2 in zip(a, b, a2, b2):
        B.tube([tuple(u), tuple(v)], .08, 7, 'rail'); B.tube([tuple(u2), tuple(v2)], .08, 7, 'rail')
        for i in range(m+1): t = i/m; B.rod(tuple(u.lerp(v, t)), tuple(u2.lerp(v2, t)), .05, 5, 'rail'); B.rod(tuple((u if i % 2 else u2).lerp(v if i % 2 else v2, t)), tuple((u2 if i % 2 else u).lerp(v2 if i % 2 else v, t+1/m)), .045, 5, 'rail') if i < m else None
    for p0, p1, q0, q1 in ((a[0], b[0], a[1], b[1]), (a2[0], b2[0], a2[1], b2[1])): [B.rod(tuple(p0.lerp(p1, i/m)), tuple(q0.lerp(q1, i/m)), .04, 5, 'rail') for i in range(m+1)]
    B.box(1.1, .9, .9, 0, 13.6, zc-.35, .08, 'rail')


# ---- the pillars that stand on her forecastle and her quarterdeck -----------------------------------------------------------------------------
def pillars(out):
    Q = P('Pillars'); Q.crease = 34; out.append(Q)
    for s in S_:
        for (x0, z0), (x1, z1) in (((4.25, 117.9), (7.9, 117.9)), ((4.9, 109.4), (9.5, 109.1))):
            y1 = U(z1)-.1; pillar_(Q, (s*x0, sheer(z0)+.02, z0), (s*x1, y1, z1), .56, .72, .6, .78)
            for e in S_:                                                              # the pale braces at its head
                za = z1+e*4.6; Q.rod((s*lerp(x0, x1, .72), lerp(sheer(z0), y1, .72), z1+e*.5), (s*(x1+.4), U(za)-.3, za), .13, 8, 'rail') if za < 122.6 else None; Q.rod((s*lerp(x0, x1, .86), lerp(sheer(z0), y1, .86), z1+e*2.6), (s*(x1-.6), U(za)-.02, z1+e*1.0), .1, 7, 'rail')
            Q.rod((s*lerp(x0, x1, .8), lerp(sheer(z0), y1, .8), z1), (s*(x1-4.2), U(z1)-.4, z1), .12, 8, 'rail')
        for (x0, z0), (x1, z1) in (((6.0, -105.4), (12.9, -106.5)), ((3.95, -118.7), (11.9, -118.9))):
            y1 = U(z1)-.2; pillar_(Q, (s*x0, sheer(z0)+.02, z0), (s*x1, y1, z1), .42, .72, .5, .78, 24, .28)
            for e in S_: Q.rod((s*lerp(x0, x1, .7), lerp(sheer(z0), y1, .7), z1+e*.6), (s*(x1+.3), U(z1+e*5.2)-.2, z1+e*5.2), .13, 8, 'rail'); Q.rod((s*lerp(x0, x1, .85), lerp(sheer(z0), y1, .85), z1+e*2.9), (s*(x1-.2), U(z1)-.2, z1+e*1.0), .1, 7, 'rail')


# every scuttle in her side, where the pictures have it: (along her, height)
SCUT = [(121.6, 5.67), (116.1, 5.57), (114.5, 5.56), (113.3, 5.55), (114.1, 3.95), (111.5, 3.95), (109.3, 3.95), (106.9, 5.53), (105.6, 5.52), (105.4, 3.95), (104.0, 3.95), (103.2, 5.51), (101.4, 5.51), (99.7, 5.50), (99.0, 5.50), (98.3, 5.50), (97.5, 5.49), (95.7, 5.49), (94.2, 5.49), (99.2, 3.95), (98.2, 3.95), (89.9, 3.95), (90.8, 5.48), (89.6, 5.47), (87.4, 5.47), (86.0, 5.47), (83.3, 5.46), (83.2, 3.95), (82.2, 3.95), (79.5, 3.95), (78.2, 3.95), (37.1, 7.10), (36.0, 7.10), (34.7, 7.10), (32.9, 7.10), (31.6, 7.10), (28.8, 7.10), (27.8, 7.10), (26.8, 7.10), (24.4, 7.10), (23.4, 7.10), (21.7, 7.10), (20.5, 7.10), (18.8, 7.10), (15.9, 7.10), (14.6, 7.10), (11.5, 7.10), (10.4, 7.10), (9.4, 7.10), (8.3, 7.10), (6.0, 7.10), (4.6, 7.10), (3.1, 7.10), (-0.6, 7.10), (-2.1, 7.10), (-3.5, 7.10), (-6.9, 7.10), (-8.3, 7.10), (-9.8, 7.10), (-11.1, 7.10), (-14.0, 7.10), (-21.4, 7.10), (-28.2, 7.10), (-29.5, 7.10), (-32.0, 7.10), (36.9, 5.40), (35.5, 5.40), (32.6, 5.40), (29.8, 5.40), (27.2, 5.40), (21.9, 5.40), (20.6, 5.40), (19.7, 5.40), (16.2, 5.40), (15.0, 5.40), (12.9, 5.40), (10.4, 5.40), (9.3, 5.40), (8.4, 5.40), (5.6, 5.40), (4.4, 5.40), (-0.4, 5.40), (-1.9, 5.40), (-3.4, 5.40), (37.2, 3.00), (34.5, 3.00), (32.2, 3.00), (28.4, 3.00), (27.1, 3.00), (24.8, 3.00), (22.0, 3.00), (20.3, 3.00), (18.7, 3.00), (16.2, 3.00), (14.1, 3.00), (12.0, 3.00), (6.7, 3.00), (5.5, 3.00), (3.8, 3.00), (2.7, 3.00), (-13.7, 3.00), (-16.1, 3.00), (-19.1, 3.00), (-20.3, 3.00), (-25.0, 3.00), (-27.9, 3.00), (-30.4, 3.00), (-47.1, 3.15), (-49.5, 3.15), (-50.8, 3.15), (-52.1, 3.15), (-57.8, 3.15), (-58.9, 3.15), (-59.9, 3.15), (-61.0, 3.15), (-66.2, 3.15), (-67.1, 3.15), (-68.1, 3.15), (-69.6, 3.15), (-75.0, 3.15), (-76.0, 3.15), (-77.4, 3.15), (-78.7, 3.15), (-100.2, 3.90), (-102.0, 3.90), (-104.1, 3.90), (-107.0, 3.90), (-109.7, 3.90), (-111.2, 3.90), (-112.7, 3.90), (-119.3, 3.90), (-122.5, 3.90), (-125.0, 3.90), (-107.2, 2.75), (-108.9, 2.75), (-111.5, 2.75), (-113.2, 2.75)]


# ---- her forecastle ------------------------------------------------------------------------------------------------------------------------------
def forecastle(out):
    F = P('Forecastle'); out.append(F); u = lambda x, z: L.deck(x, z)
    F.tube([(0, y, L.stem(y)+.02) for y in (-5.5, -3, -1, 1, 3, 4.6, 6.2, 7.2)], .1, 8, 'hull')
    for s in S_:                                                                     # the bulwark drawn up at her stem's head, the gilt boss on it
        zs = [130.3, 129.4, 128.2, 127, 125.9]; h = [8.75, 8.45, 7.95, 7.5, 7.25]; n = 5
        for d in (0, .06): F.add([(s*max(.02, L.edge(z)-d), sheer(z)-.04, z) for z in zs]+[(s*max(.05, L.edge(z)+.03-d), y, z+.0) for z, y in zip(zs, h)], [(i, i+1, n+i+1, n+i)[::s if not d else -s] for i in range(n-1)], 'grey')
        F.tube([(s*max(.05, L.edge(z)), y, z) for z, y in zip(zs, h)], .06, 6, 'grey')
        lines_on(F, [(s*(L.edge(z)-.1), z) for z in run(125.4, 61.9, 2.0)], lambda x, z: sheer(z), every=1.8); F.tube([(s*(L.edge(z)+.015), sheer(z)-.01, z) for z in run(125.6, 59.6, 1.5)], .06, 6, 'grey')
        bitts_(F, s*4.75, u(4.7, 113.6), 113.6, s*.16); bitts_(F, s*7.9, u(8, 92.5), 92.5, s*.12); one = T(s*L.half(124.9, 5.7), 5.7, 124.9)
        for x, z, l, w in ((2.0, 121.2, 2.6, 1.3), (1.9, 115.6, 2.5, 1.2)): F.box(w, .42, l, s*x, u(x, z)+.17, z, .16, 'rail')
        with F.at(T(s*(L.half(119.6, 5.0)+.06), 5.0, 119.6) @ RY(s*(pi/2+.33)) @ RX(.42)): F.beam((0, .9, .1), (0, -1.0, .1), .24, .22, 'dark'); [F.tube([(0, -1.05, .12), (e*.6, -.75, .14), (e*1.0, -.1, .1)], .14, 8, 'dark') for e in S_]; F.beam((-.7, .9, .06), (.7, .9, .06), .16, .16, 'dark')
        for z, r in ((124.4, .5), (120.0, .42)): x = L.edge(z)-.5; F.lathe([(r, 0), (r, .2), (r*.5, .3), (r*.4, .7), (r*.7, .85), (0, .9)], s*x, u(x, z), z, 'y', 16, 'dark')
        winch(F, s*2.6, u(2, 96.6), 96.6, 0)
        F.box(1.4, 1.1, 1.0, s*7.0, u(7, 84.8)+.6, 84.8, .2, 'canvas'); buoy(F, s*(L.edge(111.5)-.12), sheer(111)+.55, 111.5, 'x'); buoy(F, s*(L.edge(88)-.12), sheer(88)+.55, 88, 'x')
        # the brown decking abreast her hangar, its brass strips
        zs = run(96.4, 66.5, 2.0); o = [(max(.0, L.edge(z)-.42), z) for z in zs]; i_ = [(3.0, 66.5), (3.0, 96.4)]; o2 = sd([(x, z) for x, z in o]+i_, s); a = sum(p[0]*q[1]-q[0]*p[1] for p, q in zip(o2, o2[1:]+o2[:1])); F.prism(o2, lambda x, z: u(x, z)+.012, lambda x, z: u(x, z)+.02, 'lino', bottom=False)
        for z in run(95.6, 67.4, 2.15): x = L.edge(z)-.5; F.beam((s*max(3.2, x-6.0), u(x-6, z)+.03, z), (s*x, u(x, z)+.03, z), .1, .016, 'brass') if z > 70 else None
        F.stairs((s*(XL(78.4)+.5), u(10, 78.4), 78.4), (s*(XL(76)+.5), PD, 75.9), .8)
        o = [(XL(z)-.05, z) for z in run(75.9, 58.5, 2)]+[(min(XL(z)+1.15, L.edge(z)-.02), z) for z in run(58.5, 75.9, 2)]; F.prism(sd(o, s), PD-.14, PD-.005, 'grey', top=False); F.prism(sd(o, s), PD-.006, PD, 'deck', bottom=False); lines_on(F, [(s*(min(XL(z)+1.1, L.edge(z)-.06)), z) for z in run(75.0, 59.5, 1.7)], PD, every=1.6)
        for z, v in SCUT: scut_(F, L, s, z, v)
        for z in run(36.5, -30, 11): buoy(F, s*(L.edge(z)-.12), PD+.55, z, 'x')
    z = L.stem(7.9)+.04; F.lathe([(.5, -.1), (.5, .05), (.4, .1), (.16, .14), (0, .15)], 0, 8.1, z, 'z', 30, 'brass'); [F.beam((.2*math.cos(a), 8.1+.2*math.sin(a), z+.12), (.44*math.cos(a), 8.1+.44*math.sin(a), z+.09), .08, .03, 'brass') for a in [2*pi*i/16 for i in range(16)]]
    F.tube([(0, sheer(128)+.0, 128.8), (0, 13.2, 129.9)], .07, 8, 'grey'); [F.rod((e*.7, sheer(127), 127.2), (0, 9.9, 129.1), .035, 6, 'grey') for e in S_]


# ---- her quarterdeck -----------------------------------------------------------------------------------------------------------------------------------
def quarterdeck(out):
    F = P('Quarterdeck'); out.append(F); u = lambda x, z: L.deck(x, z)
    for s in S_:
        lines_on(F, [(s*(L.edge(z)-.09), z) for z in run(-105.8, -129.0, 1.7)]+[(s*.5, -130.1)], lambda x, z: sheer(z), every=1.7); F.tube([(s*(L.edge(z)+.015), sheer(z)-.01, z) for z in run(-98.5, -130.1, 1.2)], .06, 6, 'grey'); F.tube([(s*(L.edge(z)+.015), sheer(z)-.01, z) for z in run(-37, -98, 2.0)], .06, 6, 'grey')
        bitts_(F, s*6.2, u(6, -108.3), -108.3, -s*.1); F.box(.9, .42, 2.3, s*3.9, u(4, -114.3)+.18, -114.3, .12, 'rail'); F.box(1.5, .55, 2.1, s*1.9, u(2, -118.9)+.22, -118.9, .22, 'rail'); F.lathe([(.55, 0), (.55, .25), (.3, .3), (.25, .7), (.5, .85), (0, .95)], s*1.7, u(1, -121.2), -121.2, 'y', 22, 'rail')
        F.box(1.15, .46, 2.9, s*1.15, u(1, -127.0)+.18, -127.0, .22, 'rail'); buoy(F, s*(L.edge(-111.2)-.1), sheer(-111)+.55, -111.2, 'x'); buoy(F, s*(L.edge(-121.5)-.1), sheer(-121)+.55, -121.5, 'x'); F.tube([(s*1.7, u(1, -122)+.07, -121.9), (s*1.35, u(1, -124)+.06, -124), (s*1.2, u(1, -125.8)+.3, -125.8)], .06, 6, 'dark')
        vent_(F, s*.8, u(1, -124.3), -124.3, .24, .8)
    F.stairs((-3.0, QD+.03, -104.0), (-3.0, BD, -102.2), .8); F.stairs((3.0, QD+.03, -104.0), (3.0, BD, -102.2), .8); F.front([(-7.8, QD-.2), (7.8, QD-.2), (8.3, BD), (-8.3, BD)], .08, -101.95, mat='grey')
    F.tube([(0, sheer(-129), -128.9), (0, 10.9, -130.6)], .07, 8, 'grey'); [F.rod((e*.7, sheer(-127), -127.9), (0, 8.9, -129.7), .035, 6, 'grey') for e in S_]; F.beam((0, 3.2, -129.6), (0, 2.4, -130.3), .3, .3, 'grey')


# ---- the screens of canvas and the railed stages at her deck's edge ------------------------------------------------------------------------------------
def awnings(out):
    A = P('Awnings'); out.append(A); N = P('Edge_Stages'); out.append(N)
    for s in S_:
        for z0, z1, w, n in ((115.7, 109.8, 1.5, 2), (98.6, 93.0, 1.5, 2), (85.7, 74.3, 1.5, 4), (66.3, 60.5, 1.5, 2), (58.0, 52.2, 1.5, 2), (-91.9, -97.8, 1.75, 2), (-105.3, -113.1, 1.6, 3), (-113.9, -124.6, 1.6, 3)):
            e = lambda z, o, y: (s*(E(s, z)+o), FDY(z)+y, z); awning(A, (e(z0, .05, -.42), e(z1, .05, -.42)), (e(z0, w, -.62), e(z1, w, -.62)), n, .2, 'canvas')
        for z0, z1 in ((109.3, 99.6), (91.8, 87.9), (73.0, 67.4)): stage(N, s, lambda z: E(s, z), z0, z1, 18.15, .95); N.rungs(s*(E(s, z1+1)+.05), 18.2, 19.3, z1+1.1, 'x+' if s > 0 else 'x-', .5, .33, .05)
    w = 12.45; awning(A, ((w, 15.5, ZA-.5), (-w, 15.5, ZA-.5)), ((w, 15.15, ZA-2.6), (-w, 15.15, ZA-2.6)), 9, .3, 'canvas')
    for x in run(-w, w, 2.77): A.rod((x, 15.45, ZA-.4), (x, 15.1, ZA-2.6), .05, 6, 'grey')
    # to port over her 12 cm the screens lie flat; to starboard they are triced up
    bays = ((-9.2, -17.4), (-17.55, -25.9), (-26.05, -34.3), (-34.45, -42.6))
    for i, (a, b) in enumerate(bays):
        awning(A, ((15.65, 18.8, a), (15.65, 18.8, b)), ((18.25, 19.4, a), (18.25, 19.4, b)), 1, .3, 'canvas'); [(A.rod((E(1, z)-.1, 18.62, z), (18.25, 19.36, z), .05, 6, 'grey'), A.rod((E(1, z)-.25, 17.9, z-2.6), (18.2, 19.33, z), .045, 6, 'grey')) for z in (a, b)]
    zs = [-.3, -14.4, -27.8, -35.3, -49.0, -56.4]
    for a, b in zip(zs, zs[1:]): awning(A, ((-16.3, 19.4, a), (-16.3, 19.4, b)), ((-18.95, 20.3, a-.1), (-18.95, 20.3, b-.1)), 1, .35, 'canvas')
    for z in zs: e = E(-1, z); [A.rod((-(e-.1), 18.75, z+d), (-18.95, 20.27, z-.1), .055, 6, 'grey') for d in (-.55, .1)]
    for z0, z1 in ((-15.8, -23.0), (-29.2, -37.2), (-47.2, -54.2)): stage(N, 1, lambda z: E(1, z), z0, z1, 18.1, 1.1); N.rungs(E(1, z0-4)+.05, 18.2, 19.3, z0-4, 'x+', .5, .33, .05)


# ---- her galleries and tubs -------------------------------------------------------------------------------------------------------------------------
FORE = [(13.2, 49.1), (16.15, 49.4), (17, 49.3), (18, 49.1), (18.8, 48.6), (19.2, 47.9), (18.9, 47.2), (18.6, 46.7), (17.95, 46.3), (18, 42.7), (18.2, 42.4), (18.8, 42), (19, 41.3), (18.9, 40.6), (18.5, 40.1), (17.8, 39.65), (18, 35.6), (18.4, 35.3), (18.9, 34.7), (19, 34), (18.6, 33.2), (17.7, 32.5), (16.5, 32.4), (13.6, 32.8)]
AFT = [(13.2, -54.3), (17.0, -54.3), (17.9, -54.8), (18.4, -56.0), (18.3, -57.2), (17.6, -58), (15.95, -58.1), (16.5, -62.6), (17.1, -64.0), (17.9, -64.9), (18.0, -66.2), (17.6, -67.4), (16.9, -67.95), (15.5, -67.9), (16, -72.5), (16.6, -73.4), (17.4, -73.9), (17.9, -75.3), (17.6, -76.6), (16.9, -77.1), (15.6, -77.2), (15.8, -81), (16.5, -81.8), (17.25, -82.2), (17.9, -83.6), (17.5, -84.9), (16.6, -85.4), (15.3, -86.3), (10.2, -86.7)]
G25 = [(17.2, 47.6), (17.0, 40.8), (17.1, 33.95)]; G25A = [(16.85, -56.4), (16.6, -66.0), (16.5, -75.4), (16.45, -83.75)]; WHITE = [(16.5, -60.5), (16.3, -70.3)]
SB25 = [(16.85, 55.3), (16.95, 51.2), (17.05, 45.7)]; FY, AY = 16.42, 15.35
def galleries(out):
    G = P('Gun_Galleries'); out.append(G); wf, wa = (lambda z: WL_(z)), (lambda z: WL_(z)); lk = lambda x, y, z, w, l, h=.62: G.box(w, h, l, x, y+h/2, z, .03, 'rail')
    lobed(G, FORE, FY, 17.5, 15.3, wf, 1); G.tube([(x, 17.5, z) for x, z in FORE[1:-1]], .05, 6, 'grey')
    for z in (45.6, 34.7): G.rungs(E(1, z)+.1, FY, 19.3, z, 'x+', .55, .33, .04); [G.tube([(E(1, z)+.16, FY, z+e), (E(1, z)+.16, 19.4, z+e)], .03, 5, 'rail') for e in (-.28, .28)]
    for z in (45.1, 43.7, 38.9, 37.4): lk(17.45, FY, z, .6, 1.1)
    for z in (43.3, 42.1, 37.2, 36.0): lk(E(1, z)-.35, FY, z, .6, 1.0, .5)
    for z in (47.7, 40.9, 34.2): strut(G, (17.6, 15.35, z), (XL(z-3)+.1, 12.6, z-3.1), .2); G.lathe([(.05, -1.0), (.6, .1), (0, .1)], XL(z-3)+.25, 12.6, z-3.1, 'y', 14, 'grey')
    for s in S_:
        lobed(G, AFT, AY, 16.4, 14.5, wa, s); [lk(s*x, AY, z, .6, 1.1) for x, z in ((15.75, -61.6), (15.9, -63.2), (15.55, -71.3), (15.45, -72.6), (15.4, -79.0), (15.45, -80.4))]
        for z in (-58.5, -81.0): G.rungs(s*(E(s, z)+.1), AY, 19.2, z, 'x+' if s > 0 else 'x-', .55, .33, .04); [G.tube([(s*(E(s, z)+.16), AY, z+e), (s*(E(s, z)+.16), 19.3, z+e)], .03, 5, 'rail') for e in (-.28, .28)]
        for z in (-63.0, -65.0, -69.0, -74.0, -78.5)[0:0]: pass
        for z0, z1 in ((-54.9, -59.5), (-61.5, -65.3), (-65.4, -69.0), (-69.4, -73.2), (-74.0, -77.6)): a = WL_(z0); strut(G, (s*16.2, 14.55, z1+.9), (s*(WL_(z0-4)+.2), 12.6, z1+4.2-1.0), .2); G.lathe([(.05, -1.0), (.55, .1), (0, .1)], s*(WL_(z0-4)+.25), 12.6, z1+3.2, 'y', 14, 'grey')
        strut(G, (s*14.9, 14.7, -83.2), (s*(RIM(-84.6)-.05), 8.6, -84.6), .3); G.lathe([(.05, -1.1), (.7, .1), (0, .1)], s*(RIM(-84.6)-.05), 8.6, -84.6, 'y', 16, 'grey')
        for x, z in WHITE: ha_sight(G, s*x, AY, z, s*pi/2, 1.35, 2.1, 2.75, 'rail', 'dark')
        lamps_row(G, s, (s*(E(s, -53.2)-.2), 18.3, -53.2), (s*19.6, 17.5, -57.6), 4, 'green' if False else 'dark', .4); lamps_tower(G, s*18.35, 13.9, -69.4, 4.1, 'red', s, (s*15.6, 14.7, -69.4))
        for x, z in G25A: G.lathe([(1.0, 0), (1.0, .03), (0, .03)], s*x, AY, z, 'y', 28, 'grey')
    for x, z in G25: G.lathe([(1.0, 0), (1.0, .03), (0, .03)], x, FY, z, 'y', 28, 'grey')
    # to starboard, abreast her fore lift: three round tubs, each with its own floor, a way between them; her director's abaft
    q = [(13.0, 57.6), (15.6, 57.5), (17.2, 57.3), (18.4, 56.6), (18.75, 55.3), (18.4, 54.0), (17.3, 53.4), (17.3, 53.1), (18.5, 52.5), (18.85, 51.2), (18.5, 49.9), (17.3, 49.2), (17.2, 47.8), (18.3, 47.3), (18.9, 45.9), (18.6, 44.5), (17.6, 43.8), (15.8, 43.6), (13.1, 43.6)]; lobed(G, q, FY, 17.55, 15.3, wf, -1)
    for x, z in SB25: G.lathe([(1.0, 0), (1.0, .03), (0, .03)], -x, FY, z, 'y', 28, 'grey')
    G.rungs(-(E(-1, 48.6)+.1), FY, 19.3, 48.6, 'x-', .55, .33, .04); [lk(-15.5, FY, z, .6, 1.1) for z in (56.3, 52.9, 47.9, 44.6)]; [strut(G, (-17.4, 15.35, z), (-(XL(z-3)+.1), 12.6, z-3.1), .2) for z in (55.3, 51.2, 45.7)]; [G.lathe([(.05, -1.0), (.6, .1), (0, .1)], -(XL(z-3)+.25), 12.6, z-3.1, 'y', 14, 'grey') for z in (55.3, 51.2, 45.7)]
    D_ = [(13.0, 40.6), (15.3, 40.4), (16.8, 39.9), (17.9, 38.9), (18.3, 37.6), (18.0, 36.3), (17.0, 35.3), (15.4, 34.9), (13.0, 34.8)]; lobed(G, D_, 16.0, 17.1, 15.0, wf, -1); ha_sight(G, -16.5, 16.0, 37.6, -pi/2, 1.5, 1.9, 2.9); winged(G, -15.0, 16.0, 39.6, -pi/2)


H12 = [(16.3, -4.8), (15.95, -21.4), (15.5, -39.2)]; HY = 14.75; HW = 15.42
def sponsons(out):
    C = P('High_Angle_Tubs'); out.append(C)
    for s in S_:
        for i, (x, z) in enumerate(H12):
            R = 3.35; w = lambda q: WL_(q); a0 = 1.72; r = [(x+R*math.cos(t), z+R*math.sin(t)) for t in [lerp(a0-.12, -a0+.12, k/26) for k in range(27)]]; q = [(w(z+5.4)+.05, z+5.6), (x-.9, z+4.6)]+r+[(x-.9, z-4.6), (w(z-5.4)+.05, z-5.6)]
            lobed(C, q, HY, 15.75, 13.75, w, s); C.tube(at_(sd(q, s), 15.75), .06, 6, 'grey')
            xa = L.edge(z-.3)-1.15; strut(C, (s*(x+.55), 13.8, z), (s*xa, PD-.02, z-.3), .66); C.lathe([(.98, 0), (.98, .06), (.8, .12), (0, .12)], s*xa, PD-.01, z-.3, 'y', 30, 'grey')
            C.lathe([(1.75, 0), (1.75, .035), (0, .035)], s*x, HY, z, 'y', 40, 'grey'); [C.box(.6, .6, 1.0, s*(w(e)+.55), HY+.32, e, .03, 'grey') for e in (z+3.4, z-3.4)]
        for a, b in ((-10.2, -16.0), (-26.8, -33.8)):                                       # the walk from tub to tub
            zs = run(a+.3, b-.3, 1.8); o = [(WL_(z)-.05, z) for z in zs]+[(WL_(z)+1.45, z) for z in zs[::-1]]; C.prism(sd(o, s), HW-.15, HW-.005, 'grey', top=False); C.prism(sd(o, s), HW-.01, HW, 'deck', bottom=False); lines_on(C, [(s*(WL_(z)+1.4), z) for z in zs], HW, every=1.5); C.tube([(s*(WL_(z)+1.45), HW-.08, z) for z in zs], .07, 6, 'grey')
        louvred(C, s, WL_(-11.5)+.0, 9.9, 11.5, -14.1, -8.9); louvred(C, s, WL_(-45)+.12, 11.5, 13.1, -47.6, -42.6, 4)
        for z in (-12.2, -29.6): x = WL_(z); C.lathe([(.2, 0), (.2, .1), (.3, .2), (.34, .7), (.2, .95), (0, 1.0)], s*(x+.5), HW+.02, z, 'y', 14, 'brass')
    # the lookout's house and her director's platform, before the island's casing
    w = WL_(23); q = [(w-.1, 25.0), (16.1, 25.0), (16.65, 24.75), (17.0, 24.2), (17.0, 21.9), (16.7, 21.4), (16.2, 21.2), (w-.1, 21.2)]; C.prism(q, 15.2, 17.3, 'grey'); C.tube(at_(q, 17.28), .06, 6, 'grey', closed=True); C.tube(at_(q, 15.25), .05, 6, 'grey', closed=True); C.tube(at_(q, 16.25), .03, 5, 'grey', closed=True)
    C.cube(.03, .42, 1.5, 17.02, 16.55, 23.0, 'black'); C.tube([(17.03, 16.32, 22.22), (17.03, 16.32, 23.78), (17.03, 16.78, 23.78), (17.03, 16.78, 22.22)], .035, 5, 'rail', closed=True); C.front([(w-.1, 15.2), (16.4, 15.2), (w-.1, 13.3)], .08, 24.4, mat='grey'); C.front([(w-.1, 15.2), (16.4, 15.2), (w-.1, 13.3)], .08, 21.8, mat='grey')
    q = [(w-.1, 18.25), (16.9, 18.2), (17.3, 17.9), (17.35, 15.3), (17.9, 14.95), (18.5, 14.3), (18.8, 13.4), (18.6, 12.3), (18.0, 11.4), (17.2, 10.9), (16.3, 10.7), (15.95, 10.5), (15.9, 9.4)]; lobed(C, q, 15.0, 16.05, 14.55, WL_, 1); ha_sight(C, 17.15, 15.0, 13.3, 1.2, 1.55, 2.35, 3.0); winged(C, 15.6, 15.0, 16.9, 1.2); winged(C, 16.6, 15.0, 16.4, 1.2)
    float_(C, T(WL_(14.6)+.06, 11.2, 14.7) @ RY(pi/2), 3.5, 2.0)


# ---- her 20 cm on the shelf ------------------------------------------------------------------------------------------------------------------------------------

# ---- two whaleboats abreast her fore lift on pale davits ---------------------------------------------------------------------------------------------------------
def side_boats(out):
    B = P('Side_Boats'); out.append(B)
    for s in S_:
        for z0, z1 in ((51.2, 45.4), (39.7, 33.1)):
            if s < 0 and z1 < 36: continue
            x = L.edge(z0)-.55; c = (z0+z1)/2; [davit_r(B, s, s*x, PD-.02, z, 4.0, 1.5) for z in (z0, z1)]; boat(B, s*(x+1.35), PD+1.05, c, 6.0, 1.7, .85, 0); [B.rod((s*(x+1.42), PD+3.7, z), (s*(x+1.35), PD+1.95, c+(z-c)*.72), .02, 4, 'rail') for z in (z0, z1)]; [B.beam((s*(x-.1), PD+.02, z), (s*(x-.1), PD+1.0, z), .16, .16, 'grey') for z in (c-1.4, c+1.4)]; [B.beam((s*(x-.1), PD+.98, z), (s*(x+1.5), PD+.98, z), .14, .14, 'grey') for z in (c-1.4, c+1.4)]


# ---- her funnels: both turned out of her starboard side and down -----------------------------------------------------------------------------------------------
def funnels(out):
    from akagi42 import pipe
    for name, zc, hl, hw, y0, n in (('Funnel', 24.0, 6.3, 1.95, 13.95, 48), ('Small_Funnel', 9.3, 2.3, 1.0, 13.6, 36)):
        A = P(name); A.crease = 40; out.append(A); w = WL_(zc); k0 = 3.7 if n > 40 else 2.4
        path = [(w-.5, y0-.05, 1.0), (w+.5, y0, 1.0)]+[(w+.5+k0*math.sin(t), y0-k0*(1-math.cos(t)), 1.0) for t in [math.radians(62)*i/7 for i in range(1, 8)]]; x, y, _ = path[-1]; path += [(x+.47*k, y-.883*k, 1.0) for k in ((1.0, 2.0, 2.9) if n > 40 else (.6, 1.2, 1.9))]; R = pipe(path, hl, hw, zc, n=n); A.loft(R, 'grey', caps=False)
        e = path[-1]; g = hw/1.95; M_ = pipe([(e[0]+.47*k*g, e[1]-.883*k*g, q) for k, q in ((-.15, 1.09), (.3, 1.1), (.6, 1.03), (.61, .93), (-.2, .9), (-1.4, .88))], hl, hw, zc, n=n); A.loft(M_, 'black', caps=False); A.add(M_[-1], [tuple(range(n)), tuple(range(n))[::-1]], 'black'); A.tube([tuple(q) for q in M_[2]], .07*max(.7, g), 6, 'black', closed=True)
        for z in run(zc-hl+.8*g, zc+hl-.8*g, 1.26): A.beam((-(e[0]+.2*g-1.55*g), e[1]-(.36+.8)*g, z), (-(e[0]+.2*g+1.55*g), e[1]-(.36-.8)*g, z), .06, .2*g, 'dark')
        for q in (-.9, 0, .9): A.beam((-(e[0]+(.2+q*.883)*g), e[1]-(.36-q*.47)*g, zc-hl+.4*g), (-(e[0]+(.2+q*.883)*g), e[1]-(.36-q*.47)*g, zc+hl-.4*g), .05, .16*g, 'dark')
        for i in (2, 5, 8, 11): A.tube([tuple(Vector(q)+(Vector(q)-Vector((-path[i][0], path[i][1], q[2]))).normalized()*.02) for q in R[i]], .05, 5, 'grey', closed=True)
        A.tube([(-(w+.05), y0+(hw+.28)*math.cos(t), zc+(hl+.3)*math.copysign(abs(math.sin(t))**.58, math.sin(t))) for t in [2*pi*j/40 for j in range(40)]], .13, 8, 'grey', closed=True)
        for z in run(zc-hl*.74, zc+hl*.74, 3.1 if n > 40 else 3.0): A.front([(-(w-.05), 9.05), (-(w+.4), 9.05), (-(w+1.3*g+.5), y0-hw-1.7*g), (-(w+1.0*g), y0-hw-.1), (-(w-.05), y0-hw+.2)], .1, z, mat='grey')
    A = out[-2]; w = WL_(24); o = sd([(w-.1, 18.8), (w+2.0, 18.8), (w+2.0, 29.2), (w-.1, 29.2)], -1); deck_plate(A, o, 16.02, .08, 'dark'); lines_on(A, [(-(w+1.95), 18.85), (-(w+1.95), 29.15)], 16.02, every=1.35); [A.beam((-(w+1.8), 15.95, z), (-(w+1.8), 15.5, z), .1, .1, 'grey') for z in (19.6, 22.5, 25.5, 28.4)]


# ---- her lattice masts, the wires between them -----------------------------------------------------------------------------------------------------------------------------
MASTS = {1: [(-51.1, 12.85), (-87.9, 13.1)], -1: [(-43.6, 12.6), (-88.4, 12.9)]}
def masts(out):
    M_ = P('Wireless_Masts'); out.append(M_); W = P('Aerials'); out.append(W)
    for s in S_:
        t = []
        for z, H in MASTS[s]:
            e = E(s, z); x = s*(e+.3); y = FDY(z)-.35; yt, yy = wmast(M_, x, y, z, H, s); t.append((x, yt, yy, z)); [M_.front([(s*(WU(s, z)-.05), U(z)-.1), (s*(e+1.45), y-.5), (s*(e+1.45), y-.62), (s*(WU(s, z)-.05), U(z)-2.0)][::s], .1, z+d, mat='grey') for d in (-.6, .6)]
        (x0, a, ya, z0), (x1, b, yb, z1) = t
        for q in S_:
            W.rod((x0+q*1.4, ya, z0), (x1+q*1.4, yb, z1), .02, 4, 'rail')
            for k in (.25, .5, .76): W.rod((lerp(x0, x1, k)+q*1.4, lerp(ya, yb, k), lerp(z0, z1, k)), (s*(E(s, lerp(z0, z1, k))+.05), FD-.2, lerp(z0, z1, k)+q*.7), .016, 3, 'rail')
            W.rod((x0+q*1.4, ya, z0), (s*(E(s, z0+17)+.02), FD-.15, z0+17+q*.4), .018, 3, 'rail'); W.rod((x1+q*1.4, yb, z1), (s*(E(s, z1-15)+.02), FDY(z1-15)-.15, z1-15+q*.4), .018, 3, 'rail')


# ---- her island ------------------------------------------------------------------------------------------------------------------------------------------------------------
TW = [(15.95, 2.9), (15.95, 4.5), (15.95, 6.2), (15.95, 7.7), (15.95, 8.9), (15.85, 9.75), (15.45, 10.3), (14.9, 10.5), (14.2, 10.35), (13.5, 10.0), (12.9, 9.5), (12.45, 8.9), (12.25, 8.1), (12.2, 7.0), (12.25, 3.9), (12.6, 3.15), (13.3, 2.9)]           # her tower, from its after port corner round by ahead
BAND = [(16.9, 6.75), (16.93, 9.1), (16.8, 9.85), (16.35, 10.45), (15.7, 10.75), (14.6, 10.9), (13.4, 10.75), (12.6, 10.25), (12.1, 9.5), (11.85, 8.5), (11.82, 7.2), (11.85, 6.75)]                                # her bridge
TOP = [(16.66, 5.8), (16.68, 8.0), (16.6, 9.3), (16.25, 10.1), (15.55, 10.7), (14.5, 10.85), (13.4, 10.75), (12.5, 10.5), (11.85, 9.95), (11.6, 9.2), (11.55, 7.5), (11.6, 4.6), (11.85, 3.5), (12.5, 3.0), (13.4, 2.82), (14.9, 2.95), (15.8, 3.35), (16.4, 4.2)]
def cas(x, y, k): return x
def casing(out):
    B = P('Island_Casing'); B.crease = 40; out.append(B); X = 15.97; z0, z1 = -.62, 9.35; lv = [(PD-.02, 0), (10.6, .12), (12.6, .55), (14.4, 1), (FD-.02, 1)]; f = lambda z, k: lerp(L.edge(z)-.35, X, k); zs = run(z0, z1, 1.66); n = len(lv)
    V = [(f(z, k), y, z) for z in zs for y, k in lv]; B.add(V, [((i+1)*n+j, i*n+j, i*n+j+1, (i+1)*n+j+1)[::-1] for i in range(len(zs)-1) for j in range(n-1)], 'grey')
    for z, d in ((z0, -1), (z1, 1)): B.front(([(f(z, k), y) for y, k in lv]+[(WL_(z)-.1, FD-.02), (WL_(z)-.1, PD-.02)])[::d], .05, z-d*.03, mat='grey'); B.tube([(f(z, k), y, z) for y, k in lv], .05, 6, 'grey')
    B.prism([(14.0, z0), (X, z0), (X, z1), (14.0, z1)], FD-.1, FD-.006, 'deck'); B.tube([(X+.02, FD-.06, z) for z in zs], .07, 6, 'rail')
    for v in (18.6, 16.15): [B.port(X, v, z, 'x+', .17) for z in (7.1, 6.0, 4.9, 3.7, 2.45, 1.25)]
    for z in (6.9, 4.4, 1.9): B.cube(.03, .62, .62, X-.1+.1, 13.95+.55, z, 'black'); B.tube([(X+.03, 14.2, z-.32), (X+.03, 14.8, z-.32), (X+.03, 14.8, z+.32), (X+.03, 14.2, z+.32)], .05, 5, 'grey', closed=True)
    for z in (7.3, 1.6): B.push(T(f(z, .06)+.03, 9.9, z) @ RY(pi/2) @ RX(-.03)); B.port(0, 0, 0, 'z+', .17); B.pop()
def face(q, t):
    "a place a share of the way along an open outline, and the way it looks out"
    l = [math.dist(a, b) for a, b in zip(q, q[1:])]; d = t*sum(l)
    for (a, b), k in zip(zip(q, q[1:]), l):
        if d <= k or b is q[-1]: u = min(1, d/k); nx, nz = -(b[1]-a[1]), b[0]-a[0]; return lerp(a[0], b[0], u), lerp(a[1], b[1], u), math.atan2(-nx, -nz)
        d -= k
def on_(p, q, t, y, off=0.0): x, z, a = face(q, t); return T(x, y, z) @ RY(a) @ T(0, 0, off)
def island(out):
    B = P('Island'); B.crease = 30; out.append(B); tw = smooth(TW, 4, True); B.prism(tw, FD-.03, 24.8, 'grey', bottom=False, top=False); k0 = min(range(len(tw)), key=lambda i: abs(tw[i][1]-6.72)+(tw[i][0] < 14)*99); k1 = min(range(len(tw)), key=lambda i: abs(tw[i][1]-6.72)+(tw[i][0] > 14)*99); n = len(tw); way = 1 if tw[(k0+1) % n][1] < tw[k0][1] else -1; aft = [tw[(k0+way*i) % n] for i in range((way*(k1-k0)) % n+1)]; aft = [(aft[0][0], 6.72)]+aft[1:-1]+[(aft[-1][0], 6.72)]
    B.wall(aft, 24.78, 27.02, .05); B.slab(aft[-1][0], aft[0][0], 24.86, 27.0, 6.68, 6.76, 'grey')          # over the bridge's deck only what is abaft the bridge, so that the room is clear
    B.tube(at_(tw, FD+.04), .06, 6, 'grey', closed=True); B.tube(at_(tw, 21.7), .045, 6, 'grey', closed=True); B.tube(at_(tw, 23.02), .03, 5, 'grey', closed=True)
    for v, zs in ((23.45, (8.48, 7.53)), (21.1, (7.84, 6.21))):
        for z in zs: B.port(15.97, v, z, 'x+', .18)
    for z in (5.92, 4.91): B.port(15.97, 26.35, z, 'x+', .18)
    for z in (4.2, 6.2): B.port(12.22, 21.2, z, 'x-', .17); B.port(12.22, 23.4, z, 'x-', .17)
    B.push(T(12.22, FD+.1, 5.1)); B.door(0, 0, 0, 'x-', .74, 1.7); B.pop(); B.door(14.6, 24.95, 2.9, 'z-', .74, 1.7); B.door(15.97, 23.42, 5.1, 'x+', .72, 1.3)
    # the house abaft it: a lid with a lip, rails, a ladder up its end
    h = [(16.05, 4.3), (15.98, 1.6), (15.72, .2), (15.4, -.45), (14.9, -.6), (13.9, -.55), (13.3, -.35), (12.95, .3), (12.75, 1.6), (12.65, 4.3)]; B.prism(h, FD-.03, 21.5, 'grey', bottom=False); r = [(lerp(14.4, x, 1.06), lerp(2, z, 1.05)) for x, z in h[:]]; B.prism(r, 21.46, 21.58, 'grey', top=False); B.prism(r, 21.575, 21.582, 'deck', bottom=False); B.tube(at_(r[1:-1], 21.52), .06, 6, 'grey')
    lines_on(B, r[1:-1], 21.58, h=.95, every=.95); B.rungs(14.4, FD, 21.6, -.62, 'z-', .46, .33, .12); B.tube(at_(h, FD+.04), .05, 6, 'grey'); [B.port(x, 20.7, z, 'x+', .16) for x, z in ((16.03, 3.3), (16.0, 2.2))]; B.door(14.9, FD+.1, -.6, 'z-', .7, 1.55) if False else None
    # two platforms up her after port corner, the stair between them
    a = [(16.0, 6.75), (16.9, 6.7), (17.1, 4.8), (17.1, 2.8), (16.8, 2.0), (16.0, 1.55), (14.3, 1.5), (13.1, 1.75), (12.4, 2.5), (12.4, 3.4)]; B.prism(a, 24.7, 24.846, 'grey', top=False); B.prism(a, 24.845, 24.85, 'deck', bottom=False); B.tube(at_(a, 24.77), .06, 6, 'grey'); lines_on(B, a[2:-1], 24.85, h=1.0, every=.9); buoy(B, 17.08, 25.4, 5.05, 'x')
    for (x, z), (i, k) in (((16.8, 2.4), (15.95, 3.4)), ((15.0, 1.6), (15.0, 2.95)), ((13.2, 1.9), (13.4, 2.95)), ((17.0, 4.8), (15.95, 4.8))): B.beam((x, 24.7, z), (i, 23.7, k), .07, .12, 'grey')
    b = [(15.9, 6.75), (16.75, 6.7), (16.85, 5.8), (16.85, 3.75), (15.9, 3.7)]; B.prism(b, 23.16, 23.296, 'grey', top=False); B.prism(b, 23.295, 23.3, 'deck', bottom=False); B.tube(at_(b, 23.23), .055, 6, 'grey'); lines_on(B, b[:-1], 23.3, h=1.0, every=.8); [B.beam((16.7, 23.16, z), (15.95, 22.3, z), .07, .12, 'grey') for z in (4.1, 6.3)]
    B.stairs((16.38, 21.6, 1.75), (16.38, 23.3, 3.75), .62); B.prism([(15.9, 2.3), (16.75, 2.3), (16.75, .9), (15.9, .9)], 21.5, 21.58, 'deck') ; B.rungs(16.97, 23.3, 24.9, 5.9, 'x-', .44, .33, .05)
    # the low platform round her fore end, on two posts
    c = [(15.95, 10.0), (15.65, 10.9), (15.25, 11.35), (14.9, 11.6), (14.3, 12.2), (13.75, 12.5), (13.2, 12.35), (12.8, 11.8), (12.4, 10.8), (12.2, 9.8), (12.2, 8.9)]; cc = smooth(c, 3); f = cc+[(13.0, 9.3), (14.2, 10.1), (15.2, 10.2)]; B.prism(f, 20.78, 20.9, 'grey', top=False); B.prism(f, 20.9, 20.92, 'deck', bottom=False); B.wall(cc, 20.8, 21.75, .05); B.tube(at_(cc, 21.75), .06, 6, 'grey'); B.tube(at_(cc, 20.8), .05, 6, 'grey')
    for x, z in ((13.25, 11.25), (14.75, 10.95)): B.lathe([(.42, 0), (.42, .08), (.33, .16), (.33, 1.45), (0, 1.45)], x, FD-.01, z, 'y', 22, 'grey')
    for x, z, w in ((13.5, 11.7, 0), (14.5, 11.4, .3)): winged(B, x, 20.92, z, w, 1.1)
    B.rungs(12.15, FD, 21.0, 10.4, 'x-', .44, .33, .12)
def bridge(out):
    B = P('Bridge'); B.crease = 30; out.append(B); q = smooth(BAND, 4); flo = q+[(12.2, 6.7), (15.95, 6.7)]
    B.prism(flo, 24.72, 24.86, 'grey'); B.wall(q, 24.75, 26.25, .06); B.wall(q, 27.0, 28.1, .06); B.tube(at_(q, 24.78), .06, 6, 'grey'); B.tube(at_(q, 26.25), .05, 6, 'grey'); B.tube(at_(q, 27.02), .05, 6, 'grey')
    lo = [face(q, i/96) for i in range(97)]; V = [(x-.03*math.sin(a), y, z-.03*math.cos(a)) for x, z, a in lo for y in (26.24, 27.02)]; B.add(V, [(2*i, 2*i+1, 2*i+3, 2*i+2)[::-1] for i in range(96)], 'glass'); B.add([(x-.055*math.sin(a), y, z-.055*math.cos(a)) for x, z, a in lo for y in (26.24, 27.02)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(96)], 'glass')
    for i in range(0, 97, 3): x, z, a = lo[i]; B.push(T(x, 26.63, z) @ RY(a)); B.box(.075 if i % 6 else .11, .8, .09, 0, 0, -.01, .01, 'rail' if i % 6 else 'grey'); B.pop()
    for z in (6.72,): B.slab(15.95, 16.9, 24.8, 27.0, z-.04, z+.04, 'grey'); B.slab(11.85, 12.3, 24.8, 27.0, z-.04, z+.04, 'grey')
    # the open top over it: its bulwark, deck, glasses, a small finder, the loop on its tripod
    t = smooth(TOP, 3, True); B.prism(t, 27.0, 27.14, 'grey', top=False); B.prism(t, 27.14, 27.15, 'deck', bottom=False); B.wall(t, 27.0, 28.1, .06, closed=True); B.tube(at_(t, 28.1), .065, 7, 'grey', closed=True); B.tube(at_(t, 27.02), .05, 6, 'grey', closed=True)
    for x, z, a in ((16.1, 8.9, 1.4), (16.15, 7.9, 1.57), (16.15, 6.9, 1.57), (12.1, 9.0, -1.4), (12.05, 8.0, -1.57), (12.05, 7.0, -1.57)): winged(B, x, 27.15, z, a, 1.1)
    B.lathe([(.24, 0), (.24, .06), (.1, .2), (.09, 1.05), (0, 1.05)], 14.2, 27.15, 9.75, 'y', 16, 'rail'); B.lathe([(.14, -.85), (.14, .85), (0, .85)], 14.2, 28.35, 9.75, 'x', 14, 'rail'); B.lathe([(0, -.85), (.14, -.85)], 14.2, 28.35, 9.75, 'x', 14, 'rail'); loop_aerial(B, 14.3, 27.15, 7.65, 30.05, .52, .35, True, .62)
    # her high-angle director abaft it: a broad ring, its drum, the finder across it, the hood
    x, z = 15.15, 4.55; B.lathe([(1.5, 0), (1.5, .95), (1.42, 1.0), (1.3, 1.02), (1.3, 2.85), (1.34, 2.9), (1.34, 3.0), (1.2, 3.06), (0, 3.14)], x, 27.15, z, 'y', 48, 'grey')
    for v in (28.2, 29.95): B.tube([(x+1.31*math.cos(a), v, z+1.31*math.sin(a)) for a in [2*pi*i/36 for i in range(36)]], .035, 5, 'grey', closed=True)
    with B.at(T(x, 29.3, z) @ RY(.1)):
        for s in S_: B.lathe([(.3, 1.2), (.3, 1.5), (.17, 1.56), (.17, 2.1), (.25, 2.16), (.25, 2.55), (0, 2.55)], 0, 0, .15, 'x' if s > 0 else '-x', 18, 'rail')
        for a in (pi-.5, pi, pi+.5, -.5, .1): B.push(RY(a) @ T(0, -.05, 1.3)); B.cube(.4, .34, .03, 0, 0, .012, 'black'); B.tube([(-.22, -.18, .03), (.22, -.18, .03), (.22, .18, .03), (-.22, .18, .03)], .025, 4, 'grey', closed=True); B.pop()
        B.lathe([(.5, .9), (.46, 1.1), (.3, 1.24), (0, 1.28)], -.35, 0, .2, 'y', 22, 'grey'); B.box(.55, .12, .6, .5, 1.0, -.3, .03, 'grey'); B.tube([(.2, .95, -.7), (.2, 1.3, -.7), (.75, 1.3, -.7), (.75, .95, -.7)], .03, 5, 'rail')
def deck_gear(out):
    "before her island on her deck: the siren's housing, a loop aerial on its stand"
    B = P('Island_Gear'); out.append(B); z0, z1 = 14.15, 16.9; x0, x1 = 12.9, 15.5; c = (x0+x1)/2; o = lambda g: [(x0-g, FD-.01), (x1+g, FD-.01), (x1+g, 20.2)]+[(c+(1.5+g)*math.cos(t), 20.1+(1.3+g)*math.sin(t)) for t in [pi*i/14 for i in range(1, 14)]]+[(x0-g, 20.2)]
    for a, b, g in ((z0, z1, 0), (z0-.02, z0+.3, .06), (z1-.3, z1+.02, .06), (lerp(z0, z1, .36)-.12, lerp(z0, z1, .36)+.12, .05), (lerp(z0, z1, .66)-.12, lerp(z0, z1, .66)+.12, .05)): r = o(g); V = [(x, y, a) for x, y in r]+[(x, y, b) for x, y in r]; n = len(r); B.add(V, [(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)]+[tuple(range(n))[::-1], tuple(range(n, 2*n))], 'grey')
    for d, z in ((1, z1), (-1, z0)): B.lathe([(.85, 0), (.62, .35), (.42, .5), (.42, 1.05), (.58, 1.1), (.58, 1.45), (0, 1.45)], c, 20.15, z, 'z' if d > 0 else '-z', 26, 'grey')
    for z in (14.8, 16.2): B.beam((x0-.3, FD+.03, z), (x1+.3, FD+.03, z), .25, .07, 'grey')
    loop_aerial(B, 13.9, FD-.01, 19.5, 21.35, .52, .5, True, .6)
def signal_mast(out):
    M_ = P('Signal_Mast'); out.append(M_); f, c, t = Vector((14.15, FD-.02, -2.28)), Vector((14.25, 35.0, -2.07)), Vector((14.36, 38.58, -2.19)); M_.tube([tuple(f), tuple(f.lerp(c, .5)), tuple(c)], .2, 12, 'grey'); M_.tube([tuple(f.lerp(c, .93)+Vector((0, 0, .18))), tuple(c+Vector((0, 0, .15))), tuple(t)], .1, 8, 'grey'); M_.lathe([(.27, -.15), (.27, .15), (0, .2)], *c, 'y', 14, 'grey'); M_.box(.42, .3, .5, 14.24, 33.9, -2.0, .03, 'grey')
    M_.lathe([(.5, 0), (.5, .07), (.3, .2), (0, .2)], *f, 'y', 20, 'grey'); a = Vector((15.0, FD-.02, -3.55)); j = f.lerp(c, .62); M_.tube([tuple(a), tuple(j)], .15, 10, 'grey'); M_.lathe([(.4, 0), (.4, .07), (.22, .18), (0, .18)], *a, 'y', 16, 'grey')
    k = [.14, .34, .5]; A = [f.lerp(j, v) for v in k]; B_ = [a.lerp(j, v) for v in k]; [M_.rod(tuple(u), tuple(v), .07, 7, 'grey') for u, v in zip(A, B_)]; M_.rod(tuple(A[0]), tuple(B_[1]), .05, 6, 'grey'); M_.rod(tuple(B_[0]), tuple(A[1]), .05, 6, 'grey'); M_.rod(tuple(f), tuple(B_[0]), .05, 6, 'grey')
    y = 33.5; M_.tube([(17.65, y+.1, -1.95), (14.25, y, -1.85), (10.76, y, -2.05)], .09, 8, 'grey'); M_.tube([(14.25, 33.9, -2.3), (14.16, 35.22, -4.29)], .07, 7, 'grey'); M_.rod((14.24, 32.2, -2.15), (14.18, 34.6, -3.4), .035, 5, 'grey')
    for x in (17.3, 11.1): M_.rod((x, y+.08, -2), (14.33, 37.9, -2.18), .016, 4, 'rail'); M_.rod((x, y, -2), (14.2, 30.6, -2.15), .016, 4, 'rail')
    for x, e in ((17.4, 15.3), (16.6, 15.1), (15.8, 14.9), (12.7, 13.3), (11.9, 13.0), (11.1, 12.7)): M_.rod((x, y, -2), (e, FD+.55, -3.0), .014, 3, 'rail')
    M_.beam((12.6, FD+.55, -3.0), (15.4, FD+.55, -3.0), .07, .07, 'grey'); [M_.rod((x, FD-.02, -3.0), (x, FD+.55, -3.0), .05, 6, 'grey') for x in (12.7, 15.3)]; M_.rungs(14.16, FD+.3, 33.2, -2.05, 'z+', .36, .36, .05)


PARTS = [flight_deck, hangar, boat_deck, pillars, forecastle, quarterdeck, awnings, galleries, sponsons, side_boats, funnels, masts, casing, island, bridge, deck_gear, signal_mast]
