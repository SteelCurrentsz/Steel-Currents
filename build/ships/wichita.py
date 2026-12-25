"""Steel Currents: Naval Battles. USS Wichita (CA-45) as she fought in the Pacific in 1944 and
1945: nine 8-inch in three triples, the first American cruiser to carry the 5-inch/38, four of
her eight shut in and four open in her waist, four quadruple Bofors and four twins, eighteen
Oerlikons, two round funnels, her aeroplanes and their hangar aft.

Her hull, her sheer, her counter and stern, her deck levels aft and the way her sort was laid
out are off the Navy's booklet of general plans of USS Phoenix (CL-46), whose hull she shares.
No plan of her own upperworks is to be had here: they are placed off her photographs, abeam in
April 1942 (80-G-21010) and May 1944 (NH 90428), from the air in May 1940 (NH 93145) and at
Scapa Flow (NH 97884), where a turret, a funnel or a mast agrees to within a frame from one to
the next. Positions are frames (Z), feet of half-breadth, feet over her base line (y). Her big
searchlights are the game's own (shared/lampSeats.js), and so are her catapults' girders."""
from common import *
from hullform import number, FT
from wichita_lines import L, STATIONS, STERN
from parts import anchor, bilge_keel, rudder
import usn_cruiser as us
import guns as light
from usn import five38e
from usn_cruiser import *
from usn_battleship import PED, side, dress, light_shield, deck_quad, seat4, rangefinder
from decks import *

Z, y = L.z, L.y
P.port_seg = 12; P.door_seg = 2; tube_ = P.tube
P.tube = lambda s, pts, r, seg=8, *a, **k: tube_(s, pts, r, 4 if r <= .052 and seg == 5 else seg, *a, **k)
CAM = .022
K_ = Deck(L, CAM); MD, ME = K_.MD, K_.ME
S1, S2, S3, S4, S5 = (y(h) for h in (50.4, 58.8, 67.2, 75.3, 83.3))                  # her decks forward: over her main deckhouse, the superstructure deck, flag, navigating and open bridges
A2, A3, A4 = y(58.8), y(66.6), y(73.8)                                              # aft: upper level, after control, its top
DF34, DF33, DA34, DA33 = y(98.0), y(88.6), y(85.4), y(74.2)                         # her directors' roller paths


def O(half): return [(w*FT, Z(f)) for w, f in half]
def M(half): return mirror(O(half))
def S(half, sg): return side(O(half), sg)
def corner(w, f0, f1, k=.42, c=.8): return [(w, f0), (w, f1+c), (w-c*4*k*1.3, f1)]


KINDS = {'t203b3': us.KINDS['t203b3'], 's38e': (five38e, 1), 's38o': (light.five38, 1), 'aa4': us.KINDS['aa4'], 'aa2': light.KINDS['aa2'], 'aa1': light.KINDS['aa1']}
TT = [(37.6, y(47.4)), (48.1, y(57.0)), (117.4, y(47.3))]
FE = [(0, 54.6, y(63.2)+.14, 0), (21.6, 67.3, S1+.14, .5), (0, 110.0, S1+.14, pi)]                              # her shut 5-inch: hw, frame, floor, rest
FO = [(24.9, 90.2, y(43.9), 1.2), (24.8, 99.9, y(43.9), 1.95)]                                            # and her open ones in her waist
QR = 9.2; QD = [(19.6, 57.6, y(51.3), 1.0), (19.4, 105.0, y(51.6), 2.1)]                                   # her quads
TW = [(24.4, 78.6, y(52.2), 1.4), (22.4, 124.2, y(45.6), 2.1)]                                            # her twins
OE = [(4.6, 9.0, None, .4), (18.0, 62.4, S3, 1.2), (18.0, 65.0, S3, 1.5), (25.4, 83.2, S1, 1.5), (25.4, 85.4, S1, 1.6), (13.6, 97.4, A2, 1.5), (13.6, 99.8, A2, 1.7), (17.6, 144.6, None, 2.2), (15.4, 147.3, None, 2.6)]
def at(w, f, v): return MD(w*FT, Z(f)) if v is None else v


