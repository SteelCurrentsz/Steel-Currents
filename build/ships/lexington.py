"""Steel Currents: Naval Battles. USS Lexington (CV-2) as she fought at the Coral Sea in May 1942: her four 8-inch turrets landed that March and
quadruple 1.1-inch in tubs where they had stood, twelve 5-inch/25 in threes on her four sponsons, twelve 1.1-inch quads in all,
twenty-two Oerlikons, half of them in the recesses her boats had left, the CXAM on the fore lip of the biggest funnel afloat.

Her hull is a battlecruiser's (lexington_lines.py). Her bridge -- the plain tower, the round navigating bridge, the rangefinder, the control
drum on its column, the winged top with its two director tubs -- her funnel and the stations at either end of it are off the Navy's
photographs of her; how far apart they stand, off a detailed model of the class cut level by level. Metres: +z her bow, +x to port, her
water-line at nought; what stands to starboard is drawn about its own middle line."""
from usn_cv import *
import usn_decks as uv
from usn_decks import nose
from lexington_lines import L, STATIONS, STERN, f_, BRK
M = mirror
P.port_seg = 12; P.door_seg = 2; tube_ = P.tube
P.tube = lambda s, pts, r, seg=8, *a, **k: tube_(s, pts, r, 4 if r <= .052 and seg == 5 else seg, *a, **k)

FD, UND, GAL, G5 = 16.73, 16.1, 15.2, 13.3
MAIN = lambda z: L.sheer_at(z)
XI = -14.2
N1, N2, K1, T1 = FD+7.5, FD+10.2, FD+13.0, FD+17.3                      # her bridge, its roof, the control drum, the winged top
UT = FD+23.9                                                          # the lip of her funnel
AF, AL = -62.7, -118.0                                                   # where her side drops, and the after end of the house under her flight deck there

LIFTS = [(0, 6.9, 78.5, 89.5), (0, 5.5, -90.6, -81.4)]
P5, S5 = (57.6, 78.4), (66.6, 87.4)                                        # the bays her forward sponsons stand in
EP = table([(-132, 14.7), (-68, 14.7), (-63.6, 16.15), (P5[0]-.01, 16.15), (P5[0], 15.0), (P5[1], 15.0), (P5[1]+.01, 16.15), (97, 16.15), (110, 14.9), (122, 13.0), (130, 10.4), (133.4, 7.9), (134.9, 4.2)])
ES = table([(-132, 14.7), (-68, 14.7), (-63.6, 16.15), (S5[0]-.01, 16.15), (S5[0], 15.0), (S5[1], 15.0), (S5[1]+.01, 16.15), (97, 16.15), (110, 14.9), (122, 13.0), (130, 10.4), (133.4, 7.9), (134.9, 4.2)])
W_ = table([(-133, 11.0), (-118, 11.2), (-100, 11.8), (AF-.01, 11.8), (AF, 16.05), (30, 16.05), (56, 15.95), (68, 15.8), (78, 15.4), (88, 14.6), (98, 13.4), (107, 12.1), (114, 10.9), (120, 9.5), (126, 7.7), (134, 3.0)])
C = Carrier(L, f_, FD, UND, GAL, 11.6, EP, ES, W_, W_, LIFTS, -131.4, 134.9); C.wz = (-118, 122)

FIVE = [(1, 18.6, z, 1.4) for z in (74.6, 68.0, 61.4)]+[(1, 17.9, z, 1.7) for z in (-69.0, -77.4, -85.8)]+[(-1, 18.6, z, 1.4) for z in (83.6, 77.0, 70.4)]+[(-1, 17.9, z, 1.7) for z in (-69.0, -77.4, -85.8)]
QR = 2.25
ISQ = [(XI, 56.4, FD+1.1, 0), (XI, 49.0, FD+3.6, 0), (XI, -21.6, FD+3.6, pi), (XI, -29.2, FD+1.1, pi)]                             # where her turrets stood
EQ = [(1, 17.6, 105.0, 14.6, 1.2), (-1, 17.6, 105.0, 14.6, 1.2), (1, 18.5, 5.6+34.4, 14.7, 1.5), (1, 18.5, -57.6, 14.7, 1.7), (1, 17.4, -99.0, 14.5, 1.9), (-1, 17.4, -99.0, 14.5, 1.9), (1, 16.9, -121.0, 14.5, 2.3), (-1, 16.9, -121.0, 14.5, 2.3)]
BAYS = [(12.4, 31.6), (-14.6, 4.6), (-36.6, -20.4), (-56.0-.4+2.0, -39.6)]                                                              # the recesses her boats left, to port
BY = 11.5
BAYG = [z for a, b in BAYS for z in (lerp(a, b, .2), lerp(a, b, .5), lerp(a, b, .8))]
OI = [-9.0, -5.4, -1.8, 1.8, 5.4, 9.0]; OX, OY = -4.75, FD+.9
CT = FD+14.7                                                                                                                        # the roof of her after control

KINDS = {'m25o': (us.five25, 1), 'aa11': (uf.quad11f, 4), 'oer1': uf.KINDS['oer1']}
SEATS = [('m25o', f'Five_{"PS"[sg < 0]}{i % 6+1}', sg*x, G5+.02, z, sg*a) for i, (sg, x, z, a) in enumerate(FIVE)]
for i, (x, z, v, a) in enumerate(ISQ+[(sg*x, z, v, sg*a) for sg, x, z, v, a in EQ]): SEATS.append(('aa11', f'Quad_{i+1}', x, v+PED+.05, z, a))
SEATS += [('oer1', f'Oerlikon_B{i}', 17.45, BY+.04, z, 1.55) for i, z in enumerate(BAYG)]+[('oer1', f'Oerlikon_I{i}', XI+OX, OY+.04, z, -1.55) for i, z in enumerate(OI)]
SEATS += [('oer1', f'Oerlikon_C{i}', XI+q*1.75, CT+.04, -15.3, pi-q*.4) for i, q in enumerate((1, -1))]+[('oer1', f'Oerlikon_S{i}', q*5.4, 13.04, -130.6, pi) for i, q in enumerate((1, -1))]
SHEET = {'main': ['m25o'], 'names': ['P1', 'P2', 'P3', 'P4', 'P5', 'P6', 'S1', 'S2', 'S3', 'S4', 'S5', 'S6'], 'train': 2.4, 'aa': [
    ('aa11', '1.1"/75 quad', 28, .4, 2700, 'quad', (-.26, 1.57), ['Twelve quadruple 1.1-inch: four in tubs where her 8-inch turrets had stood, the others along the edges of', 'her flight deck.']),
    ('oer1', '20mm Oerlikon', 20, .1, 1800, 'oer', None, ['Twenty-two single Oerlikons: twelve in the recesses her boats had left to port, six at the foot of her', 'funnel, two on her after control and two on her stern.'])]}
