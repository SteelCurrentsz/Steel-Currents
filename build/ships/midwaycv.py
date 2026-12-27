"""Steel Currents: Naval Battles. USS Midway (CVB-41) as she was finished in September 1945: eighteen single 5-inch/54 in their own
gunhouses on tall barbettes along the shelves either side of her hangar, twenty-one quadruple Bofors, twenty-eight Oerlikons,
an armoured flight deck with a lift at either end of it and one out over her port side.

Her lines are worked up in metres (midwaycv_lines.py). Her decks, her galleries, her island and where every gun stands are off
the Navy's photographs of her in 1945 and 1946 (NH 105565 above all, her port side close to) and a detailed model of her cut
level by level. Metres: +z her bow, +x to port, her water-line at nought; her island is drawn about its own middle line."""
from usn_cv import *
import usn_decks as uv, usn_dome as ud
from usn_decks import nose
from midwaycv_lines import L, STATIONS, STERN, f_
M = mirror
P.port_seg = 12; P.door_seg = 2; tube_ = P.tube
P.tube = lambda s, pts, r, seg=8, *a, **k: tube_(s, pts, r, 4 if r <= .052 and seg == 5 else seg, *a, **k)

FD, UND, GAL, MAIN = 15.6, 14.95, 13.75, 7.54
XI, SX = -18.1, 20.35                                                 # her island's middle line, how far out her shelves and her side by the island stand
A1, A2, A3, RT = FD+4.3, FD+6.75, FD+8.95, FD+10.75                        # her island: flag bridge, navigating bridge, the open bridge, her pilothouse's roof
UT, TP = FD+17.4, FD+17.6                                              # the lip of her funnel, her tripod's platform

LIFTS = [(0, 8.0, 90.0, 106.0), (0, 8.0, -104.0, -88.0)]
SIDE_LIFT = (17.35, 27.2, -.5, 16.7)
EP = table([(-141.8, 13.9), (-126, 15.6), (-107, 17.3), (-44.4, 17.3), (-41, 19.3), (-35, 19.3), (-31.6, 17.3), (-5.6, 17.3), (-.6, 20.5), (-.51, 20.5), (-.5, 17.3), (16.7, 17.3), (16.71, 20.5), (16.8, 20.5), (22.4, 17.3), (54, 17.3), (57, 18.9), (62.6, 18.9), (66, 16.2), (74, 15.6), (105, 15.4), (120, 14.2), (141.5, 12.35)])
ES = table([(-141.8, 13.9), (-126, 15.6), (-107, 17.3), (-52, 17.3), (-49, 18.8), (-44, 18.8), (-41, 17.3), (-25.8, 17.3), (-25.79, 19.7), (-21, 20.35), (39.4, 20.35), (39.41, 17.3), (54, 17.3), (57, 18.9), (62.6, 18.9), (66, 16.2), (74, 15.6), (105, 15.4), (120, 14.2), (141.5, 12.35)])
AL = -137.4
WP = table([(-138, 9.9), (-130, 11.9), (-121, 13.3), (-112, 14.0), (-104, 14.6), (-.51, 14.9), (16.71, 14.9), (46, 14.9), (60, 14.6), (72, 13.7), (83.9, 13.6), (84, 14.33), (90, 13.75), (100, 12.05), (109, 10.8), (113, 10.2)])
WS = table([(-138, 9.9), (-130, 11.9), (-121, 13.3), (-112, 14.0), (-104, 14.6), (-25.3, 14.9), (-25.2, SX), (39.4, SX), (39.41, 14.9), (46, 14.9), (60, 14.6), (72, 13.7), (83.9, 13.6), (84, 14.33), (90, 13.75), (100, 12.05), (109, 10.8), (113, 10.2)])
C = Carrier(L, f_, FD, UND, GAL, MAIN, EP, ES, WP, WS, LIFTS, -141.8, 141.5); C.wz = (AL, 113)
fcs = L.sheer_at
# the shelves her guns stand on, out from her side at her hangar's deck
SHP = [[(-129.4, 13.2), (-123, 17.4), (-116, 19.5), (-108, SX), (-1.2, SX)], [(17.2, SX), (56, SX), (66, 19.6), (74, 18.3), (83.4, 14.9)]]
SHS = [[(-129.4, 13.2), (-123, 17.4), (-116, 19.5), (-108, SX), (-25.4, SX)], [(47.2, SX), (52, 19.7), (62, 18.7), (74, 17.6), (80, 15.7), (83.4, 14.9)]]

BZ, BR = 10.36, 1.58                                                     # the head of a 5-inch's barbette
F5P = [(18.95, z) for z in (49.6, 39.7, -18.6, -33.1, -43.2, -57.5, -67.6, -78.4, -91.8)]
F5S = [(16.4, 74.2), (17.4, 64.1), (18.3, 53.2)]+[(18.95, z) for z in (-33.1, -43.2, -57.5, -67.6, -78.4, -91.8)]
QF, QR = MAIN+.85, 2.6
QP = [(17.0, 74.4, 1.3), (17.8, 64.6, 1.45), (18.55, 55.4, 1.5), (18.7, 33.6, 1.57), (18.7, -4.6, 1.5), (18.7, -12.6, 1.57), (18.7, -24.6, 1.6), (18.7, -84.8, 1.57), (18.7, -103.6, 1.6), (18.5, -111.8, 1.7), (16.6, -121.6, 1.9)]
QS = [(17.75, 58.7, -1.45), (18.7, -103.6, -1.6), (18.5, -111.8, -1.7), (16.6, -121.6, -1.9)]
QI = [(-19.0, 46.0, 13.1, -.7), (-19.0, 38.6, FD+1.45, -.4)]
QE = [(sg*2.95, 143.3, 11.05, 0) for sg in (1, -1)]+[(sg*3.6, -143.9, QF, pi) for sg in (1, -1)]
BOW20 = [115.0+2.75*k for k in range(7)]; AFT20 = [-10.0+20/7*k for k in range(8)]; PAIRS = [(1, -36.6), (1, -39.6), (1, -61.0), (1, -64.0), (-1, -61.0), (-1, -64.0)]
SA = 11.9                                                                  # the gallery of light guns under her round-down aft


def five54m(b, g):
    """The single 5-inch/54 in its Mark 39 gunhouse: a tall box with its front laid back from half its height, its corners cut, its back rounded; the gun in its slot, the trainer's ports, the platform and its rail on either side."""
    ty, tz, H, W, F, B_ = 1.62, .35, 3.12, 1.72, 1.98, -2.35; hw, zn = .36, -.1
    b.lathe([(0, 0), (1.6, 0), (1.6, .07), (1.42, .1), (1.42, .3), (0, .3)], ax='y', seg=44, mat='grey'); b.bolts(28, 1.52, 0, .07, 0, r=.024)
    def half(y):
        c = max(0, y-1.45); f = F-c*.74-max(0, y-3.0)*.6; w = W-max(0, y-2.95)*.62-max(0, .34-y)*.5; a = B_+max(0, y-2.35)*.62; k = .34+max(0, y-1.45)*.05; q = [(hw, f), (w-k, f), (w, f-k*1.05)]
        return q+[(w, a+1.0)]+[(w-1.0+1.0*math.cos(t), a+1.0-1.0*math.sin(t)) for t in [pi/2*i/6 for i in range(1, 7)]]+[((w-1.0)*u, a) for u in (.5, .001)]
    lv = [.2, .34, .62, .94, .945, 1.45, 1.9, 2.35, 2.65, 2.95, 3.04, H]; S = ud.notched(b, half, .94, lv, hw, zn)
    b.prism([(hw-.01, zn), (hw-.01, half(H)[0][1]), (-hw+.01, half(H)[0][1]), (-hw+.01, zn)], H-.5, H-.06, 'grey')
    for y in (.36, 1.45): b.tube([(x*1.004, y, z*1.004) for x, z in half(y)+[(-x, z) for x, z in reversed(half(y)) if x > .01]], .022, 5, 'grey', closed=True)
    for q in (-1, 1):
        b.tube([(q*(hw+.02), r[0][1], half(r[0][1])[0][1]+.015) for r in S[3:]], .03, 6, 'grey')
        for y, w_, h_ in ((2.1, .42, .5), (1.12, .5, .4)):                                                      # the layers' ports, their shutters
            f = half(y)[0][1]; b.push(T(q*.98, y, f) @ RX(-math.atan(.74) if y > 1.45 else 0)); uf.lid(b, w_, h_, .045, ((q*.0+.1, .12), (-.1, .12)), 1); b.pop()
        with b.at(T(q*W, .5, -1.02) @ RY(q*pi/2)): b.door(0, 0, 0, 'z+', .64, 1.4)
        z0, z1 = -1.75, -.3; y = .46; o = [(q*(W+.62), z0), (q*(W+.62), z1), (q*W, z1), (q*W, z0)]; o = o if q > 0 else o[::-1]; deck_plate(b, o, y, .05, 'dark'); [b.rod((q*(W+.6), y+v, z0), (q*(W+.6), y+v, z1), .018, 5, 'rail') for v in (.5, 1.0)]
        for z in (z0, (z0+z1)/2, z1): b.rod((q*(W+.6), y, z), (q*(W+.6), y+1.0, z), .02, 5, 'rail')
        for z in (z0, z1): b.rod((q*(W+.6), y+1.0, z), (q*W, y+1.0, z), .018, 5, 'rail'); b.rod((q*(W+.55), y-.03, z), (q*(W-.02), y-.3, z), .03, 5, 'grey')
        b.beam((q*(W+.05), 1.72, .1), (q*(W+.05), 1.72, 1.25), .05, .05, 'grey'); b.rungs(q*(W), 1.75, H-.1, -1.65, 'x+' if q > 0 else 'x-', .4, .3, .1)
        b.push(T(q*.7, 1.35, B_+.02) @ RY(pi)); uf.lid(b, .62, .95, .05, ((q*.24, .3), (q*.24, -.3)), -q); b.pop()
    b.box(.5, .42, .5, -.9, H+.2, -.9, .06, 'grey'); b.cube(.3, .16, .02, -.9, H+.26, -.64, 'glass'); b.lathe([(.36, 0), (.36, .1), (.3, .14), (0, .15)], .7, H, -1.2, 'y', 20, 'grey'); b.lathe([(.1, 0), (.1, .34), (.17, .38), (.17, .5), (0, .54)], .2, H, -1.75, 'y', 12, 'grey'); b.tube([(-1.3, H-.02, -.2), (-1.3, H+.16, -.2), (1.3, H+.16, -.2), (1.3, H-.02, -.2)], .016, 5, 'rail')
    b.lathe([(.3, -.34), (.3, .34)], 0, ty, tz, 'x', 24, 'dark'); b.cube(.7, 2.0, .04, 0, 1.9, zn+.06, 'black')
    g.lathe([(r*.92, z) for r, z in ud.B54], 0, ty, tz, 'z', 24, 'gun'); g.box(.5, .62, 1.15, 0, ty+.02, tz+.35, .1, 'grey'); g.lathe([(.36, .75), (.34, 1.25), (.27, 1.55), (.22, 1.7)], 0, ty, tz, 'z', 22, 'dark')
    return ty, tz