SEATS = [('t203b3', f'Turret_{i+1}', 0, v, Z(f), pi if i == 2 else 0) for i, (f, v) in enumerate(TT)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (w, f, v, a) in enumerate(FE):
        if w or sg > 0: SEATS.append(('s38e', f'Five_{s}{i+1}' if w else f'Five_{"F" if i == 0 else "A"}', sg*w*FT, v, Z(f), sg*a if w else a))
    for i, (w, f, v, a) in enumerate(FO): SEATS.append(('s38o', f'Open_Five_{s}{i+1}', sg*w*FT, v+.02, Z(f), sg*a))
    for i, (w, f, v, a) in enumerate(QD): SEATS.append(('aa4', f'Quad_{s}{i+1}', sg*w*FT, v+PED+.05, Z(f), sg*a))
    for i, (w, f, v, a) in enumerate(TW): SEATS.append(('aa2', f'Twin_{s}{i+1}', sg*w*FT, v+.14, Z(f), sg*a))
    for i, (w, f, v, a) in enumerate(OE): SEATS.append(('aa1', f'Oerlikon_{s}{i+1}', sg*w*FT, at(w, f, v)+.03, Z(f), sg*a))

SHEET = {'main': ['t203b3'], 'sec': ['s38e', 's38o'], 'aa': [
    ('aa4', '40mm Bofors quad', 40, .26, 3400, 'quad', (-.26, 1.57), ['Her four quadruple Bofors, abreast her forward 5-inch and abreast her after control.']),
    ('aa2', '40mm Bofors twin', 40, .3, 3400, 'bofors', (-.26, 1.57), ['Four twins, abreast her fore funnel and on her quarterdeck.']),
    ('aa1', '20mm Oerlikon', 20, .1, 1800, 'oer', None, ['Eighteen single Oerlikons.'])]}
FIT = dict(seed=45, dense=1.4, bridges=('Bridge', 'Navigating_Bridge', 'Fire_Control', 'After_Control'))
VIEWS = {'bow': ((62, 24, 138), (0, 7, 22), 32), 'quarter': ((-62, 25, -140), (0, 6, -22), 32), 'port': ((245, 14, 0), (0, 10, 0), 44), 'stbd': ((-245, 14, 0), (0, 10, 0), 44), 'top': ((0, 256, 0), (0, 0, .01), 43),
         'bridge': ((30, 27, 52), (0, 16, 14), 38), 'bridgeaft': ((-34, 29, -16), (0, 15, 10), 40), 'fcsl': ((22, 18, 98), (0, 6, 62), 42), 'waist': ((42, 19, -10), (0, 9, -8), 48), 'waist2': ((-42, 20, 16), (0, 10, -6), 46),
         'after': ((30, 24, -62), (0, 10, -34), 40), 'quarterdeck': ((-28, 22, -98), (0, 6, -64), 44), 'stern': ((24, 12, -118), (0, 3, -86), 38), 'under': ((38, -14, -118), (0, -4, -72), 34), 'mast': ((26, 38, 34), (0, 28, 8), 40)}
LAMPS = []


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=34, camber=CAM, across=12, paint=lambda z: 'wood'); H.crease = 40; out.append(H)
    underwater(out); sides(out); forecastle(out); fore_house(out); bridge(out); nav_bridge(out); control(out); funnels(out); galleries(out); masts(out)
    waist(out); after_house(out); after(out); quarterdeck(out); rigging(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t203b3': 30, 's38e': 26})


# ---- below her waterline ---------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K)
    # her skeg: the deadwood standing down under the rise of her after body, rounded up at its heel
    a = [(Z(f), y(L.k(f)+1.0)) for f in (116, 119, 121.5, 124, 126.5, 128.6, 129.6)]; prof = [(Z(116), y(.0)), (Z(126.4), y(-.02)), (Z(127.2), y(.5)), (Z(127.9), y(2.2)), (Z(128.8), y(5.0)), (Z(129.6), y(6.9))]; K.side(prof+a[::-1][1:-1], .4, 0, mat='hull', c=.13)
    K_.screws(K, [(20.6, 105.6, 11.4, 22.4, 125.4, 8.0, ((123.8, 14.0, 24.6), (113.6, 15.8, 26.0)), 4.6), (10.4, 115.6, 9.4, 10.2, 137.4, 6.9, ((135.2, 3.6, 15.6),), 9.0)])
    rudder(K, [(y(.3), Z(140.2)), (y(6.6), Z(139.9)), (y(9.4), Z(139.6)), (y(14.2), Z(139.7))], [(y(.3), Z(145.7)), (y(8), Z(145.9)), (y(14.9), Z(145.9))], .62); K.lathe([(.42, y(13.0)), (.42, y(16.4))], 0, 0, Z(142.3), 'y', 20, 'hull')
    bilge_keel(K, L, Z(96), Z(56), y=lambda z: y(6.0-.9*((z-Z(76))/(Z(56)-Z(76)))**2), d=.85)


# ---- on her side ----------------------------------------------------------------------------------------
def sides(out):
    F = P('Hull_Fittings'); out.append(F)
    F.tube([(0, y(h), Z(L.stem(h))+.02) for h in (1.4, 2.6, 5, 9, 14, 20, 26, 32, 38, 43, 47, 50.6)], .075, 8, 'hull')
    for sg in (1, -1):
        F.tube([(sg*(ME(z)+.014), L.sheer(z)+.014, z) for z in [lerp(Z(150.3), Z(-1.1), i/110) for i in range(111)]], .055, 6, 'grey')                              # her waterway bar
        def scuttle(f, h, r=.15):
            z, v = Z(f), y(h); x = L.half(z, v); dz = L.half(z+.2, v)-L.half(z-.2, v); dy = L.half(z, v+.15)-L.half(z, v-.15); F.push(T(sg*x, v, z) @ RY(sg*(pi/2-math.atan2(dz, .4))) @ RX(math.atan2(dy, .3))); F.port(0, 0, 0, 'z+', r); F.pop()
        for f in range(16, 146, 3):
            if f % 9 or f > 40: scuttle(f+.4, L.d(f)-4.0)
        for f in range(24, 132, 5): scuttle(f+.2, L.d(f)-11.6, .14)
        for f in (6.8, 50.9, 71.9, 95.9, 126.2):                                        # rungs up her side
            z = Z(f); v = y(30.0); h1 = L.sheer(z)-.35
            while v < h1: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.11), v, z-.2), (sg*(x+.11), v, z+.2), (sg*(x-.02), v, z+.2)], .016, 4, 'rail'); v += .36
        for f in range(26, 144, 8): z = Z(f); h = L.d(f); F.tube([(sg*(L.half(z, y(h-1.9))-.05), y(h-1.9), z), (sg*(L.half(z, y(h-1.9))+.1), y(h-2.1), z), (sg*(L.half(z, y(h-6))+.09), y(h-6), z)], .05, 6, 'grey')
        # her boat boom housed along her side, forward; her accommodation ladder triced up aft
        v = lambda z: L.sheer(z)-.62; q_ = [(sg*(L.half(z, v(z))+.22), v(z), z) for z in [lerp(Z(62), Z(51.6), i/6) for i in range(7)]]; F.tube(q_, .14, 10, 'wood'); [F.cube(.42, .1, .14, q_[k][0]-sg*.13, q_[k][1]-.16, q_[k][2], 'grey') for k in (0, 3, 6)]
        z0, z1 = Z(118.6), Z(114.2); x, v = sg*(ME(Z(116.4))+.5), L.sheer(Z(116))-.5; F.stairs((x, v-.05, z0), (x, v+.02, z1), .82); [F.beam((sg*(ME(e)-.3), v-.2, e), (x+sg*.44, v-.16, e), .09, .11, 'grey') for e in (z0+.4, (z0+z1)/2, z1-.4)]; F.box(1.0, .08, 1.3, sg*(ME(Z(113.6))+.45), L.sheer(Z(113.6)), Z(113.4), .02, 'grey')
        # the net floats' baskets along her deck edge, the smoke pipe's guard at her stern
        z = Z(139.0); F.push(T(sg*(ME(z)+.12), L.sheer(z)-.55, z) @ RY(sg*pi/2)); F.ring(.36, .07, 0, 0, .06, ax='z', seg=18, sec=6, mat='canvas'); [F.beam((a, .5, 0), (a, -.5, 0), .05, .06, 'grey') for a in (-.3, .3)]; F.pop()
    N_ = P('Hull_Number'); N_.solid = True; out.append(N_); number(N_, L, '45', Z(9.6), y(39.6), .95, lift=.03); number(N_, L, '45', Z(141.0), y(37.0), .75)


# ---- her forecastle ---------------------------------------------------------------------------------------------
def forecastle(out):
    F = P('Forecastle'); out.append(F); anchor(F, L, Z(5.2), y(43.6), 1.0)
    for sg in (1, -1):
        h, w = (sg*.95, Z(6.6)), (sg*1.25, Z(22.4)); n = 22
        F.cable([(lerp(h[0], w[0], i/n), MD(1, lerp(h[1], w[1], i/n))+.11, lerp(h[1], w[1], i/n)) for i in range(n+1)]+[(sg*1.3, MD(0, Z(24.0))+.48, Z(23.8))], .075)
        F.lathe([(.5, 0), (.5, .15), (.35, .26), (.23, .26), (.23, .02), (0, .02)], h[0], MD(1, Z(6.4)), Z(6.4), 'y', 22, 'grey')
        for f in (10.6, 14.2, 18.0): z = Z(f); xx = lerp(h[0], w[0], (h[1]-z)/(h[1]-w[1])); F.box(.42, .3, .9, xx, MD(1, z)+.17, z, .04, 'grey'); F.beam((xx, MD(1, z)+.28, z), (xx, MD(1, z)+.58, z-.36), .075, .075, 'dark')
        x, z = sg*1.35, Z(24.4); v = MD(x, z); s = 1.0; F.lathe([(a*s, b*(.55+.45*s)) for a, b in ((.86, -.03), (.86, .07), (.7, .12), (.58, .22), (.42, .34), (.38, .68), (.44, .92), (.62, 1.04), (.62, 1.16), (.5, 1.26), (0, 1.28))], x, v, z, 'y', 32, 'grey')
        for i in range(8): a = 2*pi*i/8; F.beam((x+.41*s*math.cos(a), v+.3*s, z+.41*s*math.sin(a)), (x+.46*s*math.cos(a), v+.9*s, z+.46*s*math.sin(a)), .07, .07, 'grey')
        F.box(1.5, .05, 16.6, sg*1.15, MD(1.1, Z(15.4))+.012, Z(15.4), .02, 'dark')
        for x, f in ((.7, 26.2), (3.3, 25.0)): F.lathe([(.12, 0), (.09, .76), (0, .78)], sg*x, MD(x, Z(f)), Z(f), 'y', 12, 'grey'); F.handwheel(.26, sg*x, MD(x, Z(f))+.86, Z(f), ax='y', mat='dark', knob=False)
        paravane(F, sg*3.9, MD(3.9, Z(32.2))+.5, Z(32.4), pi); x, z = sg*(ME(Z(29.6))-.8), Z(29.6); v = MD(x, z); F.lathe([(.2, 0), (.2, .1), (.12, .22), (.11, 1.3), (0, 1.3)], x, v, z, 'y', 14, 'grey'); F.tube([(x, v+1.1, z), (x, v+2.5, z), (x+sg*.3, v+3.1, z), (x+sg*1.6, v+3.5, z)], .08, 10, 'grey'); F.rod((x+sg*1.5, v+3.45, z), (x+sg*1.5, v+2.2, z), .014, 4, 'rail')
        for f, ww, r, hh in ((21.0, 3.1, .34, .95), (28.0, 2.2, .4, 1.05), (41.4, 6.6, .42, 1.1), (44.6, 7.2, .36, 1.0)): mushroom(F, sg*ww, MD(ww, Z(f)), Z(f), r, hh)
        x, z = sg*OE[0][0]*FT, Z(OE[0][1]); oerlikon_seat(F, x, MD(x, z), z); ready_box(F, sg*5.6*FT, MD(1.7, Z(11.6)), Z(11.4), 1.1, .8, .5, pi)
        hatch(F, sg*5.0, MD(5, Z(38.8)), Z(39.2), .9, 1.3) if sg > 0 else hosereel(F, -5.0, MD(5, Z(39)), Z(39), pi/2, .4, .65)
    e = O([(7.6, 11.0), (8.4, 9.4), (7.2, 7.0), (4.6, 5.6)]); light_shield(F, e+[(0, Z(5.2))]+[(-a, b) for a, b in e[::-1]], MD, 1.15)                    # the screen round the guns in her eyes
    q = O([(18.4, 31.4), (12.0, 30.2), (5.0, 29.4)]); q = q+[(0, Z(29.2))]+[(-a, b) for a, b in q[::-1]]; F.wall(q, lambda a, b: MD(a, b)-.05, lambda a, b: MD(a, b)+.75, .05); F.tube([(a, MD(a, b)+.75, b) for a, b in q], .045, 6, 'grey')      # her breakwater
    for (a, b), (c, d) in zip(q, q[1:]):
        for t in (.25, .75): x, z = lerp(a, c, t), lerp(b, d, t); F.push(T(x, MD(x, z), z-.04)); F.side([(0, 0), (0, .7), (-.1, .7), (-.62, .05), (-.62, 0)], .04, 0, mat='grey'); F.pop()
    for x, f, w, l in ((0, 20.4, .85, 1.0), (0, 13.0, .8, .9), (0, 27.6, .85, 1.0)): hatch(F, x, MD(x, Z(f)), Z(f), w, l)
    K_.lines(F, -.9, 4.4, 1.5); K_.lines(F, 11.6, 31.0, 1.7); K_.lines(F, 32.4, 50.4, 1.7)
    K_.gear(F, (1.4, 7.6, 17.4, 26.0, 40.6), (15.4, 34.6), (), nets=(36.8,), rafts=())
    a = Z(-.6); b = MD(0, a); F.tube([(0, b, a), (0, b+5.2, a+.25)], .05, 8, 'grey'); F.lathe([(.09, 0), (.09, .09), (0, .13)], 0, b+5.2, a+.25, 'y', 10, 'grey')
    K_.barbette(F, TT[0][0], TT[0][1], 3.32); K_.barbette(F, TT[1][0], TT[1][1], 3.32)
    for sg in (1, -1): F.push(T(0, 0, Z(TT[1][0])) @ RY(sg*1.9)); F.rungs(0, MD(0, Z(48))+.3, TT[1][1]-.3, 3.33, 'z+', .42, .33, .11); F.pop()


