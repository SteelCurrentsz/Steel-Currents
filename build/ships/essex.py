"""Steel Currents: Naval Battles. USS Essex (CV-9), the first of the twenty-four, as San Francisco sent her back to the Pacific
in April 1944 and as she fought to the end of the war: four twin 5-inch/38 on her flight deck before and abaft her island and
four single ones in galleries to port, fourteen quadruple Bofors, forty-seven Oerlikons.

Her lines are worked up in metres (essex_lines.py) from her form's known breadths and her profile. Her decks, her galleries, her
lifts and where every gun stands are off her own plan and profile, her island level by level off the Navy's photographs of it at
San Francisco on 15 April 1944 (550-44, 551-44) and of the ship under way that month. Metres: +z her bow, +x to port, her
water-line at nought; her island is drawn about its own middle line, thirteen and a half metres to starboard."""
from usn_cv import *
import usn_decks as uv
from usn_decks import nose
from essex_lines import L, STATIONS, STERN, f_
M = mirror
P.port_seg = 12; P.door_seg = 2; tube_ = P.tube
P.tube = lambda s, pts, r, seg=8, *a, **k: tube_(s, pts, r, 4 if r <= .052 and seg == 5 else seg, *a, **k)

FD, UND, GAL, G5, MAIN = 16.7, 16.15, 15.25, 14.05, 8.0
XI = -13.5
A1, A2, A3, A4 = FD+4.35, FD+6.95, FD+9.6, FD+11.8                       # her island: flag bridge, navigating bridge, the quad's deck, the open bridge round her forward director
B1, B2 = FD+5.1, FD+8.6                                                # and abaft her stack: the after quad's floor, the after director's deck
UT, TP = FD+15.6, FD+20.3                                              # the head of her stack, her tripod's platform

LIFTS = [(0, 6.95, 81.0, 96.4), (0, 6.95, -48.0, -32.6)]                # her two on the middle line; the third runs up her port side
SIDE_LIFT = (12.5, 23.4, 7.95, 26.25)
EP = table([(-130, 14.63), (-91, 14.63), (-82.7, 18.1), (7.94, 18.1), (7.95, 12.5), (26.25, 12.5), (26.26, 18.1), (64.4, 18.1), (73.9, 14.63), (133, 14.63)])
ES = table([(-130, 14.63), (133, 14.63)])
WP = table([(-118, 11.4), (-108, 12.3), (-95, 13.1), (-80, 13.75), (-40, 13.95), (50, 13.95), (70, 13.4), (78.4, 12.95), (90, 11.9), (100, 11.0), (109, 10.2)])
WS = table([(-118, 10.4), (-57.01, 10.4), (-57, 13.95), (50, 13.95), (70, 13.4), (78.4, 12.95), (90, 11.9), (100, 11.0), (109, 10.2)])
C = Carrier(L, f_, FD, UND, GAL, MAIN, EP, ES, WP, WS, LIFTS, -129.7, 131.8)
fcs = L.sheer_at; C.wz = (-118, 109)

TWIN = [(XI+.2, FD+.35, 47.6, 0), (XI+.2, FD+2.25, 39.3, 0), (XI+.2, FD+2.25, -22.6, pi), (XI+.2, FD+.35, -30.4, pi)]
FIVE = [(17.0, 96.7, 1.1), (17.0, 87.1, 1.3), (17.0, -99.9, 1.8), (17.0, -109.0, 2.0)]
QR = 2.62
ISQ = [(XI, 24.3, A3, 0), (XI, -7.7, B1, pi), (XI, -15.9, FD+3.6, pi)]                       # the quads of her island
GQ = [(17.35, 80.0, 14.6, 1.3), (17.35, -92.0, 14.6, 1.9)]                                  # in her port galleries
SQ = [(1, 20.9, -42.6, 11.0, 1.55), (1, 20.9, -77.8, 11.0, 1.7), (-1, 17.5, 25.6, 11.0, -1.45), (-1, 17.5, 16.9, 11.0, -1.5), (-1, 17.5, -7.0, 11.0, -1.6), (-1, 17.5, -66.4, 10.7, -1.7), (-1, 16.4, -108.6, 10.7, -1.9)]    # out from her side
BOWQ, STERNQ = (0, 127.2, 12.95), (0, -129.4, 10.2)
ROWS = [(1, [110.6+3.35*k for k in range(5)], 3.0, 1.2), (1, [51.3+3.02*k for k in range(5)], 2.7, 1.45), (1, [-81.4+3.2*k for k in range(5)], 2.7, 1.65), (1, [-47.2+3.25*k for k in range(5)], 2.7, 1.6), (1, [-128.0, -125.0], 3.0, 2.4),
        (-1, [87.6, 90.3, 93.3, 96.0], 2.7, 1.3), (-1, [-69.6+2.35*k for k in range(10)], 2.8, 1.65), (-1, [-128.0, -125.0], 3.0, 2.4)]
OUTG = 1.25
ISO = [-4.6, -1.5, 1.6, 4.7, 17.4, 20.0, 22.6]; OX, OY = -4.35, FD+1.75                       # the ones on her island's two platforms, outboard

KINDS = {'m38f': (uf.five38tf, 2), 'dp38o': (Y_five := (lambda b, g: __import__('guns').five38(b, g)), 1), 'bof4': uf.KINDS['bof4'], 'oer1': uf.KINDS['oer1']}
SEATS = [('m38f', f'Mount_{i+1}', x, v+RING, z, a) for i, (x, v, z, a) in enumerate(TWIN)]+[('dp38o', f'Five_P{i+1}', x, G5+.02, z, a) for i, (x, z, a) in enumerate(FIVE)]
for i, (x, z, v, a) in enumerate(ISQ+[(*q[:3], q[3]) for q in GQ]+[(sg*x, z, v, a) for sg, x, z, v, a in SQ]+[(*BOWQ, 0), (*STERNQ, pi)]): SEATS.append(('bof4', f'Quad_{i+1}', x, v+PED+.05, z, a))
for j, (sg, zs, w, a) in enumerate(ROWS):
    for i, z in enumerate(zs): SEATS.append(('oer1', f'Oerlikon_{"PS"[sg < 0]}{j}{i}', sg*(C.E(sg, z)+w-OUTG), GAL+.04, z, sg*a))
for i, z in enumerate(ISO): SEATS.append(('oer1', f'Oerlikon_I{i}', XI+OX, OY+.04, z, -1.5))
SHEET = {'main': ['m38f', 'dp38o'], 'names': ['51', '52', '53', '54', 'P1', 'P2', 'P3', 'P4'], 'train': 2.4, 'aa': [
    ('bof4', '40mm Bofors quad', 40, .24, 3600, 'quad', (-.26, 1.57), ['Fourteen quads: three on her island and abaft it, two in her port galleries, one on her stem and one', 'on her stern, seven on sponsons out from her side.']),
    ('oer1', '20mm Oerlikon', 20, .1, 1800, 'oer', None, ['Forty-seven single Oerlikons in the galleries along her flight deck and outboard of her island.'])]}
FIT = dict(seed=9, dense=1.25, bridges=('Island', 'Bridge', 'Fire_Control', 'After_Island'), no=())
VIEWS = {'bow': ((74, 36, 182), (0, 8, 72), 30), 'quarter': ((-86, 42, -196), (0, 8, -62), 30), 'port': ((262, 40, 0), (0, 10, 0), 52), 'stbd': ((-262, 30, 0), (0, 10, 0), 52), 'top': ((0, 310, 0), (0, 0, .01), 48),
         'island': ((-54, 40, 66), (XI, 25, 14), 38), 'islandp': ((26, 33, 58), (XI, 25, 14), 38), 'islanda': ((22, 33, -46), (XI, 25, 2), 38), 'islands': ((-60, 30, -34), (XI, 24, 6), 40), 'nav': ((6, 26, 50), (XI, 24, 27), 34), 'top2': ((8, 50, 46), (XI, 36, 12), 34),
         'fcsl': ((30, 14, 158), (0, 12, 120), 40), 'fore': ((50, 18, 112), (12, 12, 86), 42), 'mid': ((60, 14, 34), (14, 11, 10), 46), 'sbay': ((-54, 15, -60), (-12, 11, -86), 46), 'stern': ((34, 15, -166), (0, 10, -122), 38), 'aft': ((52, 16, -76), (14, 11, -98), 42), 'smid': ((-58, 16, 30), (-14, 13, 6), 48)}


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=30); H.crease = 40; out.append(H); dk(top, lambda z: 'deck'); dk(low, lambda z: 'deck')
    underwater(out); sides(out); deck(out); forecastle(out); hangar(out); galleries(out); sponsons(out); fantail(out)
    beside(out); island(out); bridge(out); tripod(out); stack(out); after_island(out); masts(out)
    return out, stand(out, SEATS, KINDS, crease_by={'m38f': 30})