KINDS = {'s54m': (five54m, 1), 'bof4': uf.KINDS['bof4'], 'oer1': uf.KINDS['oer1']}
SEATS = [('s54m', f'Five_P{i+1}', x, BZ, z, 0 if z > -50 else pi) for i, (x, z) in enumerate(F5P)]+[('s54m', f'Five_S{i+1}', -x, BZ, z, 0 if z > -50 else pi) for i, (x, z) in enumerate(F5S)]
for i, (x, z, v, a) in enumerate([(x, z, QF, a) for x, z, a in QP]+[(-x, z, QF, a) for x, z, a in QS]+QI+QE): SEATS.append(('bof4', f'Quad_{i+1}', x, v+PED+.05, z, a))
OG = 1.2; OW = 2.3
for sg in (1, -1): SEATS += [('oer1', f'Oerlikon_B{"PS"[sg < 0]}{i}', sg*(C.E(sg, z)+OW-OG), GAL+.04, z, sg*1.3) for i, z in enumerate(BOW20)]
SEATS += [('oer1', f'Oerlikon_A{i}', x, SA+.04, -142.0, pi) for i, x in enumerate(AFT20)]+[('oer1', f'Oerlikon_M{i}', sg*18.9, MAIN+.6, z, sg*1.57) for i, (sg, z) in enumerate(PAIRS)]
SHEET = {'main': ['s54m'], 'names': [f'P{i+1}' for i in range(9)]+[f'S{i+1}' for i in range(9)], 'train': 2.4, 'aa': [
    ('bof4', '40mm Bofors quad', 40, .24, 3600, 'quad', (-.26, 1.57), ['Twenty-one quads: along the shelves either side of her hangar, two before her island, two on her', 'stem and two on her stern.']),
    ('oer1', '20mm Oerlikon', 20, .1, 1800, 'oer', None, ['Twenty-eight single Oerlikons: seven a side under her flight deck forward, eight across her stern,', 'six between her five-inch.'])]}
FIT = dict(seed=11, dense=1.2, bridges=('Island', 'Bridge', 'Fire_Control'), no=())
VIEWS = {'prow': ((22, 9, 176), (0, 7, 142), 34), 'prowb': ((40, 2, 150), (0, 6, 138), 34), 'slit': ((26, 11, -62), (16, 8, -52), 40), 'gunt': ((38, 19, -30), (18, 12, -42), 30), 'sk': ((14, 40, 52), (XI, 34, 12), 34), 'bow': ((80, 38, 198), (0, 8, 84), 30), 'quarter': ((-90, 44, -212), (0, 8, -72), 30), 'port': ((290, 44, 0), (0, 10, 0), 52), 'stbd': ((-290, 32, 0), (0, 10, 0), 52), 'top': ((0, 340, 0), (0, 0, .01), 48),
         'island': ((-58, 40, 58), (XI, 24, 10), 38), 'islandp': ((16, 32, 56), (XI, 24, 12), 38), 'islanda': ((16, 32, -46), (XI, 24, 0), 38), 'islands': ((-62, 28, -26), (XI, 20, 6), 42), 'nav': ((-2, 25, 46), (XI, 23, 18), 34), 'top2': ((0, 48, 40), (XI, 38, 8), 36),
         'fcsl': ((34, 17, 172), (0, 11, 134), 40), 'fore': ((52, 18, 92), (16, 10, 62), 42), 'mid': ((62, 16, -14), (16, 10, 12), 46), 'sbay': ((-54, 16, -34), (-16, 10, -62), 46), 'stern': ((36, 14, -182), (0, 9, -134), 38), 'aft': ((54, 15, -92), (16, 9, -114), 42), 'pbay': ((52, 14, -30), (16, 10, -52), 44), 'gun': ((30, 13, -28), (18.7, 11, -38), 34)}


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=32); H.crease = 40; out.append(H); dk(top, lambda z: 'deck'); dk(low, lambda z: 'deck')
    underwater(out); sides(out); shelves(out); deck(out); forecastle(out); hangar(out); guns(out); galleries(out); fantail(out)
    beside(out); island(out); bridge(out); tripod(out); stack(out); after_island(out); rigging(out)
    return out, stand(out, SEATS, KINDS, crease_by={'s54m': 30})


# ---- below her water-line -------------------------------------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); bilge_keel(K, L, -34, 40, y=lambda z: -8.2, d=1.0)
    for sg in (1, -1):
        rudder(K, [(-9.4, -119.6), (-6.0, -119.1), (-2.4, -118.9)], [(-9.4, -124.6), (-5.4, -125.4), (-2.2, -125.6)], .78, x=sg*3.42) if 'x' in rudder.__code__.co_varnames[:rudder.__code__.co_argcount] else None
        R = []                                                                               # the skegs her inner shafts leave by
        for z, y0, y1, w in ((-72, -9.9, -8.6, .8), (-82, -9.7, -7.6, .75), (-92, -9.2, -6.6, .66), (-100, -8.8, -5.6, .55), (-106, -8.3, -4.6, .42), (-109.4, -7.8, -4.0, .3)): R.append([(sg*3.61+a, h, z) for a, h in ((w*.7, y0), (w, y0+.15), (w, y1), (-w, y1), (-w, y0+.15), (-w*.7, y0))])
        K.loft(R, 'hull'); K.tube([(sg*3.61, -7.05, -98), (sg*3.61, -7.14, -114.2)], .3, 16, 'hull'); K.tube([(sg*3.61, -7.1, -107), (sg*3.61, -7.12, -110), (sg*3.61, -7.13, -111.2)], .56, 18, 'hull')
        a, b = Vector((sg*8.0, -5.6, -76)), Vector((sg*8.68, -6.31, -108.4)); u = (b-a).normalized(); c = lambda z: a.lerp(b, (z-a.z)/(b.z-a.z)); K.tube([tuple(a), tuple(b)], .27, 16, 'hull'); K.tube([tuple(c(-76)+Vector((0, .7, 0))), tuple(c(-79)), tuple(c(-82)), tuple(c(-83.2))], .52, 18, 'hull')
        for z in (-106.0, -95.0):
            q = c(z); K.tube([tuple(q-u), tuple(q-u*.8), tuple(q+u*.8), tuple(q+u)], .5, 18, 'hull')
            for X in (6.4, 9.9): e = Vector((sg*X, 0, z+.2)); e.y = next((v for v in [q.y+.02*k for k in range(500)] if L.half(e.z, v) > X), q.y+3.2)+.25; foil(K, q, e, 1.1, .18)


# ---- on her side ------------------------------------------------------------------------------------------------------------------------------------
def sides(out):
    F = P('Hull_Fittings'); F.port_seg = 8; out.append(F); F.tube([(0, v, z+.02) for v, z in ((-7, 136.6), (-4, 137.1), (0, 137.9), (2, 139.0), (4, 140.8), (6, 143.2), (8, 145.8), (9.4, 147.0), (10.6, 147.45))], .08, 8, 'hull')
    e = lambda z: L.edge(z)
    for sg in (1, -1):
        F.tube([(sg*(e(z)+.012), L.sheer_at(z)+.012, z) for z in [lerp(84.3, 147.2, i/36) for i in range(37)]], .06, 6, 'grey')
        for k in range(26):
            z = 134-1.9*k
            if z > 86: side_port(F, L, sg, z, 9.0); k % 3 == 0 and side_port(F, L, sg, z-.8, 6.4)
        for k in range(56):
            z = 82-3.9*k
            if z > -134: side_port(F, L, sg, z, 4.6 if z > -118 else 5.6); k % 3 == 1 and side_port(F, L, sg, z+1.4, 2.4) if z > -108 else None
        for z in (128, 104, 70, 28, -20, -64, -100, -126):
            v = 1.0 if z > -100 else 3.0; h1 = (L.sheer_at(z)-.3) if z > 84 else 6.6
            while v < h1: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.11), v, z-.2), (sg*(x+.11), v, z+.2), (sg*(x-.02), v, z+.2)], .017, 4, 'rail'); v += .36
        for k in range(17): z = 72-11.4*k; F.tube([(sg*(L.half(z, 5.6)-.05), 5.6, z), (sg*(L.half(z, 5.5)+.1), 5.5, z), (sg*(L.half(z, 3.8)+.09), 3.8, z)], .06, 6, 'grey')
        for a, b, n in ((66, -96, 60),): F.tube([(sg*(L.half(z, 3.3)+.05), 3.3, z) for z in [lerp(a, b, i/n) for i in range(n+1)]], .055, 5, 'grey')              # the degaussing cable along her
        for a, b, v in ((48, 34, 5.2), (-50, -64, 5.2)): q = [(sg*(L.half(z, v)+.2), v, z) for z in [lerp(b, a, i/6) for i in range(7)]]; F.tube(q, .15, 10, 'wood'); [F.cube(.4, .1, .16, q[i][0]-sg*.05, v-.2, q[i][2], 'grey') for i in (1, 3, 5)]
        z0, z1 = 5.0, -7.0; x = lambda z: sg*(L.half(z, 5.6)+.45); F.stairs((x(z0), 4.6, z0), (x(z1), 5.7, z1), .85); [F.beam((sg*(L.half(q, 5.4)-.1), 4.45, q), (x(q)+sg*.42, 4.45, q), .12, .14, 'grey') for q in (-4, 0, 4)]
    anchor(F, L, 135.0, 8.4, 1.35)