FIT = dict(seed=4, dense=1.25, bridges=('Bridge_Tower', 'Bridge', 'Control_Top', 'After_Control'), no=())
VIEWS = {'brk': ((-34, 14, -74), (-13, 13, -60), 34), 'brkp': ((40, 20, -84), (13, 13, -61), 30), 'sp': ((36, 10, 84), (17, 12, 68), 40), 'ctl': ((6, 34, -40), (XI, 29, -15), 34), 'bow': ((74, 36, 184), (0, 8, 74), 30), 'quarter': ((-86, 42, -196), (0, 8, -62), 30), 'port': ((262, 40, 0), (0, 10, 0), 54), 'stbd': ((-262, 30, 0), (0, 10, 0), 54), 'top': ((0, 310, 0), (0, 0, .01), 48),
         'island': ((-54, 40, 92), (XI, 27, 32), 38), 'islandp': ((22, 28, 78), (XI, 26, 34), 36), 'islanda': ((26, 34, -52), (XI, 27, 0), 40), 'islands': ((-64, 32, -20), (XI, 27, 12), 46), 'nav': ((4, 27, 64), (XI, 27, 38), 34), 'top2': ((6, 46, 56), (XI, 35, 34), 34),
         'fcsl': ((40, 12, 166), (0, 9, 122), 40), 'fore': ((56, 18, 96), (14, 12, 68), 42), 'mid': ((58, 16, 30), (14, 12, 0), 46), 'sbay': ((-54, 15, -56), (-12, 12, -80), 46), 'stern': ((38, 15, -172), (0, 10, -122), 38), 'aft': ((52, 16, -60), (14, 12, -80), 42)}


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=32); H.crease = 40; out.append(H); dk(top, lambda z: 'deck'); dk(low, lambda z: 'deck')
    underwater(out); sides(out); deck(out); gunhouses(out); recesses(out); galleries(out); after_house(out); fantail(out)
    beside(out); tower(out); bridge(out); control(out); funnel(out); after_control(out); rigging(out)
    return out, stand(out, SEATS, KINDS)


# ---- below her water-line -------------------------------------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); bilge_keel(K, L, -34, 40, y=lambda z: -7.6, d=1.0)
    rudder(K, [(-9.0, -113.6), (-6.4, -113.3), (-3.6, -113.1)], [(-9.0, -124.6), (-5.0, -124.9), (-1.8, -124.6)], 1.0); K.lathe([(.5, -4.0), (.5, -.6)], 0, 0, -116.6, 'y', 22, 'hull')
    for sg in (1, -1):
        for x0, y0, z0, x1, y1, z1, arms in ((8.2, -4.4, -58, 8.8, -5.33, -87.2, (-85.0, -75.0)), (3.4, -4.8, -80, 4.28, -5.71, -110.8, (-108.6, -99.0))):
            a, b = Vector((sg*x0, y0, z0)), Vector((sg*x1, y1, z1)); u = (b-a).normalized(); c = lambda z: a.lerp(b, (z-a.z)/(b.z-a.z)); K.tube([tuple(a), tuple(b)], .26, 16, 'hull'); K.tube([tuple(c(z0)+Vector((0, .7, 0))), tuple(c(z0-2.8)), tuple(c(z0-5.2)), tuple(c(z0-6.2))], .5, 18, 'hull')
            for z in arms:
                q = c(z); K.tube([tuple(q-u), tuple(q-u*.8), tuple(q+u*.8), tuple(q+u)], .48, 18, 'hull')
                for X in (x1-2.0, x1+1.1): e = Vector((sg*X, 0, z+.2)); e.y = next((v for v in [q.y+.02*k for k in range(500)] if L.half(e.z, v) > X), q.y+3.2)+.25; foil(K, q, e, 1.05, .17)


# ---- on her side ------------------------------------------------------------------------------------------------------------------------------------
def sides(out):
    F = P('Hull_Fittings'); F.port_seg = 8; out.append(F); F.tube([(0, v, z+.02) for v, z in ((-7, 128.4), (-5, 128.3), (-2, 128.2), (1, 128.5), (4, 129.2), (7, 130.2), (10, 131.5), (13, 133.1), (15.9, 134.7))], .08, 8, 'hull')
    shut = [(a-1, b+1, 1, 10.6, 15.2) for a, b in BAYS]+[(P5[0]-1, P5[1]+1, 1, 9.6, 16), (S5[0]-1, S5[1]+1, -1, 9.6, 16), (-60.4, -38.8, -1, 10.6, 15.2)]; ok = lambda sg, z, v: not any(a < z < b and s == sg and c < v < d for a, b, s, c, d in shut)
    for sg in (1, -1):
        for v, a, b, step in ((14.2, 128, -61, 3.05), (11.6, 124, -61, 3.05), (8.9, 126, -116, 3.7), (6.4, 118, -112, 5.2)):               # rows and rows of scuttles
            z = a; i = 0
            while z > b:
                if ok(sg, z, v) and i % 7 != 6: side_port(F, L, sg, z, v)
                z -= step; i += 1
        for z in (118, 92, 50, 8, -18, -58, -96):
            v = 1.4 if z > -90 else 2.6; h1 = min(L.sheer_at(z), 15.0)-.3
            while v < h1:
                x = L.half(z, v); ok(sg, z, v) and F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.11), v, z-.2), (sg*(x+.11), v, z+.2), (sg*(x-.02), v, z+.2)], .017, 4, 'rail'); v += .36
        for v, a, b, n in ((13.0, 126, 90, 16), (10.3, 122, -118, 80), (5.0, 60, -60, 40)): F.tube([(sg*(L.half(z, v)+.045), v, z) for z in [lerp(a, b, i/n) for i in range(n+1)]], .045, 5, 'grey')
        for k in range(14): z = 62-11.5*k; F.tube([(sg*(L.half(z, 7.6)-.05), 7.6, z), (sg*(L.half(z, 7.5)+.1), 7.5, z), (sg*(L.half(z, 5.4)+.09), 5.4, z)], .06, 6, 'grey')
        z0, z1 = 52.0, 40.0; x = lambda z: sg*(L.half(z, 8)+.45); F.stairs((x(z0), 7.2, z0), (x(z1), 8.2, z1), .85); [F.beam((sg*(L.half(q, 7.6)-.1), 7.05, q), (x(q)+sg*.42, 7.05, q), .12, .14, 'grey') for q in (42.5, 46, 49.5)]
        q = [(sg*(L.half(z, 8.0)+.2), 8.0, z) for z in [lerp(-20, 6, i/8) for i in range(9)]]; F.tube(q, .16, 10, 'wood'); [F.cube(.4, .1, .16, q[i][0]-sg*.05, 7.8, q[i][2], 'grey') for i in (1, 3, 5, 7)]
        F.tube([(sg*(L.edge(z)+.012), L.sheer_at(z)+.012, z) for z in [lerp(-132.6, AF-.2, i/40) for i in range(41)]], .06, 6, 'grey')
    anchor(F, L, 121.4, 12.6, 1.35)


# ---- her flight deck ---------------------------------------------------------------------------------------------------------------------------------
IDK = (-34.4, 66.0)
def deck(out):
    b = (-68, -63.6, *[q for a, c in (P5, S5) for q in (a-.01, a, c, c+.01)], 97, 103, 110, 116, 122, 126, 130, 132, 133.4, 134.2, IDK[0], IDK[1])
    F, G = C.flight_deck(out, breaks=b, quiet=lambda sg, z: sg < 0 and IDK[0] < z < IDK[1], bents=[(z, None, .8) for z in (-129.4, -126.6, -123.8, -121, -118.4)], stringers=((-131, -118.2),))
    C.roll(F, -131.4, -135.3, 3.3, 14.7, 14.0, n=14); e = 4.2; F.slab(-e, e, UND-.12, FD-.004, 134.84, 134.9, 'grey'); F.tube([(-e, FD-.09, 134.92), (e, FD-.09, 134.92)], .075, 6, 'grey'); C.brackets(G, 1, 90, 130); C.brackets(G, -1, 90, 130); C.brackets(G, 1, -117, -64.6, k=.12); C.brackets(G, -1, -117, -64.6, k=.12)
    # the underside of the overhang round her bow, and at the bays of her sponsons
    for sg in (1, -1):
        for a, z in ((P5 if sg > 0 else S5)[0], 1), ((P5 if sg > 0 else S5)[1], -1): F.slab(sg*15.0, sg*16.15, UND-.12, FD-.004, a-.05, a+.05, 'grey')
    # the palisade, folded flat before her forward lift: its slot, its flaps
    F.slab(-13.5, 13.5, FD-.01, FD+.012, 69.0, 69.7, 'dark')