# ---- her forward deckhouses --------------------------------------------------------------
H0 = [(10.2, 73.8), (27.6, 73.0), (28.0, 70.6), (28.0, 63.6), (21.0, 62.8), (21.0, 61.4), (12.0, 57.4), (12.0, 53.6), (7.4, 52.0)]
D1 = [(10.6, 74.0), (28.4, 73.2), (30.0, 71.2), (30.4, 67.6), (30.0, 64.8), (28.4, 63.3), (21.4, 62.5), (12.4, 60.4), (12.4, 53.4), (7.7, 51.6)]
H1 = [(9.0, 73.0), (13.4, 72.2), (13.4, 60.4), (9.6, 57.6), (9.6, 53.2), (6.2, 51.8)]
D2 = [(9.4, 73.4), (17.4, 72.4), (17.4, 69.6), (14.0, 69.0), (14.0, 60.2), (10.6, 57.0), (10.6, 53.6), (8.2, 52.3), (4.0, 51.6)]


def fore_house(out):
    A = P('Deckhouse_Forward'); out.append(A); q = O(H0); o = mirror(q); A.prism(o, lambda x, z: MD(x, z)-.06, S1-.03, 'grey', top=False, bottom=False); A.tube([(x*1.003, MD(x, z)+.04, z) for x, z in o], .05, 5, 'grey', closed=True); deck_plate(A, M(D1), S1, .1); v = S1-.98
    dress(A, q, v, door=((0, .4), (1, .5), (2, .16), (2, .5), (2, .84), (3, .5), (5, .6), (6, .5), (7, .3)), sill=MD(4, Z(62))+.16, every=2.2, r=.16)
    B = P('Deckhouse_Upper'); out.append(B); q1 = O(H1); house(B, mirror(q1), S1, S2-.03, lip=.03); dress(B, q1, S1+1.42, door=((0, .5), (1, .14), (1, .66), (3, .5), (4, .3)), sill=S1+.15, every=2.1, r=.16); deck_plate(B, M(D2), S2, .1)
    # her forward 5-inch on its drum, high enough to look over No.2, the walk round it
    z5, v5 = Z(FE[0][1]), y(63.2); B.lathe([(2.0, 0), (2.0, v5-S2-.3), (2.12, v5-S2-.1), (0, v5-S2-.1)], 0, S2, z5, 'y', 48, 'grey'); w5 = ring_of(0, z5, 2.75, n=36); B.prism(w5, v5-.1, v5, 'grey', top=False); B.prism(w5, v5-.001, v5+.001, 'deck', bottom=False); B.tube([(x, v5-.05, z) for x, z in w5], .05, 5, 'grey', closed=True); B.lathe([(1.9, -.02), (1.9, .1), (1.76, .14), (0, .14)], 0, v5, z5, 'y', 44, 'grey')
    for k in range(10): a = 2*pi*(k+.5)/10; B.push(T(0, 0, z5) @ RY(a)); B.side([(1.98, v5-.12), (2.7, v5-.12), (1.98, v5-.85)], .05, 0, mat='grey'); B.pop()
    for a, h in ((2.2, 0), (-2.2, 0)): B.push(T(0, S2+.12, z5) @ RY(a)); B.door(0, 0, 1.98, 'z+', .6, 1.05); B.pop()
    B.push(T(0, 0, z5) @ RY(pi*.62)); B.rungs(0, S2+.2, v5, 2.0, 'z+', .4, .33, .11); B.pop()
    lines_on(B, [(x*.985, z) for x, z in mirror(O([(10.6, 57.0), (10.6, 53.6), (8.2, 52.3), (4.0, 51.6)]))], S2, every=1.3)
    for sg in (1, -1):
        X = 'x+' if sg > 0 else 'x-'
        # the shut 5-inch abreast her bridge on her deck's bulge, the brackets under it
        w, f, vv, _ = FE[1]; x, z = sg*w*FT, Z(f); A.lathe([(1.9, -.02), (1.9, .1), (1.76, .14), (0, .14)], x, S1, z, 'y', 44, 'grey'); lines_on(A, [(a*.99, b) for a, b in S([(28.4, 73.0), (30.0, 71.2), (30.4, 67.6), (30.0, 64.8), (28.4, 63.4), (21.6, 62.6)], sg)], S1, every=1.5)
        for f_ in (71.0, 68.8, 66.6, 64.6): bracket(A, (sg*28.0*FT, Z(f_)), (sg*30.0*FT, Z(f_)), S1-.1, .5, .05)
        # the quad abreast her forward 5-inch, its tower off her main deck
        w, f, vq, _ = QD[0]; x, z = sg*w*FT, Z(f); K_.quad_tower(A, sg, w, f, vq, QR*FT, (-pi/2-.5, D(40)), foot=.62); seat4(A, x, vq, z)
        ready_box(A, sg*15.6*FT, S1, Z(70.4), 1.2, .85, .5, sg*pi/2); ready_box(A, sg*15.6*FT, S1, Z(63.6), 1.2, .85, .5, sg*pi/2); A.stairs((sg*24.0*FT, MD(7, Z(76.0)), Z(75.8)), (sg*24.0*FT, S1, Z(73.2)), .72); B.stairs((sg*15.6*FT, S1, Z(74.0)), (sg*15.6*FT, S2, Z(72.2)), .62)
        hosereel(A, sg*13.0*FT, MD(4, Z(59.6)), Z(59.4), sg*pi/2, .4, .65); mushroom(A, sg*25.0*FT, MD(7.6, Z(61.6)), Z(61.6), .4, 1.0); mushroom(B, sg*16.0*FT, S2, Z(71.0), .3, .8)
        for f_ in (70.4, 71.6): bracket(B, (sg*13.4*FT, Z(f_)), (sg*17.2*FT, Z(f_)), S2-.1, .9, .05)
        lines_on(B, S([(9.6, 73.3), (17.2, 72.3), (17.2, 69.8), (14.0, 69.1)], sg), S2, every=1.3)