# ---- the shelves her guns stand on, wide of her hull at her hangar's deck ------------------------------------------------------------------------------
def shelves(out):
    A = P('Gun_Shelves'); out.append(A)
    for sg, runs in ((1, SHP), (-1, SHS)):
        for r in runs:
            T_ = table(r); zs = sorted({z for z, _ in r} | {lerp(r[0][0], r[-1][0], i/40) for i in range(41)}); N = len(zs)
            inn = lambda z: (L.half(z, MAIN-.05) if z < 83.9 else 14.3)-1.1; low = lambda z: MAIN-.62-min(2.6, .55*max(0, T_(z)-L.half(z, 5.6))+.1)
            V = []
            for z in zs: X = T_(z); w = low(z); V += [(sg*inn(z), MAIN+.012, z), (sg*X, MAIN+.012, z), (sg*X, MAIN-.5, z), (sg*(L.half(z, w)-.05), w, z)]
            for k, mat in ((0, 'deck'), (1, 'grey'), (2, 'grey')): A.add([q for i in range(N) for q in V[4*i+k:4*i+k+2]], [((2*i, 2*i+1, 2*i+3, 2*i+2)[::-1] if sg > 0 else (2*i, 2*i+1, 2*i+3, 2*i+2)) for i in range(N-1)], mat)
            for i in (0, N-1): f = (0, 1, 2, 3) if (i == 0) == (sg > 0) else (3, 2, 1, 0); A.add(V[4*i:4*i+4], [f[::-1]], 'grey')
            A.tube([(sg*(T_(z)+.01), MAIN-.03, z) for z in zs], .06, 6, 'grey'); A.tube([(sg*(T_(z)+.01), MAIN-.5, z) for z in zs], .05, 5, 'grey')
            z = r[0][0]+1.2
            while z < r[-1][0]-1: X = T_(z); w = low(z); X-L.half(z, 5.6) > .8 and A.front([(sg*(X-.03), MAIN-.5), (sg*(X-.03), MAIN-.68), (sg*(L.half(z, w-.3)-.05), w-.35), (sg*(L.half(z, w)-.05), w)], .06, z, mat='grey'); z += 3.0
            # its rail, broken where a gun's tub or barbette stands at the edge
            stops = sorted([(z-2.5, z+2.5) for x, z, _ in (QP if sg > 0 else QS)]+[(z-1.6, z+1.6) for x, z in (F5P if sg > 0 else F5S)]+[(min(z for s, z in PAIRS if s == sg and a_ < z < b_)-1.6, max(z for s, z in PAIRS if s == sg and a_ < z < b_)+1.6) for a_, b_ in ((-42, -34), (-66, -59)) if any(s == sg and a_ < z < b_ for s, z in PAIRS)])
            a = r[0][0]+.2
            for lo, hi in stops+[(r[-1][0]-.2, 0)]:
                lo = min(lo, r[-1][0]-.2)
                if lo-a > .9: m = max(1, round((lo-a)/3)); lines_on(A, [(sg*(T_(z)-.08), z) for z in [lerp(a, lo, i/m) for i in range(m+1)]], MAIN, every=1.6)
                a = max(a, hi)


# ---- her flight deck ---------------------------------------------------------------------------------------------------------------------------------
IDK = (-25.79, 39.4)
def deck(out):
    b = (-126, -107, -52, -49, -44.4, -44, -41, -35, -31.6, -25.8, -25.79, -21, -5.6, -.6, -.51, -.5, 16.7, 16.71, 16.8, 22.4, 39.4, 39.41, 54, 57, 62.6, 66, 74, 105, 120)
    F, G = C.flight_deck(out, breaks=b, bents=[(z, None, .95) for z in (139.4, 135.6, 131.8, 128, 124.2, 120.4, 116.6)], stringers=((113.2, 140.6),))
    C.roll(F, 141.5, 142.7, .6, 12.4, 12.2); C.roll(F, -141.8, -144.0, 1.5, 13.95, 13.6, n=12); C.brackets(G, 1, -136, 112, skip=lambda z: -1.4 < z < 17.6); C.brackets(G, -1, -136, 112, skip=lambda z: IDK[0]-1 < z < IDK[1]+1)
    for z in SIDE_LIFT[2:4]: F.slab(17.3, 20.5, UND-.12, FD-.004, z-.05, z+.05, 'grey')
    for x, z in ((-20.0, 0),): pass
    F.slab(-20.35, -17.3, UND-.12, FD-.004, 39.36, 39.44, 'grey'); F.slab(-19.7, -17.3, UND-.12, FD-.004, -25.84, -25.76, 'grey')
    for z in (66.0, 80.0): F.slab(-10, 10, FD-.01, FD+.012, z-.3, z+.3, 'dark')                                  # her palisades, lowered
    for x in (-5.2, 5.2): F.slab(x-.09, x+.09, FD-.01, FD+.012, 84 if False else 107.5, 140.6, 'dark')               # her catapults' tracks


# ---- her forecastle, open under her flight deck ----------------------------------------------------------------------------------------------------------
def forecastle(out):
    F = P('Forecastle'); out.append(F); C.ground_tackle(F, fcs, (1.7, 134.6), (2.1, 127.2)); z = 113.0
    for sg in (1, -1):
        for q in (138.4, 131.6, 124.6, 118.0): x = sg*(L.edge(q)-.55); F.tube([(x, fcs(q), q), (x, UND-.95, q)], .2, 16, 'grey'); F.lathe([(.37, 0), (.37, .05), (.22, .3)], x, fcs(q), q, 'y', 16, 'grey'); F.front([(x, UND-.95), (x-sg*1.3, UND-.95), (x, UND-2.2)], .08, q, mat='grey')
        for q in (133, 126.4, 119.6): bitt(F, sg*(L.edge(q)-1.15), fcs(q), q, sg*.2, .18, .64, .92)
        for q in (136.2, 129.0, 122.0): chock(F, sg*(L.edge(q)-.26), fcs(q), q, sg*.2, 1.1, .44)
        ready_box(F, sg*4.6, fcs(122), 122.6, 1.2, .85, .5, sg*pi/2); mushroom(F, sg*4.4, fcs(130), 130.0, .38, 1.0); mushroom(F, sg*5.8, fcs(116), 115.6, .42, 1.1); hatch(F, sg*4.8, fcs(118), 118.6, .95, 1.25); hosereel(F, sg*7.0, fcs(114.6), 114.4, 0, .42, .6); F.lathe([(.45, 0), (.45, .8), (.36, .95), (.36, 1.15), (.45, 1.3), (0, 1.32)], sg*3.4, fcs(120), 116.4, 'y', 22, 'grey')
        lines_on(F, [(sg*(L.edge(q)-.12), q) for q in (113.4, 117, 121, 125, 129, 133, 136.6, 139.6)], lambda x, z: fcs(z)-.01, every=1.7)
        zs = [84.05, 90, 95, 100, 104.5, 109, 113]; C.hangar_wall(F, F, sg, zs, 10.6, UND, rows=(1.6, 3.2), doors=(87.4, 99.0, 110.4), floats=(), seed=sg+2)
        # the break of her side down to her hangar deck
        x1 = L.edge(84.2); F.add([(0, MAIN, 83.98), (sg*(x1-.04), MAIN, 83.98), (sg*(x1-.04), 10.62, 83.98), (0, 10.62, 83.98)], [(0, 1, 2, 3)[::-1] if sg > 0 else (0, 1, 2, 3)], 'grey')
        F.slab(sg*13.5, sg*14.33, 10.6, UND, 83.96, 84.06, 'grey'); F.door(sg*14.0, MAIN+.14, 83.96, 'z-', .7, 1.6)
    F.slab(-10.2, 10.2, fcs(z)-.02, UND, z-.06, z, 'grey')
    for x in (-8.2, -3.1, 3.1, 8.2): F.door(x, fcs(z)+.18, z, 'z+', .74, 1.65)
    for x in (-9.4, -5.6, 0, 5.6, 9.4): F.port(x, fcs(z)+1.7, z, 'z+', .18); F.port(x, fcs(z)+3.4, z, 'z+', .18)
    for x in (-7, 1.4, 7): F.push(T(x, fcs(z)+3.3, z)); louvre(F, 1.4, .8, 6); F.pop()
    # the bridge under the fore end of her deck, between the two galleries
    o = [(-11.6, 137.4), (-11.6, 139.4), (11.6, 139.4), (11.6, 137.4)]; v = 13.05; deck_plate(F, o, v, .1, 'dark'); [lines_on(F, [(-11.5, q), (11.5, q)], v, every=1.6) for q in (137.5, 139.3)]; [F.rod((x, v, 138.4), (x, UND-.9, 138.4), .07, 7, 'grey') for x in (-9, -4.5, 0, 4.5, 9)]
    # the two quads side by side in her prow, the control tub between and before them
    for sg in (1, -1): wing_quad(F, sg*2.95, 143.3, 11.05, 2.62, (-pi/2, .8), n=10, h=1.4); F.lathe([(2.55, -.4), (2.55, -.1)], sg*2.95, 11.05, 143.3, 'y', 40, 'grey')
    director_pit(F, 0, 12.4, 140.2, fcs(140), .7, .95, 0); F.tube([(0, fcs(146), 146.9), (0, fcs(146)+3.0, 147.4)], .045, 8, 'grey'); lines_on(F, [(sg_*(L.edge(q)-.1), q) for sg_, q in ((1, 145.6), (1, 146.6), (1, 147.1), (-1, 147.1), (-1, 146.6), (-1, 145.6))], lambda x, z: fcs(z)-.01, every=1.2)


