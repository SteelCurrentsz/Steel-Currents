"""Steel Currents: Naval Battles. KMS Bismarck as she sailed in May 1941: eight 38 cm in
four twins, twelve 15 cm in six, sixteen 10.5 cm in eight, sixteen 3.7 cm, twelve single
and two fourfold 2 cm.

Off the plate of her class in the American navy's recognition book of August 1942 (ONI 204),
her builders' figures for her length, her decks and her turrets' places, and photographs of
her fitting out at Blohm & Voss and at Gotenhafen (see bismarck_lines.py for her hull).
Everything is in metres: z from her middle (her own frame less 121), y from her waterline.
Her big searchlights are the game's own (shared/lampSeats.js)."""
from common import *
from hullform import FT
from bismarck_lines import L, STATIONS, STERN, M as FEET, F as FR
from parts import anchor, bilge_keel, rudder
from usn_cruiser import pole, yard_on
from usn_battleship import side, light_shield
from decks import Deck, lockers
from kriegsmarine import *
import random
import kriegsmarine as km

P.port_seg = 14; P.door_seg = 2; tube_ = P.tube
P.tube = lambda s, pts, r, seg=8, *a, **k: tube_(s, pts, r, 4 if r <= .05 and seg == 5 else seg, *a, **k)
CAM = .018; K_ = Deck(L, CAM); MD, ME = K_.MD, K_.ME
D1, D2, D3, D4 = 8.3, 10.8, 13.3, 16.0                                             # superstructure deck, lower bridge, bridge, upper bridge
AB, MB, TB = 20.9, 25.3, 28.0                                                      # up her tower: the admiral's bridge, the middle platform, the foretop
FL = 19.6                                                                          # her funnel's platform
HR = 15.2                                                                          # the after hangar's roof
O = lambda *q: list(q)
def on(x, z): return MD(x, z)
def arc_in(cx, cz, r, a, b, n=14):
    """Round the inboard side of a mounting's well from bearing a to b (degrees, 0 ahead, 90 to port)."""
    return [(cx+r*math.sin(D(t)), cz+r*math.cos(D(t))) for t in [lerp(a, b, i/n) for i in range(n+1)]]
def nosed(w, z0, z1, n=9, k=1.0): return [(w*math.cos(pi/2*i/n)**k if i < n else 0.0, lerp(z0, z1, math.sin(pi/2*i/n))) for i in range(n+1)]
def ov(hw, hl, z, n=44, sq=.0): return [(x, z+q) for x, q in oval(hw, hl, n, sq)]


# ---- her mountings ------------------------------------------------------------------------------------------
KINDS = km.KINDS
TT = [(71.55, 7.05), (53.35, 11.0), (-56.65, 11.0), (-74.85, 7.05)]
S15 = [(9.9, 31.6, 0), (14.1, 11.6, 0), (13.9, -23.2, pi)]
S15Y = 6.95
S10 = [(11.2, 25.0, pi/2), (13.4, 2.4, pi/2), (11.0, -15.9, pi/2), (9.4, -31.6, pi/2)]
S37 = [(6.3, 44.7, D1, .5), (3.35, 22.9, 18.4, .6), (7.0, -36.6, D1, pi/2), (5.8, -47.4, D1, 2.4)]
S2 = [(10.6, 47.5, None, .7), (7.6, 33.0, D3, pi/2), (3.2, -25.2, HR, pi/2), (11.8, -47.5, None, 2.2), (5.35, 97.6, None, .3), (3.7, -92.5, None, 2.8)]
TUB = 1.0                                                              # how wide the shields round her upper deck's 2 cm stand (her sister's fourfold want more)
S2Q = (4.35, 20.0, MB, .7)
SEATS = [('t38c34a', 'Turret_1', 0, TT[0][1], TT[0][0], 0), ('t38c34', 'Turret_2', 0, TT[1][1], TT[1][0], 0), ('t38c34', 'Turret_3', 0, TT[2][1], TT[2][0], pi), ('t38c34', 'Turret_4', 0, TT[3][1], TT[3][0], pi)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z, a) in enumerate(S15): SEATS.append(('s15c28r' if i == 1 else 's15c28', f'Six_{s}{i+1}', sg*x, S15Y, z, a))
    for i, (x, z, a) in enumerate(S10): SEATS.append(('dp105', f'Ten_{s}{i+1}', sg*x, D1+.45, z, sg*a))
    for i, (x, z, v, a) in enumerate(S37): SEATS.append(('aa37d', f'Flak37_{s}{i+1}', sg*x, v+.06, z, sg*a))
    for i, (x, z, v, a) in enumerate(S2): SEATS.append(('aa20', f'Flak20_{s}{i+1}', sg*x, (on(x, z) if v is None else v)+.03, z, sg*a))
    SEATS.append(('aa20q', f'Vierling_{s}', sg*S2Q[0], S2Q[2]+.06, S2Q[1], sg*S2Q[3]))

SHEET = {'main': ['t38c34a', 't38c34'], 'sec': ['s15c28', 's15c28r'], 'names': ['Anton', 'Bruno', 'Caesar', 'Dora'], 'aa': [
    ('dp105', '10.5 cm SK C/33', 105, 4.2, 6400, 'dp', (-.14, 1.396), ['Eight 10.5 cm twins, four a side on her superstructure deck, all on the LC/31 mounting.'], 'dp'),
    ('aa37d', '3.7 cm SK C/30', 37, .75, 3200, 'aa37', (-.157, 1.484), ['Eight 3.7 cm twins: before her bridge, abaft her tower, and two a side abreast her after house.']),
    ('aa20', '2 cm C/30', 20, .12, 1900, 'aa1', (-.192, 1.571), ['Twelve 2 cm singles, from her forecastle to her quarterdeck.']),
    ('aa20q', '2 cm C/38 Vierling', 20, .1, 1900, 'aa20q', (-.17, 1.571), ['And the two fourfold 2 cm she took aboard in 1941, abaft her tower.'])]}
VIEWS = {'stem': ((16, 2, 146), (0, -2, 116), 34), 'keel': ((26, -13, -126), (0, -5, -98), 34), 'bow': ((92, 34, 200), (0, 8, 34), 32), 'quarter': ((-96, 40, -206), (0, 8, -34), 32), 'port': ((360, 22, 0), (0, 12, 0), 42), 'stbd': ((-360, 22, 0), (0, 12, 0), 42), 'top': ((0, 370, 0), (0, 0, .01), 41),
         'bridge': ((42, 32, 80), (0, 18, 24), 34), 'bridgeaft': ((-44, 38, -20), (0, 18, 14), 38), 'fcsl': ((24, 22, 130), (0, 7, 92), 42), 'waist': ((52, 26, -26), (0, 11, 0), 44), 'waist2': ((-48, 26, 34), (0, 11, 0), 44),
         'after': ((38, 30, -84), (0, 13, -34), 38), 'quarterdeck': ((-36, 30, -128), (0, 7, -84), 42), 'stern': ((30, 16, -166), (0, 5, -112), 34), 'under': ((44, -18, -160), (0, -6, -98), 32), 'towr': ((26, 34, 50), (0, 27, 19), 34), 'towr2': ((-24, 36, -2), (0, 26, 17), 40),
         'bow2': ((24, 8, 162), (0, 5, 112), 36), 'aftsup': ((-26, 28, -66), (0, 14, -34), 42), 'side': ((62, 7, 30), (17, 2, 6), 44), 'turrets': ((30, 20, 92), (0, 10, 58), 34), 'cat': ((30, 26, -34), (0, 11, -8), 42)}
LAMPS = []


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=46, camber=CAM, across=12, paint=lambda z: 'wood' if z < 107 else 'deck'); H.crease = 40; out.append(H)
    underwater(out); sides(out); forecastle(out); barbettes(out); deck_one(out); bridge(out); upper_bridge(out); tower_(out); funnel(out); midships(out); cranes_(out)
    hangar(out); after_house(out); wells(out); waist(out); quarterdeck(out); rigging(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t38c34': 28, 't38c34a': 28, 's15c28': 28, 's15c28r': 28, 'dp105': 30, 'dp105b': 30})


_shield = shield
def shield(p, pts, y0, y1, closed=False, every=1.3, **k):
    """A shield as common.py draws one, with the straps and rivets of its plating on the outside."""
    _shield(p, pts, y0, y1, closed=closed, every=every, **k); plated(p, pts, y0, y1, 1.35, closed)


# ---- what is on a wall ---------------------------------------------------------------------------------------
def fit(p, o, y0, y1, plan='', sg=(1, -1), base=None):
    """A wall's fittings, wall by wall along the port outline `o`: plan is a list of (wall, share of the way, what):
    s scuttle and its lid, p plain scuttle, d door, g air intake with its lid, G a wide one, r rungs, w pipe, b lifebuoy, h hose, l locker."""
    room = {'s': .34, 'p': .28, 'd': .62, 'g': .56, 'G': 1.05, 'r': .36, 'w': .16, 'b': .5, 'h': .5, 'l': .78}; rng = random.Random(p.name+str(len(plan)))
    for i in sorted({q[0] for q in plan}):
        a, b = o[i], o[i+1]; v0 = max(y0(*a), y0(*b)) if callable(y0) else y0; wall_gear(p, a, b, v0, y1, [(t, room[w]) for j, t, w in plan if j == i], rng, sg)
        for j, t, w in plan:
            if j == i and w == 'd':
                x, z, W = wallspot(a, b, t); d = .55/math.dist(a, b)
                for q in sg: X, Z, _ = wallspot(a, b, min(.97, t+d*.0)); lamp_(p, q*X, v0+2.02, Z, q*W) if y1-v0 > 2.25 else None
    for i, t, what in plan:
        a, b = o[i], o[i+1]; x, z, w = wallspot(a, b, t); f = (lambda X, Z: y0) if not callable(y0) else y0
        for q in sg:
            X, W = q*x, q*w; v = f(x, z); n = (math.sin(W), math.cos(W))
            if what == 's': scuttle_lid(p, X, v+1.62, z, W, .2)
            elif what == 'p': p.port(X, v+1.62, z, W, .17)
            elif what == 'd': p.push(T(X, v+.16, z) @ RY(W)); p.door(0, 0, 0, 'z+', .72, 1.62); p.cube(.95, .05, .28, 0, 1.86, .13, 'grey'); p.pop()
            elif what == 'g': grille(p, X+n[0]*.01, v+1.62, z+n[1]*.01, W, .72, .62)
            elif what == 'G': grille(p, X+n[0]*.01, v+1.35, z+n[1]*.01, W, 1.7, 1.25, lid=False)
            elif what == 'r': p.push(T(X, 0, z) @ RY(W)); p.rungs(0, v+.3, y1-.06, 0, 'z+', .42, .33, .12); p.pop()
            elif what == 'w': p.tube([(X+n[0]*.09, v+.05, z+n[1]*.09), (X+n[0]*.09, y1-.12, z+n[1]*.09)], .055, 7, 'grey'); [p.cube(.2, .05, .1, X+n[0]*.05, lerp(v, y1, e), z+n[1]*.05, 'grey', RY(W)) for e in (.25, .55, .85)]
            elif what == 'b': p.push(T(X, v+1.15, z) @ RY(W)); p.lathe([(.36+.075*math.cos(2*pi*k/8), .1+.075*math.sin(2*pi*k/8)) for k in range(9)], ax='z', seg=22, mat='canvas'); [p.cube(.17, .2, .17, .36*math.cos(e), .36*math.sin(e), .1, 'white', RZ(e)) for e in (.78, 2.36, 3.93, 5.5)]; p.pop()
            elif what == 'h': p.push(T(X, v, z) @ RY(W)); hosereel(p, 0, 0, .42, 0, .4, .55); p.pop()
            elif what == 'l': p.push(T(X, v, z) @ RY(W)); p.box(1.25, .95, .48, 0, .52, .3, .03, 'grey'); p.cube(1.15, .03, .03, 0, .8, .55, 'dark'); [p.cube(.08, .12, .04, e, .74, .55, 'dark') for e in (-.35, .35)]; p.pop()


def footband(p, o, y, h=.24):
    """The band of dark waterway paint round the foot of a house: `o` its closed outline, y its deck."""
    f = y if callable(y) else lambda x, z: y
    A = sum(a[0]*b[1]-b[0]*a[1] for a, b in zip(o, o[1:]+o[:1])); q = outset(o, .024, True); q = q if sum(a[0]*b[1]-b[0]*a[1] for a, b in zip(q, q[1:]+q[:1]))*A >= A*A else outset(o, -.024, True)
    n = len(q); V = [(x, f(x, z)-.02, z) for x, z in q]+[(x, f(x, z)+h, z) for x, z in q]+[(x, f(x, z)+h, z) for x, z in o]; s = 1 if A > 0 else -1
    F_ = [(i, n+i, n+(i+1) % n, (i+1) % n) for i in range(n)]+[(n+i, 2*n+i, 2*n+(i+1) % n, n+(i+1) % n) for i in range(n)]; p.add(V, F_ if s > 0 else [t[::-1] for t in F_], 'dark')


def knees(p, o, y, d, every=1.7, drop=.7):
    """Knees under the lip of a deck that stands out `d` over the wall `o`, both sides."""
    for (ax, az), (bx, bz) in zip(o, o[1:]):
        l = math.dist((ax, az), (bx, bz)); n = int(l/every)
        if n < 1: continue
        nx, nz = (bz-az)/l, -(bx-ax)/l
        for i in range(n):
            t = (i+.5)/n; x, z = lerp(ax, bx, t), lerp(az, bz, t); [bracket(p, (s*x, z), (s*(x+nx*d), z+nz*d), y, drop, .05) for s in (1, -1)]


# ---- below her waterline -------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); m = FEET
    K_.screws(K, [(5.3*m, FR(-73.5), 2.5*m, 6.2*m, FR(-94.2), 3.2*m, ((FR(-92.2), 3.6*m, 7.6*m),), 11.0)])
    A, B = Vector((0, -6.35, -82.0)), Vector((0, -6.35, -101.2)); K.tube([A, B], .27, 18, 'hull'); K.lathe([(.9, 0), (.86, 3.0), (.7, 7.0), (.5, 10.4), (0, 10.4)], 0, -6.35, -83.0, '-z', 26, 'hull')
    for s in (1, -1): foil(K, Vector((0, -6.35, -99.4)), Vector((s*2.1, L.y(L.foot(FR(-99.4)))+.7, -99.2)), 1.0, .16)
    K.tube([(0, -6.35, -98.5), (0, -6.35, -98.7), (0, -6.35, -100.1), (0, -6.35, -100.3)], .47, 18, 'hull')
    # the web between her middle shaft and her run
    R = []
    for z in [lerp(-83, -97.4, i/14) for i in range(15)]: t = (z+83)/-14.4; w = .42*max(0, 1-t)**.6+.06; h = L.y(L.foot(FR(z)))+.25; R.append([(w, -6.35, z), (w*1.1, h, z), (-w*1.1, h, z), (-w, -6.35, z)])
    K.loft(R, 'hull')
    for s in (1, -1):
        with K.at(T(s*2.75, -3.2, 0) @ RZ(s*-.14) @ T(0, 3.2, 0)):
            rudder(K, [(-8.3, -107.0), (-6.0, -106.3), (-1.98, -106.1)], [(-8.3, -110.6), (-6.0, -111.0), (-1.9, -110.8)], .82, x=0); K.lathe([(.5, -2.5), (.5, -.9)], 0, 0, -107.7, 'y', 20, 'hull')
    bilge_keel(K, L, -34, 38, y=lambda z: -8.25+.0009*abs(z)**1.7, d=.85)


# ---- on her side ---------------------------------------------------------------------------------------------------------
def sides(out):
    F = P('Hull_Fittings'); out.append(F)
    F.tube([(0, y, L.z(L.stem((y+9.3)/FT))+.02) for y in [lerp(-8.6, 8.9, i/22) for i in range(23)]], .1, 8, 'hull')
    zz = [lerp(-124.6, 124.3, i/130) for i in range(131)]
    for sg in (1, -1):
        F.tube([(sg*(ME(z)+.015), L.sheer(z)+.012, z) for z in zz], .06, 6, 'grey')                                          # her waterway bar
        F.tube([(sg*(ME(z)-.32), MD(ME(z)-.32, z)+.05, z) for z in zz[2:-2]], 1, mat='grey', sq=(.06, .1))
        # the ledge along the head of her armour belt
        q = [(sg*(L.half(z, 2.9)+.02), 2.9, z) for z in [lerp(-73, 73, i/70) for i in range(71)]]; F.tube(q, 1, mat='grey', sq=(.13, .1))
        for z0, z1, n, v in ((76, 113, 17, 4.25), (78, 110, 13, 1.85), (-80, -112, 14, 4.0), (-82, -108, 10, 1.9)): [side_port(F, L, sg, lerp(z0, z1, i/(n-1)), v+(.35 if z0 > 0 and lerp(z0, z1, i/(n-1)) > 100 else 0), .17) for i in range(n)]
        for z in (92, 46, 17.6, -12, -46, -96):                                                                    # rungs up her side
            v = .8
            while v < L.sheer(z)-.3: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.11), v, z-.2), (sg*(x+.11), v, z+.2), (sg*(x-.02), v, z+.2)], .017, 4, 'rail'); v += .36
        for z0, z1 in ((56, 45), (-60, -71)):                                                               # boat booms housed along her side
            v = 4.75; q = [(sg*(L.half(z, v)+.25), v, z) for z in [lerp(z0, z1, i/6) for i in range(7)]]; F.tube(q, .14, 10, 'wood'); [F.cube(.44, .12, .16, a-sg*.14, b-.18, c, 'grey') for a, b, c in q[::3]]
        for z in range(-104, 104, 13): F.tube([(sg*(L.half(z, 4.9)-.05), 4.9, z), (sg*(L.half(z, 4.9)+.1), 4.8, z), (sg*(L.half(z, 3.3)+.1), 3.3, z)], .055, 6, 'grey')
        # her accommodation ladder triced up at her deck's edge
        z0, z1 = 39.0, 32.0; z = 35.5; x, v = sg*(ME(z)+.52), 5.35; F.stairs((x, v-.05, z0), (x, v+.03, z1), .85); [F.beam((sg*(ME(e)-.3), v-.18, e), (x+sg*.44, v-.14, e), .09, .11, 'grey') for e in (z0-.5, z, z1+.5)]; F.box(.95, .08, 1.2, sg*(ME(30.9)+.42), 5.7, 30.9, .02, 'grey')
        # the anchors she carries at her deck's edge, their flukes laid on her flare
        for z in (106.4,) if sg > 0 else (106.4,):
            x, v = L.half(z, 7.2), 7.2; a = math.atan2(L.half(z-.6, v)-L.half(z+.6, v), 1.2); b = math.atan2(L.half(z, v+.5)-L.half(z, v-.8), 1.3)
            with F.at(T(sg*(x+.16), v, z) @ RY(sg*(pi/2-a)) @ RX(b)):
                F.lathe([(.62, -.22), (.72, -.1), (.72, .04), (.56, .12), (.5, .02), (.5, -.2)], 0, .1, 0, 'z', 26, 'grey'); F.lathe([(.5, .0), (0, .0)], 0, .1, 0, 'z', 20, 'black'); F.beam((0, .1, .1), (0, -1.5, .16), .24, .22, 'dark'); F.box(1.5, .34, .3, 0, -1.55, .18, .06, 'dark')
                for q in (-1, 1): F.side([(.06, -1.5), (.34, -1.5), (.3, -.75), (.2, -.45), (.08, -.75)], .24, q*.58, mat='dark')