# ---- her four sponsons of 5-inch ------------------------------------------------------------------------------------------------------------------------
def gunhouses(out):
    A = P('Gun_Sponsons'); out.append(A)
    for sg, a, b, X, inner, top in ((1, *P5, 21.0, 15.2, True), (-1, *S5, 21.0, 15.2, True), (1, -90.4, -64.4, 20.2, 11.9, False), (-1, -90.4, -64.4, 20.2, 11.9, False)):
        zs = sorted(z for s, _, z, _ in FIVE if s == sg and a < z < b); R = 2.9; cx = X-2.75
        o = [(inner, a), (cx-.4, a)]+[(cx+R*math.cos(t)*.95, z+R*1.12*math.sin(t)) for z in zs for t in [lerp(-1.28, 1.28, i/9) for i in range(10)]]+[(cx-.4, b), (inner, b)]        # scalloped round its three guns
        deck_plate(A, side(o, sg), G5, .13); screen(A, side(o[1:-1], sg), G5-.13, G5+.85, every=1.05)
        h = lambda z, y: min(L.half(z, y), 40) if z > AF else L.half(z, min(y, L.sheer_at(z)))
        for i in range(12):
            z = lerp(a+.35, b-.35, i/11); e = cx-.5+max([0]+[R*.95*math.sqrt(max(0, 1-((z-q)/(R*1.12))**2))+.45 for q in zs]); lo = G5-(4.4 if top else 3.4); A.front([(sg*(h(z, G5-.2)-.1), G5-.12), (sg*(e-.05), G5-.12), (sg*(e-.05), G5-.4), (sg*(h(z, lo)-.05), lo)], .07, z, mat='grey')
        rows = [[(sg*(cx-.55+max([0]+[R*.95*math.sqrt(max(0, 1-((z-q)/(R*1.12))**2))+.42 for q in zs])), G5-.12, z), (sg*(h(z, G5-(4.4 if top else 3.4))-.02), G5-(4.4 if top else 3.4), z)] for z in [lerp(a+.35, b-.35, i/44) for i in range(45)]]
        A.add([v for r in rows for v in r], [(2*i, 2*i+1, 2*i+3, 2*i+2) if sg > 0 else (2*i+2, 2*i+3, 2*i+1, 2*i) for i in range(44)], 'grey')
        for s, x, z, _ in FIVE:
            if s == sg and a < z < b:
                A.lathe([(1.4, -.02), (1.4, .012), (0, .012)], sg*x, G5, z, 'y', 36, 'grey')
                for t in range(4): A.lathe([(.09, 0), (.09, .55), (.04, .7), (0, .71)], sg*(x-2.1), G5, z-2.4+.3*t, 'y', 10, 'brass')
        w = inner+.02
        if top:
            A.slab(sg*(w-.1), sg*w, G5, UND, a, b, 'grey')
            for z in (a, b): A.slab(sg*w, sg*16.2, G5-.1, UND, z-.04, z+.04, 'grey')
        X_ = 'x+' if sg > 0 else 'x-'; [A.door(sg*(w+.01), G5+.12, z, X_, .74, 1.6) for z in (lerp(a, b, .16), lerp(a, b, .5), lerp(a, b, .84))]; [A.locker(sg*(w+.34), G5, lerp(a, b, t), 1.4, 1.2, .55, sg*pi/2, 'grey') for t in (.28, .4, .62, .74)]; hosereel(A, sg*(w+.5), G5, lerp(a, b, .94), sg*pi/2, .42, .6)
        A.stairs((sg*(w+.75), G5, lerp(a, b, .06)+(0 if top else 0)), (sg*(w+.75), FD-.1 if top else GAL, lerp(a, b, .06)+2.6), .62)


# ---- the recesses her boats had left, Oerlikons in them -----------------------------------------------------------------------------------------------------
def recesses(out):
    A = P('Boat_Recesses'); out.append(A); x = 16.13
    def mouth(sg, a, b, y0, y1):
        A.slab(sg*x, sg*(x+.03), y0, y1, a, b, 'black'); r = [(y0, a), (y1, a), (y1, b), (y0, b)]; [A.beam((sg*(x+.05), p[0], p[1]), (sg*(x+.05), q[0], q[1]), .14, .16, 'grey') for p, q in zip(r, r[1:]+r[:1])]
        n = round((b-a)/3.2)
        for i in range(1, n): z = lerp(a, b, i/n); A.tube([(sg*(x+.06), y0, z), (sg*(x+.06), y1, z)], .09, 8, 'grey')
        A.beam((sg*(x+.05), y1-.35, a), (sg*(x+.05), y1-.35, b), .06, .1, 'dark')
    for a, b in BAYS:
        mouth(1, a, b, BY, 14.7); o = [(16.0, a+.6), (18.5, a+.6), (18.5, b-.6), (16.0, b-.6)]; deck_plate(A, o, BY, .13); screen(A, [(16.2, a+.6), (18.5, a+.6), (18.5, b-.6), (16.2, b-.6)], BY-.13, BY+1.2, every=1.0)
        for z in [lerp(a+.9, b-.9, i/7) for i in range(8)]: A.front([(L.half(z, BY)-.05, BY-.12), (18.45, BY-.12), (18.45, BY-.34), (L.half(z, BY-2.0)-.05, BY-2.0)], .06, z, mat='grey')
        for t in (.35, .65): A.locker(16.6, BY, lerp(a, b, t), 1.2, .95, .45, pi/2, 'grey')
        lines_on(A, [(18.44, a+.65), (18.44, b-.65)], BY+1.2, h=.01, every=50) if False else None
    for z in BAYG: oerlikon_seat(A, 17.45, BY, z)
    a, b = -59.2, -40.0; mouth(-1, a, b, 10.9, 14.7)                                               # the one to starboard keeps its boats
    for z in (-45.2, -54.2): A.whaleboat(-17.3, 11.7, z, yaw=0, cover=True, gripes=(-2.3, 2.3)); [(A.tube([(-x, 14.6, z+e), (-17.3, 14.75, z+e), (-17.35, 14.5, z+e)], .1, 8, 'grey'), A.rod((-17.33, 14.5, z+e), (-17.3, 12.6, z+e), .03, 5, 'rail'), A.front([(-16.05, 11.62), (-17.9, 11.62), (-17.9, 11.5), (-16.05, 10.9)], .1, z+e*.75, mat='grey')) for e in (-2.9, 2.9)]