# ---- her hangar's sides ------------------------------------------------------------------------------------------------------------------------------
CUR = {1: [(26.6, 32.0, 0), (43.0, 47.4, .5), (57.8, 62.0, 0), (-10.4, -6.4, .6), (-17.0, -14.6+.6, 0), (-30.6, -26.8, .4), (-53.6, -47.0, 0), (-74.6, -71.2, .5), (-99.6, -95.0, 0)], -1: [(47.0, 50.6, 0), (56.2, 61.4, .5), (-40.0, -36.4, .5), (-53.6, -47.0, 0), (-74.6, -71.2, .6), (-99.6, -95.0, 0)]}
def hangar(out):
    A = P('Hangar_Walls'); out.append(A); B = P('Hangar_Fittings'); out.append(B); lo = MAIN-.02
    for sg in (1, -1):
        for a, b, up in CUR[sg]: C.curtain(A, sg, a, b, MAIN+.35, MAIN+4.7, up)
        busy = [(a, b) for a, b, _ in CUR[sg]]; aft = [AL, -130, -121, -112, -104, -80, -60, -40]
        if sg > 0:
            C.hangar_wall(A, B, 1, aft+[-20, -.6], lo, UND, busy, doors=(-134, -118.6, -106.8, -88.6, -63.0, -36.0, -21.6, -2.6), floats=(-126.0, -70.0, -45.0), seed=1, rows=(1.7, 5.4))
            C.hangar_wall(A, B, 1, [16.8, 30, 46, 60, 72, 83.9], lo, UND, busy, doors=(23.4, 36.6, 52.6, 69.0, 80.6), floats=(76.6,), seed=3, rows=(1.7, 5.4)); x = 14.9
            A.slab(x-.6, x-.5, MAIN, UND-1.6, -.6, 16.8, 'black'); A.slab(x-.08, x-.02, UND-1.6, UND, -.6, 16.8, 'grey'); [A.slab(x-.4, x+.04, MAIN, UND, z-.2, z+.2, 'grey') for z in (-.4, 16.6)]; A.slab(x-.16, x+.16, UND-1.72, UND-1.5, -.6, 16.8, 'grey')        # the door of her side lift, run open
            for i in range(11): v = lerp(MAIN+4.0, UND-1.8, i/10); A.beam((x-.36, v, -.3), (x-.36, v, 16.5), .07, .2, 'grey')
        else:
            C.hangar_wall(A, B, -1, aft+[-25.35], lo, UND, busy, doors=(-134, -118.6, -106.8, -88.6, -63.0, -33.4, -28.0), floats=(-126.0, -70.0, -45.0), seed=5, rows=(1.7, 5.4)); C.hangar_wall(A, B, -1, [39.5, 46, 60, 72, 83.9], lo, UND, busy, doors=(53.8, 69.0, 80.6), floats=(65.4,), seed=4, rows=(1.7, 5.4))
        # the slanting trunks and ducts up her side between the guns
        for z in ((-47.0+1.2, -60.4, -81.6, 36.4) if sg > 0 else (-44.6, -60.4, -81.6)):
            w = C.W(sg, z); A.push(T(0, 0, z)); R = [[(sg*(w-.1+q), v, e) for q, e in ((0, -.55), (d, -.55), (d, .55), (0, .55))] for v, d in ((MAIN+.02, .55), (MAIN+3.4, .55), (MAIN+5.6, 1.7), (UND-.05, 1.7))]; A.loft(R if sg > 0 else [r[::-1] for r in R], 'grey'); A.pop()
        for z in (28.4 if sg > 0 else 50.6+1.8, -29.2, -55.6, -76.6, -101.2): x = C.W(sg, z)+.5; B.slab(sg*(x-.42), sg*(x+.42), MAIN, UND-.05, z-.38, z+.38, 'grey'); B.rungs(sg*(x+.42), MAIN+.3, GAL-.1, z, 'x+' if sg > 0 else 'x-', .42, .33, .11)      # the great posts of her deck
        for z in (-21.0, -65.6, -86.4, -94.0, 70.2): z > 0 or C.W(sg, z) < 16 and B.locker(sg*(C.W(sg, z)+.36), MAIN, z, 1.6, 1.0, .55, sg*pi/2, 'grey')
        for z in (-46.6, -69.6, -90.0, 78.0): hosereel(B, sg*(C.W(sg, z)+.5), MAIN, z, sg*pi/2, .42, .6)
    A.slab(-9.95, 9.95, lo, UND, AL-.06, AL, 'grey')


# ---- the plating of her side under her island, the guns along her shelves -----------------------------------------------------------------------------
def guns(out):
    A = P('Gun_Tubs'); out.append(A)
    for sg, l5, lq in ((1, F5P, QP), (-1, F5S, QS)):
        for x, z in l5:
            A.lathe([(BR, MAIN-.02), (BR, BZ-.1), (BR+.08, BZ-.06), (BR+.08, BZ), (0, BZ)], sg*x, 0, z, 'y', 44, 'grey'); [A.tube([(sg*x+(BR+.01)*math.sin(t), v, z+(BR+.01)*math.cos(t)) for t in [2*pi*k/40 for k in range(40)]], .05, 5, 'grey', closed=True) for v in (MAIN+.8, MAIN+1.6, MAIN+2.4)]
            for k in range(20): t = 2*pi*k/20; A.push(T(sg*x, 0, z) @ RY(t)); strap(A, .07, .05, 0, BZ-.3, BR-.004, .03); A.pop()
            A.push(T(sg*x, MAIN+.14, z) @ RY(-sg*pi/2)); A.door(0, 0, BR-.03, 'z+', .62, 1.5); A.pop(); A.tube([(sg*(x-BR-.1), MAIN+.1, z+.7), (sg*(x-BR-.1), BZ-.3, z+.7), (sg*(x-BR+.2), BZ+.02, z+.7)], .06, 7, 'grey')
        for x, z, _ in lq: wing_quad(A, sg*x, z, QF, QR, (pi if sg > 0 else 0, .8), n=10, h=1.35); A.lathe([(QR-.08, MAIN-QF-.02), (QR-.08, -.1)], sg*x, QF, z, 'y', 44, 'grey')
        for z in {round(q[1]-7.0, 1) if False else None for q in ()}: pass
        # the light directors on their stalks beside the tubs
        for z, h in (((69.6, 2.5), (59.9, 2.5), (29.6, 2.5), (-8.6, 2.5), (-28.9, 2.9), (-72.9, 2.9), (-96.8, 2.6), (-107.7, 2.6), (-116.8, 2.6)) if sg > 0 else ((69.4, 2.5), (-28.4, 2.9), (-72.9, 2.9), (-84.8, 2.6), (-96.8, 2.6), (-107.7, 2.6), (-116.8, 2.6))):
            x = {True: 18.9}.get(-110 < z < 58, 17.4 if z > 0 else 17.8); x = 17.0 if z > 68 else x; director_pit(A, sg*x, MAIN+h, z, MAIN, .52, .92, sg*1.4, .95)
    # the light guns in pairs between her five-inch
    for s, zz in ((1, (-36.6, -39.6)), (1, (-61.0, -64.0)), (-1, (-61.0, -64.0))):
        a, b = min(zz)-1.6, max(zz)+1.6; v = MAIN+.56; o = [(17.3, a), (20.0, a), (20.0, b), (17.3, b)]; deck_plate(A, side(o, s), v, .1); A.prism(side([(17.4, a+.1), (19.95, a+.1), (19.95, b-.1), (17.4, b-.1)], s), MAIN-.02, v-.08, 'grey', top=False, bottom=False); screen(A, side(o, s), v-.1, v+1.15, every=.95); [oerlikon_seat(A, s*18.9, v, z) for z in zz]
    # two of her Mark 37s stand on this deck: to port forward of her side lift, and out from her port quarter
    for x, z, y0 in ((18.4, 25.4, MAIN), (15.3, -134.6, 6.9)):
        tube_house(A, z, y0, MAIN+4.0, 1.62, rings=(MAIN+.7, MAIN+2.4), door=None, rungs=None, x=x); uf.mk37f(A, x, MAIN+4.0, z, 4, 0)
        if z < 0: A.lathe([(.3, -3.2), (1.0, -2.0), (1.62, 0)], x, y0, z, 'y', 40, 'grey'); [A.front([(L.half(z+e, 7.0)-.1, 7.5), (x-1.0, 7.5), (x-1.0, 6.4), (L.half(z+e, 5.0)-.1, 5.0)], .1, z+e, mat='grey') for e in (-.9, 0, .9)]; deck_plate(A, [(10.6, z-1.3), (x-1.3, z-1.3), (x-1.3, z+1.3), (11.0, z+1.3)], MAIN, .1); [lines_on(A, [(11.7, z+e), (x-1.5, z+e)], MAIN, every=1.1) for e in (-1.25, 1.25)]
    # her edge lift's rails and girders
    C.edge_lift(A, 1, *SIDE_LIFT)
    # her whaleboat to port aft, another to starboard, in their griping spars
    for sg in (1, -1): z = -129.0; x = C.W(sg, z)+1.7; A.whaleboat(sg*x, MAIN+3.3, z, yaw=0, cover=True, gripes=(-2.3, 2.3)); [(A.tube([(sg*(C.W(sg, z+e)-.05), MAIN+5.9, z+e), (sg*x, MAIN+6.15, z+e), (sg*(x+.05), MAIN+5.9, z+e)], .1, 8, 'grey'), A.rod((sg*x, MAIN+5.9, z+e), (sg*x, MAIN+4.1, z+e), .03, 5, 'rail')) for e in (-2.9, 2.9)]