# ---- her forecastle ---------------------------------------------------------------------------------------------------------
def capstan(F, x, z, k=1.0):
    v = on(x, z); F.lathe([(a*k, b*k) for a, b in ((1.2, -.05), (1.2, .08), (1.0, .14), (.86, .26), (.56, .4), (.5, .82), (.58, 1.08), (.8, 1.2), (.8, 1.34), (.62, 1.46), (.2, 1.5), (0, 1.5))], x, v, z, 'y', 36, 'grey')
    for i in range(8): a = 2*pi*i/8; F.beam((x+.54*k*math.cos(a), v+.36*k, z+.54*k*math.sin(a)), (x+.6*k*math.cos(a), v+1.08*k, z+.6*k*math.sin(a)), .09, .09, 'grey')
    F.bolts(18, 1.1*k, x, v+.08*k, z, r=.03); F.lathe([(1.7*k, .0), (1.7*k, .03), (0, .03)], x, v-.005, z, 'y', 32, 'dark')


def forecastle(out):
    F = P('Forecastle'); out.append(F)
    for sg in (1, -1):
        # her cables: out of the hawse at her deck's edge, over their stoppers, round the capstans, down their pipes
        h, w = (sg*2.15, 107.4), (sg*2.05, 98.3); n = 18; F.cable([(lerp(h[0], w[0], i/n), on(2, lerp(h[1], w[1], i/n))+.14, lerp(h[1], w[1], i/n)) for i in range(n+1)]+[(sg*2.0, on(2, 96.2)+.32, 96.4), (sg*1.7, on(1.7, 94.2)+.2, 94.2)], .1)
        F.cable([(lerp(sg*(ME(106.4)-.3), h[0], i/4), on(2.6, 107)+.16, 106.9+.12*i) for i in range(5)], .1)
        F.lathe([(.62, 0), (.62, .16), (.44, .3), (.28, .3), (.28, .02), (0, .02)], sg*1.6, on(1.6, 93.8), 93.8, 'y', 24, 'grey')
        capstan(F, sg*2.05, 96.8, 1.0)
        for z in (105.4, 102.6, 99.8): xx = lerp(h[0], w[0], (h[1]-z)/(h[1]-w[1])); F.box(.5, .32, 1.0, xx, on(2, z)+.18, z, .04, 'grey'); F.beam((xx, on(2, z)+.3, z), (xx, on(2, z)+.66, z-.4), .08, .08, 'dark')
        for z in (104.4, 95.2): x = sg*4.1 if z > 100 else sg*4.4; F.lathe([(.14, 0), (.11, .8), (0, .82)], x, on(4, z), z, 'y', 12, 'grey'); F.handwheel(.3, x, on(4, z)+.92, z, ax='y', mat='dark', knob=False)
        for z, x, r, hh in ((112.6, 1.2, .3, .9), (89.6, 2.6, .45, 1.1), (86.2, 6.6, .5, 1.15), (83.6, 3.0, .4, 1.0), (62.6, 8.9, .5, 1.15), (66.0, 9.6, .4, 1.0), (79.6, 7.2, .42, 1.05), (109.2, 3.0, .3, .85)): mushroom(F, sg*x, on(x, z), z, r*.72, hh*.66)
        hatch(F, sg*4.4, on(4.4, 88.4), 88.4, 1.1, 1.5); hatch(F, sg*7.6, on(7.6, 75.0), 75.0, 1.1, 1.5); hatch(F, sg*2.4, on(2.4, 115.2), 115.2, .9, 1.1)
        paravane_(F, sg*8.6, on(8.6, 70.4)+.62, 70.4, 0.0); paravane_(F, sg*10.6, on(10.6, 63.0)+.62, 60.6, 0.0)
        F.locker(sg*6.0, on(6, 82.2), 82.2, 1.6, .95, .6, sg*pi/2, 'grey'); cable_drum(F, sg*7.8, on(7.8, 80.6), 78.0, 0.0, .8, 1.2) if sg > 0 else None
        F.lathe([(.55, -.08), (.55, .03), (0, .03)], sg*S2[4][0], on(*S2[4][:2]), S2[4][1], 'y', 28, 'grey')
        # rail abreast the anchors' davits, the davit itself
        x, z = sg*(ME(100.6)-.7), 100.6; v = on(6, z); F.lathe([(.2, 0), (.2, .08), (.12, .3), (.11, .9), (0, .9)], x, v, z, 'y', 14, 'grey'); F.tube([(x, v+.2, z), (x, v+2.3, z), (x+sg*.2, v+2.75, z), (x+sg*.8, v+2.95, z), (x+sg*1.35, v+2.85, z)], .08, 9, 'grey')
    # her breakwater: a wedge of plate, its knees behind it
    q = [(9.3, 87.0), (6.4, 88.9), (3.2, 90.7), (0, 92.2)]; q = q+[(-a, b) for a, b in q[:-1][::-1]]; F.wall(q, lambda a, b: on(a, b)-.05, lambda a, b: on(a, b)+1.25-.02*abs(a), .06); F.tube([(a, on(a, b)+1.25-.02*abs(a), b) for a, b in q], .055, 6, 'grey')
    for (a, b), (c, d) in zip(q, q[1:]):
        for t in (.14, .38, .62, .86): x, z = lerp(a, c, t), lerp(b, d, t); F.push(T(x, on(x, z), z-.05)); F.side([(0, 0), (0, 1.0), (-.12, 1.0), (-.95, .06), (-.95, 0)], .05, 0, mat='grey'); F.pop()
    for x, z, w, l in ((0, 110.4, .9, 1.2), (0, 101.0, 1.0, 1.3), (0, 85.6, 1.1, 1.6)): hatch(F, x, on(x, z), z, w, l)
    # bull nose and jackstaff
    F.lathe([(.55, -.4), (.62, -.25), (.62, .25), (.55, .4), (.4, .3), (.4, -.3), (.55, -.4)], 0, on(0, 123.6)+.42, 123.7, 'z', 24, 'grey'); a, b = 122.6, on(0, 122.6); F.tube([(0, b, a), (0, b+4.6, a+.2)], .05, 8, 'grey'); [F.rod((q*.5, b, a-.7), (0, b+1.5, a+.06), .025, 5, 'grey') for q in (-1, 1)]; F.lathe([(.08, 0), (.08, .08), (0, .12)], 0, b+4.6, a+.2, 'y', 10, 'grey')
    K_.lines(F, FR(56), FR(123.4), 1.8); K_.gear(F, [FR(z) for z in (118, 108.8, 94, 80, 66, 58)], [FR(z) for z in (113.2, 91, 77, 61)])


# ---- the rings under her turrets ---------------------------------------------------------------------------------------------
def barbettes(out):
    A = P('Barbettes'); out.append(A)
    for i, (z, y1) in enumerate(TT):
        K_.barbette(A, FR(z), y1-.16, 5.02, 5.1); fd = 1 if z > 0 else -1
        with A.at(T(0, 0, z) @ RY(0 if fd > 0 else pi)):
            if i in (1, 2):
                for s in (1, -1):
                    for a in ((.42, .74, 1.02) if i == 1 else (.5, .9)): trunk(A, 5.02, 5.95, 10.2, s*a)
                    for a in (.2, 1.3): A.push(RY(s*a)); A.port(0, 7.7, 5.02, 'z+', .17); A.pop()
                    A.push(RY(s*1.22)); A.rungs(0, 6.2, 10.4, 5.02, 'z+', .42, .33, .11); A.pop()
                A.ring(5.06, .03, 0, 8.4, 0, 'y', 64, 4, 'grey')
        A.lathe([(5.13, on(5.1, z)-.3), (5.13, on(5.1, z)+.3), (5.09, on(5.1, z)+.3)], 0, 0, z, 'y', 64, 'dark')
        cable_drum(A, (1 if fd > 0 else -1)*1.6, on(1.6, z+fd*6.4), z+fd*6.35, .1, .9, 1.35) if i in (1, 2) else None


# ---- her superstructure deck, a wall right round the ship from Bruno to Caesar -------------------------------------------------
W1, W2, W3 = (S15[0][:2], 3.95), (S15[1][:2], 4.2), (S15[2][:2], 4.2)
def cut(c, r, x=None, a=None): return math.degrees(a) if a is not None else 0
A1 = arc_in(9.9, 31.6, 3.95, 148.5, 341)                                     # round the inboard side of each 15 cm
A2 = arc_in(14.1, 11.6, 4.2, 159, 333)
A3 = arc_in(13.9, -23.2, 4.2, 207, 353)
D1O = [(4.6, -58.6), (5.7, -57.4), (6.3, -52), (7.6, -48), (9.7, -38), (11.6, -33.8), (11.95, -32.6), (11.95, -29.0)]+A3+[(13.5, -18.0), (13.5, -11), (14.2, -10.2), (14.2, -1.8), (15.6, -.9), (15.75, .6), (15.75, 4.4), (15.6, 7.0)]+A2+[(12.2, 15.8), (12.2, 20.4), (13.5, 22.2), (13.6, 27.0), (12.9, 27.8)]+A1+[(8.45, 37), (8.4, 44.4), (7.2, 50), (5.0, 55.4), (4.4, 56.0)]
H1O = [(4.5, -58.4), (5.5, -57.3), (6.1, -52), (7.4, -48), (9.5, -38), (11.4, -33.8), (11.75, -32.6), (11.75, -29.2)]+[(x-(x-13.9)*-.04, z+(z+23.2)*.04) for x, z in A3]+[(13.2, -18.0), (13.2, -11), (12.9, -10.2), (12.9, -1.8), (13.1, -.9), (13.1, 6.0)]+[(x+(x-14.1)*.04, z+(z-11.6)*.04) for x, z in A2[1:]]+[(12.0, 15.9), (12.0, 20.4), (13.2, 22.2), (13.3, 26.8), (12.7, 27.5)]+[(x+(x-9.9)*.04, z+(z-31.6)*.04) for x, z in A1]+[(8.25, 37), (8.2, 44.4), (7.0, 50), (4.8, 55.3), (4.2, 55.9)]