# ---- her galleries --------------------------------------------------------------------------------------------------------------------------------------------
def galleries(out):
    A = P('Galleries'); out.append(A); own = {1: [(P5[0]-.4, P5[1]+.4)], -1: [(S5[0]-.4, S5[1]+.4), (IDK[0]-.4, IDK[1]+.2)]}
    for sg, x, z, v, _ in EQ: own[sg].append((z-2.7, z+2.7))
    for sg in (1, -1):
        a = -130.6
        for lo, hi in sorted(own[sg])+[(126.0, 0)]:
            if lo-a > 1.5: C.walk(A, sg, a, lo, 1.1); C.furnish(A, sg, a, lo, 1.1, seed=int(abs(a)) % 5)
            a = max(a, hi)
    for sg, x, z, v, _ in EQ:
        wing_quad(A, sg*x, z, v, QR, (pi if sg > 0 else 0, .8), n=9, h=1.45, cone=1.3); e = C.E(sg, z); deck_plate(A, side([(e-.4, z-1.6), (x-1.3, z-1.6), (x-1.3, z+1.6), (e-.4, z+1.6)], sg), v-.01, .1, edge=False)
        lo = v-2.6; h = L.half(z, lo) if z > AF else 0
        for q in (-1.3, 1.3):
            if z > AF: A.front([(sg*(L.half(z+q, v)-.1), v-.12), (sg*(x+.9), v-.12), (sg*(x+.9), v-.4), (sg*(L.half(z+q, lo-.6)-.05), lo-.6)], .07, z+q, mat='grey')
            else: A.tube([(sg*(L.edge(z)-.25), MAIN(z), z+q*.8), (sg*(x+.6), v-.9, z+q*.55)], .14, 10, 'grey')
    for sg, z in ((1, 98.6), (-1, 98.6), (1, 45.4), (1, -62.0+10.6), (1, -106.0), (-1, -106.0)): x = sg*(C.E(sg, z)+1.7); tub(A, x, GAL+.35, z, .9, 1.0, n=20, floor=.1, cone=.9); director_pit(A, x, GAL+.36, z, GAL-.4, .4, .86, sg*1.4, .9)
    for sg, z, h in ((1, 88.4, 9.6), (-1, 118.0, 9.6), (1, -34.0, 9.6), (-1, -110.6, 9.6)): whip9(A, sg*(C.E(sg, z)+1.4), GAL-.1, z, h)


# ---- the house under her flight deck aft, inset from her side ------------------------------------------------------------------------------------------------------
def after_house(out):
    A = P('After_House'); out.append(A); B = P('After_House_Fittings'); out.append(B)
    for sg in (1, -1):
        C.hangar_wall(A, B, sg, [AL, -106, -94, -80, AF-.02], 11.5, UND, (), rows=(1.5, 3.4), doors=(-114.6, -103.4, -93.6), floats=(-109.8, -96.8), seed=3+sg)
        A.slab(sg*11.75, sg*(L.edge(AF+.4)+.004), 11.5, 16.0, AF-.03, -62.36, 'grey'); B.door(sg*13.8, 11.7, AF-.05, 'z-', .74, 1.6)
        lines_on(B, [(sg*(L.edge(z)-.14), z) for z in [-118.6+3.0*k for k in range(10)]], lambda x, z: MAIN(z)-.01, every=1.8)
        for z in (-92.6, -100.4, -108.4, -115.4): x = sg*(L.edge(z)-.4); B.tube([(x, MAIN(z), z), (x, UND-.3, z)], .17, 14, 'grey'); B.lathe([(.32, 0), (.32, .05), (.18, .3)], x, MAIN(z), z, 'y', 14, 'grey'); B.front([(x, UND-.02), (x-sg*1.4, UND-.02), (x, UND-1.4)], .08, z, mat='grey')
        [B.locker(sg*12.15, MAIN(z), z, 1.5, 1.0, .55, sg*pi/2, 'grey') for z in (-96.2, -111.6)]; mushroom(B, sg*11.9, MAIN(-105), -105.4, .4, 1.1) if L.edge(-105) > 12.6 else None
    A.slab(-11.2, 11.2, 11.5, UND, AL-.06, AL, 'grey')


def fantail(out):
    F = P('Fantail'); out.append(F); z = AL-.06; y0 = MAIN
    for x in (-8.4, -2.0, 2.0, 8.4): F.door(x, y0(z)+.16, z, 'z-', .74, 1.6)
    for x in (-10.0, -6.4, -4.4, 0, 4.4, 6.4, 10.0): F.port(x, y0(z)+1.7, z, 'z-', .18)
    for sg in (1, -1):
        for q in (-121.6, -127.0): x = sg*(L.edge(q)-.6); F.tube([(x, y0(q), q), (x, UND-.8, q)], .18, 14, 'grey'); F.lathe([(.34, 0), (.34, .05), (.2, .3)], x, y0(q), q, 'y', 14, 'grey')
        bitt(F, sg*(L.edge(-122)-1.2), y0(-122), -123.6, sg*-.3, .18, .6, .86); [chock(F, sg*(L.edge(q)-.26), y0(q), q, sg*-.35, 1.0, .42) for q in (-120.4, -126.2)]; hatch(F, sg*2.6, y0(-121), -121.6, .95, 1.25); mushroom(F, sg*4.4, y0(-124), -124.4, .36, .95); hosereel(F, sg*6.6, y0(-119), -119.4, 0, .4, .56)
        # the platform of a light gun either side of her taffrail
        x, q = sg*5.4, -130.6; tub(F, x, 13.0, q, 1.55, 1.12, n=24, floor=.1); oerlikon_seat(F, x, 13.0, q); [F.tube([(x-sg*k, y0(-127.6), -127.6+e), (x+sg*.2, 12.9, q+e)], .09, 8, 'grey') for k, e in ((.6, .6), (.6, -.4))]; F.stairs((x-sg*1.4, y0(-126), -126.4), (x-sg*.4, 13.0, -128.9), .56)
    q = [(L.edge(z_)-.13, z_) for z_ in (-118.4, -121.4, -124.4, -127.4, -129.8, -131.6)]; lines_on(F, q+[(0, -132.8)]+[(-a, b) for a, b in reversed(q)], lambda x, z: y0(z)-.01, every=1.6)


# ---- to starboard on her flight deck: the tubs where her turrets stood, her crane -------------------------------------------------------------------------------------
def IL(p): p.push(T(XI, 0, 0)); return p
def beside(out):
    A = P('Island_Deck'); out.append(A); x1 = 18.9; a, b = IDK; o = [(-16.1, a), (-16.1, b), (-x1+1.6, b), (-x1, b-2.2), (-x1, a+2.2), (-x1+1.6, a)]
    A.prism(o, UND-.1, FD-.002, 'grey', top=False); A.prism(o, FD-.004, FD-.001, 'deck', bottom=False); A.tube([(x, FD-.03, z) for x, z in o], .06, 6, 'grey', closed=True); A.tube([(x, UND-.06, z) for x, z in o], .05, 6, 'grey', closed=True)
    for k in range(42): z = lerp(a+.8, b-.8, k/41); A.front([(-16.05, UND-.08), (-x1+.12, UND-.08), (-x1+.12, UND-.32), (-(L.half(z, UND-2.2)-.05), UND-2.2)], .07, z, mat='grey')
    IL(A)
    for (x, z, v, d) in ISQ:
        lo = v < FD+2; r = 2.9
        if lo: A.lathe([(2.6, FD-v-.02), (2.6, -.1), (0, -.1)], 0, v, z, 'y', 48, 'grey'); [A.beam((2.61*math.sin(t), FD+.04, z+2.61*math.cos(t)), (2.61*math.sin(t), v-.12, z+2.61*math.cos(t)), .06, .08, 'grey') for t in [2*pi*k/14 for k in range(14)]]
        wing_quad(A, 0, z, v, QR+.35, (pi/2 if d == 0 else -pi/2, .85), n=10, h=1.45)
    # the houses the after turrets' roots left, and the forward ones'
    for s, z0, z1 in ((1, 44.0, 51.8), (-1, -24.6, -13.0)):
        h = [(2.9, z0), (2.9, z1-1.6), (1.6, z1)] if s > 0 else [(1.6, z0), (2.9, z0+1.6), (2.9, z1)]; A.prism(M(h), FD-.02, FD+3.5, 'grey', top=False, bottom=False); A.prism(M(h), FD+3.48, FD+3.49, 'deck', bottom=False); A.tube([(x, FD+3.48, z) for x, z in M(h)], .045, 5, 'grey', closed=True)
        W = Wall(A, h[:2] if s > 0 else h[1:], FD, FD+3.48); W.door(W.z(lerp(z0, z1, .3)), W.z(lerp(z0, z1, .62 if s > 0 else .8))); W.fill(700+s, ('hose', 'jbox', 'stow', 'pipes', 'buoy'), .5, .8); W.ports(1.75, 1.5); W.plates(1.5)
        lines_on(A, M(h)[1:] if s > 0 else M(h), FD+3.49, every=1.3) if False else None
    # fire hoses, floats, the tractor along it
    A.pop()
    for a_, b_ in ((-33.6, -20.0), (17.0, 30.0), (46.0, 60.4)): lines_on(A, [(-x1+.1, a_), (-x1+.1, b_)], FD, every=1.6)
    for z in (-31.0, 21.0, 26.0, 52.6): netbasket(A, -x1-.35, FD-.35, z, 2.7, .66, .75, 0)
    x, z = -12.0, -26.6-7.4; A.box(1.3, .7, 2.1, x, FD+.62, z, .08, 'yellow'); [A.cyl(.32, .24, x+q*.62, FD+.32, z+w*.66, 'x', 14, .03, 'dark') for q in (-1, 1) for w in (-1, 1)]
    post_crane(A, -1, 15.9, 63.2, FD-.02, FD+4.6, FD+9.2, (12.5, FD+8.6), .35, r=.62)