# ---- her galleries, under the edge of her flight deck, a plated bulwark round them -------------------------------------------------------------------------
def galleries(out):
    A = P('Galleries'); out.append(A)
    for sg in (1, -1):
        C.light_row(A, sg, BOW20, OW, r=OG)
        runs = [(-136.6, -1.4), (17.6, 112.6)] if sg > 0 else [(-136.6, -26.4), (40.2, 112.6)]; W = .8
        for a, b in runs:
            brk_ = sorted({a, b, *[z for z in (-126, -107, -52, -49, -44.4, -44, -41, -35, -31.6, 22.4, 54, 57, 62.6, 66, 74, 105) if a < z < b]}); zs = []
            for p_, q in zip(brk_, brk_[1:]): n = max(1, round((q-p_)/4)); zs += [lerp(p_, q, i/n) for i in range(n)]
            zs.append(b); I = [(sg*(C.E(sg, z)-.35), z) for z in zs]; O = [(sg*(C.E(sg, z)+W), z) for z in zs]
            for i in range(len(zs)-1): deck_plate(A, [I[i], O[i], O[i+1], I[i+1]], GAL, .08, 'dark', edge=False)
            q = [I[0]]+O+[I[-1]]; screen(A, [(x, z) for x, z in (q if sg > 0 else q[::-1])], GAL-.1, GAL+1.05, every=1.25)
            z = a+1.0
            while z < b-.5:
                w, e = C.W(sg, z), C.E(sg, z)+W
                if 0 < e-w < 7 and not (sg > 0 and -1 < z < 17): A.front([(sg*(w-.04), GAL-.08), (sg*(e-.05), GAL-.08), (sg*(e-.05), GAL-.2), (sg*(w-.04), GAL-min(2.2, .5+(e-w)*.55))], .06, z, mat='grey')
                z += 3.0
            z = a+3; k = int(a) % 7
            while z < b-3:
                x = C.E(sg, z); j = k % 7; near = any(abs(z-q) < 4.0 for _, q in (F5P if sg > 0 else F5S)); j = 2 if near and j in (0, 3, 5) else j
                if j in (0, 3): netbasket(A, sg*(x+W+.42), GAL-.25, z, 2.7, .66, .95, 0)
                elif j == 1: A.stairs((sg*(x+.42), GAL, z-1.0), (sg*(x+.42), FD-.12, z+.7), .58)
                elif j == 4: hosereel(A, sg*(x+.3), GAL, z, sg*pi/2, .4, .55)
                elif j == 5: A.push(T(sg*(x+W+.3), GAL+.35, z) @ RZ(-sg*pi/2)); us.raft_flat(A, 0, 0, 0, 1.35, 2.5, .17); A.pop()
                elif j == 2: A.locker(sg*(x-.05), GAL, z, 1.0, .9, .42, sg*pi/2, 'grey')
                k += 1; z += 3.4
        for z in ((84.4, -112.4) if sg > 0 else (68.6, -48.2, -112.4)): x = sg*(C.E(sg, z)+W+.9); director_pit(A, x, GAL+.4, z, GAL-.9, .4, .92, sg*1.4, .95); A.lathe([(.1, -1.3), (.4, -.6), (.4, 0)], x, GAL-.4, z, 'y', 20, 'grey')
    # the landing officer's platform to port aft with its screen
    x, z = C.E(1, -124)+W+.05, -124.0; A.slab(x-1.2, x+1.4, FD-.42, FD-.34, z-1.0, z+1.0, 'dark'); [A.rod((x+1.3, FD-.4, z+e), (x, GAL+.1, z+e), .05, 6, 'grey') for e in (-.9, .9)]; [A.rod((x+e, FD-.34, z+1.0), (x+e, FD+1.5, z+1.0), .02, 5, 'grey') for e in (-.9, .2, 1.3)]; A.slab(x-1.0, x+1.3, FD-.2, FD+1.5, z+.985, z+1.0, 'canvas')
    # her radio masts, folded up from her deck's edge
    B = P('Radio_Masts'); out.append(B); H = {}
    for sg, z in ((-1, 86.4), (-1, 50.0), (-1, -52.4), (-1, -86.4), (1, 104.6), (1, -52.0)): H[sg, z] = C.mast(B, sg, C.E(sg, z)+2.0, z, FD-1.9, h=14.6)
    C.aerials(B, H[-1, 86.4], H[-1, 50.0], 1.0); C.aerials(B, H[-1, -52.4], H[-1, -86.4], 1.4)


# ---- her fantail, the gallery of light guns over it ---------------------------------------------------------------------------------------------------------
def fantail(out):
    F = P('Fantail'); out.append(F); z = AL-.06; y0 = MAIN
    F.slab(-4.6, 4.6, MAIN+.02, MAIN+3.6, z-.03, z-.01, 'black'); [F.beam(p, q, .18, .16, 'grey') for p, q in (((-4.7, MAIN, z-.04), (-4.7, MAIN+3.7, z-.04)), ((4.7, MAIN, z-.04), (4.7, MAIN+3.7, z-.04)), ((-4.8, MAIN+3.7, z-.04), (4.8, MAIN+3.7, z-.04)))]                 # the engine shop's open end
    for x in (-8.4, -6.2, 6.2, 8.4): F.door(x, y0+.16, z, 'z-', .76, 1.7); F.port(x+1.0 if x < 0 else x-1.0, y0+1.8, z, 'z-', .18)
    a = -140.2; o = [(-11.6, AL-.1), (-11.6, -143.2), (11.6, -143.2), (11.6, AL-.1)]; deck_plate(F, o, SA, .12); screen(F, [(11.6, AL-.8), (11.6, -143.2), (-11.6, -143.2), (-11.6, AL-.8)], SA-.12, SA+1.2, every=.95); [oerlikon_seat(F, x, SA, -142.0) for x in AFT20]
    for x in (-10.6, -7.6, -4.6, -1.5, 1.5, 4.6, 7.6, 10.6): F.side([(AL-.05, SA-.1), (-143.1, SA-.1), (-143.1, SA-.32), (AL-.05, SA-1.9)], .08, x, mat='grey'); F.port(min(9.4, max(-9.4, x)), SA+1.7, z, 'z-', .17)
    [F.locker(x, SA, AL-.5, 1.2, .95, .45, pi, 'grey') for x in (-8.4, -2.8, 2.8, 8.4)]; [F.stairs((q*9.6, MAIN, -141.6+.6), (q*9.6, SA, -138.6+.4), .6) for q in (1, -1)]
    for sg in (1, -1):
        for x in (12.4,): F.tube([(sg*x, SA, -141.0), (sg*x, UND-.2, -141.0)], .001, 4, 'grey') if False else None
        F.tube([(sg*11.3, SA+.02, -142.6), (sg*11.3, UND-.1, -141.4)], .12, 10, 'grey'); F.tube([(sg*(L.edge(-139.6)-.5), MAIN, -139.6), (sg*(L.edge(-139.6)-.5), SA-.1, -139.6)], .18, 14, 'grey')
        wing_quad(F, sg*3.6, -143.9, QF, 2.62, (pi/2, .8), n=10, h=1.4); F.lathe([(2.52, MAIN-QF-.02), (2.52, -.1)], sg*3.6, QF, -143.9, 'y', 44, 'grey')
        bitt(F, sg*8.4, MAIN, -141.6, sg*-.7, .18, .64, .92); chock(F, sg*(L.edge(-140)-.26), MAIN, -140.0, sg*-.4, 1.1, .44); chock(F, sg*(L.edge(-144.6)-.26), MAIN, -144.6, sg*-1.1, 1.0, .42); mushroom(F, sg*6.8, MAIN, -140.0, .4, 1.0); ready_box(F, sg*2.6, MAIN, -140.2, 1.3, .9, .55, 0)
    q = [(L.edge(z_)-.13, z_) for z_ in (-129.6, -133, -136.4, -139.4, -142, -144, -145.6, -146.6)]; [lines_on(F, [(s*a_, b_) for a_, b_ in q]+[(s*1.6, -147.15)], MAIN, every=1.6) for s in (1, -1)]; director_pit(F, 0, MAIN+2.3, -141.0, MAIN, .7, .95, pi)


# ---- to starboard, by her island ---------------------------------------------------------------------------------------------------------------------------
def IL(p): p.push(T(XI, 0, 0)); return p
def beside(out):
    A = P('Island_Side'); out.append(A); X = SX; zs = [-25.3, -21, -14, -6, 2, 10, 18, 26, 33, 39.4]
    # her side carried up plain from her shelf to her flight deck
    o = [(-(X-.0), z) for z in zs]; A.wall(o[::-1], MAIN-.02, UND+.02, .06); [A.tube([(-X-.02, v, z) for z in zs], .045, 5, 'grey') for v in (MAIN+.06, MAIN+2.4, MAIN+4.8, UND-.1)]
    low = lambda z: 5.3; V = [q for z in zs+[43.0, 47.2] for q in ((-X, MAIN+.0, z), (-(L.half(z, 5.3)-.05), 5.3, z))]; A.add(V, [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(len(zs)+1)], 'grey')
    A.slab(-X, -14.8, MAIN-.02, UND, -25.36, -25.3, 'grey'); A.door(-17.6, MAIN+.14, -25.36, 'z-', .76, 1.7); A.port(-19.2, MAIN+1.8, -25.36, 'z-', .18); A.port(-19.2, MAIN+5, -25.36, 'z-', .18)
    A.slab(-X, -14.8, MAIN-.02, UND, 39.4, 39.46, 'grey')
    # and the lower house forward of it, a quad in its tub on its roof
    A.prism([(-14.9, 39.4), (-X, 39.4), (-X, 47.2), (-14.9, 47.2)][::-1], MAIN-.02, 12.5, 'grey', bottom=False); A.prism([(-14.9, 39.4), (-X, 39.4), (-X, 47.2), (-14.9, 47.2)][::-1], 12.48, 12.51, 'deck', bottom=False); A.door(-17.6, MAIN+.14, 47.2, 'z+', .76, 1.7); [A.port(-19.4, MAIN+k, 47.2, 'z+', .18) for k in (1.8, 4.0)]; A.port(-15.9, MAIN+4.0, 47.2, 'z+', .18)
    A.prism([(-14.9, MAIN-2.2), ][:0] or [(-14.8, 39.5), (-X+.0, 39.5), (-X+.0, 47.1), (-14.8, 47.1)][::-1], MAIN-.3, MAIN, 'grey')
    for x, z, v, a in QI:
        hi = v > FD; wing_quad(A, x, z, v, 2.66, (.0, .8), n=10, h=1.45); A.lathe([(2.55, (FD if hi else 12.5)-v-.02), (2.55, -.1)], x, v, z, 'y', 44, 'grey')
        if hi: A.lathe([(1.2, -3.2), (2.55, FD-v-.0)], x, v, z, 'y', 44, 'grey')
    lines_on(A, [(-X+.1, 39.7), (-X+.1, 43.2)], 12.5, every=1.2)
    P_ = P('Side_Stowage'); out.append(P_); P_.port_seg = 8
    for i, z in enumerate([-23.6+2.05*k for k in range(31)]):
        for v in (MAIN+1.7, MAIN+4.0): (i % 3 != 1) and P_.port(-X-.03, v, z, 'x-', .18)
    def ledge(v, a, b, w=1.25):
        deck_plate(P_, [(-X+.1, a), (-X-w, a), (-X-w, b), (-X+.1, b)][::-1], v, .08, 'dark'); lines_on(P_, [(-X-w+.05, a), (-X-w+.05, b)], v, every=1.7); k = round((b-a)/2.6); [P_.front([(-X+.04, v-.08), (-X-w+.05, v-.08), (-X-w+.05, v-.22), (-X+.04, v-.95)], .06, lerp(a+.3, b-.3, i/k), mat='grey') for i in range(k+1)]
    ledge(12.55, -23.4, 34.6); ledge(9.7, -18.0, 26.0, .9)
    for z in [-21.4+2.9*k for k in range(19)]:                                                                          # her floats slung in a row along it, the nets in theirs below
        if abs(z-12.2) > 1.2: P_.push(T(-X-1.62, 12.95, z) @ RZ(pi/2-.18)); us.raft_flat(P_, 0, 0, 0, 1.5, 2.55, .2); P_.pop()
    for z in [-16.4+2.95*k for k in range(15)]: netbasket(P_, -X-1.32, 9.55, z, 2.75, .66, .85, 0)
    P_.stairs((-X-.65, 9.7, 24.6), (-X-.65, 12.55, 21.6), .6); P_.stairs((-X-.65, 12.55, 32.0), (-X-.65, FD-.05, 28.8), .6)
    # along her deck's edge
    IL(P_)
    for a, b in ((-25.0, -21.8), (-13.0, 34.4)): lines_on(P_, [(-2.15, a), (-2.15, b)], FD, every=1.6)
    P_.pop()
    for z in (29.4+7.6, -24.2): netbasket(P_, -X-.4, FD-.5, z, 2.7, .66, .75, 0)
    x, z = -14.6, -27.0; P_.box(1.3, .7, 2.1, x, FD+.62, z, .08, 'yellow'); [P_.cyl(.32, .24, x+q*.62, FD+.32, z+w*.66, 'x', 14, .03, 'dark') for q in (-1, 1) for w in (-1, 1)]
    # her two Mark 37s here, before her island and abaft it, on their tubes; a light director before the first
    B = P('Directors'); out.append(B)
    for z, r in ((30.6, 0), (-18.4, pi)): tube_house(B, z, FD-.02, FD+4.3, 1.62, rings=(FD+.08, FD+1.6, FD+3.2), door=None, rungs=None, x=XI); B.push(T(XI, FD+4.3, z) @ RY(r)); uf.mk37f(B, 0, 0, 0, 4, 1); B.pop(); B.push(T(XI, FD+.14, z) @ RY(pi/2)); B.door(0, 0, 1.6, 'z+', .66, 1.6); B.pop(); B.push(T(XI, 0, z) @ RY(-pi/2)); B.rungs(0, FD+.3, FD+4.3, 1.62, 'z+', .42, .33, .11); B.pop()
    director_pit(B, XI+.3, FD+2.4, 34.4, FD, .6, .98, 0)