def deck_one(out):
    A = P('Superstructure_Deck'); out.append(A); A.prism(mirror(H1O), lambda x, z: on(x, z)-.06, D1-.06, 'grey', bottom=False, top=False); A.tube([(x*1.002, on(x, z)+.05, z) for x, z in mirror(H1O)], .05, 5, 'dark', closed=True); footband(A, mirror(H1O), on)
    deck_plate(A, mirror(D1O), D1, .1, 'wood')
    w = lambda z0, z1: next(i for i in range(len(H1O)-1) if abs(H1O[i][1]-z0) < .06 and abs(H1O[i+1][1]-z1) < .06)
    a, b, c, d, e, f, g, h, j = w(-52, -48), w(-48, -38), w(-38, -33.8), w(-18, -11), w(-10.2, -1.8), w(-.9, 6.0), w(15.9, 20.4), w(22.2, 26.8), w(37, 44.4)
    fit(A, H1O, on, D1-.1, [(a, .3, 's'), (a, .75, 'd'), (b, .08, 's'), (b, .2, 's'), (b, .3, 'g'), (b, .4, 'g'), (b, .52, 'd'), (b, .64, 's'), (b, .76, 's'), (b, .88, 'w'), (c, .3, 's'), (c, .72, 's'),
        (d, .1, 's'), (d, .28, 'g'), (d, .42, 'g'), (d, .6, 'd'), (d, .78, 's'), (d, .92, 'b'), (e, .08, 's'), (e, .22, 's'), (e, .4, 'G'), (e, .62, 'd'), (e, .76, 's'), (e, .9, 's'), (f, .12, 's'), (f, .3, 'g'), (f, .44, 'g'), (f, .62, 'd'), (f, .8, 's'), (f, .93, 'b'),
        (g, .2, 's'), (g, .5, 'd'), (g, .82, 's'), (h, .2, 's'), (h, .5, 's'), (h, .8, 's'), (j, .08, 's'), (j, .22, 'g'), (j, .34, 'g'), (j, .5, 'd'), (j, .64, 's'), (j, .78, 's'), (j, .92, 'b'), (j+1, .12, 's'), (j+1, .3, 's'), (j+1, .46, 'd'), (j+1, .64, 's'), (j+1, .82, 'w'), (j+2, .3, 's'), (j+2, .7, 's')])
    knees(A, [(12.9, -10.2), (12.9, -1.8)], D1-.1, 1.25, 1.4, 1.0); knees(A, [(13.1, -.9), (13.1, 6.0)], D1-.1, 2.55, 1.35, 1.5)
    for sg in (1, -1):
        for (x, z, _), r in zip(S10, (1.62,)*4): A.lathe([(1.62, -.02), (1.62, .28), (1.5, .36), (1.5, .45), (0, .45)], sg*x, D1, z, 'y', 40, 'grey'); A.bolts(24, 1.56, sg*x, D1+.36, z, r=.025)
        for x, z, v, _ in S37:
            if v == D1: A.lathe([(.95, -.02), (.95, .06), (0, .06)], sg*x, v, z, 'y', 32, 'grey')
        # stairs up from her main deck
        for x, z0, z1 in ((8.05, 46.6, 49.4), (9.4, -45.6, -42.6)): X = sg*x; A.stairs((X, on(x, z0), z0), (X, D1, z1), .74); deck_plate(A, side([(x-1.6, z1-.05), (x+.5, z1-.05), (x+.5, z1+1.1), (x-1.6, z1+1.1)], sg), D1-.003, .09); lines_on(A, [(sg*(x+.42), z1+.05), (sg*(x+.42), z1+1.0), (sg*(x-.9), z1+1.0)], D1, every=1.0)
        for x, z, r, hh in ((10.2, 19.0, .42, 1.0), (10.6, -11.6, .45, 1.05), (12.0, -13.0, .36, .9), (8.6, -39.6, .42, 1.0), (4.9, -53.6, .0, 0), (6.9, 49.0, .4, 1.0), (10.4, -27.6, .4, 1.0)):
            if r: mushroom(A, sg*x, D1, z, r, hh)
        for x, z, a in ((11.1, 20.7, 0), (14.9, 5.7, 0), (11.4, 5.9, 0), (12.6, -12.0, 0), (7.3, -27.6, 0), (10.6, -35.0, 0)):       # ready boxes for the 10.5 cm
            ready_box(A, sg*x, D1, z, 1.15, .95, .55, a)
    for sg in (1, -1):
        for x, z, yw, rr, h in ((9.6, 13.4, .4, .3, 1.7), (9.4, -12.6, 2.4, .3, 1.7), (8.2, -21.4, 1.2, .26, 1.5), (6.0, 47.6, .4, .28, 1.5)): cowl(A, sg*x, D1, z, sg*yw, rr, h)
        for x, z in ((11.6, 13.8 if False else 17.6), (7.6, -26.0), (4.0, -50.6), (12.4, -12.9)): hosereel(A, sg*x, D1, z, sg*pi/2, .38, .6) if x != 12.4 else None
        for x, z in ((10.9, 22.2 if False else 18.6), (7.0, -44.0), (6.6, 51.0)): hatch(A, sg*x, D1, z, .95, 1.2) if x != 10.9 else None
        for z in (-3.6, 8.9, 14.8): jbox(A, sg*13.0, 6.9, z, sg*pi/2, .22, .3, .8, 2) if False else None
    holes = [(s*x, z, r) for s in (1, -1) for x, z, r in ((8.05, 49.9, 1.4), (9.4, -42.0, 1.6), (16, -6.3, 2.2), *((a, b, 2.85) for a, b, _ in S10))]+[(0, TT[1][0], 5.4), (0, TT[2][0], 5.4)]
    rails(A, [(x*.985, z) for x, z in outset(mirror(D1O), -.12, True)], D1, holes=holes, every=1.8)


# ---- her bridge ---------------------------------------------------------------------------------------------------------------
B1 = [(7.4, 14.4), (7.4, 26.6), (5.2, 27.6), (5.2, 34.6), (7.5, 35.6), (7.5, 41.0), (5.5, 43.0), (0, 43.8)]
B2 = [(7.4, 14.4), (7.5, 26.4), (8.95, 27.0), (8.95, 35.0), (7.5, 35.6), (7.5, 41.0), (5.5, 43.0), (0, 43.8)]
B3 = [(7.65, 14.2), (7.75, 26.2), (9.15, 26.8), (9.15, 35.15), (7.65, 35.75), (7.6, 39.1), (5.5, 40.85), (0, 41.5)]                  # her open bridge's edge: its shield
BF = 13.0                                                                                # the front block's walls end here, its roof slopes up from there to the shield


def bridge(out):
    B = P('Bridge'); out.append(B); B.crease = 24; B.prism(mirror(B1), D1-.01, D2, 'grey', bottom=False, top=False); B.tube([(x*1.003, D1+.05, z) for x, z in mirror(B1)], .045, 5, 'dark', closed=True); footband(B, mirror(B1), D1)
    K0 = mirror(B2[:5]+[(7.5, 39.2)]+B2[5:]); n = len(K0); top = [(x, BF if z > 39.5 else D3-.1, z) for x, z in K0]; B.prism(K0, D2-.12, lambda x, z: BF if z > 39.5 else D3-.1, 'grey', top=False)
    e = [(7.5, D3-.1, 39.2), (7.5, BF, 41.0), (5.5, BF, 43.0), (0, BF, 43.8), (-5.5, BF, 43.0), (-7.5, BF, 41.0), (-7.5, D3-.1, 39.2)]; u = [(7.5, D3+.32, 39.18), (7.5, D3+.32, 39.2), (5.45, D3+.32, 40.95), (0, D3+.32, 41.6), (-5.45, D3+.32, 40.95), (-7.5, D3+.32, 39.2), (-7.5, D3+.32, 39.18)]; B.add(e+u, [(i, i+1, 8+i, 7+i) for i in range(6)], 'grey'); B.tube([(x*1.002, y, z*1.0003) for x, y, z in e[1:6]], .05, 6, 'grey')
    for a_, b_ in zip(e[1:5], e[2:6]):                                                       # rivet lines along the slope's edges and its butts
        for t in [k_/8 for k_ in range(9)]: q_ = [lerp(a_[m_], b_[m_], t) for m_ in range(3)]; B.lathe([(.03, -.01), (.025, .02), (0, .028)], q_[0]*.985, q_[1]+.055, q_[2]-.12, 'y', 6, 'grey')
    B.tube([(x*1.002, D2-.1, z) for x, z in mirror(B2)], .05, 5, 'grey', closed=True); deck_plate(B, mirror(B3), D3, .12)
    fit(B, B1, D1, D2-.2, [(0, .06, 'd'), (0, .2, 's'), (0, .34, 'g'), (0, .44, 'g'), (0, .84, 's'), (0, .94, 's'), (2, .2, 'p'), (2, .5, 'd'), (2, .8, 'p'), (4, .25, 'd'), (4, .7, 's'), (5, .35, 's'), (5, .75, 's'), (6, .35, 's'), (6, .8, 's')])
    fit(B, B2, D2-.25, BF, [(0, .08, 's'), (0, .2, 's'), (0, .33, 'g'), (0, .43, 'g'), (0, .86, 's'), (2, .08, 's'), (2, .2, 's'), (2, .36, 'G'), (2, .58, 'G'), (2, .76, 's'), (2, .9, 's'), (4, .3, 's'), (4, .75, 's'), (5, .5, 's'), (6, .5, 's')])
    for sg in (1, -1):
        for z in (28.2, 30.2, 32.2, 34.2): bracket(B, (sg*5.2, z), (sg*8.9, z), D2-.12, .9, .07)
        # the shield round her open bridge
        shield(B, side(B3[2:], sg)[:-1] if sg > 0 else side(B3[2:], sg)[1:], D3-.12, D3+1.2, every=1.25); lines_on(B, [(sg*x*.99, z) for x, z in B3[:3]], D3, every=1.6)
        q = [(sg*5.5, 40.85), (0, 41.5)]; shield(B, q if sg > 0 else q[::-1], D3-.12, D3+1.2, every=1.5)
        with B.at(T(0, 0, -2.35)):
            # the wing of her bridge: a long gangway out to the side, folded back in dock, screened with canvas
            o = side([(7.4, 38.55), (13.4, 38.55), (13.9, 38.8), (14.1, 39.4), (13.9, 40.0), (13.4, 40.25), (7.2, 40.25)], sg); deck_plate(B, o, D3+.004, .12); m_ = side([(13.0, 38.62), (13.4, 38.62), (13.85, 38.85), (14.03, 39.4), (13.85, 39.95), (13.4, 40.18), (8.0, 40.18)], sg)
            shield(B, [(a, b) for a, b in m_], D3-.1, D3+1.15, every=1.1); w_ = side([(8.6, 38.62), (13.0, 38.62)], sg); B.wall(w_, D3-.1, D3+1.15, .03, 'canvas'); B.tube([(a, D3+1.15, b) for a, b in w_], .035, 5, 'grey'); [B.rod((a, D3, 38.64), (a, D3+1.15, 38.64), .025, 5, 'grey') for a in [sg*lerp(8.6, 13.0, i/4) for i in range(5)]]
            for z in (38.75, 40.05):
                # the wing's two webs, deep at the wall and swept up to a thin end, pierced, with a flange along the foot
                c = [(7.4, D3-.12), (13.9, D3-.12), (13.9, D3-.3), (12.4, D3-.42), (10.8, D3-.66), (9.6, D3-1.0), (8.8, D3-1.5), (8.35, D3-2.15), (7.4, D3-2.3)]; q = [(sg*a, b) for a, b in c]; hs = [[(sg*a+k*math.cos(t), b+k*math.sin(t)) for t in [2*pi*i/12 for i in range(12)]] for a, b, k in ((8.0, D3-1.75, .16), (8.05, D3-1.15, .24), (8.75, D3-.75, .24), (9.5, D3-.58, .18), (10.3, D3-.47, .13))]
                B.plate(q[::-1] if sg > 0 else q, .04, holes=hs, m=T(0, 0, z), c=0, mat='grey'); B.tube([(sg*a, b, z) for a, b in c[2:]], 1, mat='grey', sq=(.03, .2))
            for a, b in ((8.6, 1.4), (9.6, .95), (10.8, .62), (12.2, .42)): B.beam((sg*a, D3-.2, 38.75), (sg*a, D3-.2, 40.05), .08, .14, 'grey'); B.rod((sg*a, D3-b, 38.75), (sg*a, D3-.16, 40.05), .03, 5, 'grey') if a < 11 else None
            windscreen(B, [(a_, b_) for a_, b_ in m_[:-1]] if sg > 0 else [(a_, b_) for a_, b_ in m_[1:]], D3+1.15, .15, .24, .8)
            voicepipes(B, sg*12.4, D3, 40.0, pi, 3); stand_box(B, sg*10.2, D3, 39.9, pi+.0, 0); duckboard(B, sg*12.2, D3, 39.3, 1.6, .9); duckboard(B, sg*10.2, D3, 39.3, 1.6, .9); speaker(B, sg*8.2, D3+1.35, 40.3, sg*.4)
            target_post(B, sg*13.1, D3, 39.4, sg*pi/2); pelorus(B, sg*11.6, D3, 39.5); B.push(T(sg*14.12, D3+.5, 39.4) @ RY(sg*pi/2)); B.box(.5, .4, .24, 0, 0, .1, .03, 'dark'); B.cube(.3, .26, .02, 0, 0, .23, 'glass'); B.pop()              # her side light at the wing's end
        for x, z, a in ((5.4, 39.4, .6), (8.4, 34.2, pi/2), (8.4, 29.6, pi/2)): target_post(B, sg*x, D3, z, sg*a)
        lookout(B, sg*3.0, D3, 40.4, sg*.3); lookout(B, sg*6.6, D3, 28.0, sg*pi/2); B.lathe([(.55, -.02), (.55, .03), (0, .03)], sg*S2[1][0], D3, S2[1][1], 'y', 28, 'grey'); ready_box(B, sg*8.2, D3, 31.0, 1.0, .8, .45, sg*pi/2)
        B.rungs(sg*7.42, D1+.3, D3-.2, 25.6, 'x+' if sg > 0 else 'x-', .42, .33, .11)
    pelorus(B, 0, D3, 40.4); f = B3[4:]; windscreen(B, f+[(-a, b) for a, b in f[:-1][::-1]], D3+1.2, .2, .32)
    for sg in (1, -1):
        B.box(1.0, .92, .5, sg*1.5, D3+.47, 40.9, .04, 'grey'); B.box(1.06, .04, .6, sg*1.5, D3+.96, 40.87, .012, 'wood'); B.cube(.8, .02, .4, sg*1.5, D3+.99, 40.87, 'white')            # chart tables under the shield
        voicepipes(B, sg*2.6, D3, 40.75, pi-sg*.3, 4); stand_box(B, sg*3.8, D3, 40.4, pi, 0); stand_box(B, sg*.75, D3, 41.0, pi, 1); stand_box(B, sg*4.7, D3, 39.9, pi, 2); phone(B, sg*5.8, D3+.6, 39.6, pi+sg*.9); jbox(B, sg*3.9, D3+.7, 40.95, pi+sg*.4, .24, .3, .25, 2)
        duckboard(B, sg*1.6, D3, 39.6, 2.4, 1.1); duckboard(B, sg*5.6, D3, 38.4, 1.6, 1.0, sg*.5); B.locker(sg*2.0, D3, 38.2, 1.3, .8, .5, 0, 'grey'); B.locker(sg*7.1, D3, 33.9, 1.1, .8, .45, sg*pi/2, 'grey'); flagbag(B, sg*8.2, D3, 27.7, 1.3); signal12(B, sg*8.5, D3, 31.6, sg*pi/2, 1.35); signal12(B, sg*8.5, D3, 33.4, sg*pi/2, 1.35); hosecoil(B, sg*9.05, D3+.7, 29.0, sg*-pi/2) if False else None
        voicepipes(B, sg*8.7, D3, 30.6, sg*-pi/2, 2); speaker(B, sg*9.05, D3+1.4, 33.4, sg*pi/2); duckboard(B, sg*8.2, D3, 34.2, 1.2, 1.5)
        # the foot rail and hand rail along her bridge's face, the box of her steaming light on its shoulder
        for v in (D1+3.05, D2+.15): B.tube([(sg*(x+.09), v, z+.05) for x, z in B2[5:7]], .02, 5, 'rail'); [B.rod((sg*x, v, z), (sg*(x+.09), v, z+.05), .014, 4, 'rail') for x, z in B2[5:7]]
        B.box(.46, .4, .5, sg*7.75, D2+1.7, 38.4, .03, 'dark'); B.cube(.3, .24, .02, sg*7.75, D2+1.7, 38.66, 'glass'); B.box(.62, .04, .72, sg*7.75, D2+1.94, 38.45, .01, 'grey')
        B.box(1.7, .3, .4, sg*8.95+sg*.2, D2+.02, 30.6, .05, 'canvas', RY(pi/2)) if False else None