# ---- her bridge: the tower -----------------------------------------------------------------------------------------------------------------------------------------
TW = [(.35, 27.6), (2.75, 31.8), (2.75, 41.0)]; TWN = nose(2.75, 41.0, 44.6, 10)
def tower(out):
    B = IL(P('Bridge_Tower')); out.append(B); B.prism(M(TW+TWN), FD-.02, N1-.12, 'grey', top=False, bottom=False)
    for o, s in ((TW[1:], 411), (TW[:2], 412)):
        W = Wall(B, o, FD, N1-.14); W.door(W.z(33.4) if s == 411 else W.L.L*.55); W.door(W.z(39.4)) if s == 411 else None; W.fill(s, ('jbox', 'pipes', 'hose', 'stow', 'buoy', 'pipes3', 'lamp'), .5, .75); W.ports(2.0, 1.6); W.took = []; W.ports(4.4, 1.7); W.ports(6.3, 1.7); W.plates(1.5, (FD+2.5, FD+5.0))
    W = Wall(B, TWN[:-1], FD, N1-.14); W.ports(4.4, 1.2); W.ports(6.3, 1.2); W.plates(1.5, (FD+2.5, FD+5.0))
    # a gallery round it at half its height with the flag bags, the ladders up
    v = FD+4.7
    for sg in (1, -1):
        o = [(2.75, 31.9), (4.0, 31.9), (4.0, 38.6), (2.75, 39.4)]; deck_plate(B, side(o, sg), v, .09, 'dark'); lines_on(B, side([(3.95, 31.95), (3.95, 38.6), (2.85, 39.35)], sg), v, every=1.2); [knee(B, (sg*2.76, z), (sg*3.95, z), v-.09, .9, .05, True) for z in (32.4, 34.4, 36.4, 38.2)]; flagbag(B, sg*3.4, v, 33.2, 1.4); stair(B, (sg*3.4, FD, 28.8), (sg*3.4, v, 31.95), .6); stair(B, (sg*3.4, v, 36.0), (sg*3.4, N1, 33.4), .56)
    for x, z, r in ((-2.95, 40.6, .1), (-2.95, 40.2, .07), (2.95, 40.7, .09)): B.tube([(x, FD+.1, z), (x, N1-.2, z)], r, 9, 'grey'); [B.cube(r*2+.12, .06, r*2+.12, x, FD+k, z, 'grey') for k in (1.0, 2.8, 4.6, 6.4)]
    B.pop()


B1 = [(2.4, 29.4), (4.4, 30.2), (5.0, 31.4), (5.0, 39.0)]; B1N = nose(5.0, 39.0, 44.9, 14)
PH = [(2.75, 32.6), (2.75, 38.8)]; PHN = nose(2.75, 38.8, 42.0, 11)
ZC = 36.8                                                                  # the column that carries her control and her top
def bridge(out):
    """The navigating bridge: a round-fronted gallery behind a plain high bulwark on deep plate knees, her pilothouse inside it with its band of windows, the long rangefinder on its roof."""
    B = IL(P('Bridge')); out.append(B); deck_plate(B, M(B1+B1N), N1, .13); s = B1[1:]+B1N; full = s+[(-x, z) for x, z in reversed(s[:-1])]; screen(B, full, N1-.13, N1+1.5, every=.8, deflect=False, cap=.05)
    for sg in (1, -1):
        [knee(B, (sg*2.75, z), (sg*4.9, z), N1-.13, 2.0, .07, True) for z in (32.4, 34.2, 36.0, 37.8, 39.4)]; [knee(B, (sg*2.75*math.sin(t), 41.0+3.55*math.cos(t)), (sg*4.85*math.sin(t), 39.0+5.75*math.cos(t)), N1-.13, 2.0, .07, True) for t in (1.05, .55)]
        lines_on(B, side([(4.3, 30.2), (2.5, 29.5)], sg), N1, every=1.0); lookout(B, sg*4.3, N1, 36.4, sg*pi/2); lookout(B, sg*4.2, N1, 39.8, sg*1.3); lookout(B, sg*2.6, N1, 42.9, sg*.5); pelorus(B, sg*3.6, N1, 41.6); signal12(B, sg*4.4, N1, 33.2, sg*pi/2, 1.35); flagbag(B, sg*4.0, N1, 31.4, 1.4); uv.voice(B, sg*1.0, N1, 43.4)
    knee(B, (0, 44.6), (0, 44.8), N1-.13, 1.0, .07, False)
    f = PH[1:]+PHN; f = f+[(-x, z) for x, z in reversed(f[:-1])]; g = [(2.75, 35.0)]+f+[(-2.75, 35.0)]; o = M(PH+PHN); B.prism(M([PH[0], (2.75, 35.0)]), N1-.02, N2-.1, 'grey', top=False, bottom=False); g = [q for i, q in enumerate(g) if not i or math.dist(q, g[i-1]) > 1e-3]
    B.wall(g, N1-.02, N1+1.0, .05); framed(B, Line(g), N1+1.02, .8, .62, mull=.11, visor=.18, wipe=3); B.wall(g, N1+1.86, N2-.08, .05); B.prism([(x*.95, z-.1) for x, z in g], N1+.03, N2-.12, 'black', top=False, bottom=False); [B.tube([(x*1.006, v, z+.01) for x, z in g], .03, 5, 'grey') for v in (N1+.06, N1+1.0, N2-.14)]
    W = Wall(B, [PH[0], (2.75, 35.0)], N1, N2-.12); W.door(W.L.L*.5)
    r = M([(3.0, 32.2), (3.0, 38.8)]+nose(3.0, 38.8, 42.4, 11)); deck_plate(B, r, N2, .1); lines_on(B, [q for q in r if q[1] < 38.9][:2], N2, every=1.1); lines_on(B, [q for q in r if q[1] < 38.9][-2:], N2, every=1.1); s = [(3.0, 36.6), (3.0, 38.8)]+nose(3.0, 38.8, 42.4, 11); s = s+[(-x, z) for x, z in reversed(s[:-1])]; screen(B, [q for i, q in enumerate(s) if not i or math.dist(q, s[i-1]) > 1e-3], N2-.1, N2+.95, every=.9)
    # her twenty-foot rangefinder
    z, v = 40.0, N2; B.lathe([(1.25, 0), (1.25, .14), (1.1, .2), (1.1, .5), (0, .5)], 0, v, z, 'y', 36, 'grey'); B.bolts(20, 1.18, 0, v+.15, z, r=.024); h = [(1.35, -1.1), (1.35, .75), (.95, 1.15)]; B.prism([(x, z+q) for x, q in M(h)], v+.5, v+1.95, 'grey'); [B.tube([(x*1.004, w, z+q*1.004) for x, q in M(h)], .03, 5, 'grey', closed=True) for w in (v+.54, v+1.93)]
    for q in (-1, 1): B.lathe([(.36, 1.3), (.36, 1.6), (.3, 1.7), (.27, 2.9), (.34, 2.96), (.34, 3.2), (.1, 3.24), (0, 3.24)], 0, v+1.3, z+.1, 'x' if q > 0 else '-x', 20, 'grey'); B.cube(.03, .22, .3, q*3.0, v+1.3, z+.44, 'glass'); B.port(q*.55, v+1.45, z+1.16, 'z+', .1)
    B.lathe([(.32, 0), (.32, .12), (.24, .24), (0, .26)], .5, v+1.95, z-.3, 'y', 16, 'grey'); B.box(.5, .24, .6, -.5, v+2.06, z+.2, .03, 'grey'); B.pop()