# ---- her bridge ---------------------------------------------------------------------------------------------------
H2 = [(9.0, 71.0), (12.8, 70.2), (12.8, 61.4), (9.4, 58.9), (4.4, 58.2)]
D3 = [(9.4, 72.0), (16.0, 71.0), (16.0, 67.2), (21.6, 66.6), (22.4, 64.6), (22.4, 62.6), (21.4, 60.9), (15.4, 60.6), (10.4, 58.4), (4.8, 57.7)]
H3 = [(8.6, 70.2), (12.0, 69.4), (12.0, 61.5), (8.9, 59.1), (4.2, 58.5)]
D4 = [(9.0, 71.4), (15.4, 70.4), (15.4, 61.0), (10.4, 58.1), (4.8, 57.4)]
D5 = [(8.8, 71.0), (14.0, 70.0), (14.0, 60.9), (10.0, 58.3), (4.8, 57.6)]


def windows(B, F_, v, step=.74, wmax=.58, h=.56):
    """A row of square windows close together round a wall, each under its visor."""
    for (ax, az), (bx, bz) in zip(F_, F_[1:]):
        l = math.dist((ax, az), (bx, bz)); n = max(1, round(l/step)); w = math.atan2(bz-az, -(bx-ax))
        for i in range(n): t = (i+.5)/n; B.push(T(lerp(ax, bx, t), v, lerp(az, bz, t)) @ RY(w)); W = min(wmax, l/n-.12); B.cube(W+.1, h+.12, .04, 0, 0, .012, 'grey'); B.cube(W, h, .03, 0, 0, .026, 'glass'); B.cube(W+.12, .035, .16, 0, h/2+.09, .07, 'grey'); B.beam((-W*.2, -.2, .05), (W*.16, .16, .05), .015, .012, 'dark'); B.pop()


def bridge(out):
    """Her flag bridge on her superstructure deck's house: windows and scuttles, its wings with their light guns, her rafts."""
    B = P('Bridge'); out.append(B); q = O(H2); house(B, mirror(q), S2, S3-.03, lip=.03); dress(B, q, S2+1.4, door=((0, .5), (1, .12), (1, .5)), sill=S2+.15, every=1.7, r=.16); deck_plate(B, M(D3), S3, .1); o = O(D3); s = o[2:]
    shield(B, s+[(-x, z) for x, z in reversed(s)], S3-.1, S3+1.24, every=1.2); [B.port(s_*w*FT, S2+1.4, Z(58.2)+.005, 'z+', .16) for s_ in (1, -1) for w in (1.4, 3.2)]
    q3 = O(H3); house(B, mirror(q3), S3, S4-.03, lip=.03); doors(B, q3[1], q3[2], S3+.15, (.12, .62), .7, 1.55); f = q3[2:]; windows(B, f+[(-a, b) for a, b in reversed(f)], S3+1.5); ports(B, q3[1], q3[2], S3+1.45, (.3, .44, .8, .92), .16); doors(B, q3[0], q3[1], S3+.15, (.5,), .66, 1.5)
    for sg in (1, -1):
        for i in (1, 2): x, z = sg*OE[i][0]*FT, Z(OE[i][1]); oerlikon_seat(B, x, S3, z)
        ready_box(B, sg*14.0*FT, S3, Z(66.0), 1.1, .85, .5, sg*pi/2); [bracket(B, (sg*12.8*FT, Z(f_)), (sg*(21.8 if f_ < 66.8 else 15.6)*FT, Z(f_)), S3-.1, 1.9 if f_ < 66.8 else .8, .06) for f_ in (61.8, 63.8, 65.8, 68.6, 70.2)]
        flagbag(B, sg*13.0*FT, S3, Z(71.2), 2.0); signal12(B, sg*14.6*FT, S3, Z(69.2), sg*pi/2, 1.25); lookout(B, sg*12.6*FT, S3, Z(59.7), sg*.6)
        B.rungs(sg*12.8*FT, S2+.3, S3+.1, Z(69.6), 'x+' if sg > 0 else 'x-', .42, .33, .11)
        # her rafts, slung on the shoulders of her bridge as her photographs of 1942 show them
        a, b = (12.8*FT, Z(61.4)), (9.4*FT, Z(58.9)); xx, zz, ww = wallspot(a, b, .5); B.push(T(sg*(xx+.32*math.sin(ww)), S2+1.3, zz+.32*math.cos(ww)) @ RY(sg*ww) @ RX(pi/2)); raft_flat(B, 0, 0, 0, 1.45, 2.1, .18); B.pop(); [B.beam((sg*(xx+.02*math.sin(ww)+e*math.cos(ww)), S2+.32, zz+.02*math.cos(ww)-e*math.sin(ww)), (sg*(xx+.56*math.sin(ww)+e*math.cos(ww)), S2+.32, zz+.56*math.cos(ww)-e*math.sin(ww)), .06, .08, 'grey') for e in (-.45, .45)]


def nav_bridge(out):
    """Her navigating bridge: the pilothouse and its walk; over it the open bridge."""
    B = P('Navigating_Bridge'); out.append(B); deck_plate(B, M(D4), S4, .1); o = O(D4); s = o[1:]; full = s+[(-x, z) for x, z in reversed(s)]; shield(B, full, S4-.1, S4+1.24, every=1.1)
    h = [(8.4, 69.6), (11.0, 68.8), (11.0, 61.9), (8.2, 59.6), (3.9, 59.0)]; q = O(h); house(B, mirror(q), S4, S5-.03, lip=.03); doors(B, q[1], q[2], S4+.15, (.2, .6), .7, 1.55); ports(B, q[1], q[2], S4+1.45, (.06, .4, .86), .16); f = q[2:]; windows(B, f+[(-a, b) for a, b in reversed(f)], S4+1.52); doors(B, q[0], q[1], S4+.15, (.5,), .66, 1.5)
    g = o[2:]; g = g+[(-x, z) for x, z in reversed(g)]; B.tube([(x*.997, S4+1.86, z) for x, z in g], .03, 6, 'grey')                                      # glass over the screen's fore part
    for (ax, az), (bx, bz) in zip(g, g[1:]):
        l = math.dist((ax, az), (bx, bz)); n = max(1, round(l/.9)); yaw = math.atan2(bz-az, -(bx-ax))
        for i in range(n): x, z = lerp(ax, bx, (i+.5)/n)*.997, lerp(az, bz, (i+.5)/n); B.push(T(x, S4+1.55, z) @ RY(yaw)); B.cube(l/n-.1, .52, .024, 0, 0, 0, 'glass'); B.cube(l/n-.02, .05, .05, 0, -.29, 0, 'grey'); B.pop(); e = (lerp(ax, bx, i/n)*.997, lerp(az, bz, i/n)); B.tube([(e[0], S4+1.22, e[1]), (e[0], S4+1.86, e[1])], .026, 5, 'grey')
    deck_plate(B, M(D5), S5, .1); o5 = O(D5); s = o5[1:]; full = s+[(-x, z) for x, z in reversed(s)]; shield(B, full, S5-.1, S5+1.26, every=1.1)
    fl = o5[2:]; fl = fl+[(-x, z) for x, z in reversed(fl)]
    for (ax, az), (bx, bz) in zip(fl, fl[1:]):                                       # the wind's deflector round her open bridge
        l = math.dist((ax, az), (bx, bz)); nx, nz = (bz-az)/l, -(bx-ax)/l; V_ = [(ax, S5+1.08, az), (bx, S5+1.08, bz), (bx+nx*.42, S5+1.5, bz+nz*.42), (ax+nx*.42, S5+1.5, az+nz*.42)]; B.add(V_+[(a-nx*.03, b+.03, c-nz*.03) for a, b, c in V_], [(0, 1, 2, 3), (7, 6, 5, 4), (3, 2, 6, 7)], 'grey'); n = max(1, round(l/.8)); [B.beam((lerp(ax, bx, (i+.5)/n)+nx*.02, S5+.98, lerp(az, bz, (i+.5)/n)+nz*.02), (lerp(ax, bx, (i+.5)/n)+nx*.39, S5+1.45, lerp(az, bz, (i+.5)/n)+nz*.39), .03, .07, 'grey') for i in range(n)]; B.tube([V_[3], V_[2]], .022, 5, 'grey')
    for sg in (1, -1):
        lines_on(B, [(sg*9.0*FT, Z(71.3)), (sg*15.2*FT, Z(70.35))], S4, every=1.2); lines_on(B, [(sg*8.8*FT, Z(70.9)), (sg*13.8*FT, Z(69.95))], S5, every=1.2)
        pelorus(B, sg*13.4*FT, S4, Z(62.4)); lookout(B, sg*13.2*FT, S4, Z(65.6), sg*pi/2); lookout(B, sg*13.2*FT, S4, Z(67.4), sg*1.9); [bracket(B, (sg*11.8*FT, Z(f_)), (sg*15.0*FT, Z(f_)), S4-.1, .9, .05) for f_ in (69.6, 66.8, 64.0, 61.8)]; [bracket(B, (sg*11.0*FT, Z(f_)), (sg*13.6*FT, Z(f_)), S5-.1, .8, .05) for f_ in (69.2, 66.4, 63.6, 61.8)]
        lookout(B, sg*11.6*FT, S5, Z(63.0), sg*1.1); lookout(B, sg*11.6*FT, S5, Z(64.6), sg*pi/2); pelorus(B, sg*8.6*FT, S5, Z(59.8)); B.rungs(sg*12.0*FT, S3+.3, S4+.1, Z(68.0), 'x+' if sg > 0 else 'x-', .4, .33, .11); B.rungs(sg*11.0*FT, S4+.3, S5+.1, Z(67.6), 'x+' if sg > 0 else 'x-', .4, .33, .11)