# the plated house of her upper bridge, square shouldered, her conning tower standing in it
C3 = [(5.4, 16.6), (5.6, 17.4), (5.6, 23.2), (6.6, 23.8), (6.6, 34.7), (5.0, 36.8), (0, 37.5)]
C4 = C3
CT = [(2.1, 26.4), (3.1, 27.3), (3.45, 30.2), (3.05, 33.0), (1.7, 34.7), (0, 35.0)]                                # her conning tower: a pear of flat plates


def upper_bridge(out):
    B = P('Upper_Bridge'); out.append(B); B.crease = 24; o = mirror(C3); B.prism(o, D3, D4-.05, 'grey', bottom=False, top=False); footband(B, o, D3); deck_plate(B, o, D4, .1, edge=False); fr = C3[2:]
    fit(B, C3, D3, D4-.15, [(1, .25, 's'), (1, .5, 'd'), (1, .8, 's'), (3, .06, 's'), (3, .16, 's'), (3, .27, 'G'), (3, .42, 'd'), (3, .53, 'g'), (3, .61, 'g'), (3, .7, 's'), (3, .8, 'b')])
    # the front goes up in one flat face to its coping; the slits of her armoured steering position in it
    f = C3[3:]; w = f+[(-a, b) for a, b in f[:-1][::-1]]; shield(B, w, D4-.06, D4+1.2, every=1.25, foot=False); windscreen(B, w, D4+1.2, .16, .26)
    for a, b in ((C3[3], C3[4]), (C3[4], C3[5]), (C3[5], C3[6])):
        l = math.dist(a, b); n = max(1, round(l/2.4)); W = wallspot(a, b, 0)[2]
        for sg in (1, -1):
            for k in range(1, n):
                x, z = lerp(a[0], b[0], k/n), lerp(a[1], b[1], k/n)
                with B.at(T(sg*x, 0, z) @ RY(sg*W)): B.cube(.12, 3.6, .02, 0, D3+2.0, .0, 'grey'); [B.lathe([(.022, .008), (.018, .024), (0, .028)], e, D3+.4+.24*j, 0, 'z', 5, 'grey') for e in (-.035, .035) for j in range(15)]
            B.tube([(sg*a[0]*1.002, D4+.02, a[1]+.01), (sg*b[0]*1.002, D4+.02, b[1]+.01)], .03, 5, 'grey')
    for i, n in ((4, 3), (5, 3)):
        for k in range(n):
            for sg in (1, -1):
                with B.at(wall_at(B, D3+1.62, C3, i, (k+.5)/n, sg)): B.box(.86, .36, .1, 0, 0, .02, .03, 'grey'); B.cube(.68, .17, .02, 0, 0, .075, 'black'); B.cube(.96, .04, .2, 0, .23, .1, 'grey')
    for sg in (1, -1):
        with B.at(wall_at(B, D3+1.6, C3, 3, .93, sg)): B.box(1.1, .5, .12, 0, 0, .02, .03, 'grey'); B.cube(.9, .28, .02, 0, 0, .085, 'black')
        lines_on(B, [(sg*x*.985, z) for x, z in C3[:4]], D4, every=1.5); target_post(B, sg*5.6, D4, 33.8, sg*.9); lookout(B, sg*5.5, D4, 30.6, sg*pi/2); lookout(B, sg*5.5, D4, 27.6, sg*pi/2); target_post(B, sg*2.6, D4, 36.4, sg*.2)
        B.stairs((sg*6.2, D3, 18.6), (sg*6.2, D4, 21.6), .62); B.locker(sg*5.8, D4, 25.4, 1.3, .9, .5, sg*pi/2, 'grey'); signal12(B, sg*4.9, D4, 35.2, sg*.8, 1.3)
        voicepipes(B, sg*3.6, D4, 36.4, pi+sg*.3, 3); stand_box(B, sg*1.2, D4, 36.7, pi, 1); duckboard(B, sg*1.6, D4, 36.0, 1.6, .7, sg*.1); duckboard(B, sg*5.4, D4, 32.2, .9, 1.5); phone(B, sg*6.45, D4+.6, 31.8, sg*-pi/2); jbox(B, sg*6.45, D4+.6, 29.2, sg*-pi/2, .24, .3, .3, 2); speaker(B, sg*6.5, D4+1.35, 26.4, sg*pi/2); hosereel(B, sg*4.2, D4, 25.5, sg*pi/2, .34, .5); mushroom(B, sg*5.0, D4, 24.3, .24, .75)
    # her conning tower: its thick flat plates, their roof laid in on a slope, slits, telescopes, the hood on it
    zc = 30.4; r = lambda v, k, d=0.0: [(x*k, v, zc+(z-zc)*k+d) for x, z in mirror(CT)]; CR = 18.35; B.loft([r(D4, 1.0), r(CR-.45, .985), r(CR, .82), r(CR+.12, .5)], 'grey'); B.tube(r(CR-.45, .99), .04, 5, 'grey', closed=True); B.tube(r(D4+.1, 1.012), .06, 5, 'dark', closed=True)
    for i, ts in ((1, (.35, .75)), (2, (.3, .75)), (3, (.5,)), (4, (.3, .8))):
        for t in ts:
            for sg in (1, -1):
                with B.at(wall_at(B, D4+1.5, CT, i, t, sg)): B.box(.78, .24, .17, 0, 0, .02, .03, 'grey'); B.cube(.62, .11, .03, 0, 0, .1, 'black'); B.cube(.9, .05, .24, 0, .17, .06, 'grey')
    for i in range(len(CT)-1):                                                                             # the butt straps at her corners, bolted
        a, b = CT[i], CT[i+1]; l = math.dist(a, b)
        for t in (.13/l, 1-.13/l):
            for sg in (1, -1):
                with B.at(wall_at(B, 0, CT, i, t, sg)): B.cube(.2, 1.7, .04, 0, D4+1.0, 0, 'grey'); [B.lathe([(.035, .02), (.03, .042), (0, .048)], 0, D4+.35+.26*k, 0, 'z', 7, 'grey') for k in range(6)]
    B.push(T(0, D4+.15, 26.4) @ RY(pi)); B.door(0, 0, .0, 'z+', .8, 1.6); B.pop(); B.rungs(3.3, D4+.3, CR-.2, 28.6, 'x+', .42, .3, .12)
    for sg in (1, -1):
        for i, t, k in ((1, .5, 0), (2, .5, 1), (3, .4, 0)):
            x, z, W = wallspot(CT[i], CT[i+1], t); n = (math.sin(W), math.cos(W)); B.push(T(sg*(x+n[0]*.28), D4, z+n[1]*.28) @ RY(sg*W)); B.box(1.0, .74, .42, 0, .39, 0, .025, 'grey') if not k else B.box(1.0, .5, .42, 0, .27, 0, .03, 'grey'); B.box(1.06, .06, .48, 0, .79 if not k else .55, 0, .012, 'grey' if not k else 'canvas'); B.pop()
    for x, z in ((1.0, 33.0), (-1.0, 33.0), (1.75, 31.6), (-1.75, 31.6)): B.lathe([(.34, -.12), (.34, .04), (.24, .08), (.2, .42), (.27, .48), (.27, .74), (.2, .82), (0, .84)], x, CR+.0, z, 'y', 18, 'grey'); B.cube(.3, .15, .04, x, CR+.61, z+.26, 'glass')
    B.lathe([(1.75, -.1), (1.62, .15), (1.62, .85), (0, .85)], 0, CR, 28.6, 'y', 44, 'grey'); tower_gear(B, 0, 28.6, 1.64, CR+.02, CR+.8, (1.2, 2.6, 3.7, 5.1), random.Random(5)); cupola(B, 0, CR+.8, 28.6, 5.25, True)


# ---- her tower, the foretop ---------------------------------------------------------------------------------------------------------
TZ = 18.0
TS = [(2.3, 14.7), (2.35, 15.0), (2.35, 20.2), (1.55, 21.3), (.6, 21.6), (0, 21.6)]                                                    # her shaft: long and narrow, flat sided, its fore corners cut off
def ts_x(z): return max([lerp(a[0], b[0], (z-a[1])/(b[1]-a[1])) for a, b in zip(TS, TS[1:]) if a[1] <= z <= b[1] and b[1] > a[1]] or [0])
TA = [(.05, 14.7)]+TS
# the platforms' outlines, port side, aft to forward
PA = [(3.0, 13.3), (4.7, 13.3), (5.1, 13.8), (5.1, 16.6), (6.9, 17.0), (7.1, 17.4), (7.1, 20.6), (6.7, 21.1), (3.5, 21.3)]
AH = [(2.35, 16.4), (3.5, 16.6), (3.5, 20.9), (2.5, 22.3), (0, 22.6)]
PM = [(2.3, 18.2)]+arc_in(4.35, 20.0, 1.95, 215, 40, 13)+[(3.7, 22.3), (2.2, 22.5)]+arc_in(0, 23.6, 1.5, 115, 0, 8)
PT = [(4.6, 11.9), (5.1, 12.5), (5.1, 16.9), (4.75, 17.7), (3.7, 18.4), (2.75, 19.5), (2.05, 20.9), (1.55, 21.9), (1.35, 22.7), (.75, 23.15), (0, 23.25)]
def wall_at(b, y, o, i, t, sg): x, z, w = wallspot(o[i], o[i+1], t); return T(sg*x, y, z) @ RY(sg*w)


def platform(p, half, y, h, screen=16.0):
    """One of her tower's platforms: its plate, the shield right round it, the wind's deflector on its fore part."""
    o = mirror(half); deck_plate(p, o, y, .1, 'deck'); shield(p, o, y-.32, y+h, closed=True, every=.9); f = [q for q in half if q[1] > screen]; f = f+[(-a, b) for a, b in f[:-1][::-1]] if abs(f[-1][0]) < 1e-6 else f; windscreen(p, f, y+h, .19, .28)
    i = outset(o, -.16, True); p.tube([(x, y+h-.14, z) for x, z in i], .022, 5, 'rail', closed=True); [p.rod((a, y+h-.14, b), (x, y+h-.18, z), .014, 4, 'rail') for (a, b), (x, z) in list(zip(i, o))[::3]]