# ---- below her water-line -------------------------------------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); bilge_keel(K, L, -32, 38, y=lambda z: -7.0-.0*z, d=.9); R = []
    for z, y0, y1, w in ((-74, -8.68, -7.6, .7), (-78, -8.68, -7.2, .62), (-82, -8.6, -6.6, .52), (-86, -8.2, -5.6, .4), (-89, -7.6, -5.0, .24), (-90.6, -6.9, -4.8, .1)): R.append([(a, h, z) for a, h in ((w*.7, y0), (w, y0+.1), (w, y1))]+[(-a, h, z) for a, h in ((w, y1), (w, y0+.1), (w*.7, y0))])
    K.loft(R, 'hull'); rudder(K, [(-8.3, -101.6), (-5.4, -101.2), (-2.6, -101.0)], [(-8.3, -111.0), (-4.6, -111.6), (-2.0, -111.4)], .95); K.lathe([(.5, -3.4), (.5, -1.4)], 0, 0, -104.6, 'y', 22, 'hull')
    for sg in (1, -1):
        for x0, y0, z0, x1, y1, z1, arms in ((7.9, -5.2, -50, 8.6, -6.15, -82.4, (-80.2, -70.0)), (3.4, -5.0, -70, 3.95, -6.2, -98.4, (-96.2, -86.4))):
            a, b = Vector((sg*x0, y0, z0)), Vector((sg*x1, y1, z1)); u = (b-a).normalized(); c = lambda z: a.lerp(b, (z-a.z)/(b.z-a.z)); K.tube([tuple(a), tuple(b)], .24, 16, 'hull'); K.tube([tuple(c(z0)+Vector((0, .6, 0))), tuple(c(z0-2.6)), tuple(c(z0-4.8)), tuple(c(z0-5.8))], .46, 18, 'hull')
            for z in arms:
                q = c(z); K.tube([tuple(q-u*.9), tuple(q-u*.7), tuple(q+u*.7), tuple(q+u*.9)], .44, 18, 'hull')
                for X in (x1-1.9, x1+1.0): e = Vector((sg*X, 0, z+.2)); e.y = next((v for v in [q.y+.02*k for k in range(500)] if L.half(e.z, v) > X), q.y+2.8)+.25; foil(K, q, e, 1.0, .16)


# ---- on her side ------------------------------------------------------------------------------------------------------------------------------------
def sides(out):
    F = P('Hull_Fittings'); F.port_seg = 8; out.append(F); F.tube([(0, v, L.z(L.ends((v+8.66)/21)[0][0])+.02) if False else (0, v, z+.02) for v, z in ((-6.6, 125.6), (-4, 125.8), (-1, 126.0), (1, 126.4), (3, 127.0), (5, 127.8), (7, 128.8), (9, 130.0), (11, 131.4), (12.3, 132.25))], .075, 8, 'hull')
    e = lambda z: L.edge(z); busy = [(z-2.3, z+2.3, sg) for sg, _, z, _, _ in SQ]+[(6.4, 27.8, 1)]; free = lambda sg, z: not any(a < z < b and s == sg for a, b, s in busy)
    for sg in (1, -1):
        for a, b, n in ((78.6, 131.6, 34), (-127.0, 78.2, 90)): F.tube([(sg*(e(z)+.012), L.sheer_at(z)+.012, z) for z in [lerp(a, b, i/n) for i in range(n+1)]], .06, 6, 'grey')
        for k in range(24):
            z = 121-2.45*k
            if z > 64: side_port(F, L, sg, z, L.sheer_at(z)-1.6 if z > 79 else 6.2); k % 3 == 0 and side_port(F, L, sg, z-.8, L.sheer_at(z)-4.2 if z > 79 else 3.9)
        for k in range(50):
            z = 62-3.7*k
            if z > -122 and free(sg, z): side_port(F, L, sg, z, 5.9); k % 3 == 1 and side_port(F, L, sg, z+1.4, 3.3)
        for z in (122, 98, 58, 31, -12, -53, -88, -117):                                             # rungs down her side
            v = 1.0 if z > -100 else 2.4; h1 = L.sheer_at(z)-.3
            while v < h1: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.11), v, z-.2), (sg*(x+.11), v, z+.2), (sg*(x-.02), v, z+.2)], .017, 4, 'rail'); v += .36
        for k in range(16):                                                                         # her overboard discharges
            z = 66-12.0*k
            if free(sg, z): F.tube([(sg*(L.half(z, 7.2)-.05), 7.2, z), (sg*(L.half(z, 7.1)+.1), 7.1, z), (sg*(L.half(z, 5.6)+.09), 5.6, z)], .06, 6, 'grey')
        for a, b, v in ((44, 30, 6.9), (-22, -36, 6.9)): q = [(sg*(L.half(z, v)+.2), v, z) for z in [lerp(b, a, i/6) for i in range(7)]]; F.tube(q, .15, 10, 'wood'); [F.cube(.4, .1, .16, q[i][0]-sg*.05, v-.2, q[i][2], 'grey') for i in (1, 3, 5)]
        z0, z1 = 60.5, 50.0; x = lambda z: sg*(L.half(z, 7.4)+.45); F.stairs((x(z0), 6.7, z0), (x(z1), 7.6, z1), .85); [F.beam((sg*(L.half(q, 7.2)-.1), 6.55, q), (x(q)+sg*.42, 6.55, q), .12, .14, 'grey') for q in (52, 56, 60)]          # an accommodation ladder triced up
        for v, a, b, n in ((6.4, 40, -20, 20), (5.0, -52, -118, 22)): F.tube([(sg*(L.half(z, v)+.045), v, z) for z in [lerp(a, b, i/n) for i in range(n+1)]], .05, 5, 'grey')
    anchor(F, L, 121.6, 9.4, 1.3)


# ---- her flight deck ---------------------------------------------------------------------------------------------------------------------------------
IDK = (-35.4, 52.6)                                                                     # where the steel deck round her island joins it
def deck(out):
    b = (-91, -82.7, 7.95, 26.25, 64.4, 73.9, IDK[0], IDK[1], SIDE_LIFT[2]-.001, SIDE_LIFT[3]+.001)
    F, G = C.flight_deck(out, breaks=b, quiet=lambda sg, z: sg < 0 and IDK[0] < z < IDK[1], bents=[(z, None, .95) for z in (130.4, 127.8, 125.2, 122.6, 120, 117.4, 114.8, 112.2, 109.6)]+[(z, None, .95) for z in (-128, -125.6, -123.2, -120.8, -118.6)], stringers=((109.2, 131.4), (-129.4, -118.2)))
    C.roll(F, 131.8, 133.0, .55, 14.65, 14.5); C.roll(F, -129.7, -131.4, .95, 14.65, 14.4); C.brackets(G, 1, -116, 108, skip=lambda z: 6.5 < z < 27.5 or 84 < z < 100 or -113 < z < -89); C.brackets(G, -1, -116, 108, skip=lambda z: IDK[0]-1 < z < IDK[1]+1)
    # the three edges round the notch her side lift runs in
    for z in SIDE_LIFT[2:4]: F.slab(12.5, 18.1, UND-.12, FD-.004, z-.05, z+.05, 'grey')
    # her palisades, lowered: the wind breaks' boxes across her deck; the island light trap; tie-down strips are in the planking the game lays
    for z in (58.6, 70.4): F.slab(-9, 9, FD-.01, FD+.012, z-.3, z+.3, 'dark')