def control(out):
    """Over it, on one tall plated column and two raking legs: the round control station with its ring of windows, and the winged top with a heavy gun director's tub at either end; her foremast."""
    B = IL(P('Control_Top')); out.append(B); r = 1.5; B.lathe([(r, 0), (r, T1-N2)], 0, N2, ZC, 'y', 44, 'grey'); [B.tube([((r+.01)*math.sin(t), v, ZC+(r+.01)*math.cos(t)) for t in [2*pi*k/40 for k in range(40)]], .03, 4, 'grey', closed=True) for v in (N2+.08, N2+1.4, K1+3.0, K1+3.9)]
    for k in range(10): t = 2*pi*k/10; B.push(T(0, 0, ZC) @ RY(t)); strap(B, .1, 2.0, 0, N2+1.2, r-.008, .02); B.pop()
    for sg in (1, -1): pole(B, (sg*2.5, N2, 32.6), (sg*1.2, K1-.4, 35.4), lambda v: .34, 20); B.lathe([(.6, 0), (.6, .06), (.4, .3)], sg*2.5, N2, 32.6, 'y', 20, 'grey')
    # the control station
    R = 2.7; zc = ZC+.35; B.lathe([(r, -1.5), (R-.05, -.12), (R, -.1), (R, 1.45), (R-.05, 1.47), (R-.1, 1.44)], 0, K1, zc, 'y', 56, 'grey'); [B.tube([((R+.01)*math.sin(t), v, zc+(R+.01)*math.cos(t)) for t in [2*pi*k/48 for k in range(48)]], .035, 5, 'grey', closed=True) for v in (K1-.08, K1+.7, K1+1.46)]
    for k in range(16): t = 2*pi*k/16; B.push(T(0, 0, zc) @ RY(t)); strap(B, .09, 1.5, 0, K1+.7, R-.006, .02); B.pop()
    g = [(math.sin(t)*(R-.06), zc+math.cos(t)*(R-.06)) for t in [pi*1.02*(1-2*i/40) for i in range(41)]][::1]; g = g if Line(g).yaw(.3) is not None else g; framed(B, Line(ring_line(R-.05, zc)), K1+1.5, .72, .56, mull=.1, visor=0, wipe=0) if False else None
    n = 26
    for k in range(n):
        t = 2*pi*k/n; B.push(T(0, K1+1.86, zc) @ RY(t)); B.box(.08, .82, .08, 0, 0, R-.12, .01, 'grey'); B.pop(); t += pi/n; B.push(T(0, K1+1.86, zc) @ RY(t)); B.cube(2*(R-.12)*math.sin(pi/n)-.07, .72, .02, 0, 0, (R-.14)*math.cos(pi/n), 'glass'); B.pop()
    B.lathe([(R-.2, 1.44), (R-.2, 2.26)], 0, K1, zc, 'y', 40, 'black'); B.lathe([(R-.02, 2.24), (R+.1, 2.26), (R+.1, 2.34), (r, 2.62)], 0, K1, zc, 'y', 56, 'grey'); [B.lathe([(.26, 0), (.26, .3), (.2, .4), (0, .42)], 2.0*math.sin(t), K1+2.42, zc+2.0*math.cos(t), 'y', 14, 'grey') for t in (.9, -.9, 2.4)]
    for t in (0, .55, -.55, 1.1, -1.1): B.push(T(0, K1+3.4, ZC) @ RY(t)); B.box(.44, .5, .1, 0, 0, r, .02, 'grey'); B.cube(.32, .36, .02, 0, 0, r+.06, 'glass'); B.pop()             # the slits of the conning flat over it
    # the winged top
    n = 12; o = [(6.0-1.0*(1-math.cos(t)) if False else 4.6+1.75*math.cos(t), ZC+1.75*math.sin(t)) for t in [lerp(-pi/2, pi/2, i/n) for i in range(n+1)]]; half = [(1.4, ZC-2.9), (2.6, ZC-2.6)]+o+[(2.8, ZC+2.7), (1.4, ZC+3.3)]; top = M(half); deck_plate(B, top, T1, .12)
    screen(B, [q for q in half[2:-2]], T1-.12, T1+1.05, every=.85); screen(B, [(-x, z) for x, z in reversed(half[2:-2])], T1-.12, T1+1.05, every=.85)
    for z in (ZC-1.1, ZC, ZC+1.1): B.front([(-6.1, T1-.12), (6.1, T1-.12), (6.1, T1-.3), (r, T1-1.9), (-r, T1-1.9), (-6.1, T1-.3)], .07, z, mat='grey')
    B.side([(ZC-2.7, T1-.12), (ZC+3.1, T1-.12), (ZC+3.1, T1-.3), (ZC+r, T1-1.5), (ZC-r, T1-1.5), (ZC-2.7, T1-.3)], .08, 0, mat='grey')
    R2 = 2.5; B.lathe([(R2, 0), (R2, 2.75), (R2-.05, 2.8), (R2-.12, 2.75), (R2-.12, 1.7), (0, 1.7)], 0, T1, ZC+.15, 'y', 52, 'grey'); [B.tube([((R2+.01)*math.sin(t), v, ZC+.15+(R2+.01)*math.cos(t)) for t in [2*pi*k/44 for k in range(44)]], .03, 5, 'grey', closed=True) for v in (T1+.05, T1+1.35, T1+2.74)]; [(B.push(T(0, 0, ZC+.15) @ RY(2*pi*k/14)), strap(B, .09, 2.6, 0, T1+1.35, R2-.006, .02), B.pop()) for k in range(14)]
    for t in (.8, -.8): B.push(T(0, T1+1.9, ZC+.15) @ RY(t)); B.box(1.3, .3, .08, 0, 0, R2-.02, .02, 'grey'); B.cube(1.1, .16, .02, 0, 0, R2+.03, 'black'); B.pop()
    B.push(T(0, T1+.12, ZC+.15) @ RY(pi)); B.door(0, 0, R2-.03, 'z+', .66, 1.5); B.pop(); lookout(B, .9, T1+1.7, ZC+1.5, .5); lookout(B, -.9, T1+1.7, ZC+1.5, -.5)
    for sg in (1, -1): x = sg*4.55; tub(B, x, T1+.4, ZC, 1.35, 1.0, n=28, floor=.1); drum_dir(B, x, T1+.42, ZC, 1.0, 1.55, .3, sg*.5, arms=True)
    v = T1-.75; hy = 8.8; B.tube([(-hy, v+.1, ZC-1.7), (0, v, ZC-1.7), (hy, v+.1, ZC-1.7)], .09, 9, 'grey')
    for q in (-1, 1):
        B.rod((q*hy*.72, v+.06, ZC-1.7), (q*4.4, T1-.1, ZC-1.5), .04, 6, 'grey'); [B.lathe([(.08, 0), (.08, .05), (.06, .06), (.06, .24), (.08, .25), (0, .33)], q*hy*t, v+.14, ZC-1.7, 'y', 12, 'glass') for t in (.98, .8)]
        for t in (.5, .58, .66, .74, .82, .9): B.box(.06, .14, .06, q*hy*t, v-.02, ZC-1.7, .01, 'dark'); B.rod((q*hy*t, v-.08, ZC-1.7), (q*(3.6+.7*t), N1+1.2, 31.2), .009, 3, 'rail')
    # her foremast
    zt = ZC-2.9; y1 = FD+33.0; pole(B, (0, N2, zt-.6), (0, y1, zt-.6), table([(N2, .24), (y1, .09)]), 16); B.rungs(0, T1+.3, y1-2, zt-.82, 'z-', .36, .33, .1); yard_v = FD+27.4; B.tube([(-5.2, yard_v+.08, zt-.5), (0, yard_v, zt-.45), (5.2, yard_v+.08, zt-.5)], .07, 8, 'grey'); [B.rod((q*3.4, yard_v+.05, zt-.5), (0, yard_v+1.8, zt-.6), .025, 5, 'grey') for q in (-1, 1)]; [B.box(.16, .44, .16, q*4.9, yard_v+.3, zt-.5, .03, 'grey') for q in (-1, 1)]; radar_ye(B, 0, y1, zt-.6)
    for q in (-1, 1): stay(B, (q*2.1, T1+.05, ZC+1.0), (q*.05, FD+29.0, zt-.55))
    B.pop()