def tower_(out):
    B = P('Tower'); out.append(B); B.crease = 24; X = lambda s: 'x+' if s > 0 else 'x-'; rng = random.Random(41); L_ = lambda v, k=1.0: [(x*k, v, z) for x, z in mirror(TS)]
    # -- the house at her foot, square, a 3.7 cm pair in a round fronted stand on either shoulder
    h = [(3.6, 13.8), (4.3, 14.1), (4.3, 23.4), (3.5, 24.6), (0, 24.6)]; TB0 = 18.4; B.prism(mirror(h), D4-.02, TB0-.1, 'grey', bottom=False, top=False); footband(B, mirror(h), D4); deck_plate(B, mirror([(a*1.02, b) for a, b in h]), TB0, .1); B.tube([(x*1.003, 17.35, z) for x, z in mirror(h)], .025, 4, 'grey', closed=True)
    fit(B, [(.05, 13.8)]+h, D4, TB0-.2, [(0, .3, 'd'), (0, .75, 's'), (2, .08, 's'), (2, .2, 'g'), (2, .3, 'g'), (2, .45, 'd'), (2, .6, 's'), (2, .74, 's'), (2, .9, 'r'), (3, .5, 's'), (4, .25, 's'), (4, .62, 'g')])
    for sg in (1, -1):
        x, z = sg*S37[1][0], S37[1][1]; f = [(4.35, 19.4), (4.35, 20.6), (5.0, 20.9)]+arc_in(3.35, 22.9, 1.95, 100, 8, 9)+[(3.3, 24.9), (0.02, 24.7)]; o = side(f, sg); deck_plate(B, side([(2.0, 19.4)]+f[:-1]+[(2.0, 24.7)], sg), TB0+.004, .12); shield(B, o, TB0-.35, TB0+.95, every=.9); B.lathe([(.95, -.02), (.95, .06), (0, .06)], x, TB0, z, 'y', 32, 'grey')
        lines_on(B, [(sg*4.25, 19.4), (sg*4.25, 14.2), (sg*3.0, 13.9)], TB0, every=1.4); ready_box(B, sg*3.7, TB0, 19.0, 1.0, .8, .45, sg*pi/2); B.locker(sg*3.7, TB0, 16.3, 1.1, .8, .45, sg*pi/2, 'grey'); mushroom(B, sg*3.6, TB0, 14.8, .22, .65); B.stairs((sg*4.75, D4, 14.6), (sg*4.75, TB0, 17.3), .55)
    lines_on(B, [(-3.0, 13.9), (3.0, 13.9)], TB0, every=1.4)
    # -- her shaft, plated flat, its straps and seams
    B.loft([L_(D4), L_(TB0), L_(AB), L_(AB+2.5, .98), L_(TB, .96)], 'grey')
    for v in (19.8, AB-.45, 23.9, 24.6, 26.4): B.tube(L_(v, 1.002 if v < 22 else .985), .024, 4, 'grey', closed=True)
    fit(B, TA, TB0, AB-.15, [(0, .3, 'd'), (2, .1, 's'), (2, .45, 'd'), (2, .8, 's'), (3, .5, 's')]); fit(B, TA, AB, MB-.35, [(0, .3, 'd'), (2, .1, 's'), (2, .24, 'r')]); fit(B, [(x*.97, z) for x, z in TA], MB, TB-.35, [(0, .3, 'd'), (2, .1, 's'), (2, .3, 'd'), (2, .55, 's'), (2, .85, 'r'), (3, .5, 's')])
    # -- the admiral's bridge: a square fronted house with its row of windows, wings out to either side, a stage abaft it
    o = mirror(PA+[(3.5, 21.3)][:0]); o = PA+[(-x, z) for x, z in PA[::-1]]; deck_plate(B, o, AB, .12)
    for sg in (1, -1):
        s = side(PA, sg); shield(B, s, AB-.55, AB+1.12, every=.95); windscreen(B, side(PA[4:-1], sg), AB+1.12, .18, .28)
        for z in (17.6, 18.8, 20.0): bracket(B, (sg*2.3, z), (sg*6.95, z), AB-.12, 1.5, .06)
        for z in (13.9, 15.6): bracket(B, (sg*2.3, z), (sg*5.0, z), AB-.12, 1.2, .06)
        B.tube([(sg*4.1, TB0, 20.6), (sg*6.3, AB-.2, 20.3)], .1, 10, 'grey'); B.tube([(sg*4.1, TB0, 16.9), (sg*6.3, AB-.2, 17.8)], .1, 10, 'grey')
        # the rangefinder on the wing, its canvas screen, the watch's glasses
        B.lathe([(.3, 0), (.3, .06), (.16, .12), (.14, .95), (.3, 1.0), (.3, 1.1), (0, 1.1)], sg*5.6, AB, 18.6, 'y', 20, 'grey'); B.push(T(sg*5.6, AB+1.36, 18.6) @ RY(sg*pi/2)); B.box(.5, .42, .5, 0, 0, 0, .05, 'grey'); B.lathe([(0, -1.5), (.19, -1.5), (.19, -1.3), (.15, -1.26), (.15, 1.26), (.19, 1.3), (.19, 1.5), (0, 1.5)], ax='x', seg=18, mat='smooth'); [B.cube(.13, .15, .02, e, 0, .195, 'glass') for e in (-1.4, 1.4)]; B.pop()
        for z, a in ((20.4, 1.2), (17.5, 2.0)): target_post(B, sg*6.5, AB, z, sg*a)
        lookout(B, sg*4.6, AB, 20.7, sg*.4); voicepipes(B, sg*4.0, AB, 21.05, pi, 3); stand_box(B, sg*6.75, AB, 19.2, sg*-pi/2, 1); duckboard(B, sg*6.2, AB, 19.4, 1.1, 1.6); target_post(B, sg*4.6, AB, 14.4, sg*2.3); signal12(B, sg*4.6, AB, 16.0, sg*pi/2, 1.25); speaker(B, sg*3.6, AB+1.9, 16.9, sg*pi/2); B.locker(sg*3.4, AB, 13.9, 1.0, .8, .45, pi, 'grey')
        B.tube([(sg*7.12, AB+.42, 17.6), (sg*7.12, AB+.42, 20.5)], .03, 5, 'grey'); B.tube([(sg*7.12, AB-.2, 17.6), (sg*7.12, AB-.2, 20.5)], .03, 5, 'grey')
        B.box(.5, .4, .3, sg*7.2, AB+.75, 19.0, .03, 'dark'); B.cube(.02, .26, .2, sg*7.46, AB+.75, 19.0, 'glass')
    W0, W1 = AB-.8, AB+2.45; H_ = [(x*.985, z-.02*(z > 20)) for x, z in AH]; B.prism(mirror(H_), W0, W1, 'grey', top=False); deck_plate(B, mirror([(2.35, 16.2), (3.68, 16.4), (3.68, 21.0), (2.62, 22.5), (0, 22.82)]), W1+.05, .1); [B.tube([(x*1.003, v, z+.01) for x, z in mirror(H_)], .03, 5, 'grey', closed=True) for v in (W0, AB+.98)]
    B.loft([[(x*k, v, 21.0+(z-21.0)*k) for x, z in mirror(H_) if z > 20.8] for v, k in ((W0-.45, .7), (W0, .97))], 'grey')
    for i, n in ((2, 3), (3, 3), (1, 4)):                                                              # square windows, each in its frame under a lip
        a, b = H_[i], H_[i+1]; l = math.dist(a, b)
        for k in range(i == 1, n):
            for sg in (1, -1):
                t = (k+.5)/n if i != 3 else 1-(k+.5)/(n)*.97; m = wall_at(B, AB+1.6, H_, i, t, sg)
                with B.at(m): B.box(.62, .84, .05, 0, 0, .01, .02, 'grey'); B.cube(.46, .66, .03, 0, 0, .03, 'glass'); B.cube(.7, .04, .16, 0, .46, .08, 'grey'); B.cube(.46, .03, .03, 0, .0, .05, 'grey') if k % 2 else B.lathe([(.16, .046), (.14, .062), (0, .062)], 0, .04, 0, 'z', 16, 'glass'); [B.cube(.03, .06, .04, e*.27, -.34, .05, 'dark') for e in (-1, 1)]
    for sg in (1, -1):
        B.push(wall_at(B, AB+.12, H_, 1, .06, sg)); B.door(0, 0, 0, 'z+', .66, 1.6); B.pop(); B.port(sg*1.3, AB+.2, 22.45, 'z+', .16); B.port(sg*2.0, AB-.35, 22.37, 'z+', .16); mushroom(B, sg*2.9, W1+.05, 17.6, .2, .5); lines_on(B, [(sg*3.55, 17.0), (sg*3.55, 20.9), (sg*2.55, 22.3), (sg*.4, 22.62)], W1+.05, h=.8, wires=2, every=1.0); phone(B, sg*3.5, AB+1.4, 17.4, sg*pi/2)
    # sun and spray visors standing out over her windows in two strakes
    for v, k in ((W1+.62, 1.1), (W1+1.05, 1.07)):
        q = [(x*k, 20.0+(z-20.0)*k) for x, z in [(3.4, 19.6), (3.45, 20.9), (2.5, 22.3), (0, 22.62)]]; q = q+[(-a, b) for a, b in q[:-1][::-1]]; i_ = [(x*.8, 20.0+(z-20.0)*.84) for x, z in q]; n = len(q)
        for d, fl in ((0, 0), (.035, 1)): B.add([(x, v-d, z) for x, z in q]+[(x, v+.12-d, z) for x, z in i_], [((n+i, n+i+1, i+1, i) if fl else (i, i+1, n+i+1, n+i)) for i in range(n-1)], 'grey')
        B.tube([(x, v-.015, z) for x, z in q], .03, 5, 'grey')
        for a, b in zip(q, i_): B.rod((a[0], v, a[1]), (b[0]*.9, W1+.05, b[1]-.1), .025, 5, 'grey')
    # -- the middle platform: three round bays, the fourfold 2 cm in the outer two, her big lamp in the foremost
    platform(B, PM, MB, 1.05, 18.0); LAMPS.append((0, MB+.02, 23.6, 0))
    for sg in (1, -1):
        for a, b, d in (((2.2, 19.2), (5.9, 19.2), 1.5), ((2.0, 20.3), (5.9, 20.6), 1.5), ((1.2, 21.4), (3.4, 22.2), 1.0), ((.5, 21.5), (.7, 24.6), 1.25)): bracket(B, (sg*a[0], a[1]), (sg*b[0], b[1]), MB-.12, d, .06)
        B.tube([(sg*3.0, W1, 20.2), (sg*5.2, MB-.2, 20.3)], .08, 8, 'grey'); B.lathe([(.95, 0), (.95, .06), (0, .06)], sg*S2Q[0], MB, S2Q[1], 'y', 32, 'grey'); lockers(B, sg*4.35, MB, 20.0, 1.9, 4, 2.6 if sg > 0 else 2.4, 3.9 if sg > 0 else 3.7, .4, .5); voicepipes(B, sg*1.2, MB, 24.1, sg*-2.2, 2); target_post(B, sg*2.6, MB, 21.9, sg*.2); B.tube([(sg*.9, W1, 22.2), (sg*1.1, MB-.3, 23.6)], .07, 8, 'grey')
    # -- the foretop: narrow at its nose, spreading aft to the full breadth of its stage
    platform(B, PT, TB, 1.3, 13.0); lp = [z for z in (12.9, 14.6, 16.2, 17.4)]
    for sg in (1, -1):
        for z in lp: bracket(B, (sg*2.2, max(14.8, z)), (sg*5.0, z), TB-.12, 1.5, .06)
        bracket(B, (sg*1.5, 14.75), (sg*1.5, 12.1), TB-.12, 1.6, .06); bracket(B, (sg*2.2, 19.0), (sg*3.0, 19.1), TB-.12, .6, .06); bracket(B, (sg*.5, 21.5), (sg*.5, 23.0), TB-.12, 1.0, .06); B.tube([(sg*2.2, MB+.6, 15.4), (sg*4.4, TB-.2, 13.4)], .08, 8, 'grey'); B.tube([(sg*2.2, MB+.6, 17.0), (sg*4.5, TB-.2, 16.8)], .08, 8, 'grey')
        # the long screens let down along its quarter, windows in its after face
        s = side([(5.2, 12.8), (5.2, 16.7)], sg); [B.beam((s[0][0], TB+v, s[0][1]), (s[1][0], TB+v, s[1][1]), .1, .34, 'grey') for v in (.12, .72)]; [B.box(1.05, .7, .05, sg*e, TB+.78, 11.9, .02, 'dark') for e in (1.2, 2.5, 3.8)]; [B.cube(.88, .54, .03, sg*e, TB+.78, 11.87, 'glass') for e in (1.2, 2.5, 3.8)]
        target_post(B, sg*4.4, TB, 16.6, sg*1.2); target_post(B, sg*2.4, TB, 19.6, sg*.7); target_post(B, sg*4.3, TB, 13.0, sg*2.4); lookout(B, sg*4.4, TB, 15.4, sg*pi/2); lookout(B, sg*1.2, TB, 21.9, sg*.3); voicepipes(B, sg*4.85, TB, 14.3, sg*-pi/2, 3); stand_box(B, sg*3.5, TB, 17.7, sg*.8, 1); phone(B, sg*4.95, TB+.6, 15.9, sg*-pi/2); duckboard(B, sg*3.9, TB, 14.8, .9, 1.7); signal12(B, sg*2.6, TB, 12.7, sg*2.9, 1.25)
        # yards out to either side at three heights, their stays and flag halyards' blocks
        for v, z, x0, x1 in ((TB+.9, 13.2, 5.15, 8.6), (MB+.55, 19.2, 6.2, 8.9), (AB+.6, 17.8, 7.12, 9.3)):
            B.tube([(sg*x0, v, z), (sg*lerp(x0, x1, .5), v+.02, z), (sg*x1, v+.06, z)], .07, 8, 'grey'); B.rod((sg*lerp(x0, x1, .72), v, z), (sg*(x0-.02), v-.7, z), .035, 6, 'grey'); B.rod((sg*lerp(x0, x1, .8), v, z), (sg*(x0-.05), v+.1, z+1.0), .03, 5, 'grey'); [B.box(.05, .12, .05, sg*lerp(x0, x1, k), v-.12, z, .01, 'dark') for k in (.45, .7, .95)]; B.lathe([(.07, 0), (.07, .05), (.055, .06), (.055, .22), (.07, .23), (0, .29)], sg*(x1-.08), v+.09, z, 'y', 9, 'glass')
    # the director's house on it, square with its corners cut, and the hood of her great rangefinder
    g = [(1.9, 13.1), (2.5, 13.7), (2.5, 18.2), (1.7, 19.7), (0, 19.9)]; T1 = TB+2.35; ring = lambda k, v: [(x*k, v, 16.6+(z-16.6)*k) for x, z in mirror(g)]; B.loft([ring(1, TB), ring(1, T1-.3), ring(.93, T1), ring(.6, T1+.06)], 'grey'); B.tube(ring(1.004, T1-.3), .03, 5, 'grey', closed=True); footband(B, mirror(g), TB)
    fit(B, [(.05, 13.1)]+g, TB, T1-.35, [(0, .4, 'd'), (2, .2, 'g'), (2, .5, 'd'), (2, .8, 's'), (3, .5, 's')])
    for i, t in ((1, .92), (2, .28), (2, .72), (3, .35), (3, .85)):
        for sg in (1, -1):
            with B.at(wall_at(B, TB+1.72, g, i, t, sg)): B.box(.46, .22, .13, 0, 0, .03, .02, 'grey'); B.cube(.36, .1, .02, 0, 0, .1, 'black')
    B.lathe([(1.75, 0), (1.62, .1), (1.62, .5), (0, .5)], 0, T1, 17.2, 'y', 44, 'grey'); cupola(B, 0, T1+.45, 17.2, 5.25, True)
    for sg in (1, -1): lines_on(B, [(sg*2.1, 13.7), (sg*2.1, 18.0)], T1+.02, h=.8, wires=2, every=1.0); mushroom(B, sg*1.5, T1, 14.2, .18, .5); B.rungs(sg*2.5, TB+.2, T1, 14.4, X(sg), .4, .33, .12)
    # the direction finder's loop at the fore edge of her admiral's bridge's roof, her bell under it
    B.lathe([(.16, 0), (.16, .05), (.08, .1), (.08, .5), (.12, .52), (.12, .62), (0, .62)], 0, W1+.05, 21.9, 'y', 14, 'grey'); B.lathe([(0, 0), (.1, 0), (.14, .36), (.26, .48), (.3, .58), (.22, .58), (0, .55)], 0, D4+1.7, 24.95, 'y', 20, 'brass'); B.beam((0, D4+2.35, 24.6), (0, D4+2.3, 25.0), .06, .08, 'grey')
    # the staging out from her tower's after side to the funnel's platform
    sg = 1; q = [(1.0, 7.3), (2.1, 7.3), (2.1, 13.4), (1.0, 13.4)]; deck_plate(B, q, AB-.9, .08, 'dark'); [lines_on(B, [(e, 7.4), (e, 13.2)], AB-.9, h=.95, every=1.2) for e in (1.05, 2.05)]; [B.rod((e, AB-1.0, 9.4), (e, TB0+.1, 13.9), .06, 7, 'grey') for e in (1.05, 2.05)]
    # the ball directors on their straight round towers either side of her
    for sg in (1, -1):
        x, z = sg*7.9, 19.6; B.lathe([(1.55, D1), (1.55, 15.55), (1.72, 15.75), (1.72, 15.95), (0, 15.95)], x, 0, z, 'y', 40, 'grey'); [B.tube([(x+1.56*math.cos(q), v, z+1.56*math.sin(q)) for q in [2*pi*k/36 for k in range(36)]], r_, 4, 'grey', closed=True) for v, r_ in ((D1+.05, .04), (10.4, .02), (12.4, .02), (14.4, .02))]; sphere(B, x, 15.93, z, 1.75, 0, 1.35, 1.2)
        tower_gear(B, x, z, 1.55, D1, 15.5, (sg*.2, sg*2.65), rng); B.push(T(x, D1+.15, z) @ RY(sg*pi/2)); B.door(0, 0, 1.53, 'z+', .66, 1.55); B.pop(); [(B.push(T(x, 0, z) @ RY(sg*q)), B.port(0, v, 1.55, 'z+', .15), B.pop()) for q, v in ((1.0, 11.8), (2.1, 11.8), (1.55, 14.0))]; B.push(T(x, 0, z) @ RY(sg*.6)); B.rungs(0, D1+.3, 15.6, 1.55, 'z+', .4, .33, .13); B.pop()