# ---- under her flight deck forward -----------------------------------------------------------------------------------------------------------------
def forecastle(out):
    F = P('Forecastle'); out.append(F); C.ground_tackle(F, fcs, (1.35, 122.5), (1.85, 116.0)); C.pillars(F, (129.0, 123.6, 117.6, 112.4), fcs)
    for sg in (1, -1):
        F.tube([(sg*2.6, fcs(126), 124.8), (sg*2.6, UND-.95, 124.8)], .16, 14, 'grey'); bitt(F, sg*(L.edge(126)-1.0), fcs(126), 126, .3*sg, .18, .64, .92)
        for z in (119.8, 113.4): bitt(F, sg*(L.edge(z)-1.15), fcs(z), z, sg*.22, .18, .64, .92)
        for z in (128.4, 122.0, 115.6): chock(F, sg*(L.edge(z)-.26), fcs(z), z, sg*.25, 1.1, .44)
        ready_box(F, sg*4.4, fcs(118), 118.4, 1.2, .85, .5, sg*pi/2); mushroom(F, sg*3.6, fcs(120), 120.6, .38, 1.0); mushroom(F, sg*5.6, fcs(111), 111.2, .42, 1.1); hatch(F, sg*4.8, fcs(114), 114.4, .95, 1.25); hosereel(F, sg*7.4, fcs(110), 110.4, 0, .42, .6)
        lines_on(F, [(sg*(L.edge(z)-.12), z) for z in (109.4, 113, 117, 121, 125, 128, 130.4, 131.7)], lambda x, z: fcs(z)-.01, every=1.7)
        # the walls of the house under it, back to the break
        zs = [78.4, 82, 86, 90, 94.5, 99, 104, 109]; C.hangar_wall(F, F, sg, zs, 10.94, UND, rows=(1.6, 3.6), doors=(80.4, 92.4, 103.0), floats=(97.4,), seed=sg+2)
        for z in (84, 101.6): netbasket(F, sg*(C.W(sg, z)+.75), fcs(z), z, 3.0, .7, .75, 0) if L.edge(z)-C.W(sg, z) > .5 else None
        C.K.lines(F, f_(108.6), f_(79.0), 1.8) if sg > 0 else None
        # the break of her side down to her hangar deck
        x1 = L.edge(78.7); F.add([(0, MAIN, 78.4), (sg*(x1-.04), MAIN, 78.4), (sg*(x1-.04), 10.92, 78.4), (0, 10.92, 78.4)], [(0, 1, 2, 3)[::-1] if sg > 0 else (0, 1, 2, 3)], 'grey'); F.side([(78.4, 10.9), (78.4, MAIN), (75.0, MAIN), (76.2, 8.9), (77.4, 10.0)], .06, sg*(L.edge(77)-.05), mat='grey')
    z = 109.0; F.slab(-10.2, 10.2, fcs(109)-.02, UND, z-.06, z, 'grey')
    for x in (-7.8, -2.9, 2.9, 7.8): F.door(x, fcs(z)+.18, z, 'z+', .74, 1.65)
    for x in (-9.2, -5.4, 0, 5.4, 9.2): F.port(x, fcs(z)+1.7, z, 'z+', .18); F.port(x, fcs(z)+3.7, z, 'z+', .18)
    for x in (-6.5, 1.4, 6.5): F.push(T(x, fcs(z)+3.4, z)); louvre(F, 1.4, .8, 6); F.pop()
    # her stem's quad: its drum, the brackets round it, its ladder
    x, zq, v = BOWQ; R = 2.5; F.lathe([(1.4, fcs(zq)-v-.05), (1.4, -.7), (R-.06, -.14)], 0, v, zq, 'y', 40, 'grey'); [F.beam((1.41*math.sin(t), fcs(zq)+.02, zq+1.41*math.cos(t)), (1.41*math.sin(t), v-.66, zq+1.41*math.cos(t)), .06, .08, 'grey') for t in [2*pi*k/10 for k in range(10)]]; wing_quad(F, 0, zq, v, R, (pi/2, .85), n=10, h=1.35); F.tube([(0, fcs(131), 131.3), (0, fcs(131)+3.4, 131.9)], .045, 8, 'grey')


# ---- her hangar's sides ------------------------------------------------------------------------------------------------------------------------------
CUR = {1: [(61.6, 68.0, 0), (53.4, 59.8, .5), (36.2, 42.6, 0), (-4.6, 1.8, .4), (-13.0, -6.6, 0), (-30.6, -24.2, .6), (-59.4, -53.0, 0), (-67.2, -60.8, .5)], -1: [(36.4, 41.8, 0), (43.4, 48.8, 0), (57.6, 65.4, .86), (67.4, 75.6, .7), (-20.6, -14.2, .45), (-31.0, -24.6, 0), (-46.4, -40.0, .5)]}
def hangar(out):
    A = P('Hangar_Walls'); out.append(A); B = P('Hangar_Fittings'); out.append(B)
    for sg in (1, -1):
        for a, b, up in CUR[sg]: C.curtain(A, sg, a, b, MAIN+.35, MAIN+5.3, up)
        busy = [(a, b) for a, b, _ in CUR[sg]]+([(7.0, 27.2)] if sg > 0 else [])
        if sg > 0:
            C.hangar_wall(A, B, 1, [-118, -108, -95, -80, -60, -40, -16, 7.9], MAIN-.02, UND, busy, doors=(-114.4, -103.6, -88.4, -73.0, -49.6, -36.0, -18.4, 5.0), floats=(-84.0, -69.6, -46.4, -21.4), seed=1, rows=(1.7, 6.0))
            C.hangar_wall(A, B, 1, [26.3, 40, 50, 60, 70, 78.4], MAIN-.02, UND, busy, doors=(31.4, 47.0, 71.6), floats=(45.0, 74.6), seed=3, rows=(1.7, 6.0)); x = 13.95
            A.slab(x-.08, x-.02, UND-1.6, UND, 7.9, 26.3, 'grey'); A.slab(x-.6, x-.5, MAIN, UND-1.6, 7.9, 26.3, 'black'); [A.slab(x-.4, x+.04, MAIN, UND, z-.2, z+.2, 'grey') for z in (8.1, 26.1)]; A.slab(x-.16, x+.16, UND-1.72, UND-1.5, 7.9, 26.3, 'grey')
            for i in range(12): v = lerp(MAIN+4.6, UND-1.8, i/11); A.beam((x-.36, v, 8.2), (x-.36, v, 26.0), .07, .2, 'grey')
        else:
            C.hangar_wall(A, B, -1, [-57, -40, -20, 0, 25, 50, 60, 70, 78.4], MAIN-.02, UND, busy, doors=(-50.4, -35.6, -9.6, 4.2, 12.4, 31.0, 52.4), floats=(-53.6, -22.8, 8.0, 54.8), seed=5, rows=(1.7, 6.0)); C.hangar_wall(A, B, -1, [-118, -100, -80, -57.05], MAIN-.02, UND, (), doors=(-115, -96.4, -83.0, -61.4), floats=(-105.4, -77.0), seed=2, rows=(1.7, 5.6))
            A.slab(-13.98, -10.4, MAIN-.02, UND, -57.06, -57.0, 'grey'); B.door(-12.2, MAIN+.16, -57.06, 'z-', .76, 1.7)
        C.K.lines(B, f_(77.4), f_(66.6), 1.8) if sg > 0 else None
    for w, z, n in ((1, -118.0, 'z-'),): A.slab(-10.4, 11.4, MAIN-.02, UND, z-.06, z, 'grey')
    # her boats in the open bay aft to starboard, the posts at its rail, the crane that works them
    for z in (-60.4, -76.2, -85.4, -94.4, -101.8, -114.4): x = -(L.edge(z)-.5); B.tube([(x, MAIN, z), (x, UND-.3, z)], .2, 14, 'grey'); B.lathe([(.36, 0), (.36, .05), (.21, .3)], x, L.sheer_at(z), z, 'y', 14, 'grey'); B.front([(x, UND-.02), (x+1.6, UND-.02), (x, UND-1.7)], .08, z, mat='grey')
    B.whaleboat(-12.0, MAIN+1.0, -80.8, yaw=0, cover=True, gripes=(-2.2, 2.2)); motor_boat(B, -11.9, MAIN+.95, -90.2, 0, 10.6, 2.7, 1.45); chocks(B, -11.9, MAIN, -90.2, 10.6, 2.7, 1.45, 0, .95); [B.side([(-80.8+e-.1, MAIN), (-80.8+e+.1, MAIN), (-80.8+e+.1, MAIN+1.3), (-80.8+e-.1, MAIN+1.3)], 1.4, -12.0, mat='wood') for e in (-2.2, 2.2)]
    C.bent_crane(B, -1, 12.75, -72.6, MAIN, 9.0, 6.0, -1); B.stairs((-11.4, MAIN, -98.4), (-11.4, GAL, -104.2), .7); [B.locker(-10.75, MAIN, z, 1.6, 1.0, .6, -pi/2, 'grey') for z in (-65.2, -86.6, -100.2, -112.0)]; [hosereel(B, -10.95, MAIN, z, -pi/2, .42, .6) for z in (-68.0, -93.8)]; mushroom(B, -11.6, MAIN, -106.6, .42, 1.1); bitt(B, -11.9, MAIN, -99.0, 0, .18, .64, .92)
    lines_on(B, [(-(L.edge(z)-.14), z) for z in [-117.4+3.6*k for k in range(17)]], lambda x, z: L.sheer_at(z)-.01, every=1.8)
    lines_on(B, [(L.edge(z)-.14, z) for z in [-117.4+3.6*k for k in range(6)]], lambda x, z: L.sheer_at(z)-.01, every=1.8)