def ring_line(R, z): return [(R*math.cos(t), z+R*math.sin(t)) for t in [2*pi*i/40 for i in range(41)]]


# ---- her funnel --------------------------------------------------------------------------------------------------------------------------------------------------------
ZF, HL, HW = .6, 15.4, 3.35
LAMPS = [(XI+4.75, FD+14.2, 7.6, 1), (XI-4.75, FD+14.2, 7.6, -1), (XI+4.75, FD+14.2, -6.4, 1), (XI-4.75, FD+14.2, -6.4, -1)]
def funnel(out):
    """The great slab of it, a hundred feet long and eighty high: its plates, the walk round it near the top, the floats hung on it, four lamps on their platforms, the light guns at its foot, the air search on its fore lip."""
    p = IL(P('Funnel')); out.append(p); n = 64
    O_ = [(HW*math.copysign(min(1, abs(math.cos(a))**.42), math.cos(a)), HL*math.copysign(min(1, abs(math.sin(a))**.86), math.sin(a))) for a in [2*pi*i/n for i in range(n)]]; pts = [(x, ZF+z) for x, z in O_]
    casing(p, pts, FD-.02, UT, 1.55, tuple(FD+k for k in (2.6, 5.2, 7.8, 10.4, 13.0, 15.6, 18.2, 20.8))); lip = [(x*1.05, ZF+z*1.012) for x, z in O_]; p.loft([[(x, UT-.9, z) for x, z in pts], [(x, UT-.2, z) for x, z in lip], [(x, UT+.25, z) for x, z in lip], [(x*.94, UT+.25, ZF+(z-ZF)*.985) for x, z in lip], [(x*.94, UT-.5, ZF+(z-ZF)*.985) for x, z in lip]], 'grey', caps=False); p.prism([(x*.93, ZF+(z-ZF)*.98) for x, z in lip], UT-.55, UT-.5, 'dark', bottom=False)
    for k in range(4):                                                                       # four uptakes side by side under it
        a, b = ZF-HL+1.5+k*7.25, ZF-HL+1.5+k*7.25+6.3; o = [(2.5, a+.5), (2.5, b-.5), (2.0, b), (-2.0, b), (-2.5, b-.5), (-2.5, a+.5), (-2.0, a), (2.0, a)]; p.wall(o, UT-.52, UT+.5, .06, closed=True); p.tube([(x, UT+.5, z) for x, z in o], .05, 6, 'grey', closed=True); p.prism(o, UT-.1, UT-.07, 'black', bottom=False); [p.beam((-2.45, UT+.4, lerp(a, b, t)), (2.45, UT+.4, lerp(a, b, t)), .05, .14, 'dark') for t in (.17, .33, .5, .67, .83)]; p.beam((0, UT+.4, a), (0, UT+.4, b), .05, .14, 'dark')
    v = FD+18.6; g = [(x+math.copysign(1.15, x) if abs(x) > 1 else x*1.35, ZF+z*1.075) for x, z in O_]; deck_plate(p, g, v, .08, 'dark'); lines_on(p, [(x*.99, z) for x, z in g+[g[0]]], v, every=1.5)
    for i in range(1, n, 3): a = pts[i]; b = g[i]; bracket(p, a, (b[0]*.985, b[1]), v-.08, .95, .05)
    for sg in (1, -1):
        for z in (7.6, -6.4):
            q = FD+14.2; o = [(3.1, z-2.2), (4.6, z-1.9), (5.6, z-.9), (5.6, z+.9), (4.6, z+1.9), (3.1, z+2.2)]; deck_plate(p, side(o, sg), q, .12); screen(p, side(o[1:-1], sg), q-.12, q+1.1, every=.85); [knee(p, (sg*3.3, z+e), (sg*(5.5 if abs(e) < 1 else 4.8), z+e), q-.12, 1.9, .06, True) for e in (-1.5, 0, 1.5)]
        for k in range(6): p.push(T(sg*3.42, FD+8.0, -4.6+2.0*k) @ RY(sg*pi/2) @ T(0, 0, -.02)); hung_float(p, 1.35, 2.6) if False else us_float(p); p.pop()
        for k in range(5): p.push(T(sg*3.42, FD+4.9, -3.6+2.0*k) @ RY(sg*pi/2)); us_float(p); p.pop()
        for z, r_ in ((13.2, .12), (12.8, .08), (-11.8, .14), (2.8+9.2, .07)): x = sg*(HW*(1-abs((z-ZF)/HL)**2.4)**.42+r_+.05); p.tube([(x, FD+.2, z), (x, v-.2, z)], r_, 9, 'grey'); [p.cube(r_*2+.12, .06, r_*2+.12, x, FD+k, z, 'grey') for k in (2, 5, 8, 11, 14, 17)]
        X = 'x+' if sg > 0 else 'x-'; p.rungs(sg*3.33, FD+.3, v-.05, -9.2, X, .42, .33, .11); p.rungs(sg*3.33, v+.1, UT, 3.6, X, .42, .33, .11); [p.door(sg*3.36, FD+.16, z, X, .76, 1.7) for z in (-8.0, 1.8, 10.6)]; [p.port(sg*3.36, FD+2.0, z, X, .17) for z in (-5.6, -3.4, -1.2, 4.0, 6.2, 8.4)]
        for z in (-10.6, 11.6): p.push(T(sg*3.3, FD+3.0, z) @ RY(sg*pi/2)); louvre(p, 1.7, 1.2, 8); p.pop()
        for z in (-2.6, 5.2) if sg > 0 else (-11.0, 11.4): p.locker(sg*3.75, FD, z, 1.6, 1.05, .55, sg*pi/2, 'grey')
    # the platform at its foot, outboard
    a, b = OI[0]-1.9, OI[-1]+1.9; o = [(3.2, a), (5.4, a), (5.9, a+.6), (5.9, b-.6), (5.4, b), (3.2, b)]; deck_plate(p, side(o, -1), OY, .12); screen(p, side(o[1:-1], -1), OY-.12, OY+1.2, every=.95); [oerlikon_seat(p, OX, OY, z) for z in OI]; [knee(p, (-3.3, z), (-5.8, z), OY-.12, .75, .06, True) for z in [lerp(a+.5, b-.5, i/9) for i in range(10)]]; [p.locker(-3.75, OY, (c+d)/2, 1.1, .95, .45, -pi/2, 'grey') for c, d in zip(OI, OI[1:])]
    # the bedspring on her fore lip, an aftermast at the other end
    zf = ZF+HL-1.4; p.lathe([(.9, 0), (.9, .8), (.5, 1.1), (.5, 1.5), (0, 1.5)], 0, UT-.1, zf, 'y', 28, 'grey'); cxam(p, 0, UT+1.4, zf); o = ring_of(0, zf, 1.6, n=24); deck_plate(p, o, UT+.62, .07, 'dark'); lines_on(p, o+[o[0]], UT+.62, every=1.1)
    za = ZF-HL+.9; pole(p, (0, UT-.5, za), (0, UT+9.4, za), table([(UT-.5, .16), (UT+9.4, .07)]), 12); p.tube([(-3.4, UT+5.4, za), (3.4, UT+5.4, za)], .06, 7, 'grey'); [p.rod((q*2.4, UT+5.4, za), (0, UT+6.8, za), .022, 5, 'grey') for q in (-1, 1)]; [stay(p, (q*2.3, UT+.3, za+2.4), (0, UT+7.6, za)) for q in (-1, 1)]
    p.pop()