# ---- her funnel ------------------------------------------------------------------------------------------------------------------------
FZ, FHL, FHW = 4.2, 5.25, 2.6; FD = -2.55                                             # drawn about 4.2, then set back whole by FD


def funnel(out):
    A = P('Funnel'); out.append(A); A.push(T(0, 0, FD)); n = 60; SQ = .5; OV = oval(FHW, FHL, n, SQ); ring = lambda k, v, tilt=0.0, d=0.0: [(x*k, v+tilt*(q/FHL), FZ+d+q*(1+(k-1)*FHW/FHL)) for x, q in OV]
    A.loft([ring(1.16, D1), ring(1.16, 12.3), ring(1.1, 12.6), ring(1.0, 12.9), ring(1.0, 16.0), ring(1.0, 22.4), ring(1.0, 23.3, .5)], 'grey', caps=False)
    # the raked cap: a black band as deep again forward as aft, straight sided, its rolled lip
    A.loft([ring(1.0, 22.75), ring(1.035, 22.85), ring(1.035, 23.2, .1), ring(1.02, 25.1, 1.35), ring(1.0, 25.22, 1.35), ring(.965, 25.22, 1.35), ring(.945, 25.0, 1.35), ring(.94, 23.6, .6)], 'black', caps=False); inn = ring(.945, 23.7, .6); A.add(inn, [tuple(range(n))[::-1]], 'black'); A.tube(ring(1.03, 24.1, .55), .03, 5, 'dark', closed=True)
    # the vents in two rows right round under the cap
    for k in range(0, n, 2):
        x, q = OV[k]; W = math.atan2(OV[(k-1) % n][1]-OV[(k+1) % n][1], -(OV[(k-1) % n][0]-OV[(k+1) % n][0]))+pi
        with A.at(T(x, 22.36, FZ+q) @ RY(W)): A.box(.3, .52, .16, 0, 0, .05, .02, 'grey'); A.cube(.2, .4, .02, 0, 0, .14, 'black')
    # her forward uptakes: the casing swells out ahead of her at its foot, down to the superstructure deck
    G = []
    for v, d in ((D1, 5.4), (12.8, 5.2), (14.6, 4.5), (16.0, 3.5), (17.2, 2.2), (18.2, .95), (18.8, .15)):
        zf = FZ+FHL+d; w_ = FHW*.985; G.append([(w_, v, FZ), (w_, v, zf-1.9), (w_*.86, v, zf-.9), (w_*.5, v, zf-.2), (0, v, zf), (-w_*.5, v, zf-.2), (-w_*.86, v, zf-.9), (-w_, v, zf-1.9), (-w_, v, FZ)])
    A.loft(G, 'grey', caps=False); [A.tube([tuple(q) for q in G[k][1:-1]], .025, 4, 'grey') for k in (2, 3, 4, 5)]
    A.tube(ring(1.045, 22.87), .035, 6, 'dark', closed=True); A.tube(ring(.99, 25.23, 1.35), .045, 6, 'black', closed=True)
    for q in (-.55, -.18, .18, .55): v = 24.95+1.35*q; A.beam((-FHW*.95, v, FZ+q*FHL), (FHW*.95, v, FZ+q*FHL), .06, .2, 'dark')
    A.beam((0, 24.95-1.2, FZ-FHL*.9), (0, 24.95+1.2, FZ+FHL*.9), .06, .2, 'dark'); [A.tube([(q*2.2, 25.1+.67*q_, FZ+q_*FHL*.5), (q*1.1, 26.0+.67*q_, FZ+q_*FHL*.5), (q*.0, 26.25+.67*q_, FZ+q_*FHL*.5)], .04, 6, 'dark') for q in (-1, 1) for q_ in (-1.0, -.35, .35, 1.0)]
    for v in (14.4, 16.6, 18.6, 21.0): A.tube(ring(1.004, v), .028, 5, 'grey', closed=True)
    # her lamps' platform round it at half height: a wide one with a round bay at each lamp
    o = [(2.2, -3.9), (4.0, -3.3), (5.6, -2.7), (6.0, -1.3), (5.6, .1), (4.4, .9), (3.5, 1.6), (3.5, 4.8), (4.4, 4.8), (6.2, 5.0), (7.1, 5.9), (7.1, 8.0), (6.2, 8.9), (4.4, 9.2), (2.6, 9.9), (0, 10.1)]; o = [(0, -4.1)]+o
    m = o+[(-x, z) for x, z in o[1:-1][::-1]]; deck_plate(A, m, FL, .12, 'dark'); lines_on(A, [(x*.98, FZ+(z-FZ)*.985) for x, z in m+m[:1]], FL, h=1.0, every=1.3)
    fx = lambda z: FHW*math.sqrt(max(0, 1-(max(0, abs(z-FZ)-FHL*SQ)/(FHL*(1-SQ)))**2))
    for sg in (1, -1):
        X = 'x+' if sg > 0 else 'x-'
        for z in (-.5, .9, 6.1, 7.7): bracket(A, (sg*(fx(z)-.05), z), (sg*(5.6 if z < 0 else 4.2 if z < 1 else 6.1), z), FL-.12, 2.0, .05)
        for z in (2.4, 4.0): bracket(A, (sg*2.5, z), (sg*3.45, z), FL-.12, .8, .06)
        # the forward pair under their domes, in two halves that turn back; the after pair in the open
        x, z = sg*4.95, 6.95; R_ = 1.86; dm = [(R_*math.cos(t), 1.55+R_*math.sin(t)) for t in [pi/2*i/11 for i in range(12)]]; A.lathe([(R_+.1, 0), (R_+.1, .12), (R_, .2)]+dm[:-1]+[(0, 1.55+R_)], x, FL, z, 'y', 44, 'smooth'); [A.ring(R_+.02, .035, x, FL+v, z, 'y', 44, 5, 'grey') for v in (.35, 1.5)]
        for a_ in (0, .8, -.8, 1.57): A.tube([(x+(R_+.008)*math.cos(t)*math.cos(a_), FL+1.55+(R_+.008)*math.sin(t), z+(R_+.008)*math.cos(t)*math.sin(a_)) for t in [pi*i/20 for i in range(21)]], .018 if a_ else .035, 4, 'grey')
        for t in (-.7, .7): A.push(T(x, FL+.56, z) @ RY(sg*pi/2+t)); A.tube([(-.16, .35, 1.82), (-.16, .35, 1.98), (.16, .35, 1.98), (.16, .35, 1.82)], .016, 4, 'rail'); A.pop()
        LAMPS.append((sg*4.5, FL+.02, -1.25+FD, sg))
        # steam pipes up her side, their silencers' heads, rungs, the catwalk below her cap
        for z, r, top in ((-.4, .13, 25.3), (.1, .1, 25.0), (3.6, .11, 26.3)): A.tube([(sg*(fx(z)+.02+r), 13.2, z), (sg*(fx(z)+.02+r), 22.6, z), (sg*(fx(z)+.3+r), 23.3, z), (sg*(fx(z)+.28+r), top, z)], r, 9, 'grey'); [A.cube(.18, .07, r*2+.14, sg*(fx(z)+r*.5), v, z, 'grey') for v in (14.6, 17.0, 21.4)]
        A.rungs(sg*FHW, FL+.4, 22.9, 3.2, X, .42, .33, .12); A.rungs(sg*FHW, 13.2, FL-.2, 3.2, X, .42, .33, .12)
        for z in (1.95, 4.6): grille(A, sg*(FHW*1.0+.005), 14.0, z, sg*pi/2, 1.5, .9, lid=False)
        for z in (2.6, 3.8): A.box(.5, .8, .9, sg*(FHW+.22), FL+.45, z, .04, 'grey') if z == 2.6 else None
        siren = lambda x, z: (A.lathe([(.1, 0), (.1, .25), (.18, .35), (.18, .9), (.12, 1.05), (0, 1.07)], x, FL+1.6, z, 'y', 16, 'brass'), A.box(.5, .06, .5, x, FL+1.58, z, .01, 'grey'), A.beam((sg*2.4, FL+1.5, z), (x, FL+1.55, z), .08, .08, 'grey')); siren(sg*3.05, 4.9)
    # her casing's plating: straps and rivet lines, the steam pipes' clamps, stays to her cap
    for k in range(0, n, 3):
        x, q = OV[k]; W = math.atan2(OV[(k-1) % n][1]-OV[(k+1) % n][1], -(OV[(k-1) % n][0]-OV[(k+1) % n][0]))
        with A.at(T(x*1.001, 0, FZ+q*1.001) @ RY(W+pi)): A.cube(.09, 8.9, .02, 0, 17.6, 0, 'grey') if k % 6 == 0 else [A.lathe([(.014, 0), (0, .016)], 0, v, 0, 'z', 4, 'grey') for v in [13.4+.42*i for i in range(22)]]
        if k % 6 == 0: None
    # a gallery under the cap, its rail, the ladder's hoops up to it
    g = [(x*1.23, FZ+z*1.1) for x, z in OV]; deck_plate(A, g, 21.75, .06, 'dark'); lines_on(A, [(x*.985, FZ+(z-FZ)*.99) for x, z in g+g[:1]], 21.75, h=.95, wires=2, every=1.05); [A.push(T(x, 21.69, FZ+z) @ RY(math.atan2(x*FHL/FHW, z*FHW/FHL))) or 0 for x, z in ()]
    for k in range(0, n, 5): x, q = OV[k]; A.rod((x*.995, 21.0, FZ+q*.995), (x*1.2, 21.7, FZ+q*1.09), .03, 5, 'grey')
    for k in range(2): v = 20.3+.75*k; A.lathe([(.4+.014*math.cos(2*pi*i/5), .014*math.sin(2*pi*i/5)) for i in range(6)], 0, v, FZ+FHL+.38, 'y', 14, 'rail')
    for sg in (1, -1):
        for x, z, yw, rr, hh in ((3.6, 1.0, .3, .3, 1.7), (3.7, 3.4, .8, .26, 1.45), (3.5, 9.6, 1.2, .3, 1.6), (2.0, 10.0, .2, .24, 1.35)): cowl(A, sg*x, 12.6 if x > 3.2 and z < 9 else 12.6, z, sg*yw, rr, hh) if z < 9 else None
        for z, v in ((2.0, 16.3), (5.4, 17.6)): A.push(T(sg*(FHW+.02), v, z) @ RY(sg*pi/2)); A.lathe([(.36+.07*math.cos(2*pi*k/8), .06+.07*math.sin(2*pi*k/8)) for k in range(9)], ax='z', seg=20, mat='canvas'); A.pop()
        for z in (1.6, 4.6): jbox(A, sg*FHW, FL+1.1, z, sg*pi/2, .28, .4, .7, 2)
        valve(A, sg*FHW, FL+.9, 2.0, sg*pi/2, .15, 1.9, .85); signal12(A, sg*6.1, FL, 7.4, sg*pi/2, 1.3) if False else None; phone(A, sg*FHW, FL+1.4, 5.8, sg*pi/2); hosereel(A, sg*3.2, FL, 3.1, sg*pi/2, .32, .5); speaker(A, sg*3.4, FL+1.0, 9.6, sg*.4)
    A.rungs(0, 19.4, 21.8, FZ+FHL, 'z+', .42, .33, .1); [A.tube([(q*.6, 13.2, FZ-FHL*.985-.1), (q*.6, 23.8, FZ-FHL*.985-.12)], .12, 9, 'grey') for q in (-1, 0, 1)]
    q = ring(1.2, 22.2); A.tube([(a*1.0, 22.35, c) for a, b, c in q], .02, 5, 'rail', closed=True); [A.rod((a, 22.35, c), (a*.835, 22.25, FZ+(c-FZ)*.92), .016, 4, 'rail') for a, b, c in q[::5]]
    A.pop()


# ---- round her funnel: the small hangars, the 3.7 cm guns' house, her boats --------------------------------------------------------------
G1 = [(2.9, -1.0), (8.7, -.9), (8.7, 12.2), (7.2, 14.0), (2.9, 14.2)]


def midships(out):
    A = P('Side_Hangars'); out.append(A); yh = 12.6
    for sg in (1, -1):
        o = side(G1, sg); A.prism(o, D1-.01, yh-.08, 'grey', top=False, bottom=False); deck_plate(A, side([(3.0, -1.2), (8.72, -1.1), (8.75, 1.0), (8.95, 1.6), (8.95, 12.3), (7.35, 14.35), (3.0, 14.4)], sg), yh, .1); A.tube([(x*1.002, D1+.05, z) for x, z in o], .045, 5, 'dark', closed=True); footband(A, o, D1); lines_on(A, [(sg*x, z) for x, z in ((8.8, 3.4), (8.8, 12.2), (7.3, 14.1))], yh, every=1.7); lines_on(A, [(sg*3.2, -1.0), (sg*7.0, -1.0)], yh, every=1.7)
        # its roller door aft, towards the catapult
        A.cube(4.5, 3.2, .1, sg*5.9, D1+1.66, -1.0, 'grey'); [A.cube(4.4, .05, .05, sg*5.9, D1+.3+.32*i, -1.06, 'grey') for i in range(10)]; [A.beam((sg*(5.9+e*2.35), D1, -1.06), (sg*(5.9+e*2.35), D1+3.4, -1.06), .16, .16, 'grey') for e in (-1, 1)]; A.beam((sg*3.4, D1+3.42, -1.08), (sg*8.4, D1+3.42, -1.08), .2, .26, 'grey')
        with A.at(T(sg*5.9, 0, 5.8)):
            pass
        # her 11 metre boats on the hangars' roofs, chocked and griped
        seabee(A, sg*6.95, yh+.5, 8.3, 8.6, 2.2, 1.25); cradle(A, sg*6.95, yh, 8.3, 8.6, .55); seabee(A, sg*4.45, yh+1.45, 5.2, 8.6, 2.2, 1.25); cradle(A, sg*4.45, yh+.95, 5.2, 8.6, .5); [A.beam((sg*4.45-1.1, yh+.93, 5.2+e), (sg*4.45+1.1, yh+.93, 5.2+e), .14, .12, 'grey') or [A.beam((sg*4.45+c, yh, 5.2+e), (sg*4.45+c, yh+.9, 5.2+e), .1, .1, 'grey') for c in (-1.0, 1.0)] for e in (-2.6, 2.6)]
    fit(A, [(8.7, -.9), (8.7, 12.2), (7.2, 14.0)], D1, yh-.2, [(0, .2, 's'), (0, .34, 'g'), (0, .44, 'g'), (0, .56, 'd'), (0, .68, 's'), (0, .8, 's'), (0, .92, 'r'), (1, .5, 's')])
    for sg in (1, -1):
        cowl(A, sg*8.1, yh, -.3, sg*2.6, .28, 1.5); mushroom(A, sg*4.2, yh, 12.9, .3, .85); mushroom(A, sg*5.0, yh, 13.5, .22, .65); hosereel(A, sg*7.9, yh, 12.4, sg*pi/2, .34, .5); [bracket(A, (sg*8.7, z), (sg*8.92, z), yh-.1, .35, .05) for z in (1, 3.5, 6, 8.5, 11)]
        B_ = lambda z: (A.box(.7, .55, .6, sg*9.3, D1+.3, z, .04, 'grey'), A.cyl(.2, .5, sg*9.3, D1+.72, z, 'x', 14, .02, 'dark')); B_(3.2)
    H = P('Flak_House'); out.append(H); h = [(4.9, 9.9), (5.4, 10.4), (5.4, 16.7)]; H.prism(mirror(h), D1, D4-.1, 'grey', bottom=False, top=False); deck_plate(H, mirror([(5.0, 9.7), (5.6, 10.3), (5.6, 16.65)]), D4, .11)
    fit(H, h, yh, D4-.15, [(1, .1, 's'), (1, .28, 'g'), (1, .42, 'g'), (1, .62, 'd'), (1, .85, 's')]); [H.port(s*3.4, 14.2, 9.9, 'z-', .17) for s in (1, -1)]
    for sg in (1, -1):
        ready_box(H, sg*2.8, D4, 11.2, 1.1, .85, .5, 0); H.stairs((sg*5.9, yh, 11.0), (sg*5.9, D4, 13.9), .6); lines_on(H, [(sg*4.9, 9.9), (sg*5.5, 10.4), (sg*5.5, 13.4)], D4, every=1.4); mushroom(H, sg*4.2, D4, 12.6, .3, .85); H.locker(sg*1.4, D4, 13.4, 1.2, .8, .45, pi, 'grey')
    lines_on(H, [(-4.8, 9.85), (4.8, 9.85)], D4, every=1.4); zp = 11.25
    # the wireless pole abaft her foretop, stayed to it
    pole(H, (0, D4, zp), (0, 40.6, zp), table([(D4, .24), (28, .2), (34, .13), (40.6, .06)]), 14); H.lathe([(.5, 0), (.5, .08), (.32, .14), (.3, .35), (0, .35)], 0, D4, zp, 'y', 24, 'grey')
    for q in (-1, 1): H.tube([(q*1.6, TB-.1, 12.2), (q*.12, TB+2.0, zp+.05)], .07, 8, 'grey'); H.tube([(q*1.6, AB-.1, 13.4), (q*.15, AB+.2, zp+.1)], .08, 8, 'grey')
    yard_on(H, 34.4, zp-.1, 3.2, .06); H.rungs(0, 16.6, 33.6, zp-.2, 'z-', .36, .34, .1)