# ---- her galleries -------------------------------------------------------------------------------------------------------------------------------------
def galleries(out):
    A = P('Galleries'); out.append(A); row = {1: [], -1: []}
    for sg, zs, w, _ in ROWS: C.light_row(A, sg, zs, w, r=OUTG); row[sg].append((min(zs)-1.9, max(zs)+1.9))
    own = {1: [(6.4, 27.8), (76.6, 103.6), (-115.6, -88.6)], -1: [(IDK[0]-.5, IDK[1]+.5)]}
    for sg in (1, -1):
        cut = sorted(row[sg]+own[sg]); a = -130.4
        for lo, hi in cut+[(130.6, 0)]:
            if lo-a > 1.5: C.walk(A, sg, a, lo, 1.15); C.furnish(A, sg, a, lo, 1.15, seed=int(abs(a)) % 5)
            a = max(a, hi)
    # the wide platforms of her port 5-inch, forward and aft, the quad's tub at one end of each
    for z0, z1, zq in ((77.0, 103.2, GQ[0][1]), (-115.2, -89.0, GQ[1][1])):
        x = 19.1; zz = (83.4, z1-1.0) if zq > 0 else (z0+1.0, -95.6); a, b = zz; o = [(C.E(1, a)-1.7, a), (x-1.4, a), (x, a+1.6), (x, b-1.6), (x-1.4, b), (C.E(1, b)-1.7, b)]; deck_plate(A, o, G5, .12); screen(A, o[1:-1], G5-.12, G5+.95, every=1.1)
        for z in [lerp(a+.4, b-.4, i/6) for i in range(7)]: w = C.W(1, z); v0 = L.sheer_at(z); e = min(x, x-1.4+(z-a)*.875, x-1.4+(b-z)*.875); A.front([(w-.05, G5-.1), (e-.05, G5-.1), (e-.05, G5-.4), (w-.05, G5-3.3)], .07, z, mat='grey')
        ez = lambda z: min(x, x-1.4+(z-a)*.875, x-1.4+(b-z)*.875)-.04; zs = [a+.05, a+1.6, lerp(a, b, .3), lerp(a, b, .5), lerp(a, b, .7), b-1.6, b-.05]; V = [q for z in zs for q in ((ez(z), G5-.1, z), (C.W(1, z)-.02, G5-3.25, z))]; A.add(V, [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(len(zs)-1)], 'grey')
        for X, z, _ in FIVE:
            if a < z < b:
                A.lathe([(1.62, -.02), (1.62, .012), (0, .012)], X, G5, z, 'y', 40, 'grey'); [A.locker(C.E(1, z)-1.0, G5, z+e, 1.2, 1.2, .5, pi/2, 'grey') for e in (-2.0, 2.0)]
                for t in range(5): A.lathe([(.1, 0), (.1, .72), (.04, .86), (0, .87)], 15.4+.32*t, G5, z+2.7, 'y', 10, 'brass')
        A.wall([(C.E(1, a)-1.7, a), (C.E(1, b)-1.7, b)], G5, UND, .05); [A.door(C.E(1, z)-1.68, G5+.12, z, 'x+', .74, 1.6) for z in (lerp(a, b, .12), lerp(a, b, .5), lerp(a, b, .88))]; m = (a+b)/2; hosereel(A, 15.0, G5, m+.4, pi/2, .42, .6); A.stairs((14.6, G5, m-3.0), (14.6, FD-.1, m-.6), .6)
        X, zq, v, _ = next(q for q in GQ if abs(q[1]-zq) < .1); wing_quad(A, X, zq, v, QR, (-pi/2 if zq > 0 else pi/2, .85), n=10, h=1.5, cone=1.7); deck_plate(A, [(C.E(1, zq)-.6, zq-1.6), (X-1.6, zq-1.6), (X-1.6, zq+1.6), (C.E(1, zq)-.6, zq+1.6)], v-.01, .1, edge=False)
        for e in (-1.4, 1.4): A.tube([(L.edge(zq)-.2, L.sheer_at(zq), zq+e*.8), (X+.5, v-1.0, zq+e*.6)], .14, 10, 'grey')
        director_pit(A, C.E(1, zq+(-4.6 if zq > 0 else 4.6))+1.5, 15.7, zq+(-4.6 if zq > 0 else 4.6), 14.9, .5, 1.0, pi/2)
    # the light directors in their tubs along her side, the landing officer's platform with its screen
    for sg, z in ((1, 48.6), (1, -52.4), (1, 107.4), (-1, 83.6), (-1, -44.6), (-1, -74.8)): x = sg*(C.E(sg, z)+1.7); tub(A, x, GAL+.35, z, .9, 1.0, n=20, floor=.1, cone=.9); mk51(A, x, GAL+.36, z, sg*1.4)
    x, z = C.E(1, -121)+.1, -121.0; A.slab(x, x+1.8, FD-.42, FD-.34, z-1.0, z+1.0, 'dark'); [A.rod((x+1.7, FD-.4, z+e), (x, GAL+.1, z+e), .05, 6, 'grey') for e in (-.9, .9)]; [A.rod((x+e, FD-.34, z+1.0), (x+e, FD+1.5, z+1.0), .02, 5, 'grey') for e in (.05, .85, 1.65)]; A.slab(x+.05, x+1.65, FD-.2, FD+1.5, z+.985, z+1.0, 'canvas')
    for sg, z, h in ((1, -58.6, 9.6), (1, 33.0, 9.6), (-1, 100.6, 9.6)): whip9(A, sg*(C.E(sg, z)+1.7), GAL-.1, z, h)


def sponsons(out):
    A = P('Sponsons'); out.append(A)
    for sg, x, z, v, _ in SQ: C.sponson(A, sg, x, z, v, QR, gap=pi if sg > 0 else 0, depth=3.6)
    C.edge_lift(A, 1, *SIDE_LIFT)


# ---- her fantail -----------------------------------------------------------------------------------------------------------------------------------------
def fantail(out):
    F = P('Fantail'); out.append(F); z = -118.06; y0 = L.sheer_at
    for x in (-7.6, -1.6, 4.6, 9.4): F.door(x, y0(z)+.16, z, 'z-', .76, 1.7)
    for x in (-9.4, -5.6, -3.6, .6, 2.6, 7.0): F.port(x, y0(z)+1.7, z, 'z-', .18); F.port(x, y0(z)+5.4, z, 'z-', .18)
    C.pillars(F, (-120.4, -125.2), y0, inset=.6)
    for sg in (1, -1):
        F.tube([(sg*4.0, y0(-123), -123.6), (sg*4.0, UND-.95, -123.6)], .18, 14, 'grey'); bitt(F, sg*(L.edge(-121)-1.1), y0(-121), -121.2, sg*-.25, .18, .64, .92); [chock(F, sg*(L.edge(q)-.26), y0(q), q, sg*-.3, 1.1, .44) for q in (-119.4, -123.6)]; mushroom(F, sg*5.6, y0(-122), -122.4, .4, 1.0); hatch(F, sg*2.4, y0(-121), -121.4, .95, 1.25); ready_box(F, sg*3.4, y0(-119), -119.4, 1.3, .9, .55, 0); hosereel(F, sg*8.2, y0(-119), -119.6, sg*pi/2, .42, .6)
    q = [(L.edge(z_)-.13, z_) for z_ in (-118.4, -120.6, -122.8, -124.6, -126.0, -127.0)]; lines_on(F, q+[(3.4, -127.45)], lambda x, z: y0(z)-.01, every=1.6); lines_on(F, [(-a, b) for a, b in q]+[(-3.4, -127.45)], lambda x, z: y0(z)-.01, every=1.6)
    x, zq, v = STERNQ; R = 2.55; wing_quad(F, 0, zq, v, R, (-pi/2, .85), n=10, h=1.4); F.lathe([(R-.06, -.12), (1.3, -1.7), (1.3, -3.4), (.4, -4.6), (0, -4.6)], 0, v, zq, 'y', 40, 'grey'); deck_plate(F, [(-1.7, -127.9), (1.7, -127.9), (1.7, -126.2), (-1.7, -126.2)], v-.01, .1); F.stairs((1.0, y0(-125), -124.6), (1.0, v, -126.3), .64); [F.front([(s*.4, v-.12), (s*2.3, v-.12), (s*1.1, v-2.4)], .06, zq+e, mat='grey') for s in (1, -1) for e in (.8, 1.6)]