# ---- her island ------------------------------------------------------------------------------------------------------------------------------------------
HW = 1.9
H1 = [(HW-.05, -14.0), (HW, -13.9), (HW, 22.4), (HW-.4, 22.9)]
def island(out):
    """Her island's foot, a long narrow house plated up plain from her flight deck: its doors and scuttles, the squadrons' board, the banks of louvres, the pipes and trunks that run up it."""
    B = IL(P('Island')); out.append(B); B.prism(M(H1), FD-.02, A1-.02, 'grey', top=False, bottom=False); B.prism(M(H1), A1-.04, A1-.02, 'deck', bottom=False)
    W = Wall(B, H1[1:3], FD, A1-.13, taken=((14.0, 3.6),)); W.door(W.z(-11.4), W.z(-4.4), W.z(2.6), W.z(9.4), W.z(20.2)); W.put(14.0, FD+3.2, louvre, 3.2, .8, 6, w=3.4, sides=(1,)); W.fill(951, ('hose', 'jbox', 'pipes', 'stow', 'buoy', 'pipes3', 'lamp'), .5, .75); W.ports(1.8, 2.6); W.ports(3.3, 2.3); W.plates(1.9, (FD+2.2,))
    for z0, f in ((22.9, 1), (-14.0, -1)):
        B.push(T(0, 0, z0) @ RY(0 if f > 0 else pi)); B.door(-.6, FD+.15, 0, 'z+', .7, 1.6); B.port(.7, FD+1.8, 0, 'z+', .17); [B.port(x, FD+3.3, 0, 'z+', .17) for x in (-.8, .7)]; B.pop()
    # to port on it: the squadrons' board behind its glass, the crash crew's gear, a clock over a door
    B.box(.14, 1.3, 2.6, HW+.06, FD+2.5, 14.0, .04, 'dark'); B.cube(.02, 1.1, 2.4, HW+.15, FD+2.5, 14.0, 'glass')
    for z in (-7.6, 5.4, 17.4): B.locker(HW+.3, FD, z, 1.5, 1.05, .55, pi/2, 'grey')
    for sg, z, r, y1 in ((1, -12.4, .09, A1), (1, -1.0, .1, A2), (1, -.5, .07, A2), (-1, -2.4, .13, A2), (-1, -1.8, .08, A2), (-1, 21.4, .07, A1), (1, 21.7, .08, A1)): x = sg*(HW+r+.06); B.tube([(x, FD+.1, z), (x, y1-.15, z)], r, 9, 'grey'); [B.cube(r*2+.12, .06, r*2+.12, x, FD+k, z, 'grey') for k in (.9, 2.2, 3.5)]
    # three rafts leaned on its outer side
    for z in (2.4, 4.6, 6.8): B.push(T(-HW-.75, FD+3.0, z) @ RZ(pi/2-.25)); us.raft_flat(B, 0, 0, 0, 1.6, 1.9, .2); B.pop(); [B.beam((-HW, FD+1.9, z+e), (-HW-.95, FD+1.9, z+e), .07, .1, 'grey') for e in (-.6, .6)]
    B.pop()