def control(out):
    """On her open bridge: the secondary battery's director on its pedestal, the main battery's on its tower with its lookouts' ring."""
    B = P('Fire_Control'); out.append(B); z = Z(61.9); B.lathe([(1.5, 0), (1.5, .08), (.98, .3), (.92, DF33-S5-1.0), (.92, DF33-S5)], 0, S5, z, 'y', 32, 'grey'); 
    for k in range(4): B.push(T(0, S5, z) @ RY(pi/4+k*pi/2)); B.side([(.9, .05), (1.46, .05), (.92, .95)], .05, 0, mat='grey'); B.pop()
    B.push(T(0, 0, z) @ RY(pi*.8)); B.rungs(0, S5+.4, DF33-.1, .93, 'z+', .38, .33, .1); B.pop(); mk33(B, 0, DF33+.1, z)
    z = Z(66.9); tube_house(B, z, S5, DF34, 1.72, rings=(S5+1.3, S5+2.7), door=pi*.9, rungs=2.3, ports_=((.8, S5+1.6), (-.8, S5+1.6), (1.5, S5+1.6), (-1.5, S5+1.6))); v = DF34-1.75; w = ring_of(0, z, 2.75, n=30); B.prism(w, v-.08, v, 'grey', top=False); B.prism(w, v-.001, v+.002, 'deck', bottom=False); shield(B, ring_of(0, z, 2.75, pi+.32, 3*pi-.32, 28), v-.08, v+1.08, every=1.1)
    for i in range(8): a = 2*pi*(i+.5)/8; B.rod((1.75*math.sin(a), v-.95, z+1.75*math.cos(a)), (2.68*math.sin(a), v-.1, z+2.68*math.cos(a)), .045, 6, 'grey')
    [lookout(B, s*2.2, v, z+.5, s*1.2) for s in (1, -1)]; mk34(B, 0, DF34, z)


# ---- her funnels, the galleries round them, her masts ----------------------------------------------------------------------------
F1, F2 = 75.6, 84.0


def funnels(out):
    A = P('Funnels'); out.append(A)
    for f, nm in ((F1, 0), (F2, 1)):
        zc = Z(f); hw, hl = 9.0*FT, 10.4*FT; o = [(x, zc+q) for x, q in oval(hw, hl, 40, .3)]; v1 = y(63.8); A.prism(o, S1-.03, v1, 'grey', bottom=False, top=False); A.loft([[(x, v1, z) for x, z in o], [(x*.86, v1+.42, zc+(z-zc)*.8) for x, z in o]], 'grey', caps=False)
        for v in (S1+.05, S2, v1): A.tube([(x*1.004, v, zc+(z-zc)*1.004) for x, z in o], .035, 5, 'grey', closed=True)
        n = 44; r = 7.5*FT; Y0, Y1 = v1+.3, y(97.6); A.lathe([(r, Y0), (r, Y1-1.0), (r+.05, Y1-.98), (r+.05, Y1-.86), (r, Y1-.84), (r, Y1-.3), (r+.16, Y1-.22), (r+.16, Y1), (r+.02, Y1), (r-.04, Y1-.3), (r-.06, Y1-2.2), (0, Y1-2.2)], 0, 0, zc, 'y', n, 'grey'); A.lathe([(r-.05, Y1-1.7), (0, Y1-1.7)], 0, 0, zc, 'y', n, 'black')
        for v in (Y0+1.5, Y0+3.6, Y0+5.7, Y0+7.8): A.tube([(math.sin(t)*(r+.008), v, zc+math.cos(t)*(r+.008)) for t in [2*pi*k/40 for k in range(40)]], .025, 4, 'grey', closed=True)
        for x in (-.75, 0, .75): w = math.sqrt(max(0, (r-.05)**2-x*x)); A.beam((x, Y1-.12, zc-w), (x, Y1-.12, zc+w), .05, .14, 'dark'); A.beam((-w, Y1-.12, zc+x), (w, Y1-.12, zc+x), .05, .14, 'dark')
        A.tube([(math.sin(t)*(r+.34), Y1-1.5, zc+math.cos(t)*(r+.34)) for t in [2*pi*k/36 for k in range(36)]], .018, 5, 'rail', closed=True); [A.rod((math.sin(t)*r, Y1-1.5, zc+math.cos(t)*r), (math.sin(t)*(r+.34), Y1-1.5, zc+math.cos(t)*(r+.34)), .014, 4, 'rail') for t in [2*pi*k/12 for k in range(12)]]
        A.push(T(0, 0, zc) @ RY(2.5)); A.rungs(0, Y0+.4, Y1-.3, r, 'z+', .42, .34, .13); A.pop(); A.rungs(0, S1+.3, v1-.1, zc-hl, 'z-', .42, .34, .13)
        for t, rr, top in ((pi-.45, .13, 1.0), (pi+.1, .1, .4), (pi+.5, .15, 1.2)): e = lambda v, d=0: (math.sin(t)*(r+rr+.05+d), v, zc+math.cos(t)*(r+rr+.05+d)); A.tube([e(Y0-.1), e(lerp(Y0, Y1, .5)), e(Y1+top*.5), e(Y1+top*.5+.22, .2)], rr, 9, 'grey'); [A.cube(rr*2+.1, .06, rr*2+.12, *e(v, -.04), 'grey') for v in (Y0+1.5, Y0+4.6, Y0+7.8)]
        a, b = (hw, zc-1.7), (hw, zc+1.7); intake(A, a, b, S1+.5, S2-.2, 4, 2); intake(A, a, b, S2+.3, v1-.35, 4, 1)
        t = -.35 if nm else .35; c = lambda v, d: (math.sin(t)*(r+d), v, zc+math.cos(t)*(r+d)); A.box(.9, .06, .6, *c(y(88), .3), .015, 'grey'); A.lathe([(.09, 0), (.09, .3), (.16, .5), (.16, .55), (0, .55)], *c(y(88)+.03, .3), 'y', 14, 'brass')
    # the searchlights' tower between her funnels
    B = P('Searchlight_Tower'); out.append(B); zc = Z(79.8); vl = y(69.4); W = 1.35
    for sx in (1, -1):
        for sz in (1, -1): B.tube([(sx*W*1.2, S1, zc+sz*1.35), (sx*W, vl-.1, zc+sz*1.0)], .085, 8, 'grey')
    for k in range(3):
        v0, v1 = lerp(S1, vl-.1, k/3), lerp(S1, vl-.1, (k+1)/3); g = lambda t: (lerp(W*1.2, W, t), lerp(1.35, 1.0, t)); (a, b), (c, d) = g(k/3), g((k+1)/3)
        for s in (1, -1): B.rod((s*a, v0, zc-b), (s*c, v1, zc+d), .035, 5, 'grey'); B.rod((s*a, v0, zc+b), (s*c, v1, zc-d), .035, 5, 'grey'); B.rod((-a, v0, zc+s*b), (c, v1, zc+s*d), .035, 5, 'grey'); B.rod((a, v0, zc+s*b), (-c, v1, zc+s*d), .035, 5, 'grey'); B.rod((s*c, v1, zc-d), (s*c, v1, zc+d), .045, 5, 'grey'); B.rod((-c, v1, zc+s*d), (c, v1, zc+s*d), .045, 5, 'grey')
    o = [(3.5, zc-1.15), (3.5, zc+1.15), (2.6, zc+1.75), (-2.6, zc+1.75), (-3.5, zc+1.15), (-3.5, zc-1.15), (-2.6, zc-1.75), (2.6, zc-1.75)]; o = o[::-1]; deck_plate(B, o, vl, .09); shield(B, o, vl-.09, vl+.72, closed=True, every=1.1); [B.rod((s*W, vl-1.5, zc+e*1.0), (s*3.2, vl-.1, zc+e*.9), .05, 6, 'grey') for s in (1, -1) for e in (1, -1)]; B.rungs(0, S1+.3, vl+.1, zc-1.28, 'z-', .42, .34, .16)
    for sg in (1, -1): LAMPS.append((sg*2.25, vl+.02, zc, sg))