# ---- the steel deck round her island: her four twins, the quads and directors between them ----------------------------------------------------------------
def beside(out):
    A = P('Island_Deck'); out.append(A); x1 = 17.3; a, b = IDK; o = [(-14.6, a), (-14.6, b), (-x1+1.4, b), (-x1, b-1.6), (-x1, a+1.6), (-x1+1.4, a)]
    A.prism(o, UND-.1, FD-.002, 'grey', top=False); A.prism(o, FD-.004, FD-.001, 'deck', bottom=False); A.tube([(x, FD-.03, z) for x, z in o], .06, 6, 'grey', closed=True); A.tube([(x, UND-.06, z) for x, z in o], .05, 6, 'grey', closed=True)
    for k in range(37): z = lerp(a+.8, b-.8, k/36); A.front([(-13.9, UND-.08), (-x1+.12, UND-.08), (-x1+.12, UND-.34), (-13.9, UND-1.9)], .07, z, mat='grey')
    for x, v, z, r in TWIN:
        hi = v > FD+1
        if hi:
            A.lathe([(2.35, FD-v-.02), (2.35, -.42), (3.1, -.1), (3.1, 0), (0, 0)], x, v, z, 'y', 52, 'grey'); A.lathe([(3.05, .004), (0, .004)], x, v, z, 'y', 52, 'deck'); [A.beam((x+2.36*math.sin(t), FD+.04, z+2.36*math.cos(t)), (x+2.36*math.sin(t), v-.4, z+2.36*math.cos(t)), .07, .09, 'grey') for t in [2*pi*k/14 for k in range(14)]]
            ring_ = ring_of(x, z, 3.04, n=40); lines_on(A, ring_+[ring_[0]], v, every=1.25); A.push(T(x, FD+.14, z) @ RY(pi/2)); A.door(0, 0, 2.33, 'z+', .66, 1.55); A.pop(); A.push(T(x, 0, z) @ RY(-pi/2)); A.rungs(0, FD+.2, v+.1, 3.08, 'z+', .42, .33, .06); A.pop()
        else: A.lathe([(2.9, FD-v-.02), (2.9, -.06), (2.75, 0), (0, 0)], x, v, z, 'y', 52, 'grey')
        d = 1 if r == 0 else -1; [A.locker(-16.6, FD, z+e, 1.3, .95, .5, pi/2, 'grey') for e in (3.6*d-.6*d,)]
    # a director's tall drum before her island and one abaft it, the quad's house with its curtain
    director_pit(A, XI, FD+4.3, 35.7, FD, .86, 1.12, 0); director_pit(A, XI, FD+5.0, -12.0, FD, .95, 1.18, pi)
    x, z, v, _ = ISQ[2]; h = [(x-2.3, -18.6), (x-2.3, -13.3), (x+2.3, -13.3), (x+2.3, -18.6)]; A.prism(h, FD-.02, v-.14, 'grey', bottom=False, top=False); [A.tube([(a_, w_, c) for a_, c in h], .04, 5, 'grey', closed=True) for w_ in (FD+.05, v-.18)]; deck_plate(A, [(x-2.45, -18.75), (x-2.45, -13.15), (x+2.45, -13.15), (x+2.45, -18.75)], v-.13, .1); wing_quad(A, x, z, v, QR+.1, (0, .85), n=10, h=1.45)
    X = x+2.3; A.slab(X-.02, X+.04, FD+.15, FD+2.4, -17.8, -14.6, 'grey'); [A.beam((X+.07, FD+.3+.2*i, -17.7), (X+.07, FD+.3+.2*i, -14.7), .05, .15, 'grey') for i in range(11)]; A.box(.4, .42, 3.5, X+.18, FD+2.62, -16.2, .05, 'grey'); A.door(x-2.3, FD+.15, -16.8, 'x-', .7, 1.6); A.port(x-2.3, FD+1.9, -14.4, 'x-', .17); A.rungs(x-1.2, FD+.2, v+.1, -18.6, 'z-', .42, .33, .11)
    # along its edge: lifelines, floats, nets; the tractor and the crash crew's gear
    for a_, b_ in ((-34.6, -26.6), (-19.0, -7.2), (7.2, 14.6), (26.0, 35.8), (43.2, 51.0)): lines_on(A, [(-x1+.1, a_), (-x1+.1, b_)], FD, every=1.6)
    for z in (-31.4, -10.4, 10.2, 32.2, 44.6): netbasket(A, -x1-.35, FD-.35, z, 2.7, .66, .75, 0)
    for z in (-26.6, 29.4): A.push(T(-15.9, FD+.05, z)); us.raft_flat(A, 0, .2, 0, 1.5, 2.7, .19); us.raft_flat(A, 0, .6, 0, 1.5, 2.7, .19); A.pop()
    x, z = -11.9, 33.2; A.box(1.3, .7, 2.1, x, FD+.62, z, .08, 'yellow'); [A.cyl(.32, .24, x+q*.62, FD+.32, z+w*.66, 'x', 14, .03, 'dark') for q in (-1, 1) for w in (-1, 1)]; A.box(.5, .4, .5, x, FD+1.1, z-.5, .04, 'dark')


# ---- her island ------------------------------------------------------------------------------------------------------------------------------------------
def IL(p): p.push(T(XI, 0, 0)); return p
def ns(w, a, b, n=10): return nose(w, a, b, n)
H1 = [(2.1, -4.9), (2.7, -4.4), (2.7, 28.9)]; H1N = ns(2.7, 28.9, 31.8)
def island(out):
    """Her island's foot, plated up plain from her flight deck to her flag bridge: its doors and scuttles, the banks of louvres, the pipes and trunks that run up it, the two platforms of light guns outboard."""
    B = IL(P('Island')); out.append(B); B.prism(M(H1+H1N), FD-.02, A1-.02, 'grey', top=False, bottom=False); B.prism(M(H1+H1N), A1-.04, A1-.02, 'deck', bottom=False)
    W = Wall(B, H1[1:3], FD, A1-.13, taken=((21.0, 3.4),)); W.door(W.z(-2.2), W.z(3.0), W.z(9.4), W.z(14.0), W.z(26.6)); W.put(21.0, FD+1.7, louvre, 2.6, 2.0, 11, w=3.3, sides=(1,)); W.put(6.0+4.4, FD+3.0, louvre, 1.5, .8, 6, w=1.8); W.fill(911, ('hose', 'jbox', 'pipes', 'stow', 'buoy', 'pipes3', 'lamp'), .5, .75); W.ports(2.75, 2.05); W.ports(1.75, 3.1); W.plates(1.9, (FD+2.2,))
    W = Wall(B, H1N[:-1], FD, A1-.13); W.ports(2.75, 1.7); W.plates(1.6, (FD+2.2,)); B.slab(-2.1, 2.1, FD, B1-.12, -4.94, -4.9, 'grey'); B.push(T(0, 0, -4.94) @ RY(pi)); B.door(.9, FD+.15, 0, 'z+', .7, 1.6); B.port(-.9, FD+1.8, 0, 'z+', .17); B.port(.9, FD+3.4, 0, 'z+', .17); B.pop()
    # the platforms outboard with her light guns in them
    for a, b in ((-6.5, 6.6), (15.5, 24.5)):
        o = [(-2.6, a), (-5.1, a), (-5.6, a+.6), (-5.6, b-.6), (-5.1, b), (-2.6, b)][::-1]; deck_plate(B, o, OY, .12); screen(B, o[1:-1], OY-.12, OY+1.2, every=.95)
        for z in ISO:
            if a < z < b: oerlikon_seat(B, OX, OY, z)
        for z in [lerp(a+.5, b-.5, i/5) for i in range(6)]: knee(B, (-2.7, z), (-5.5, z), OY-.12, 1.35, .06, True)
        [B.locker(-3.05, OY, z, 1.0, .9, .42, -pi/2, 'grey') for z in (lerp(a, b, .3), lerp(a, b, .7))]; B.stairs((-3.4, FD, b+2.0), (-3.4, OY, b+.05), .6)
    # her inboard side: the squadron's board, the crash crew's lockers, the fuel station's box
    for z in (-.4, 17.4): B.locker(2.98, FD, z, 1.5, 1.05, .55, pi/2, 'grey')
    B.box(.14, .6, 2.0, 2.8, FD+2.75, 24.2, .04, 'canvas'); B.box(.5, 1.0, 1.4, 2.95, FD+.55, 28.6, .05, 'grey')
    # pipes up it
    for sg, z, r, y1 in ((1, -3.2, .09, B1), (1, 11.6, .1, A2), (1, 12.1, .07, A2), (-1, 10.4, .13, B2), (-1, 11.0, .08, B2), (-1, 27.6, .07, A1), (1, 27.9, .08, A1)): x = sg*(2.7+r+.06); B.tube([(x, FD+.1, z), (x, y1-.15, z)], r, 9, 'grey'); [B.cube(r*2+.12, .06, r*2+.12, x, FD+k, z, 'grey') for k in (.9, 2.2, 3.5)]
    B.pop()