V1 = [(2.35, 7.4), (3.0, 7.8), (3.0, 13.6), (2.8, 17.4), (3.8, 19.2), (3.8, 21.0), (1.05, 24.9)]                       # flag bridge
V2 = [(2.4, 7.2), (3.45, 7.8), (3.45, 11.0), (3.2, 12.6), (3.2, 16.6), (4.05, 17.4), (4.05, 19.0), (3.4, 19.7)]             # navigating bridge, either side
V3 = [(2.3, 12.9), (2.85, 13.3), (2.85, 19.4)]
TWR = [(HW, 7.0), (HW, 19.6)]
PH = [(3.1, 19.4), (3.1, 21.2), (1.0, 24.2)]                                                                            # her pilothouse
def bridge(out):
    """Her bridges, stepped one over another round her island's fore end: the flag bridge drawn out to a blunt point behind its high plating, the round tower over it with its slits, the open bridges either side, her pilothouse glazed right round its fore end, open bridge above."""
    B = IL(P('Bridge')); out.append(B); N = nose(HW, 19.6, 23.2, 12)
    # the flag bridge
    o = M(V1); s = V1[1:]; full = s+[(-x, z) for x, z in reversed(s)]; deck_plate(B, o, A1, .13); screen(B, full, A1-.13, A1+1.6, every=.8, deflect=True)
    for sg in (1, -1):
        [knee(B, (sg*HW, z), (sg*(x-.1), z), A1-.13, 1.3, .07, True) for z, x in ((9, 3.0), (11, 3.0), (13, 3.0), (15.2, 2.9), (17.4, 2.8), (19.3, 3.8), (20.8, 3.8), (22.2, 2.95))]
        flagbag(B, sg*2.55, A1, 9.4, 1.6); lookout(B, sg*3.2, A1, 19.6, sg*pi/2); lookout(B, sg*2.3, A1, 22.2, sg*.7); signal12(B, sg*3.1, A1, 21.3, sg*1.2, 1.35); lines_on(B, side([(2.9, 7.75), (2.0, 7.35)], sg), A1, every=1.0)
        o_ = [(2.8, 9.4), (4.4, 9.6), (4.4, 13.4), (2.8, 13.6)]; B.prism(side(o_, sg), A1-.1, A1+1.5, 'grey'); [B.tube([(x, v, z) for x, z in side(o_, sg)], .035, 5, 'grey', closed=True) for v in (A1-.08, A1+1.48)]; [knee(B, (sg*HW, z), (sg*4.3, z), A1-.12, 1.7, .06, True) for z in (10.2, 12.8)]                      # the lockers hung out from it
    knee(B, (0, 22.9), (0, 24.8), A1-.13, 1.3, .07, True); pelorus(B, 0, A1, 23.9)
    # the tower through all of them
    B.prism(M(TWR+N), A1-.02, A3+.0, 'grey', top=False, bottom=False); W = Wall(B, TWR, A1, A3-.14); W.door(W.z(8.6), W.z(15.6)); W.fill(952, ('jbox', 'stow', 'hose', 'pipes', 'buoy'), .5, .7); W.ports(1.7, 2.1); W.took = []; W.door(W.z(10.0), W.z(17.6), v=A2+.02) if 'v' in Wall.door.__code__.co_varnames else W.ports(4.3, 1.8); W.plates(1.7, (A2,)); W = Wall(B, N[:-1], A1, A3-.14); W.plates(1.3, (A1+2.3,))
    ln = Line([(0+x, z) for x, z in reversed(N)][::-1])
    for t in (0, .5, -.5, 1.0, -1.0): x, z = HW*math.sin(t*1.25), 19.6+3.6*math.cos(t*1.25); B.push(T(x, A2+1.15, z) @ RY(t*.95)); B.box(.62, .24, .1, 0, 0, .0, .02, 'grey'); B.cube(.5, .12, .03, 0, 0, .06, 'black'); B.pop()
    # the navigating bridge's wings
    for sg in (1, -1):
        o = side(V2+[(1.7, 21.4), (1.7, 7.2)], sg); deck_plate(B, o, A2, .12); screen(B, side(V2[1:]+[(2.0, 21.2)], sg), A2-.12, A2+1.35, every=.8, deflect=True); [knee(B, (sg*HW, z), (sg*(x-.1), z), A2-.12, 1.0, .06, True) for z, x in ((8.6, 3.45), (10.6, 3.45), (12.8, 3.2), (14.8, 3.2), (16.8, 3.4), (18.6, 4.05))]
        lookout(B, sg*3.4, A2, 18.3, sg*pi/2); lookout(B, sg*2.7, A2, 15.4, sg*pi/2); signal12(B, sg*2.9, A2, 9.0, sg*pi/2, 1.35); flagbag(B, sg*2.75, A2, 11.4, 1.4); pelorus(B, sg*3.1, A2, 17.0); lines_on(B, side([(3.35, 7.75), (2.0, 7.15)], sg), A2, every=1.0); stair(B, (sg*2.5, A1, 15.0), (sg*2.5, A2, 13.2), .54)
    # the bridge over them, open about the tripod's feet
    o = M(V3+[(2.85, 19.8)]); deck_plate(B, o, A3, .12)
    for sg in (1, -1): screen(B, side([(2.0, 12.9), (2.85, 13.3), (2.85, 19.3)], sg), A3-.12, A3+1.5, every=.85); [knee(B, (sg*HW, z), (sg*2.8, z), A3-.12, .8, .05, True) for z in (13.8, 15.6, 17.4)]; stair(B, (sg*2.55, A2, 14.0), (sg*2.4, A3, 12.2), .5); lookout(B, sg*2.3, A3, 15.0, sg*pi/2)
    # her pilothouse
    f = PH; g = f+[(-x, z) for x, z in reversed(f)]; deck_plate(B, M([(2.3, 19.2)]+PH), A3-.0, .38); B.wall([(3.1, 19.4)]+g[1:-1]+[(-3.1, 19.4)], A3-.35, A3+1.05, .05); framed(B, Line(g), A3+1.07, .78, .64, mull=.1, visor=.0, wipe=3); B.prism([(x*.94, z-.12) for x, z in g], A3+.03, RT-.1, 'black', top=False, bottom=False); B.slab(-3.1, 3.1, A3, RT-.1, 19.36, 19.42, 'grey'); [B.tube([(x*1.004, v, z+.01) for x, z in g], .03, 5, 'grey') for v in (A3-.33, A3+1.05)]
    [knee(B, (sg*1.8, z), (sg*3.0, z), A3-.13, .9, .06, True) for sg in (1, -1) for z in (20.0, 21.2)]; knee(B, (0, 23.2), (0, 24.1), A3-.13, .8, .06, True)
    r = [(3.35, 19.0), (3.35, 21.4), (1.15, 24.6)]; r = r+[(-x, z) for x, z in reversed(r)]; deck_plate(B, r, RT, .12); q = [(3.2, 19.2), (3.2, 21.3), (1.05, 24.4)]; q = q+[(-x, z) for x, z in reversed(q)]; lines_on(B, q, RT, every=1.1); pelorus(B, 0, RT, 23.4); lookout(B, 2.3, RT, 21.0, .9); lookout(B, -2.3, RT, 21.0, -.9); signal12(B, 2.6, RT, 19.8, pi/2, 1.2); signal12(B, -2.6, RT, 19.8, -pi/2, 1.2); B.door(1.2, A3+.1, 19.36, 'z-', .64, 1.5); B.rungs(-1.4, A3+.2, RT+.1, 19.36, 'z-', .4, .33, .1)
    # the mast on it: the great round dish of her air search, the arm with the homing gear below
    zp = 18.4; yp = FD+19.0; pole(B, (0, A3, zp), (0, yp, zp), table([(A3, .34), (yp, .22)]), 18); B.rungs(0, A3+.3, yp-.3, zp-.33, 'z-', .4, .33, .1); v = FD+15.2; B.tube([(-2.1, v, zp), (2.1, v, zp)], .09, 8, 'grey'); [B.rod((q*1.9, v, zp), (0, v-1.6, zp), .035, 5, 'grey') for q in (-1, 1)]; [B.box(.3, .5, .3, q*1.95, v+.35, zp, .04, 'grey') for q in (-1, 1)]; B.box(.9, .6, .1, .9, v+.5, zp+.1, .02, 'grey')
    deck_plate(B, ring_of(0, zp, 1.05, n=22), yp, .07, 'dark'); rails(B, ring_of(0, zp, 1.0, n=16), yp, every=.8); us.radar_sk2(B, 0, yp+.1, zp, 2.6); B.pop()


# ---- her tripod ---------------------------------------------------------------------------------------------------------------------------------------------
def tripod(out):
    """The tripod abaft her bridges: three plated legs drawn in to its platform, the height finder and its search set back to back there, her topmast stepped on its after end with everything a fleet's flagship carried in 1945."""
    B = IL(P('Fire_Control')); out.append(B); zm = 13.0; pole(B, (0, A3, zm), (0, TP-.1, zm), lambda v: .42, 22); B.rungs(0, A3+.3, TP, zm+.42, 'z+', .42, .33, .11); zl = lambda t: lerp(9.0, 12.3, t)
    for sg in (1, -1):
        pole(B, (sg*1.65, A1+.05, 9.0), (sg*.62, TP-.15, 12.3), lambda v: .34, 18); B.lathe([(.58, 0), (.58, .06), (.4, .3)], sg*1.65, A1, 9.0, 'y', 20, 'grey')
        for t in (.46, .64, .82): p_ = (sg*lerp(1.65, .62, t), lerp(A1, TP-.15, t), zl(t)); B.rod(p_, (0, p_[1]+.2, zm), .08, 7, 'grey'); sg > 0 and B.rod(p_, (-p_[0], p_[1], p_[2]), .08, 7, 'grey')
    # the two stages between them
    for v, a in ((FD+12.4, 2.0),): deck_plate(B, [(-1.5, 10.4), (1.5, 10.4), (1.5, 13.0), (-1.5, 13.0)][::-1], v, .07, 'dark'); rails(B, [(-1.45, 10.45), (1.45, 10.45), (1.45, 13.0), (-1.45, 13.0)][::-1], v, every=1.0)
    o = M([(1.7, 7.4), (2.5, 8.4), (2.5, 14.6), (1.4, 16.4)]); deck_plate(B, o, TP, .12, 'dark'); rails(B, o, TP, every=1.2)
    for z, w in ((9.2, 2.4), (zm, 2.4), (14.8, 2.2)): B.front([(-w, TP-.12), (w, TP-.12), (w, TP-.3), (.45, TP-1.3), (-.45, TP-1.3), (-w, TP-.3)], .07, z, mat='grey')
    B.side([(7.5, TP-.12), (16.3, TP-.12), (16.3, TP-.3), (zm+.5, TP-1.6), (zm-.5, TP-1.6), (7.5, TP-.3)], .08, 0, mat='grey')
    sx(B, 0, TP, 14.0)
    zt = 9.6; y1 = TP+13.2; pole(B, (0, TP, zt), (0, y1, zt), table([(TP, .24), (y1, .1)]), 14); B.rungs(0, TP+.3, y1-1.4, zt-.22, 'z-', .36, .33, .1); [B.rod((q*.05, TP+4.6, zt), (q*2.2, TP+.05, zt-1.2), .025, 5, 'rail') for q in (-1, 1)]
    for v, r in ((TP+4.8, 1.0), (TP+9.4, .75)): deck_plate(B, ring_of(0, zt, r, n=20), v, .06, 'dark'); rails(B, ring_of(0, zt, r-.04, n=14), v, every=.8)
    __import__('usn').radar_sg(B, 0, TP+5.6, zt+.75) if False else None; B.push(T(0, TP+4.86, zt+.95)); B.lathe([(.16, 0), (.16, .6), (.24, .66), (0, .7)], ax='y', seg=14, mat='grey'); [B.rod((-.8, .8+.13*i, .35-.03*(i-2)**2), (.8, .8+.13*i, .35-.03*(i-2)**2), .015, 4, 'grey') for i in range(5)]; [B.beam((x, .78, .3), (x, 1.36, .3), .04, .08, 'grey') for x in (-.6, 0, .6)]; B.pop()
    for v, h in ((TP+7.6, 2.3), (TP+11.2, 1.7)):
        B.tube([(-h, v, zt), (h, v, zt)], .055, 7, 'grey'); [B.rod((q*h*.8, v, zt), (0, v-.9, zt), .022, 5, 'grey') for q in (-1, 1)]
        for q in (-1, 1): B.rod((q*h*.95, v, zt), (q*h*.95, v+.95, zt), .025, 5, 'grey'); [B.rod((q*h*.95-.28, v+.3*k+.2, zt), (q*h*.95+.28, v+.3*k+.2, zt), .012, 4, 'rail') for k in range(3)]
    radar_ye(B, 0, y1, zt)
    zy, v, hy = zm-.7, TP-2.1, 6.4; B.tube([(-hy, v+.16, zy), (-hy*.5, v+.04, zy), (0, v, zy), (hy*.5, v+.04, zy), (hy, v+.16, zy)], .09, 9, 'grey')
    for q in (-1, 1):
        B.rod((q*hy*.62, v+.06, zy), (q*2.3, TP-.2, zy+.2), .04, 6, 'grey'); [B.lathe([(.08, 0), (.08, .05), (.06, .06), (.06, .24), (.08, .25), (0, .33)], q*hy*t, v+.18, zy, 'y', 12, 'glass') for t in (.98, .8)]
        for t in (.5, .58, .66, .74, .82, .9): B.box(.06, .14, .06, q*hy*t, v+.02, zy, .01, 'dark'); B.rod((q*hy*t, v-.05, zy), (q*(2.4+.5*t), A1+1.0, 9.4), .009, 3, 'rail')
    B.pop()