G1 = [(23.4, 88.6), (26.6, 87.4), (28.0, 85.0), (28.0, 82.8), (26.0, 81.4), (18.0, 81.0), (18.0, 74.4)]


def galleries(out):
    """The deck round her funnels, open under it to her rail: the boats and floats on it, a twin Bofors and two Oerlikons a side."""
    A = P('Boat_Deck'); out.append(A); core = O([(9.5, 93.0), (15.6, 91.0), (15.6, 74.0)]); o = mirror(core); A.prism(o, lambda x, z: MD(x, z)-.06, S1-.05, 'grey', bottom=False, top=False); A.tube([(x*1.003, MD(x, z)+.04, z) for x, z in o], .05, 5, 'grey', closed=True); dress(A, core, S1-1.0, door=((0, .5), (1, .14), (1, .38), (1, .6), (1, .86)), sill=MD(4, Z(82))+.15, every=2.2, r=.16)
    deck = [(10.6, 92.6), (16.0, 91.6), (18.0, 88.8)]+G1[:-1]+[(18.0, 74.05), (10.0, 74.05)]; deck_plate(A, M(deck), S1-.012, .1)
    for sg in (1, -1):
        X = 'x+' if sg > 0 else 'x-'; e = S([(18.0, 88.8), (23.4, 88.6), (26.6, 87.4), (28.0, 85.0), (28.0, 82.8), (26.0, 81.4), (18.0, 81.0)], sg); light_shield(A, e, S1, 1.2)
        for w, f in ((25.8, 87.2), (27.2, 85.0), (27.2, 82.9), (25.2, 81.7), (17.4, 78.4), (17.4, 75.4), (17.4, 88.2)): pillar(A, sg*w*FT, MD(w*FT, Z(f))-.02, S1-.1, Z(f), .075)
        for i in (3, 4): x, z = sg*OE[i][0]*FT, Z(OE[i][1]); oerlikon_seat(A, x, S1, z)
        ready_box(A, sg*19.6*FT, S1, Z(82.4), 1.2, .85, .5, sg*pi/2); ready_box(A, sg*19.6*FT, S1, Z(85.0), 1.2, .85, .5, sg*pi/2)
        # the twin's tub on its tower off her main deck
        w, f, vt, _ = TW[0]; x, z = sg*w*FT, Z(f); R = 6.4*FT; b = MD(x, z)-.2; A.lathe([(R*.55, b-vt), (R*.55, -1.0), (R-.02, -.12), (R-.02, 0), (0, 0)], x, vt, z, 'y', 32, 'grey'); A.lathe([(R-.05, .004), (0, .004)], x, vt, z, 'y', 32, 'deck'); g = D(56); a0 = (-pi/2+g/2 if sg > 0 else pi/2+g/2); shield(A, ring_of(x, z, R, a0, a0+2*pi-g, 28), vt-.05, vt+1.05, every=1.2); lockers(A, x, vt, z, R, 6, a0+.2, a0+2*pi-g-.2, .62, .6); A.lathe([(.85, 0), (.85, .14), (0, .14)], x, vt, z, 'y', 24, 'grey')
        A.push(T(x, MD(x, z)+.2, z) @ RY(sg*pi*.75)); A.door(0, 0, R*.55-.02, 'z+', .62, 1.5); A.pop(); A.prism(S([(17.8, 79.4), (18.6, 79.4), (18.6, 77.8), (17.8, 77.8)], sg), S1-.1, S1-.013, 'grey')
        lines_on(A, S([(17.8, 81.0), (17.8, 79.6)], sg), S1, every=1.2); lines_on(A, S([(17.8, 77.7), (17.8, 74.4)], sg), S1, every=1.3); lines_on(A, S([(17.8, 88.8), (15.8, 91.5), (10.6, 92.5)], sg), S1, every=1.3)
        # her boats nested on it, and the floats
        us.launch(A, sg*13.6*FT, S1+.55, Z(80.0)-.1, 6.8, 2.1, 1.15, cover=True); [A.side([(Z(80.0)-.1+e-.1, S1-.02), (Z(80.0)-.1+e+.1, S1-.02), (Z(80.0)-.1+e+.1, S1+.72), (Z(80.0)-.1+e-.1, S1+.72)], 1.5, sg*13.6*FT, mat='wood') for e in (-1.8, 1.6)]
        for k in range(3): raft_flat(A, sg*21.6*FT, S1+.2+.4*k, Z(86.9), 1.5, 2.5, .19)
        # the crane abreast her after funnel, its boom stowed fore and aft
        us.king_crane(A, sg*13.4*FT, S1, Z(90.2), 6.4, 9.6, -sg*.12, D(38), 2.3)


def masts(out):
    M_ = P('Foremast'); out.append(M_); a, c, Y = mast(M_, (S2, Z(71.7)), y(133.0), .045, .34, .19, 5.6, -1); us.radar_sk(M_, 0, Y+.1, c.z+.5, 4.6); zp = c.z-1.85; pole(M_, (0, Y+.06, zp), (0, y(157.0), zp), table([(Y, .13), (y(157), .08)])); us.radar_sg(M_, 0, y(157.0), zp, 0); [M_.rod((s*.5, Y+.1, zp+.6), (0, Y+2.6, zp), .03, 5, 'grey') for s in (1, -1)]
    v = y(116); q = a(v); o = ring_of(0, q.z+.75, .8, n=20); M_.prism(o, v-.06, v, 'grey'); shield(M_, ring_of(0, q.z+.75, .8, pi+.4, 3*pi-.4, 18), v-.06, v+.95, every=.9)                      # her crow's nest
    for s in (1, -1): M_.rod((0, S5+3.2, a(S5+3.2).z), (s*1.5, S5, Z(70.4)), .055, 7, 'grey')
    N = P('Mainmast'); out.append(N); a, c, Y = mast(N, (A2, Z(100.9)), y(120.0), .05, .31, .17, 4.4, 1); us.radar_sg(N, 0, Y+.12, c.z+.4, 2.6); N.rod((0, y(108), a(y(108)).z-.1), (0, y(111), a(y(108)).z-2.6), .045, 7, 'grey'); N.rod((0, y(115), a(y(115)).z), (0, y(110.8), a(y(108)).z-2.4), .013, 4, 'rail')