V1 = [(2.5, 13.6), (4.0, 14.2), (5.1, 16.6), (5.1, 28.3)]; V1N = ns(5.1, 28.3, 34.4, 14)                       # flag bridge
V2 = [(2.4, 13.0), (4.3, 13.8), (4.6, 15.4), (4.6, 26.6)]; V2N = ns(4.6, 26.6, 32.0, 14)                       # navigating bridge
H2 = [(2.45, -4.4), (2.45, 26.9)]; H2N = ns(2.45, 26.9, 29.6)
H3 = [(2.35, 13.4), (2.35, 25.0)]; H3N = ns(2.35, 25.0, 27.7)
def bridge(out):
    """Her bridges, one over another round her island's fore end: the flag bridge on its deep knees, the navigating bridge with her pilothouse glazed round its front, the quad in its tub over that, the open bridge about her forward director's foot."""
    B = IL(P('Bridge')); out.append(B)
    # the flag bridge
    o = M(V1+V1N); s = V1[1:]+V1N; full = s+[(-x, z) for x, z in reversed(s[:-1])]; deck_plate(B, o, A1, .13); screen(B, full, A1-.13, A1+1.5, every=.8, deflect=True)
    for sg in (1, -1):
        [knee(B, (sg*2.7, z), (sg*(5.0 if z > 16 else 4.0), z), A1-.13, 1.7, .07, True) for z in (14.6, 16.6, 18.6, 20.6, 22.6, 24.6, 26.6, 28.4)]; [knee(B, (sg*2.7*math.sin(t), 28.9+2.9*math.cos(t)), (sg*4.9*math.sin(t), 28.3+5.9*math.cos(t)), A1-.13, 1.7, .07, True) for t in (1.0, .5)]
        flagbag(B, sg*4.0, A1, 15.7, 1.6); lookout(B, sg*4.5, A1, 21.8, sg*pi/2); lookout(B, sg*4.4, A1, 24.8, sg*pi/2); lookout(B, sg*3.4, A1, 31.2, sg*.7); signal12(B, sg*4.3, A1, 27.8, sg*1.2, 1.35); pelorus(B, sg*1.6, A1, 33.0)
        lines_on(B, side([(3.9, 14.25), (2.6, 13.7)], sg), A1, every=1.2)
    knee(B, (0, 31.8), (0, 34.3), A1-.13, 1.7, .07, True); B.prism(M(H2+H2N), A1-.02, A2-.12, 'grey', top=False, bottom=False)
    W = Wall(B, H2, A1, A2-.16); W.door(W.z(-1.0), W.z(7.6), W.z(16.4), W.z(23.4)); W.fill(912, ('jbox', 'stow', 'hose', 'pipes', 'buoy'), .5, .7); W.ports(1.7, 2.1); W.plates(1.7); W = Wall(B, H2N[:-1], A1, A2-.16); W.ports(1.7, 1.0); W.plates(1.3)
    # the navigating bridge
    s = V2[1:]+V2N; full = s+[(-x, z) for x, z in reversed(s[:-1])]; deck_plate(B, M(V2+V2N), A2, .13); screen(B, full, A2-.13, A2+1.35, every=.8, deflect=True); g = [q for q in full if q[1] > 25]; glass_rail(B, g, A2+1.35)
    for sg in (1, -1):
        [knee(B, (sg*2.45, z), (sg*(4.5 if z > 15 else 4.2), z), A2-.13, 1.1, .06, True) for z in (14.4, 16.6, 18.8, 21.0, 23.2, 25.4)]; [knee(B, (sg*2.45*math.sin(t), 26.9+2.7*math.cos(t)), (sg*4.45*math.sin(t), 26.6+5.2*math.cos(t)), A2-.13, 1.1, .06, True) for t in (1.0, .5)]
        lookout(B, sg*4.0, A2, 24.6, sg*pi/2); lookout(B, sg*3.7, A2, 28.0, sg*.9); pelorus(B, sg*2.4, A2, 30.2); signal12(B, sg*4.0, A2, 16.8, sg*pi/2, 1.35); flagbag(B, sg*3.6, A2, 19.4, 1.5); uv.voice(B, sg*1.0, A2, 31.2); lines_on(B, side([(4.2, 13.85), (2.5, 13.1)], sg), A2, every=1.2); stair(B, (sg*3.4, A1, 20.0), (sg*3.4, A2, 18.0), .58)
    knee(B, (0, 29.6), (0, 31.9), A2-.13, 1.1, .06, True)
    # her pilothouse: plated aft, glazed right round its fore end
    B.prism(M([(2.35, 13.4), (2.35, 18.2)]), A2-.02, A3-.12, 'grey', top=False, bottom=False); f = [(2.35, 18.2), (2.35, 25.0)]+H3N; f = f+[(-x, z) for x, z in reversed(f[:-1])]; f = [q for i, q in enumerate(f) if not i or math.dist(q, f[i-1]) > 1e-3]; B.wall(f, A2-.02, A2+1.02, .05); framed(B, Line(f), A2+1.04, .86, .66, mull=.1, visor=.2, wipe=3); B.wall(f, A2+1.94, A3-.1, .05); B.prism([(x*.95, z-.1) for x, z in f], A2+.03, A3-.14, 'black', top=False, bottom=False); [B.tube([(x*1.006, v, z+.01) for x, z in f], .03, 5, 'grey') for v in (A2+.06, A2+1.02, A3-.16)]
    W = Wall(B, [(2.35, 13.4), (2.35, 18.2)], A2, A3-.14); W.door(W.z(14.4), W.z(17.0)); W.ports(1.65, 1.3); W.plates(1.2)
    # the quad's deck over it, its tub on the fore end
    V3 = [(2.3, 12.6), (3.4, 13.2), (3.4, 21.2)]; o = M(V3+[(2.3, 22.6)]); deck_plate(B, o, A3, .12); wing_quad(B, 0, 24.3, A3, 2.78, (pi/2, .9), n=11, h=1.5)
    for sg in (1, -1): screen(B, side([(3.4, 13.4), (3.4, 21.2), (2.6, 22.2)], sg), A3-.12, A3+1.2, every=.9); [knee(B, (sg*2.35, z), (sg*3.35, z), A3-.12, .9, .05, True) for z in (14.2, 16.2, 18.2, 20.2)]; stair(B, (sg*3.0, A2, 21.8), (sg*2.9, A3, 19.8), .54); pit(B, sg*2.75, A3+.5, 21.6, sg*.5, .95, 1.0) if False else None; B.locker(sg*2.95, A3, 15.4, 1.2, .95, .45, sg*pi/2, 'grey'); lookout(B, sg*2.9, A3, 17.6, sg*pi/2)
    for t in (.0, .55, -.55, 1.1, -1.1): knee(B, (2.0*math.sin(t), 25.2+1.9*math.cos(t)), (2.7*math.sin(t), 24.3+2.7*math.cos(t)), A3-.12, .8, .05, True)
    # the house under her open bridge, the open bridge, the director's tube
    h = M([(2.05, 12.9), (2.05, 20.0), (1.1, 21.3)]); B.prism(h, A3-.02, A4-.1, 'grey', top=False, bottom=False); W = Wall(B, [(2.05, 12.9), (2.05, 20.0)], A3, A4-.14); W.door(W.z(14.2)); W.ports(1.45, 1.6); W.plates(1.4); o = M([(2.2, 12.2), (3.5, 12.9), (3.7, 14.0), (3.7, 19.6), (2.0, 22.0)]); deck_plate(B, o, A4, .12)
    s = [(3.5, 12.9), (3.7, 14.0), (3.7, 19.6), (2.0, 22.0)]; full = s+[(-x, z) for x, z in reversed(s)]; screen(B, full, A4-.12, A4+1.25, every=.85, deflect=True)
    for sg in (1, -1): [knee(B, (sg*2.05, z), (sg*3.6, z), A4-.12, 1.0, .05, True) for z in (14.2, 16.4, 18.6)]; lookout(B, sg*3.1, A4, 15.0, sg*pi/2); lookout(B, sg*3.1, A4, 17.0, sg*pi/2); lookout(B, sg*2.5, A4, 20.3, sg*.8); signal12(B, sg*3.1, A4, 13.2, sg*2.0, 1.2); stair(B, (sg*2.8, A3, 14.0), (sg*2.8, A4, 12.4), .54); lines_on(B, side([(3.4, 12.85), (2.3, 12.25)], sg), A4, every=1.0)
    pelorus(B, 0, A4, 21.4); tube_house(B, 18.2, A4, A4+1.7, 1.56, rings=(A4+.1, A4+.9), door=None, rungs=None); uf.mk37f(B, 0, A4+1.7, 18.2, 4, 0); B.pop()