# ---- her cranes and the catapult across her ------------------------------------------------------------------------------------------------
def cranes_(out):
    for sg, nm in ((1, 'Crane_P'), (-1, 'Crane_S')): C = P(nm); out.append(C); C.push(T(sg*11.7, 0, -2.4) @ RY(sg*-math.atan2(7.4, 14.2))); crane(C, 0, D1+.6, 0, 15.6, 10.2, sg); C.lathe([(1.12, D1-.02), (1.12, D1+.1), (1.0, D1+.16), (1.0, D1+.6)], 0, 0, 0, 'y', 36, 'grey'); C.pop()
    K = P('Catapult_Track'); out.append(K); cat_track(K, D1+.38, -7.4, 17.4)
    for x in [lerp(-16.4, 16.4, i/12) for i in range(13)]:
        if abs(x) < 14: K.box(.3, .4, 2.6, x, D1+.2, -7.4, .02, 'grey')
        else: s = 1 if x > 0 else -1; [K.rod((x, D1+.36, -7.4+e), (s*13.6, D1-1.6, -7.4+e), .08, 7, 'grey') for e in (-.95, .95)]; K.beam((s*13.9, D1+.34, -6.45), (s*17.3, D1+.34, -6.45), .12, .16, 'grey'); K.beam((s*13.9, D1+.34, -8.35), (s*17.3, D1+.34, -8.35), .12, .16, 'grey')
    for sg in (1, -1):
        for x, z in ((8.2, -10.3), (3.4, -3.2)): K.box(1.6, 1.0, .9, sg*x, D1+.52, z, .05, 'grey')
        K.locker(sg*5.6, D1, -11.4, 1.6, .9, .6, 0, 'grey')


# ---- the after hangar, her mainmast -------------------------------------------------------------------------------------------------------
def hangar(out):
    A = P('After_Hangar'); out.append(A); A.crease = 24; o = [(4.6, -27.6), (5.9, -27.0), (5.9, -13.0)]; HS = 13.7; rg = lambda v, k, d: [(x-k if x > 5 else x-k*.6, v, max(-27.6+d, min(-13.0-d*.25, z))) for x, z in o]; full = lambda q: q+[(-x, y, z) for x, y, z in q[::-1]]; A.loft([full(rg(D1-.01, 0, 0)), full(rg(HS, 0, 0)), full(rg(HR-.08, 1.15, .4))], 'grey', caps=False); A.tube(full(rg(HS, -.01, 0)), .04, 5, 'grey', closed=True); deck_plate(A, mirror([(3.9, -27.4), (4.9, -26.8), (4.9, -12.95)]), HR, .1); A.tube([(x*1.002, D1+.05, z) for x, z in mirror(o)], .045, 5, 'dark', closed=True); footband(A, mirror(o), D1)
    fit(A, o, D1, HS-.1, [(1, .12, 's'), (1, .24, 'g'), (1, .32, 'g'), (1, .44, 'd'), (1, .56, 's'), (1, .7, 'r'), (1, .82, 's'), (1, .93, 'w')]); [A.port(sg*5.905, 12.6, z, 'x+' if sg > 0 else 'x-', .17) for sg in (1, -1) for z in (-25.2, -19.8, -14.6)]
    for sg in (1, -1):                                                                                           # its two folding doors, their rails
        A.cube(4.9, 4.4, .12, sg*2.5, D1+2.25, -12.98, 'grey'); [A.beam((sg*(.3+2.4*i), D1+(.4 if j else 4.1), -12.88), (sg*(2.6+2.4*i), D1+(4.1 if j else .4), -12.88), .06, .1, 'grey') for i in (0, 1) for j in (0, 1)]; [A.cube(.06, 4.3, .07, sg*(.25+.75*i), D1+2.25, -12.9, 'grey') for i in range(7)]; [A.cube(4.8, .08, .06, sg*2.5, D1+v, -12.9, 'grey') for v in (.4, 1.6, 2.9, 4.1)]; [A.cube(.5, .4, .03, sg*(1.0+1.5*i), D1+3.5, -12.89, 'glass') for i in range(3)]
        A.beam((sg*5.4, D1, -12.9), (sg*5.4, D1+4.8, -12.9), .2, .2, 'grey')
    A.beam((-5.6, D1+4.75, -12.82), (5.6, D1+4.75, -12.82), .26, .36, 'grey')
    holes = [(0, -23.7, 0.1)]; lines_on(A, [(s*x, z) for s, x, z in ((1, 4.8, -23.0), (1, 4.8, -13.1))], HR, every=1.6); lines_on(A, [(-4.8, -23.0), (-4.8, -13.1)], HR, every=1.6); lines_on(A, [(-4.75, -13.05), (4.75, -13.05)], HR, every=1.6)
    for sg in (1, -1):
        seabee(A, sg*3.75, HR+.5, -18.2, 9.2, 2.45, 1.35); cradle(A, sg*3.75, HR, -18.2, 9.2, .55); light_shield(A, side([(2.2, -27.1), (3.9, -27.1), (4.8, -26.4), (4.8, -23.6), (4.2, -23.1)], sg), HR, 1.1); A.lathe([(.55, -.02), (.55, .03), (0, .03)], sg*S2[2][0], HR, S2[2][1], 'y', 28, 'grey')
        A.stairs((sg*6.9, D1, -26.0), (sg*6.9, 11.1, -23.2), .62); deck_plate(A, side([(5.9, -23.3), (7.4, -23.3), (7.4, -21.6), (5.9, -21.6)], sg), 11.1, .08); lines_on(A, [(sg*7.3, -23.1), (sg*7.3, -21.7), (sg*6.0, -21.7)], 11.1, every=1.2); bracket(A, (sg*5.9, -22.4), (sg*7.3, -22.4), 11.02, .9, .06); A.rungs(sg*5.9, 11.3, HS, -22.2, 'x+' if sg > 0 else 'x-', .42, .33, .12)
        cowl(A, sg*2.5, HR, -21.6, sg*.4, .26, 1.4); mushroom(A, sg*1.6, HR, -26.6, .26, .7); A.locker(sg*1.9, HR, -14.0, 1.2, .8, .45, 0, 'grey'); hosereel(A, sg*5.5, HR, -13.8, sg*pi/2, .34, .5) if False else None
        A.lathe([(.42, 0), (.42, .06), (.2, .1), (.18, .5), (.4, .55), (.4, .7), (0, .72)], sg*7.4, D1, -14.6, 'y', 18, 'grey'); A.cyl(.26, .8, sg*7.4, D1+.42, -17.4, 'x', 16, .02, 'dark'); A.box(1.2, .4, .6, sg*7.4, D1+.2, -17.4, .04, 'grey')
    # the after flak director's round tower
    A.lathe([(1.5, HR-.02), (1.5, HR+1.6), (1.95, HR+1.95), (1.95, HR+2.15), (0, HR+2.15)], 0, 0, -23.9, 'y', 44, 'grey'); A.lathe([(1.93, HR+2.152), (0, HR+2.152)], 0, 0, -23.9, 'y', 44, 'deck'); flakstand(A, 0, HR+2.16, -23.9, pi/2, 1.93); A.push(T(0, HR+.1, -23.9) @ RY(.0)); A.door(0, 0, 1.49, 'z+', .62, 1.45); A.pop(); A.push(T(0, 0, -23.9) @ RY(1.5)); A.rungs(0, HR+.3, HR+2.0, 1.72, 'z+', .4, .33, .2); A.pop()
    # her mainmast: a stout pole on two legs, the lamps' stage, the crow's nest, its yards
    N = P('Mainmast'); out.append(N); zm = -17.7; pole(N, (0, HR, zm), (0, 31.3, zm), table([(HR, .5), (22, .44), (31.3, .3)]), 22); N.lathe([(.8, 0), (.8, .1), (.55, .2), (.5, .5), (0, .5)], 0, HR, zm, 'y', 28, 'grey')
    for q in (-1, 1): N.tube([(q*.62, HR, zm+.5), (q*.5, 26.4, zm+.42)], .075, 8, 'grey'); [N.beam((q*.3, v, zm+.2), (q*.6, v, zm+.48), .05, .08, 'grey') for v in (17, 20, 23, 25.8)]
    vl = 18.6; o = [(0, -19.4), (1.6, -19.2), (3.2, -18.6), (4.1, -17.4), (3.9, -16.2), (2.8, -15.5), (0, -15.3)]; m = o+[(-x, z) for x, z in o[1:-1][::-1]]; deck_plate(N, m, vl, .11, 'dark'); lines_on(N, [(x*.97, z) for x, z in m+m[:1]], vl, h=.95, every=1.3); [N.rod((q*.3, vl-1.8, zm), (q*3.5, vl-.1, -17.2+e), .07, 7, 'grey') for q in (-1, 1) for e in (-.8, .8)]; [LAMPS.append((s*2.75, vl+.02, -17.3, s)) for s in (1, -1)]
    tower_gear(N, 0, zm, .44, HR+.6, 26.0, (1.57, -1.57), random.Random(3)); [N.lathe([(.44, -.06), (.52, -.05), (.52, .05), (.44, .06)], 0, v, zm, 'y', 22, 'grey') for v in (17.0, 20.4, 22.8, 24.8)]
    for q in (-1, 1): speaker(N, q*1.0, vl+.9, -15.6, q*.5); N.box(.4, .5, .3, q*1.2, vl+.27, -18.6, .03, 'grey'); target_post(N, q*3.4, vl, -18.2, q*2.2)
    o = ring_of(0, zm-.1, 1.35, n=28); deck_plate(N, o, 26.6, .1, 'dark'); shield(N, o, 26.5, 27.75, closed=True, every=1.1); N.lathe([(1.36, 27.74), (1.4, 27.7), (1.4, 26.45), (1.3, 26.38), (.4, 25.9)], 0, 0, zm-.1, 'y', 28, 'slate'); yard_on(N, 29.6, zm+.3, 7.2, .1); [N.rod((q*3.6, 29.6, zm+.3), (0, 28.0, zm), .045, 6, 'grey') for q in (-1, 1)]
    o = ring_of(0, zm, .85, n=22); deck_plate(N, o, 31.3, .08, 'dark'); lines_on(N, [(x*.95, zm+(z-zm)*.95) for x, z in o+o[:1]], 31.3, h=.85, wires=2, every=1.0); pole(N, (0, 31.0, zm-.5), (0, 46.5, zm-.5), table([(31.0, .19), (38, .14), (46.5, .05)]), 14); yard_on(N, 38.6, zm-.35, 4.6, .07); [N.cube(.3, .12, .5, 0, v, zm-.3, 'grey') for v in (31.6,)]
    N.tube([(0, 36.4, zm-.6), (0, 40.2, zm-4.6)], .07, 8, 'grey'); N.rod((0, 40.0, zm-4.4), (0, 40.6, zm-.5), .014, 4, 'rail'); N.rungs(0, HR+.6, 31.0, zm-.36, 'z-', .4, .34, .14)