# ---- her waist: the open 5-inch, her boats at their davits -----------------------------------------------------------------------------------------------------------------
def waist(out):
    A = P('Waist'); out.append(A)
    for sg in (1, -1):
        for w, f, v, _ in FO:
            x, z = sg*w*FT, Z(f); R = 8.1*FT; b = MD(ME(z), z)-.05
            A.lathe([(R*.66, b-1.5-v), (R-.03, -.16), (R-.03, 0), (0, 0)], x, v, z, 'y', 44, 'grey'); A.lathe([(R-.06, .004), (0, .004)], x, v, z, 'y', 44, 'deck'); A.lathe([(R-.03, min(-.02, MD(x-sg*R, z)-.05-v)), (R-.03, 0)], x, v, z, 'y', 44, 'grey'); g = D(74); a0 = (-pi/2+g/2 if sg > 0 else pi/2+g/2); shield(A, ring_of(x, z, R, a0, a0+2*pi-g, 34), v-.05, v+1.02, every=1.25); lockers(A, x, v, z, R, 7, a0+.15, a0+2*pi-g-.15, .6, .75); A.lathe([(1.3, 0), (1.3, .05), (1.2, .08)], x, v, z, 'y', 36, 'grey')
        w, f = 14.0, 95.2; ready_box(A, sg*15.4*FT, MD(4.6, Z(88.6)), Z(93.0), 1.3, .9, .55, sg*pi/2)
    F = P('Lifelines'); out.append(F); K_.lines(F, 50.6, 53.2, 1.6); K_.lines(F, 61.0, 74.6, 1.6); K_.lines(F, 81.0, 87.8, 1.6); K_.lines(F, 93.0, 97.0, 1.6); K_.lines(F, 102.8, 121.4, 1.7)
    K_.gear(F, (52.0, 72.6, 94.8, 108.6), (75.6, 112.2), (), nets=(62.6, 71.0, 85.4, 109.8), rafts=(107.2,))


# ---- her after superstructure ------------------------------------------------------------------------------------------------------
HA0 = [(6.8, 113.0), (9.4, 112.0), (9.4, 108.6), (15.0, 107.6), (15.0, 93.6), (9.6, 92.6)]
DA1 = [(6.8, 113.3), (9.8, 112.2), (9.8, 109.0), (15.4, 107.9), (15.4, 93.4), (9.8, 92.65)]
HA1 = [(5.4, 107.3), (9.2, 106.3), (9.2, 97.4), (5.4, 96.4)]
DA2 = [(5.8, 107.8), (9.6, 106.8), (9.6, 101.6), (15.6, 101.0), (16.6, 99.6), (16.6, 97.2), (15.4, 95.9), (5.8, 95.8)]
HA2 = [(4.6, 107.0), (7.4, 106.0), (7.4, 101.8), (4.6, 101.2)]
DA3 = [(4.8, 108.5), (9.4, 107.4), (10.6, 105.8), (10.6, 102.4), (8.0, 100.9), (4.8, 100.7)]


def after_house(out):
    A = P('Deckhouse_After'); out.append(A); q = O(HA0); o = mirror(q); A.prism(o, lambda x, z: MD(x, z)-.06, S1-.03, 'grey', top=False, bottom=False); A.tube([(x*1.003, MD(x, z)+.04, z) for x, z in o], .05, 5, 'grey', closed=True); deck_plate(A, M(DA1), S1, .1); dress(A, q, S1-1.0, door=((0, .5), (2, .5), (3, .12), (3, .4), (3, .66), (3, .9)), sill=MD(4, Z(100))+.16, every=2.2, r=.16)
    A.lathe([(1.9, -.02), (1.9, .1), (1.76, .14), (0, .14)], 0, S1, Z(FE[2][1]), 'y', 44, 'grey'); [A.door(s*1.1, MD(1, Z(113))+.16, Z(113.0), 'z-', .7, 1.6) for s in (1, -1)]
    B = P('After_House'); out.append(B); q1 = O(HA1); house(B, mirror(q1), S1, A2-.03, lip=.03); dress(B, q1, S1+1.42, door=((0, .5), (1, .2), (1, .62), (2, .5)), sill=S1+.15, every=2.0, r=.16); deck_plate(B, M(DA2), A2, .1)
    for sg in (1, -1):
        w, f, vq, _ = QD[1]; x, z = sg*w*FT, Z(f); K_.quad_tower(A, sg, w, f, vq, QR*FT, (-pi/2+.45, D(40)), foot=.62); seat4(A, x, vq, z)
        lines_on(A, S([(6.8, 113.2), (9.6, 112.1), (9.6, 109.1)], sg), S1, every=1.2); lines_on(A, S([(15.2, 101.6), (15.2, 93.6), (9.8, 92.75)], sg), S1, every=1.4)
        e = S([(9.6, 101.6), (15.6, 101.0), (16.6, 99.6), (16.6, 97.2), (15.4, 95.9), (9.6, 95.8)], sg); light_shield(B, e, A2, 1.2); [oerlikon_seat(B, sg*OE[i][0]*FT, A2, Z(OE[i][1])) for i in (5, 6)]; ready_box(B, sg*10.8*FT, A2, Z(98.6), 1.2, .85, .5, sg*pi/2)
        for f_ in (100.4, 98.6, 96.8): bracket(B, (sg*9.2*FT, Z(f_)), (sg*16.0*FT, Z(f_)), A2-.1, 1.6, .06)
        lines_on(B, S([(6.0, 107.7), (9.4, 106.7), (9.4, 101.7)], sg), A2, every=1.3); B.rungs(sg*9.2*FT, S1+.3, A2+.1, Z(103.0), 'x+' if sg > 0 else 'x-', .42, .33, .11); A.stairs((sg*17.6*FT, MD(5.4, Z(96.6)), Z(96.6)), (sg*17.6*FT, S1, Z(94.0)), .66); A.prism(S([(15.2, 94.2), (18.9, 94.2), (18.9, 93.4), (15.2, 93.4)], sg), S1-.1, S1-.013, 'grey')
        # her floats, slung on her after house's side as in her photographs
        raft_flat(A, sg*12.4*FT, S1+.22, Z(98.8), 1.4, 2.4, .19); raft_flat(A, sg*12.4*FT, S1+.62, Z(98.8), 1.4, 2.4, .19)
        mushroom(A, sg*12.0*FT, S1, Z(102.2), .34, .9); hosereel(A, sg*16.6*FT, MD(5, Z(103)), Z(102.4), sg*pi/2, .4, .65)


def after(out):
    B = P('After_Control'); out.append(B); q = O(HA2); house(B, mirror(q), A2, A3-.03, lip=.03); dress(B, q, A2+1.4, door=((1, .3), (2, .5)), sill=A2+.15, every=1.5, r=.16); deck_plate(B, M(DA3), A3, .1); o = O(DA3); s = o[:5]; shield(B, s, A3-.1, A3+1.25, every=1.1); shield(B, side(s, -1), A3-.1, A3+1.25, every=1.1); shield(B, [(-4.8*FT, Z(108.5)), (4.8*FT, Z(108.5))][::-1], A3-.1, A3+1.25, every=1.1); lines_on(B, [(4.8*FT, Z(100.8)), (-4.8*FT, Z(100.8))], A3, every=1.2)
    # her secondary conn round the foot of the after director's tower, the slits it looks out by
    z = Z(103.7); tube_house(B, z, A3, DA34, 1.72, rings=(A3+1.1, A3+2.4), door=.4, rungs=1.1); v = A3+1.5
    for i in range(9): a = pi+(i-4)*.3; B.push(T(0, v, z) @ RY(a)); B.box(.42, .24, .1, 0, 0, 1.74, .02, 'grey'); B.cube(.32, .11, .03, 0, 0, 1.8, 'black'); B.pop()
    v = DA34-1.75; w = ring_of(0, z, 2.6, n=30); B.prism(w, v-.08, v, 'grey', top=False); B.prism(w, v-.001, v+.002, 'deck', bottom=False); shield(B, ring_of(0, z, 2.6, pi+.32, 3*pi-.32, 28), v-.08, v+1.05, every=1.1); [B.rod((1.75*math.sin(a), v-.95, z+1.75*math.cos(a)), (2.54*math.sin(a), v-.1, z+2.54*math.cos(a)), .045, 6, 'grey') for a in [2*pi*(i+.5)/8 for i in range(8)]]; mk34(B, 0, DA34, z, -1)
    z = Z(107.0); B.lathe([(1.35, 0), (1.35, .08), (.96, .28), (.92, DA33-A3-1.0), (.92, DA33-A3)], 0, A3, z, 'y', 32, 'grey'); mk33(B, 0, DA33+.1, z, -1)
    for sg in (1, -1): lookout(B, sg*8.8*FT, A3, Z(105.4), sg*pi/2); lookout(B, sg*8.8*FT, A3, Z(103.8), sg*1.2); pelorus(B, sg*7.6*FT, A3, Z(107.0)); [bracket(B, (sg*7.4*FT, Z(f_)), (sg*10.2*FT, Z(f_)), A3-.1, .9, .05) for f_ in (105.6, 104.0, 102.4)]; B.rungs(sg*7.4*FT, A2+.3, A3+.1, Z(104.8), 'x+' if sg > 0 else 'x-', .42, .33, .11)