# ---- her tripod, the platform on it and what turns there --------------------------------------------------------------------------------------------------
def tripod(out):
    B = IL(P('Fire_Control')); out.append(B); zm = 13.2; pole(B, (0, A3, zm), (0, TP-.1, zm), lambda v: .4, 22)
    for sg in (1, -1): pole(B, (sg*2.15, B2+.05, 8.9+3.9), (sg*.5, TP-.15, 12.0), lambda v: .3, 18) if False else pole(B, (sg*3.0, B2, 11.0), (sg*.62, TP-.15, 12.6), lambda v: .31, 18); B.lathe([(.56, 0), (.56, .06), (.38, .3)], sg*3.0, B2, 11.0, 'y', 20, 'grey'); [B.rod((sg*lerp(3.0, .62, t), lerp(B2, TP-.15, t), lerp(11.0, 12.6, t)), (0, lerp(B2, TP-.15, t)+.3, zm), .07, 7, 'grey') for t in (.42, .7)]
    B.rungs(0, A4+.3, TP+.1, zm+.4, 'z+', .42, .33, .11); o = M([(1.6, 9.6), (2.3, 10.4), (2.3, 15.2), (1.4, 17.2)]); deck_plate(B, o, TP, .12, 'dark'); rails(B, o, TP, every=1.2)
    for z, w in ((10.6, 2.2), (zm, 2.2), (15.0, 2.2)): B.front([(-w, TP-.12), (w, TP-.12), (w, TP-.3), (.45, TP-1.3), (-.45, TP-1.3), (-w, TP-.3)], .07, z, mat='grey')
    B.side([(9.7, TP-.12), (17.1, TP-.12), (17.1, TP-.3), (zm+.5, TP-1.6), (zm-.5, TP-1.6), (9.7, TP-.3)], .08, 0, mat='grey')
    # the fighter directors' dish on its house at the fore end
    B.lathe([(.8, 0), (.8, .9), (.86, .95), (.86, 1.05), (.5, 1.15), (.46, 1.7), (0, 1.7)], 0, TP, 15.6, 'y', 26, 'grey'); [B.box(.16, 1.3, .5, q*.62, TP+2.1, 15.5, .04, 'grey') for q in (-1, 1)]; dish(B, 0, TP+2.55, 15.9, 1.25, 0, .08, solid=False)
    # her topmast: the homing beacon, the surface set at its head
    zt = 11.4; y1 = TP+10.0; pole(B, (0, TP, zt), (0, y1, zt), table([(TP, .2), (y1, .1)]), 14); B.rungs(0, TP+.3, y1-1.2, zt-.2, 'z-', .36, .33, .1); [B.rod((q*.05, TP+5.4, zt), (q*1.9, TP+.05, zt-1.4), .02, 5, 'rail') for q in (-1, 1)]
    deck_plate(B, ring_of(0, zt, .8, n=20), TP+6.4, .06, 'dark'); rails(B, ring_of(0, zt, .76, n=14), TP+6.4, every=.8); us_sg(B, 0, y1, zt); radar_ye(B, 0, TP+7.6, zt) if False else None; B.push(T(0, TP+4.2, zt+.0)); [B.rod((-.9*q, 0, .1), (.9*q, 0, .1), .03, 6, 'grey') for q in (1,)]; [B.box(.16, .5, .16, q*.85, .2, .1, .03, 'grey') for q in (-1, 1)]; B.pop()
    # her yard, its halyards down to the flag bags, the lamps at its arms
    zy, v, hy = zm-.55, TP-2.3, 8.0; B.tube([(-hy, v+.16, zy), (-hy*.5, v+.04, zy), (0, v, zy), (hy*.5, v+.04, zy), (hy, v+.16, zy)], .09, 9, 'grey')
    for q in (-1, 1):
        B.rod((q*.5, TP-.6, zy+.2), (q*hy*.62, v+.08, zy), .04, 6, 'grey'); B.rod((q*.45, v-2.2, zy+.2), (q*hy*.45, v, zy), .05, 6, 'grey'); [B.lathe([(.08, 0), (.08, .05), (.06, .06), (.06, .24), (.08, .25), (0, .33)], q*hy*t, v+.2, zy, 'y', 12, 'glass') for t in (.98, .8)]
        for t in (.46, .54, .62, .7, .78, .86, .94): B.box(.06, .14, .06, q*hy*t, v-.02, zy, .01, 'dark'); B.rod((q*hy*t, v-.08, zy), (q*(3.6+.6*t), A1+1.2, 15.6), .009, 3, 'rail')
    B.pop()


def us_sg(p, x, y, z): __import__('usn').radar_sg(p, x, y, z)