def us_float(p):
    """A Carley float hung on a wall, standing on its end."""
    p.push(T(0, 0, .22) @ RX(pi/2)); us.raft_flat(p, 0, 0, 0, 1.4, 2.6, .18); p.pop(); [p.beam((q*.5, 1.24, 0), (q*.5, 1.24, .42), .06, .05, 'grey') for q in (-1, 1)]; p.beam((-.6, -1.32, .2), (.6, -1.32, .2), .08, .36, 'grey')


# ---- the stations at either end of her funnel ------------------------------------------------------------------------------------------------------------------------------
def after_control(out):
    """Before it, her flight control's round balcony; abaft it, her after control: two balconies one over the other, a windowed house on them, the pair of light guns on its roof."""
    B = IL(P('After_Control')); out.append(B)
    def balcony(z, d, v, R, back, wall=1.35, glass=False, n=18, knees=True):
        a = [(R*math.cos(t), z+d*R*math.sin(t)) for t in [pi*i/n for i in range(n+1)]]; a = a if d < 0 else a; o = [(R, z-d*back)]+a+[(-R, z-d*back)]; deck_plate(B, o, v, .12); s = o if d < 0 else o; s = [q for i, q in enumerate(s) if not i or math.dist(q, s[i-1]) > 1e-3]; s = s[::-1] if d < 0 else s; screen(B, s, v-.12, v+wall, every=.85)
        if knees: [knee(B, (2.4*math.cos(t), z+d*.8*math.sin(t)), ((R-.1)*math.cos(t), z+d*(R-.1)*math.sin(t)), v-.12, 1.7, .06, True) for t in (.35, .95, pi/2, pi-.95, pi-.35)]
        return s
    # forward: over the flight deck between her bridge and her funnel
    zf = ZF+HL-.5; B.prism([(2.4*math.cos(t), zf-.4+1.6*math.sin(t)) for t in [pi*i/12 for i in range(13)]], FD-.02, FD+12.4, 'grey', top=False, bottom=False); [B.port(0, FD+k, zf+1.2, 'z+', .17) for k in (2.0, 5.0)]
    s = balcony(zf, 1, FD+8.0, 3.6, 1.6); g = [(3.0*math.cos(t), zf+3.0*math.sin(t)) for t in [pi*i/18 for i in range(19)]]; B.wall([(q[0]*.97, q[1]) for q in s], FD+10.4, FD+11.3, .05); ln = Line([(q[0]*.97, q[1]) for q in s]); framed(B, ln, FD+9.4, .92, .7, mull=.11, visor=0, wipe=3); deck_plate(B, [(q[0], q[1]) for q in s], FD+11.36, .1); lines_on(B, [(q[0]*.97, q[1]) for q in s], FD+11.36, every=1.2); lookout(B, 1.6, FD+11.36, zf+2.2, .6); lookout(B, -1.6, FD+11.36, zf+2.2, -.6)
    # aft
    za = ZF-HL+.5; B.prism([(2.5*math.cos(t), za-1.9*math.sin(t)) for t in [pi*i/12 for i in range(13)]], FD+3.4, CT-.1, 'grey', top=False, bottom=False)
    balcony(za, -1, FD+7.6, 3.7, 1.8); s = balcony(za, -1, FD+11.3, 3.4, 1.8, wall=1.2); ln = Line([(q[0]*.96, q[1]) for q in s]); framed(B, ln, FD+12.52, .86, .7, mull=.11, visor=0, wipe=3); B.wall([(q[0]*.96, q[1]) for q in s], FD+13.4, CT-.1, .05); B.prism([(q[0]*.92, q[1]) for q in s], FD+12.4, CT-.12, 'black', top=False, bottom=False); deck_plate(B, [(q[0], q[1]) for q in s], CT, .12); screen(B, s, CT-.12, CT+1.15, every=.85); [oerlikon_seat(B, q*1.75, CT, -15.3) for q in (1, -1)]
    lookout(B, 2.6, FD+7.6, za-1.4, 2.0); lookout(B, -2.6, FD+7.6, za-1.4, -2.0); pelorus(B, 0, FD+7.6, za-3.0); [stair(B, (q*2.9, FD+7.6, za+1.2), (q*2.9, FD+11.3, za-.9), .54) for q in (1,)]; B.rungs(-1.6, FD+3.6, FD+7.6, za-1.5, 'z-', .42, .33, .11); [B.door(q*.0, FD+k, za-1.9, 'z-', .7, 1.6) for q, k in ((0, 7.72),)]
    # the bridge of planks from her flag bridge back to it
    v = FD+8.0; deck_plate(B, [(-.55, zf+3.4), (.55, zf+3.4), (.55, 29.6), (-.55, 29.6)], v-.35, .08, 'dark'); [lines_on(B, [(q*.52, zf+3.6), (q*.52, 29.4)], v-.35, every=1.4) for q in (1, -1)]; [B.beam((q*.5, v-.52, zf+3.0), (q*.5, v-.52, 29.8), .08, .22, 'grey') for q in (1, -1)]
    B.pop()


def rigging(out):
    w = P('Rigging'); out.append(w)
    for q in (-1, 1): wire(w, (XI+q*4.8, FD+27.4, ZC-3.4), (XI+q*3.2, UT+5.4, ZF-HL+.9), 1.0); wire(w, (XI+q*5.0, FD+27.4, ZC-3.4), (q*3.0+(0 if q > 0 else -2), GAL+1.2, 133.0) if False else (XI+q*2.6, FD+4.8, 62.0), .8)
    stay(w, (XI, FD+3.6, 53.0), (XI, FD+31.0, ZC-3.4))