# ---- her after house ------------------------------------------------------------------------------------------------------------------------
def after_house(out):
    A = P('After_House'); out.append(A); A.crease = 24; a = [(2.6, -41.6), (4.6, -40.4), (4.9, -38.6), (4.9, -28.2)]; L2, L3, L4 = 11.0, 13.7, 16.2
    A.prism(mirror(a), D1-.01, L2-.08, 'grey', bottom=False, top=False); A.tube([(x*1.003, D1+.05, z) for x, z in mirror(a)], .045, 5, 'dark', closed=True); footband(A, mirror(a), D1); d2 = [(2.9, -43.0), (5.0, -41.6), (6.1, -39.2), (6.1, -28.0)]; deck_plate(A, mirror(d2), L2, .11); fit(A, a, D1, L2-.2, [(0, .5, 'd'), (1, .5, 's'), (2, .12, 's'), (2, .26, 'g'), (2, .36, 'g'), (2, .5, 'd'), (2, .64, 's'), (2, .78, 's'), (2, .92, 'w')])
    knees(A, a[2:], L2-.11, 1.15, 1.9, .9)
    b = [(1.8, -40.0), (3.7, -39.0), (4.1, -37.2), (4.1, -28.0)]; A.prism(mirror(b), L2, L3-.08, 'grey', bottom=False, top=False); d3 = [(2.0, -41.0), (4.2, -39.8), (5.2, -37.6), (5.2, -30.4), (4.3, -29.0), (4.3, -27.9)]; deck_plate(A, mirror(d3), L3, .11); A.tube([(x*1.003, L2+.05, z) for x, z in mirror(b)], .04, 5, 'dark', closed=True); footband(A, mirror(b), L2); fit(A, b, L2, L3-.2, [(0, .5, 'p'), (1, .5, 's'), (2, .14, 's'), (2, .3, 'd'), (2, .46, 'g'), (2, .56, 'g'), (2, .72, 's'), (2, .88, 's')])
    lines_on(A, [(s*x*.98, z) for s, x, z in ((1, 6.1, -28.2), (1, 6.1, -39.2), (1, 5.0, -41.5), (1, 2.9, -42.9), (-1, 2.9, -42.9), (-1, 5.0, -41.5), (-1, 6.1, -39.2), (-1, 6.1, -28.2))], L2, every=1.7); shield(A, mirror(d3[:4])[-4:]+mirror(d3[:4])[:4], L3-.11, L3+1.12, every=1.2)
    c = [(1.3, -38.0), (2.6, -37.2), (3.05, -35.2), (3.05, -32.6), (2.2, -31.2), (0, -31.0)]; r_ = lambda v, k: [(x*k, v, -34.4+(z+34.4)*k) for x, z in mirror(c)]; A.loft([r_(L3, 1), r_(L4-.35, .985), r_(L4, .84), r_(L4+.06, .5)], 'grey'); A.tube(r_(L4-.35, .99), .04, 5, 'grey', closed=True); A.tube(r_(L3+.1, 1.01), .05, 5, 'dark', closed=True)      # her after conning tower, flat plated
    for i, ts in ((0, (.5,)), (1, (.5,)), (2, (.3, .75)), (3, (.5,))):
        for t in ts:
            for sg in (1, -1):
                with A.at(wall_at(A, L3+1.45, c, i, t, sg)): A.box(.7, .22, .16, 0, 0, .02, .03, 'grey'); A.cube(.55, .1, .03, 0, 0, .1, 'black'); A.cube(.8, .05, .22, 0, .16, .06, 'grey')
    A.push(T(0, L3+1.45, -38.0) @ RY(pi)); A.box(.7, .22, .16, 0, 0, .02, .03, 'grey'); A.cube(.55, .1, .03, 0, 0, .1, 'black'); A.pop()
    A.push(T(0, L3+.12, -31.02)); A.door(0, 0, 0, 'z+', .72, 1.6); A.pop(); A.lathe([(1.75, 0), (1.62, .5), (1.62, .6), (0, .6)], 0, L4, -34.4, 'y', 44, 'grey'); cupola(A, 0, L4+.65, -34.4, 5.25, True, -1); pole(A, (0, L4+3.2, -34.4), (0, 28.4, -34.4), table([(L4+3.2, .16), (24, .12), (28.4, .05)]), 12); yard_on(A, 25.8, -34.25, 1.9, .05); A.lathe([(.36, -.08), (.36, .05), (.2, .12)], 0, L4+3.24, -34.4, 'y', 16, 'grey')
    for sg in (1, -1):
        target_post(A, sg*4.3, L3, -36.6, sg*2.0); lookout(A, sg*4.3, L3, -32.2, sg*pi/2); target_post(A, sg*2.4, L3, -39.6, pi); A.stairs((sg*5.5, D1, -30.6), (sg*5.5, L2, -33.4), .6) if False else A.rungs(sg*4.9, D1+.3, L2, -29.0, 'x+' if sg > 0 else 'x-', .42, .33, .12); A.rungs(sg*4.1, L2+.2, L3, -29.6, 'x+' if sg > 0 else 'x-', .42, .33, .12)
        for x, z in ((3.3, -52.0),): pass
        ready_box(A, sg*5.4, D1, -34.0, 1.2, .9, .5, sg*pi/2); ready_box(A, sg*3.4, D1, -49.2, 1.1, .85, .5, 0); [bracket(A, (sg*4.1, z), (sg*5.1, z), L3-.11, .7, .06) for z in (-36.6, -34.4, -32.2)]
        voicepipes(A, sg*3.4, L3, -39.2, sg*.5, 3); stand_box(A, sg*1.1, L3, -40.2, 0, 0); duckboard(A, sg*4.4, L3, -34.4, .9, 1.6); phone(A, sg*4.95, L3+.6, -37.4, sg*-pi/2); signal12(A, sg*4.6, L3, -30.9, sg*pi/2, 1.3); speaker(A, sg*4.9, L3+1.3, -38.2, sg*2.2); mushroom(A, sg*3.6, L3, -29.0, .24, .7); A.locker(sg*5.5, L2, -36.0, 1.1, .8, .45, sg*pi/2, 'grey'); hosereel(A, sg*5.4, L2, -31.4, sg*pi/2, .32, .5); mushroom(A, sg*5.3, L2, -39.4, .24, .7); lamp_(A, sg*4.95, D1+2.1, -33.0, sg*pi/2)
    q = mirror(d3[:4]); q = q[-4:]+q[:4]; windscreen(A, q, L3+1.12, .18, .28); tower_gear(A, 0, -34.4, 1.66, L4+.05, L4+.55, (1.0, 2.4, 3.9, 5.3), random.Random(8))
    # the third flak director, low before Caesar
    A.lathe([(1.4, D1-.02), (1.4, 9.75), (1.86, 10.05), (1.86, 10.2), (0, 10.2)], 0, 0, -45.1, 'y', 44, 'grey'); A.lathe([(1.84, 10.202), (0, 10.202)], 0, 0, -45.1, 'y', 44, 'deck'); flakstand(A, 0, 10.21, -45.1, pi/2, 1.84); A.push(T(0, D1+.1, -45.1) @ RY(pi/2)); A.rungs(0, .2, 1.9, 1.65, 'z+', .4, .33, .2); A.pop()


# ---- the 15 cm guns' rings ------------------------------------------------------------------------------------------------------------------------
def wells(out):
    A = P('Gun_Rings'); out.append(A)
    for sg in (1, -1):
        for x, z, _ in S15: A.lathe([(2.05, 5.4), (2.05, S15Y-.3), (2.18, S15Y-.18), (2.18, S15Y-.1), (0, S15Y-.1)], sg*x, 0, z, 'y', 48, 'grey'); A.tube([(sg*x+2.07*math.sin(t), on(x+sg*2.07*math.sin(t), z)+.03, z+2.07*math.cos(t)) for t in [2*pi*k/44 for k in range(44)]], .045, 5, 'grey', closed=True); [(A.push(T(sg*x, 6.45, z) @ RY(t)), A.beam((0, -.6, 2.05), (0, .55, 2.05), .1, .05, 'grey'), A.pop()) for t in [2*pi*k/8 for k in range(8)]]
        for x, z, v, _ in S2:
            if v is None and z != S2[4][1]: A.lathe([(.55, -.08), (.55, .03), (0, .03)], sg*x, on(x, z), z, 'y', 28, 'grey')
        x, z = S2[0][:2]; k = TUB; light_shield(A, side([(x+a*k, z+b*k) for a, b in ((-1.7, -1.6), (.9, -1.6), (1.6, -.6), (1.6, .8), (.8, 1.7), (-1.0, 1.7))], sg), on, 1.05); ready_box(A, sg*(x-1.5*k-.5*(k > 1)), on(x, z), z, 1.0, .8, .45, sg*pi/2)
        x, z = S2[3][:2]; light_shield(A, side([(x+a*k, z+b*k) for a, b in ((-1.0, -1.7), (.8, -1.7), (1.6, -.8), (1.6, .6), (.9, 1.6), (-1.7, 1.6))], sg), on, 1.05); ready_box(A, sg*(x-1.5*k-.5*(k > 1)), on(x, z), z, 1.0, .8, .45, sg*pi/2)


# ---- along her waist ---------------------------------------------------------------------------------------------------------------------------------
def waist(out):
    F = P('Lifelines'); out.append(F)
    for a, b in ((54, 41), (29.5, 6), (3, -16), (-29, -58)): K_.lines(F, FR(a), FR(b), 1.8)
    K_.gear(F, [FR(z) for z in (44.6, 24, 0, -14, -38, -56)], [FR(z) for z in (51.6, 21, -11, -34, -53)])
    for sg in (1, -1):
        for x, z, r, hh in ((14.6, 38.0, .45, 1.05), (16.2, 20.6, .4, 1.0), (15.4, -5.0, .45, 1.05), (15.6, -13.6, .4, 1.0), (14.6, -34.4, .5, 1.1), (12.2, -42.4, .4, 1.0), (10.4, -52.4, .5, 1.15), (12.0, 42.0, .5, 1.1)): mushroom(F, sg*x, on(x, z), z, r*.72, hh*.66)
        for x, z in ((12.6, 45.0), (15.6, 24.4), (15.6, -9.4), (14.4, -39.0), (9.6, -56.6)): hatch(F, sg*x, on(x, z), z, 1.05, 1.5)
        for x, z, a in ((9.4, 47.4, 0), (14.6, 2.4, sg*pi/2), (9.4, -48.6, 0)): cable_drum(F, sg*x, on(x, z), z, 0.0, .72, 1.1) if x < 10 and z < 0 else F.locker(sg*x, on(x, z), z, 1.5, .95, .6, sg*pi/2, 'grey')
        # a cutter in its davits abreast the after hangar's fore end
        z = -9.2; xb = sg*(ME(z)-.1); v = on(17, z)+1.2; F.whaleboat(xb, v, z, 8.4, 2.25, 1.05, yaw=0, cover=sg < 0, gripes=(-2.6, 2.6)) if False else None


# ---- her quarterdeck ------------------------------------------------------------------------------------------------------------------------------------
def quarterdeck(out):
    F = P('Quarterdeck'); out.append(F)
    for sg in (1, -1):
        for x, z, r, hh in ((9.2, -66.4, .5, 1.15), (7.0, -85.2, .45, 1.05), (4.2, -88.6, .4, 1.0), (5.4, -98.6, .45, 1.05), (2.6, -108.6, .36, .95), (9.8, -70.6, .4, 1.0), (3.4, -114.4, .32, .9)): mushroom(F, sg*x, on(x, z), z, r*.72, hh*.66)
        for x, z, l in ((8.2, -80.4, 1.5), (3.0, -95.8, 1.6), (5.6, -92.4, 1.4), (3.2, -104.4, 1.5)): hatch(F, sg*x, on(x, z), z, 1.05, l)
        capstan(F, sg*2.6, -100.6, .72); F.locker(sg*6.4, on(6, -89.6), -89.6, 1.6, .95, .6, sg*pi/2, 'grey'); cable_drum(F, sg*5.6, on(5.6, -104.0), -103.0, 0.0, .78, 1.2)
        for x, z in ((6.2, -94.8),): F.lathe([(.14, 0), (.11, .8), (0, .82)], sg*x, on(x, z), z, 'y', 12, 'grey'); F.handwheel(.3, sg*x, on(x, z)+.92, z, ax='y', mat='dark', knob=False)
        x, z = S2[5][:2]; ready_box(F, sg*(x+1.4), on(x, z), z+.2, 1.0, .8, .45, sg*pi/2)
    # the after anchor's cable on her port quarter, its hawse
    F.cable([(1.3+i*.32, on(2, -110)+.14, -106.0-i*.52) for i in range(10)], .085); F.lathe([(.5, 0), (.5, .14), (.34, .26), (.22, .26), (.22, .02), (0, .02)], 1.3, on(1.3, -105.8), -105.8, 'y', 22, 'grey')
    # a skylight over her wardroom
    z = -90.6; v = on(0, z); F.box(1.5, .5, 2.6, 0, v+.25, z, .04, 'wood'); [F.plate(rrect(-.6, -.36, .6, .36, .05, 2), .05, m=T(q*.36, v+.66, z+e) @ RY(pi/2) @ RX(-pi/2+q*0) @ RY(q*-.5), c=.01, mat='wood') for q in (-1, 1) for e in (-.62, .62)] if False else F.loft([[(-.75, v+.5, z-1.3), (.75, v+.5, z-1.3), (0, v+.92, z-1.3)], [(-.75, v+.5, z+1.3), (.75, v+.5, z+1.3), (0, v+.92, z+1.3)]], 'wood')
    for q in (-1, 1):
        for e in (-.85, -.28, .28, .85): F.push(T(q*.375, v+.715, z+e) @ RZ(q*-.51)); F.cube(.5, .03, .46, 0, .0, 0, 'wood'); F.cube(.38, .03, .34, 0, .02, 0, 'glass'); F.pop()
    K_.lines(F, FR(-58), FR(-117), 1.8); K_.gear(F, [FR(z) for z in (-66, -80, -94, -106, -114)], [FR(z) for z in (-72, -88, -110.4)])
    o = [(ME(z)-.12, z) for z in (-117, -119.6, -121.6, -123.2, -124.4)]; lines_on(F, o+[(0, -124.95)]+[(-x, z) for x, z in o[::-1]], lambda x, z: on(x, z)-.01, every=1.6)
    a = -123.6; F.tube([(0, on(0, a), a), (0, on(0, a)+6.2, a-1.5)], .06, 9, 'grey'); [F.rod((q*.7, on(.7, a), a+1.2), (0, on(0, a)+2.2, a-.5), .03, 5, 'grey') for q in (-1, 1)]; F.lathe([(.1, 0), (.1, .1), (0, .15)], 0, on(0, a)+6.2, a-1.5, 'y', 10, 'grey')


UPPER = ((4.2, 38.65, -18.05), (38.4, -18.2), (31.35, -17.4), (44.0, -18.2))                  # what her main topmast holds up: her upper yard's arm, its lift's head and foot, her truck


def rigging(out):
    w = P('Rigging'); out.append(w)
    def span(A, B, sag=.5, r=.012, n=10):
        A, B = Vector(A), Vector(B); w.tube([A+(B-A)*(i/n)-Vector((0, 4*sag*(i/n)*(1-i/n), 0)) for i in range(n+1)], r, 4, 'rail')
        for t in (.06, .94): c = A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.26), (.05, -.2), (.03, -.1), (.05, 0), (.03, .1), (.05, .2), (0, .26)], ax='y', seg=7, mat='dark'); w.pop()
    for q in (-1, 1):
        for a, b in ((7.6, 6.6), (5.4, 4.6)): span((q*a, TB+.95, 13.2), (q*b, 29.65, -17.4), .9)
        span((q*2.9, 34.45, 11.15), (q*UPPER[0][0], *UPPER[0][1:]), .6); w.rod((q*.24, 26.4, -17.7), (q*5.6, HR+.05, -26.6), .018, 4, 'rail'); w.rod((q*.2, 31.0, -17.7), (q*5.9, HR+.05, -13.2), .018, 4, 'rail'); w.rod((q*.05, *UPPER[1]), (q*.8, *UPPER[2]), .012, 3, 'rail')
        for t in (.42, .54, .66, .78, .9): w.rod((q*8.5*t, TB+.84, 13.2), (q*(3.6+1.2*(t-.42)), D4+.9, 13.4), .008, 3, 'rail')
        for t in (.5, .7, .9): w.rod((q*7.2*t, 29.5, -17.4), (q*(4.4+2.0*(t-.5)), HR+.9, -13.4), .008, 3, 'rail')
    for q in (-1, 1): span((q*1.7, 25.85, -34.25), (q*3.4, 29.65, -17.4), .35)
    span((0, 40.4, 11.25), (0, *UPPER[3]), .5)