# ---- her stack ----------------------------------------------------------------------------------------------------------------------------------------------
LAMPS = [(XI+3.75, FD+10.9, 7.9, 1), (XI-3.75, FD+10.9, 7.9, -1)]
def stack(out):
    """One great flat-sided casing rounded off fore and aft, its uptakes side by side inside it; the lamps' platforms, the bedspring's bracket to starboard."""
    p = IL(P('Stack')); out.append(p); zc = 6.9; n = 44; hw, hl = 2.42, 4.75; r = 2.0
    O_ = [(hw*math.copysign(min(1, abs(math.cos(a))**.5), math.cos(a)), hl*math.copysign(min(1, abs(math.sin(a))**.8), math.sin(a))) for a in [2*pi*i/n for i in range(n)]]; pts = [(x, zc+z) for x, z in O_]; casing(p, pts, B2-.02, UT, 1.25, (B2+2.4, B2+4.7, UT-.3)); lip = [(x*1.05, zc+z*1.04) for x, z in O_]
    p.loft([[(x, UT-.5, z) for x, z in pts], [(x, UT, z) for x, z in lip], [(x, UT+.35, z) for x, z in lip], [(x*.94, UT+.35, zc+(z-zc)*.95) for x, z in lip], [(x*.94, UT-.4, zc+(z-zc)*.95) for x, z in lip]], 'grey', caps=False); p.prism([(x*.93, zc+(z-zc)*.94) for x, z in lip], UT-.45, UT-.4, 'dark', bottom=False)
    for a, b in ((2.75, 6.5), (7.3, 11.05)):                                                         # the uptakes' mouths under their bars
        o = M([(1.55, a), (1.55, b)]) if False else [(1.6, a+.4), (1.6, b-.4), (1.1, b), (-1.1, b), (-1.6, b-.4), (-1.6, a+.4), (-1.1, a), (1.1, a)]; p.wall(o, UT-.45, UT+.6, .06, closed=True); p.tube([(x, UT+.6, z) for x, z in o], .05, 6, 'grey', closed=True); p.prism(o, UT+.05, UT+.08, 'black', bottom=False); [p.beam((-1.55, UT+.5, lerp(a, b, t)), (1.55, UT+.5, lerp(a, b, t)), .05, .14, 'dark') for t in (.2, .4, .6, .8)]; p.beam((0, UT+.5, a), (0, UT+.5, b), .05, .14, 'dark')
    g = [(x*1.36, zc+z*1.16) for x, z in O_]; deck_plate(p, g, UT-.75, .08, 'dark'); lines_on(p, [(x*.985, z) for x, z in g+[g[0]]], UT-.75, every=1.35)
    for i in range(0, n, 4): a = pts[i]; b = g[i]; bracket(p, a, (b[0]*.98, b[1]), UT-.83, .9, .05)
    for q, zz, r_ in ((1, 11.0, .11), (1, 2.6, .14), (-1, 10.8, .14), (-1, 2.9, .11)): x = q*2.2; steam(p, [(x*1.12, B2+.2, zz), (x*1.12, UT+.5, zz), (x*1.08, UT+1.0, zz-.12)], r_, .2, 1.9, sec=10)
    p.rungs(2.42, B2+.3, UT-.7, 6.9, 'x+', .42, .33, .11); p.rungs(-2.42, B2+.3, UT-.7, 9.0, 'x-', .42, .33, .11)
    for sg in (1, -1):                                                                        # the lamps' platforms on its flanks
        v = LAMPS[0][1]; o = [(2.3, 3.6), (4.1, 4.4), (4.9, 6.2), (4.9, 9.2), (4.1, 10.4), (2.3, 10.9)]; deck_plate(p, side(o, sg), v, .12); screen(p, side(o[1:-1], sg), v-.12, v+1.15, every=.9); [knee(p, (sg*2.42, z), (sg*(4.8 if 6 < z < 9.5 else 4.1), z), v-.12, 1.5, .06, True) for z in (4.6, 6.4, 8.0, 9.4)]; p.locker(sg*2.8, v, 5.2, 1.0, .9, .45, sg*pi/2, 'grey')
    # the air search bedspring on its arm to starboard, the after set's on its pole
    q = -4.6; deck_plate(p, [(-2.3, 2.6), (-5.6, 2.6), (-5.6, 4.9), (-2.3, 4.9)], UT-2.0, .1, 'dark'); lines_on(p, [(-2.4, 2.65), (-5.55, 2.65), (-5.55, 4.85), (-2.4, 4.85)], UT-2.0, every=1.2); [knee(p, (-2.42, z), (-5.5, z), UT-2.1, 2.0, .07, True) for z in (2.9, 4.6)]; us.radar_sk(p, q, UT-2.0, 3.75)
    zp = 2.3; lattice(p, (0, B2, zp-1.2) if False else (0, UT+.35, 6.9), (0, UT+5.0, 6.9), .8, .5, 4, r0=.05, r1=.04, ladder=True); deck_plate(p, ring_of(0, 6.9, .85, n=18), UT+5.0, .06, 'dark'); rails(p, ring_of(0, 6.9, .8, n=12), UT+5.0, every=.8); __import__('usn').radar_sc(p, 0, UT+5.05, 6.9)
    p.pop()


# ---- abaft it: her after director, the quad on her island's after end ------------------------------------------------------------------------------------------
def after_island(out):
    B = IL(P('After_Island')); out.append(B); h = M([(1.9, -4.7), (2.4, -4.2), (2.4, 13.0)]); B.prism(h, A2-.14, B2-.12, 'grey', top=False, bottom=False); W = Wall(B, [(2.4, -4.2), (2.4, 12.4)], A2, B2-.14); W.ports(.9, 1.9); W.plates(1.8); B.prism(M([(2.45, -4.4), (2.45, 13.7)]), A2-.13, A2-.115, 'deck', bottom=False)
    # the after quad's platform, thrown out over her deck on two struts
    deck_plate(B, [(2.6, -5.0), (2.6, -7.2), (-2.6, -7.2), (-2.6, -5.0)], B1-.01, .12); wing_quad(B, 0, -7.7, B1, 2.8, (-pi/2, .9), n=11, h=1.5)
    for q in (-1, 1): B.beam((q*1.6, FD+1.5, -4.95), (q*1.6, B1-.2, -8.9), .16, .22, 'grey'); knee(B, (q*2.3, -4.9), (q*2.3, -7.4), B1-.12, 1.6, .06, True)
    B.slab(-2.4, 2.4, B1-.1, B2-.13, -4.74, -4.7, 'grey') if False else None; B.push(T(0, 0, -4.7) @ RY(pi)); B.door(.0, B1+.15, .02, 'z+', .7, 1.6); B.pop(); B.prism(M([(2.4, -4.68), (2.4, -4.2)]), B1-.1, B2-.12, 'grey', top=False, bottom=False)
    # the long screened gallery either side at the height of her flag plot
    for sg in (1, -1):
        v = FD+6.3; o = [(2.4, -3.9), (3.9, -3.9), (4.5, -3.1), (4.5, 5.2), (3.6, 6.6), (2.4, 6.6)]; deck_plate(B, side(o, sg), v, .12); screen(B, side(o[1:-1], sg), v-.12, v+1.25, every=.9); [knee(B, (sg*2.45, z), (sg*4.4, z), v-.12, 1.4, .06, True) for z in (-3.0, -.8, 1.4, 3.6, 5.4)]; B.push(T(sg*3.95, v+.45, -1.6)); us.raft_flat(B, 0, 0, 0, 1.0, 2.4, .16); B.pop(); lookout(B, sg*3.7, v, 2.6, sg*pi/2)
    # her after director's deck: its bulwark, floats on its side, the light director's tub on its after end, the ensign's gaff
    V = [(1.6, -5.2), (3.2, -4.6), (4.2, -3.2), (4.2, 1.6), (3.0, 3.0), (2.4, 3.0)]; deck_plate(B, M(V), B2, .12); [screen(B, side(V[:5], sg), B2-.12, B2+1.35, every=.85) for sg in (1, -1)]; [knee(B, (sg*2.4, z), (sg*4.1, z), B2-.12, 1.2, .06, True) for sg in (1, -1) for z in (-3.0, -1.2, .6)]
    tube_house(B, -1.0, B2, FD+11.0, 1.56, rings=(B2+.1, B2+1.2), door=None, rungs=None); uf.mk37f(B, 0, FD+11.0, -1.0, 4, 0)
    pit(B, 0, B2+.75, -5.9, pi, 1.15, 1.05, .9); B.tube([(0, B2+1.6, -7.0), (0, B2+7.2, -10.2)], .055, 8, 'grey')
    for sg in (1, -1): B.push(T(sg*4.24, B2+.62, -.9) @ RY(sg*pi/2)); B.box(1.7, .95, .12, 0, 0, .1, .02, 'grey'); [B.box(.06, 1.05, .2, e, 0, .14, .01, 'grey') for e in (-.85, -.28, .28, .85)]; [B.beam((-.85, e, .2), (.85, e, .2), .06, .06, 'grey') for e in (-.45, 0, .45)]; B.pop(); lookout(B, sg*3.6, B2, .6, sg*pi/2); lookout(B, sg*3.4, B2, -3.4, sg*2.2); stair(B, (sg*3.4, FD+6.3, 4.2), (sg*3.2, B2, 2.4), .54); signal12(B, sg*2.9, B2, 2.0, sg*pi/2, 1.25)
    B.pop()


# ---- the lattice masts along her starboard side, her aerials --------------------------------------------------------------------------------------------------------
def masts(out):
    A = P('Radio_Masts'); out.append(A); w = P('Rigging'); out.append(w); H = []
    for z in (127.0, 56.4, -74.6 if False else -72.8, -120.4): H.append(C.mast(A, -1, 16.6, z, FD-.6, 14.2))
    C.aerials(w, H[1], H[0], 1.1); C.aerials(w, H[3], H[2], .9); q = Vector((XI, TP+9.0, 11.4))
    for s_ in (-1, 1): wire(w, (XI+s_*.6, TP+6.4, 11.4), (XI+s_*2.0, UT+.5, 2.6), .3); stay(w, (XI+s_*2.6, A4+1.2, 21.0), (XI+s_*.6, TP-.2, 16.4)) if False else None