def sx(p, x, y, z):
    """The SX set: the height finder's tall narrow reflector and the search set's wide one back to back on one turning yoke."""
    with p.at(T(x, y, z)):
        p.lathe([(.62, 0), (.62, .1), (.5, .16), (.46, .7), (.58, .8), (.58, 1.0), (0, 1.02)], ax='y', seg=24, mat='grey'); [p.box(.2, 1.9, .6, q*.62, 1.95, 0, .05, 'grey') for q in (-1, 1)]; p.box(1.5, .3, .8, 0, 1.12, 0, .05, 'grey')
        for f, w, h, c in ((1, 1.5, 3.3, 2.7), (-1, 4.0, 1.25, 2.35)):
            d = lambda a, b: f*(.42+.28*((a/(w/2))**2 if w > h else (b/(h/2))**2)+.05); N = 10
            if h > w: rows = [[(a*w/2, c+b*h/2, d(a*w/2, b*h/2)) for a in (-1, 0, 1)] for b in [lerp(-1, 1, i/N) for i in range(N+1)]]
            else: rows = [[(a*w/2, c+b*h/2, d(a*w/2, b*h/2)) for a in [lerp(-1, 1, i/N) for i in range(N+1)]] for b in (-1, -.5, 0, .5, 1)]
            [p.tube(r, .022, 5, 'grey') for r in rows]; [p.tube([r[j] for r in rows], .03, 5, 'grey') for j in range(len(rows[0]))]; p.beam((0, c-h*.42, f*.36), (0, c+h*.42, f*.36), .12, .14, 'grey') if h > w else p.beam((-w*.42, c, f*.36), (w*.42, c, f*.36), .14, .12, 'grey')
            [p.rod((a*w*.4, c+b*h*.4, d(a*w*.4, b*h*.4)), (0, c, f*1.55), .02, 5, 'grey') for a in (-1, 1) for b in (-1, 1)]; p.box(.2, .5 if h > w else .2, .16, 0, c, f*1.55, .03, 'dark')


# ---- her funnel --------------------------------------------------------------------------------------------------------------------------------------------
LAMPS = [(XI+3.05, A1+4.6, -3.4, 1), (XI-3.05, A1+4.6, -3.4, -1)]
def stack(out):
    """Her funnel: a broad flat-sided casing rounded off fore and aft, its cap raked up to its fore end, the uptakes' gratings laid along the slope, the walk round under it, her lamps on its flanks."""
    p = IL(P('Stack')); out.append(p); zc = .1; hw, hl = HW-.02, 7.7; n = 14; r = hw
    pts = [(r*math.cos(t), zc+hl-r+r*math.sin(t)) for t in [pi*i/n for i in range(n+1)]]+[(-r*math.cos(t), zc-hl+r-r*math.sin(t)) for t in [pi*i/n for i in range(n+1)]]; casing(p, pts, A1-.02, UT-1.5, 1.35, (A1+2.6, A1+5.2, A1+7.8, A1+10.4)); cap = lambda z: UT-1.5+lerp(.35, 2.6, (z-zc+hl)/(2*hl))
    lip = [(x*1.04, zc+(z-zc)*1.01) for x, z in pts]; inn = [(x*.9, zc+(z-zc)*.97) for x, z in pts]; p.loft([[(x, UT-1.52, z) for x, z in pts], [(x, UT-1.4, z) for x, z in lip], [(x*.97, cap(z)-.1, z) for x, z in lip], [(x*.94, cap(z), z) for x, z in lip], [(x, cap(z), z) for x, z in inn], [(x, cap(z)-.35, z) for x, z in inn]], 'grey', caps=False)
    a = math.atan2(2.25, 2*hl); p.add([(x, cap(z)-.3, z) for x, z in inn], [tuple(range(len(inn)))[::-1]], 'dark')
    for z0, z1 in ((-6.6, -3.2), (-2.2, 1.6), (3.0, 6.4)):
        c = lambda z: cap(zc+z)-.1; o = [(1.35, zc+z0), (1.35, zc+z1), (-1.35, zc+z1), (-1.35, zc+z0)]; p.add([(x, c(z-zc)-.12, z) for x, z in o], [(0, 1, 2, 3)[::-1]], 'black'); p.tube([(x, c(z-zc), z) for x, z in o], .07, 6, 'grey', closed=True)
        for i in range(1, 6): z = lerp(zc+z0, zc+z1, i/6); p.beam((-1.35, c(z-zc), z), (1.35, c(z-zc), z), .05, .12, 'dark')
        for x in (-.68, 0, .68): p.beam((x, c(z0), zc+z0), (x, c(z1), zc+z1), .05, .12, 'dark')
    v = UT-2.3; g = [(x+math.copysign(.85, x)*min(1, abs(x)*2), zc+(z-zc)*1.1) for x, z in pts]; deck_plate(p, g, v, .07, 'dark'); lines_on(p, [(x*.985, z) for x, z in g+[g[0]]], v, every=1.4)
    for i in range(0, len(pts), 2): a_ = pts[i]; b = g[i]; bracket(p, a_, (b[0]*.98, b[1]), v-.08, .8, .05)
    for z in (-5.4, -1.8, 1.8, 5.4): [bracket(p, (sg*hw, z), (sg*(hw+.8), z), v-.08, .8, .05) for sg in (1, -1)]
    for q, zz, r_ in ((1, 7.2, .12), (1, -6.4, .13), (-1, 7.0, .13), (-1, -6.6, .1)): x = q*2.12; steam(p, [(x, A1+.2, zz), (x, UT-.4, zz), (x*1.02, UT+.3, zz-.12)], r_, .2, 1.9, sec=10)
    p.rungs(hw, A1+.3, v-.05, 3.6, 'x+', .42, .33, .11); p.rungs(-hw, A1+.3, v-.05, 3.0, 'x-', .42, .33, .11); [p.door(q*(hw+.01), A1+.14, z, 'x+' if q > 0 else 'x-', .72, 1.6) for q in (1, -1) for z in (-1.0, 5.6)]
    for sg in (1, -1):
        w = LAMPS[0][1]; o = [(1.8, -5.6), (3.0, -5.1), (3.9, -4.2), (3.9, -2.6), (3.0, -1.7), (1.8, -1.2)]; deck_plate(p, side(o, sg), w, .12); screen(p, side(o[1:-1], sg), w-.12, w+1.1, every=.85); [knee(p, (sg*hw, z), (sg*(3.8 if abs(z+3.4) < 1 else 3.0), z), w-.12, 1.4, .06, True) for z in (-4.8, -3.4, -2.0)]
        p.push(T(sg*(hw-.02), A1+2.9, -5.2) @ RY(sg*pi/2)); louvre(p, 1.6, 1.0, 7); p.pop()
    p.pop()


def after_island(out):
    """Abaft her funnel: the after end of the house's roof with its rail, the lookouts' wings, the height finder's pole, the crane that works her boats."""
    B = IL(P('After_Island')); out.append(B); o = [(1.95, -7.0), (3.1, -7.4), (3.1, -10.4), (2.0, -10.9), (2.0, -11.4), (3.7, -11.7), (3.7, -12.6), (2.4, -14.1)]; o = o+[(-x, z) for x, z in reversed(o)]; deck_plate(B, o[::-1], A1, .1); s = o[1:7]; [screen(B, [(q*x, z) for x, z in (s[::-1] if q < 0 else s)][::-1], A1-.1, A1+1.2, every=.85) for q in (1, -1)]; lines_on(B, [(2.4, -14.05), (-2.4, -14.05)], A1, every=1.2)
    [knee(B, (q*HW, z), (q*(w-.1), z), A1-.1, 1.1, .06, True) for q in (1, -1) for z, w in ((-8.0, 3.1), (-9.8, 3.1), (-12.1, 3.7))]; [lookout(B, q*2.9, A1, -12.1, q*2.2) for q in (1, -1)]; B.prism(chamfer([(1.5, -10.4), (1.5, -7.9), (-1.5, -7.9), (-1.5, -10.4)][::-1], .3), A1, A1+2.3, 'grey', bottom=False); B.door(0, A1+.12, -10.4, 'z-', .68, 1.6); [B.port(q*1.5, A1+1.6, -9.2, 'x+' if q > 0 else 'x-', .17) for q in (1, -1)]
    zp = -12.9; y1 = FD+11.4; pole(B, (0, A1, zp), (0, y1, zp), table([(A1, .3), (y1, .2)]), 18); B.rungs(0, A1+.3, y1-.2, zp-.29, 'z-', .4, .33, .1); deck_plate(B, ring_of(0, zp, 1.0, n=20), y1, .07, 'dark'); rails(B, ring_of(0, zp, .96, n=14), y1, every=.8); [B.rod((q*.9, y1-.1, zp), (0, y1-1.1, zp), .04, 5, 'grey') for q in (-1, 1)]
    B.lathe([(.4, 0), (.4, .1), (.26, .16), (.24, .8), (0, .82)], 0, y1, zp, 'y', 18, 'grey'); [B.tube([(1.9*math.sin(t)*c, y1+.9+h, zp-.3+1.9*math.cos(t)*c*-.35) for t in [lerp(-1.25, 1.25, i/10) for i in range(11)]], .025, 5, 'grey') for h, c in ((0, 1), (.4, 1), (.8, .95), (1.2, .8), (1.5, .55))]; [B.tube([(1.9*math.sin(t)*c, y1+.9+h, zp-.3+1.9*math.cos(t)*c*-.35) for h, c in ((0, 1), (.4, 1), (.8, .95), (1.2, .8), (1.5, .55))], .02, 5, 'grey') for t in (-1.2, -.6, 0, .6, 1.2)]; B.rod((0, y1+.8, zp), (0, y1+1.5, zp+.9), .03, 5, 'grey')
    B.tube([(-1.7, FD+9.0, zp), (1.7, FD+9.0, zp)], .06, 7, 'grey'); [B.lathe([(.1, 0), (.1, .5), (0, .55)], q*1.6, FD+9.0, zp, 'y', 10, 'grey') for q in (-1, 1)]; B.pop()
    A = P('Boat_Crane'); out.append(A); C.bent_crane(A, -1, 18.5, -23.4+.6, FD-.02, 9.0, 8.4, -1)


def rigging(out):
    w = P('Rigging'); out.append(w); v = TP-2.0
    for q in (-1, 1): wire(w, (XI+q*6.0, v, 12.3), (XI+q*1.7, FD+9.05, -12.9), 1.0)
    stay(w, (XI, TP+9.0, 9.6), (XI, FD+19.0, 18.2)); [stay(w, (XI+q*.1, TP+4.4, 9.5), (XI+q*1.7, UT-1.0, -4.0)) for q in (-1, 1)]