def quarterdeck(out):
    F = P('Quarterdeck'); out.append(F); K_.barbette(F, TT[2][0], TT[2][1], 3.32)
    # the hangar's hatch: its coaming, the sliding cover on its rails
    z0, z1, zr = Z(146.6), Z(137.4), Z(129.0); w = 8.4*FT
    F.prism([(w, z0), (w, z1), (-w, z1), (-w, z0)], lambda x, z: MD(x, z)-.05, lambda x, z: MD(0, z)+.34, 'grey', bottom=False); F.tube([(x, MD(0, z)+.34, z) for x, z in ((w, z0), (w, z1), (-w, z1), (-w, z0))], .06, 6, 'grey', closed=True)
    for i in range(9): z = lerp(z0+.4, z1-.4, i/8); F.beam((-w+.1, MD(0, z)+.37, z), (w-.1, MD(0, z)+.37, z), .14, .06, 'grey')
    for x in (-w*.5, 0, w*.5): F.beam((x, MD(0, z0)+.36, z0+.15), (x, MD(0, z1)+.36, z1-.15), .1, .04, 'grey')
    for sg in (1, -1):
        F.beam((sg*(w+.16), MD(w, z0)+.1, z0), (sg*(w+.16), MD(w, zr)+.1, zr), .09, .2, 'grey'); [F.box(.3, .08, .24, sg*(w+.16), MD(w, z)+.04, z, .02, 'grey') for z in [lerp(z0+.3, zr-.3, i/13) for i in range(14)]]
        x, z = sg*19.6*FT, Z(134.6)+.27; v = MD(x, z); F.lathe([(1.7, -.1), (1.7, .1), (1.56, .14), (1.56, .2), (0, .2)], x, v, z, 'y', 44, 'grey'); F.bolts(28, 1.63, x, v+.1, z, r=.03)            # her catapults' turntables
        # the twin's tub abreast her after turret's guns
        w_, f, vt, _ = TW[1]; x, z = sg*w_*FT, Z(f); R = 6.2*FT; b = MD(x, z)-.2; F.lathe([(R-.35, b-vt), (R-.35, -.35), (R-.02, -.1), (R-.02, 0), (0, 0)], x, vt, z, 'y', 32, 'grey'); F.lathe([(R-.05, .004), (0, .004)], x, vt, z, 'y', 32, 'deck'); g = D(56); a0 = (-pi/2+g/2 if sg > 0 else pi/2+g/2); shield(F, ring_of(x, z, R, a0, a0+2*pi-g, 28), vt-.05, vt+1.05, every=1.2); lockers(F, x, vt, z, R, 6, a0+.2, a0+2*pi-g-.2, .62, .6); F.lathe([(.85, 0), (.85, .14), (0, .14)], x, vt, z, 'y', 24, 'grey')
        light_shield(F, S([(13.0, 143.4), (19.4, 143.2), (20.4, 144.2), (20.2, 145.8), (19.6, 147.6), (18.6, 148.8), (13.2, 149.2)], sg), MD, 1.15)
        for i in (7, 8): x, z = sg*OE[i][0]*FT, Z(OE[i][1]); oerlikon_seat(F, x, MD(x, z), z)
        ready_box(F, sg*11.4*FT, MD(3.5, Z(147.6)), Z(147.8), 1.2, .85, .5, sg*pi/2); F.box(1.0, .8, 1.2, sg*12.2*FT, MD(3.7, Z(127.6))+.4, Z(127.6), .05, 'grey')
        for f, ww, r, hh in ((121.6, 10.0, .46, 1.1), (126.4, 14.8, .36, 1.0), (130.4, 11.2, .3, .9), (123.6, 12.0, .3, .85)): mushroom(F, sg*ww*FT, MD(ww*FT, Z(f)), Z(f), r, hh)
        hatch(F, sg*15.4*FT, MD(4.7, Z(120.4)), Z(120.6), .95, 1.4); vent_goose(F, sg*12.6*FT, MD(3.8, Z(134)), Z(134.0), .85, .13, 0); bitt(F, sg*17.6*FT, MD(5.3, Z(141.6)), Z(141.4), -sg*.2, .16, .58, .82)
    us.stern_crane(F, 0, MD(0, Z(149.0))+.02, Z(149.0), 0.0, 6.6, 8.6)
    hatch(F, 0, MD(0, Z(126.4)), Z(126.4), .95, 1.3); K_.lines(F, 127.4, 142.6, 1.7); o = [(ME(Z(f))-.12, Z(f)) for f in (149.4, 149.9, 150.3, 150.6)]; lines_on(F, o+[(-x, z) for x, z in o[::-1]], lambda x, z: MD(x, z)-.01, every=1.7)
    K_.gear(F, (120.4, 129.4, 140.0), (128.4,), (), nets=(131.6,), rafts=()); z = Z(150.5); F.tube([(0, MD(0, z), z), (0, MD(0, z)+4.8, z-.9)], .05, 8, 'grey'); F.lathe([(.09, 0), (.09, .08), (0, .12)], 0, MD(0, z)+4.8, z-.9, 'y', 10, 'grey')


def rigging(out):
    w = P('Rigging'); out.append(w); f = lambda Y, a, z, r: z-r*(Y-a); vf, zf, vm, zm = y(133), f(y(133), S2, Z(71.7), .045), y(120), f(y(120), A2, Z(100.9), .05)
    for q in (-1, 1):
        for x0, x1 in ((5.2, 4.1), (3.2, 2.5)):
            A, B = Vector((q*x0, vf, zf-.3)), Vector((q*x1, vm, zm+.1)); n = 12; w.tube([A+(B-A)*(i/n)-Vector((0, 4*.6*(i/n)*(1-i/n), 0)) for i in range(n+1)], .012, 4, 'rail')
            for t in (.06, .94): c = A+(B-A)*t-Vector((0, 4*.6*t*(1-t), 0)); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.28), (.05, -.22), (.03, -.12), (.05, -.03), (.03, .05), (.05, .14), (0, .28)], ax='y', seg=8, mat='dark'); w.pop()
        w.rod((q*.14, vf-.6, zf), (q*14.0*FT, S1+.1, Z(79.4)), .016, 4, 'rail'); w.rod((q*.12, vf-.6, zf), (q*13.4*FT, S5+.1, Z(68.6)), .016, 4, 'rail'); w.rod((q*.12, vm-.6, zm), (q*15.0*FT, S1+.1, Z(94.6)), .016, 4, 'rail'); w.rod((q*.12, vm-.6, zm), (q*9.0*FT, A3+.1, Z(107.6)), .016, 4, 'rail')
        for t in (.4, .55, .7, .85): w.rod((q*5.6*t, vf-.05, zf-.3), (q*(13.0*FT+1.2*(t-.6)*2), S3+.95, Z(71.2)), .008, 3, 'rail')
