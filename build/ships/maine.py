"""Steel Currents: Naval Battles. USS Maine (BB-69) as she might have been finished in the 1950s: ordered with the
Montanas and never laid down, here with sixteen 16-inch in four quadruple turrets, twenty 5-inch/54 in ten round-shouldered
twin mounts, twelve 3-inch/50 in six domed ones and twenty-eight Oerlikons, one broad funnel between two plated towers.

Her hull and what is under it are her class's, off the Navy's general arrangement of 1941 (see montana.py). Her blocks,
her towers and her guns were looked at from every side on a detailed model of her and drawn afresh. Metres from the
middle of her length (z), her centreline (x, port) and her waterline (y)."""
import importlib.util, os, sys
from usn_late import *
from usn_dome import *
from usn_decks import *
import usn_dome as ud
import usn_battleship as bb
from usn_battleship import radar_sps6, radar_sps8
# her class's drawing, a copy of it to herself: her skegs, her screws, her side
_s = importlib.util.spec_from_file_location('maine_class', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'montana.py')); M_ = importlib.util.module_from_spec(_s); _s.loader.exec_module(M_)
L, STATIONS, STERN = M_.L, M_.STATIONS, M_.STERN; _n = M_.number; M_.number = lambda p, l, t, *a: _n(p, l, '69', *a)

SH = Ship(L, L.f, .018); MD, ME = SH.MD, SH.ME
S1, S2, S3, S4, S5, S6, S7, S8 = 7.85, 9.85, 11.9, 13.9, 15.9, 17.95, 20.0, 22.1           # her decks, up from the long house her guns stand along to the open bridge and the platform over it
G = -.4                                                                             # where her two blocks part
TT = [(73.05, 7.1), (48.03, 9.75), (-52.92, 9.55), (-77.87, 7.1)]
BOX = [(0, 32.84, S3, 0), (13.6, 7.82, S1, pi/2), (9.23, 17.68, S2, .9), (9.23, -22.53, S2, pi/2+.5), (13.55, -12.7, S1, pi/2), (0, -37.69, S3, pi)]
DOME = [(0, 25.4, S4+.12, 0), (9.25, 1.89, 12.2, 1.2), (9.2, -6.75, 12.2, 1.95), (0, -30.24, S4+.12, pi)]
OE = [(3.0, 95.2, .4), (4.1, 91.6, .7), (7.9, 55.3, .8), (9.6, 52.1, .9), (11.3, 48.9, 1.0), (15.9, 29.0, pi/2), (16.0, 25.4, pi/2), (16.1, 21.8, pi/2), (14.6, -51.6, 2.0), (13.0, -55.0, 2.1), (11.4, -58.4, 2.2), (9.6, -98.0, 2.2), (8.2, -101.6, 2.4), (6.8, -105.2, 2.6)]
KINDS = {**ud.KINDS, 'oer1': uf.KINDS['oer1']}
SEATS = [('t406v4', f'Turret_{i+1}', 0, v, z, 0 if i < 2 else pi) for i, (z, v) in enumerate(TT)]
UP = .34                                                                            # the ring a gunhouse stands on
for kind, nm, R_ in (('s54d', 'Five', BOX), ('dp76d', 'Three', DOME)):
    for i, (x, z, v, a) in enumerate(R_):
        for sg, s in ((1, 'P'), (-1, 'S')) if x else ((1, 'C'),): SEATS.append((kind, f'{nm}_{s}{i+1}', sg*x, v+UP, z, sg*a if a < 3 else a))
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z, a) in enumerate(OE): SEATS.append(('oer1', f'Oerlikon_{s}{i+1}', sg*x, MD(x, z)+.03, z, sg*a))
SHEET = {'main': ['t406v4'], 'sec': ['s54d'], 'names': ['No.1', 'No.2', 'No.3', 'No.4'], 'aa': [
    ('dp76d', '3"/50 Mk 27 twin', 76, 1.3, 6400, 'dp', (-.26, 1.48), ['Her six twin 3-inch/50s, each under its dome.'], 'dp'),
    ('oer1', '20mm Oerlikon', 20, .1, 1800, 'oer', None, ['Her twenty-eight Oerlikons, by threes in their pits along her deck.'])]}
FIT = dict(seed=69, dense=1.25, bridges=('Bridge', 'Open_Bridge', 'After_Control'))
VIEWS = {'bow': ((96, 36, 206), (0, 8, 34), 32), 'quarter': ((-100, 40, -212), (0, 8, -34), 32), 'port': ((372, 22, 0), (0, 14, 0), 44), 'stbd': ((-372, 22, 0), (0, 14, 0), 44), 'top': ((0, 386, 0), (0, 0, .01), 43), 'under': ((48, -20, -168), (0, -6, -98), 34),
         'bridge': ((46, 36, 62), (0, 18, 14), 38), 'bridgeaft': ((-46, 40, -34), (0, 20, 6), 40), 'fcsl': ((26, 24, 142), (0, 8, 96), 42), 'waist': ((52, 28, -34), (0, 12, -6), 46), 'waist2': ((-52, 24, 34), (0, 12, 4), 46), 'after': ((38, 32, -78), (0, 14, -26), 40),
         'quarterdeck': ((-38, 34, -142), (0, 7, -92), 42), 'stern': ((30, 20, -172), (0, 6, -120), 42), 'mast': ((36, 50, 44), (0, 36, 0), 44), 'nav': ((22, 25, 44), (0, 18.5, 17), 36), 'tw': ((-30, 38, 34), (0, 30, 8), 40), 'fun': ((-30, 36, 12), (0, 24, -8), 44), 'house': ((40, 15, 34), (9, 10, 12), 42), 'aft2': ((30, 24, -54), (0, 14, -30), 42),
         'pits': ((30, 18, 66), (9, 7, 44), 44), 'low': ((44, 12, -8), (8, 11, -8), 50)}
LAMPS = []


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=44, camber=.018, across=12, paint=lambda z: 'deck' if z > 101 else 'wood'); H.crease = 40; out.append(H)
    M_.underwater(out); M_.sides(out); forecastle(out); long_house(out); gun_deck(out); third_deck(out); fourth_deck(out); blocks(out); posts(out); bridge(out); open_bridge(out); fore_tower(out); funnel(out); after_control(out); masts(out); boats(out); waist(out); quarterdeck(out); rigging(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t406v4': 30, 's54d': 38, 'dp76d': 38})


def ringseat(p, x, y, z, r=2.12): p.lathe([(r, -.02), (r, UP-.1), (r-.1, UP-.02), (r-.1, UP), (0, UP)], x, y, z, 'y', 48, 'grey')


# ---- her forecastle -----------------------------------------------------------------------------------------------------------------
def trio(F, o, sg): low_screen(F, side(o, sg), MD, 1.15)


def forecastle(out):
    F = P('Forecastle'); out.append(F); anchor(F, L, L.z(-2.6), L.y(59.6), 1.3); SH.tackle(F, 129.6, 107.2, (125.4, 119.6, 113.6), (4.0, 104.4), 1.05, 1.15, .09, 1.15); SH.staffs(F, 139.4, None, 6.4); SH.breakwater(F, 86.2, 8.4, 3.2, 1.05)
    e = [(ME(z)*.985, z) for z in [lerp(133.0, 139.6, i/9) for i in range(10)]]; q = e+[(-a, b) for a, b in e[::-1]]; F.wall(q, lambda a, b: MD(a, b)-.03, lambda a, b: MD(a, b)+1.15, .04); F.tube([(a, MD(a, b)+1.15, b) for a, b in q], .05, 6, 'grey')
    SH.barbette(F, TT[0][0], TT[0][1], 6.15, 6.0); SH.barbette(F, TT[1][0], TT[1][1], 6.35, 6.1)
    SH.put(F, vents=((1.6, 101.4, .5, 1.2), (5.6, 100.6, .4, 1.0), (4.4, 84.0, .45, 1.1), (8.2, 82.0, .5, 1.15), (9.6, 66.0, .5, 1.2), (12.2, 62.0, .42, 1.0), (7.6, 61.4, .5, 1.2), (3.0, 63.0, .4, 1.0)), hatches=((6.4, 88.6, 1.0, 1.4), (10.6, 70.2, 1.0, 1.4), (12.6, 57.2, 1.0, 1.4)), mid=((126.6, .95, 1.2), (118.2, .95, 1.2), (110.4, 1.0, 1.3), (99.6, 1.0, 1.4), (88.6, 1.0, 1.4), (61.6, 1.0, 1.4)),
           hoses=((8.0, 78.2), (12.4, 65.0)), reels=((3.2, 104.0), (7.2, 86.4), (4.2, 61.6)), geese=((5.0, 108.0), (9.6, 74.6)), rafts=((11.0, 74.0, -.12, 2), (13.0, 60.0, -.1, 2)), boxes=((2.0, 93.4, -.5), (2.0, 96.4, -.4), (7.0, 53.4, -.8), (8.8, 50.2, -.8)), vanes=((8.6, 71.4),), lockers=((11.6, 67.6, 1.6),), guns=[q[:2] for q in OE[:5]])
    for sg in (1, -1): trio(F, [(5.4, 89.8), (5.7, 91.4), (4.4, 96.2), (3.7, 97.1), (1.4, 97.4)], sg); trio(F, [(12.9, 47.4), (12.6, 49.6), (9.2, 56.4), (8.5, 57.1), (6.6, 57.2)], sg)
    [pit(F, sg*2.4, MD(2.4, 87.2)+.35, 87.2, sg*.4, 1.0, 1.1, 0, .35) for sg in (1, -1)]
    SH.rails(F, (132.8, 30.4)); SH.gear(F, (131, 122, 104, 88, 68, 50), (127, 98, 62), nets=(79.0, 44.0), rafts=())


# ---- the long house her lower mounts stand along -------------------------------------------------------------------------------------------------
B1 = [(6.4, -53.0), (9.1, -52.9), (11.1, -48.6), (11.45, -44.0), (11.45, -10.4), (10.85, -10.3), (10.85, -7.4), (9.3, -5.4), (9.3, .6), (10.3, 1.6), (10.9, 2.8), (10.9, 5.0), (11.4, 5.7), (11.4, 10.4), (10.2, 30.0), (9.6, 34.0), (7.9, 47.0), (7.0, 47.8), (6.3, 47.9)]
LOWR = [(13.55, -12.7), (13.6, 7.82)]
BLK = 2.12


def bulge(o, rounds):
    """An outline carried out round a mount that stands clear of it: straight out to its ring's flanks and round it."""
    for x, z, r in rounds:
        ln = lambda c, o=o: next(lerp(a[0], b[0], (c-a[1])/max(1e-9, b[1]-a[1])) for a, b in zip(o, o[1:]) if a[1]-1e-9 <= c <= b[1]+1e-9); n = 22; q = [(z-r*math.cos(t), x+r*math.sin(t)) for t in [pi*i/n for i in range(n+1)]]
        o = [p for p in o if p[1] < z-r-.01]+[(ln(z-r), z-r)]+[(max(ln(c), w), c) for c, w in q[1:-1]]+[(ln(z+r), z+r)]+[p for p in o if p[1] > z+r+.01]
    return o


def long_house(out):
    A = P('Deckhouse_Main'); out.append(A); o = bulge(B1, [(x, z, BLK) for x, z in LOWR]); A.prism(M(o), lambda x, z: MD(x, z)-.08, S1-.06, 'grey', top=False, bottom=False)
    d = bulge(outset(B1, .16), [(x, z, 3.15) for x, z in LOWR]); deck_plate(A, M(d), S1, .13); h = [(sg*x, z, 2.0) for x, z in LOWR for sg in (1, -1)]+[(0, 48.0, 6.6), (0, -53, 6.7)]; rails(A, [(x*.988, z) for x, z in M(d)], S1, holes=[(0, 48.0, 7.0), (0, -53, 7.2)], every=1.8); y0 = 5.95
    W = Wall(A, o, y0, S1-.1); W.took += [(W.z(z), 6.6) for _, z in LOWR]; W.door(W.z(-50.9), W.z(-39.0), W.z(-28.2), W.z(-18.4), W.z(-2.6), W.z(13.8), W.z(24.4), W.z(37.6), W.z(44.4))
    for z in (-45.4, -33.4, -23.0, 20.0, 31.4): W.put(W.z(z), y0+1.05, louvre, 1.5, 1.0, 6, w=1.7)
    for z in (-42.0, -36.2, 17.0, 40.8): W.put(W.z(z), y0+1.0, spares, 3.4, 4, .06, w=3.6)
    for z in (-30.8, 34.4, 28.0): W.put(W.z(z), y0+.95, bottles, 5, w=1.7)
    W.fill(71, ('jbox', 'hose', 'stow', 'pipes', 'buoy', 'lamp', 'duct'), .35, .92); W.ports(1.35, 1.7); W.plates(1.9)
    for sg in (1, -1):
        for x, z in LOWR:
            ringseat(A, sg*x, S1, z); n = 9
            for k in range(n): a = lerp(.25, pi-.25, k/(n-1)); knee(A, (sg*(x+BLK*math.sin(a)*.97), z-BLK*math.cos(a)*.97), (sg*(x+3.05*math.sin(a)), z-3.05*math.cos(a)), S1-.13, .7, .05, False)
            for k in range(8):
                with A.at(T(sg*x, 0, z) @ RY(sg*lerp(.5, pi-.5, k/7))): strap(A, .1, S1-MD(x, z)-.4, 0, (S1+MD(x, z))/2, BLK, .02)
            with A.at(T(sg*x, MD(x, z)+.14, z) @ RY(sg*pi/2)): A.door(0, 0, BLK-.01, 'z+', .7, 1.45)
        for z in (-16.8, 12.2): stair(A, (sg*12.8, MD(12.8, z), z+(-1.2 if z < 0 else 1.2)), (sg*12.8, S1, z+(.9 if z < 0 else -.9)), .7)
        for z in (-46.4, -25.4, 15.4, 36.4): mushroom(A, sg*(9.6 if abs(z) < 40 else 9.4), S1, z, .45, 1.05)
        for x, z, l in ((10.2, -30.6, 1.5), (10.2, -18.0, 1.4), (9.6, 23.4, 1.5), (8.4, 31.6, 1.4)): A.locker(sg*x, S1, z, l, .95, .6, sg*pi/2, 'grey')
        hosereel(A, sg*8.4, S1, -34.6, sg*pi/2, .42, .66); hosereel(A, sg*8.0, S1, 29.0, sg*pi/2, .42, .66); hatch(A, sg*9.4, S1, -48.0, 1.0, 1.4); hatch(A, sg*8.0, S1, 38.0, 1.0, 1.4); [floats(A, sg*9.6, S1, z, sg*.02, 2) for z in (-36.6,)]; [raft_rack(A, sg*7.5, S1, z, sg*pi/2, 1.2, 1.4, 2.3) for z in (39.0+2.8, 45.0)]


def bottles(p, n=5):
    """Gas bottles stood in a wall rack."""
    for k in range(n): p.lathe([(.12, -.85), (.13, -.8), (.13, .45), (.08, .58), (.05, .62), (.05, .72), (0, .74)], (k-(n-1)/2)*.29, 0, .17, 'y', 10, 'grey')
    for y in (-.5, .2): p.beam((-n*.15, y, .31), (n*.15, y, .31), .05, .02, 'grey')


# ---- the deck her upper box mounts stand on --------------------------------------------------------------------------------------------------------
A2 = [(2.1, -40.0), (6.5, -32.5), (6.5, -25.0), (9.25, -24.95), (9.25, -20.0), (9.2, -5.4), (7.6, -5.3), (7.6, G-.55)]
F2 = [(9.3, G+.55), (9.25, 3.6), (9.2, 15.2), (9.2, 20.2), (6.6, 20.3), (6.6, 27.4), (2.1, 35.0)]
UPB, COL = (9.23, 2.12), 1.56


def gun_deck(out):
    A = P('Gun_Deck'); out.append(A); y0 = S1
    for o0, zb, zc, sd in ((A2, -22.53, -6.75, 1), (F2, 17.68, 1.89, -1)):
        o = bulge(o0, [(9.23, zb, 2.12)] if sd < 0 else []); o = [(2.1, -40.0), (6.5, -32.5), (6.5, -24.66)]+[(max(6.5, 9.23+2.12*math.sin(t)), zb-2.12*math.cos(t)) for t in [pi*i/18 for i in range(19)] if 9.23+2.12*math.sin(t) > 9.2 or t < pi/2]+[(9.2, -20.38)]+A2[5:] if sd > 0 else F2[:2]+[(9.2, 15.5)]+[(9.23+2.12*math.sin(t), zb-2.12*math.cos(t)) for t in [pi*i/18 for i in range(1, 18)]]+[(9.2, 19.82), (6.6, 20.0)]+F2[5:]
        A.prism(M(o), S1-.02, S2-.06, 'grey', top=False, bottom=False); d0 = outset(o0, .16); r = 3.05
        d = ([(2.15, -40.2), (6.66, -32.6), (6.66, zb-2.1)]+[(9.23+r*math.sin(t), zb-r*math.cos(t)) for t in [lerp(.35, pi-.25, i/18) for i in range(19)]]+[(9.36, -19.0), (9.36, -9.6)]+[(9.2+2.3*math.sin(t), -6.75-2.3*math.cos(t)) for t in [lerp(.9, pi-.6, i/9) for i in range(10)]]+[(7.76, -4.4), (7.76, G-.5)]) if sd > 0 else \
            ([(9.46, G+.5)]+[(9.25+2.3*math.sin(t), 1.89-2.3*math.cos(t)) for t in [lerp(.6, pi-.4, i/9) for i in range(10)]]+[(9.36, 5.0), (9.36, 14.4)]+[(9.23+r*math.sin(t), zb-r*math.cos(t)) for t in [lerp(.25, pi-.35, i/18) for i in range(19)]]+[(6.76, zb+2.1), (6.76, 27.5), (2.15, 35.2)])
        deck_plate(A, M(d), S2, .13); q = [(x*.988, z*(.997)) for x, z in d]; [lines_on(A, side(q, sg), S2, every=1.7) for sg in (1, -1)]; e = q[0] if sd > 0 else q[-1]; lines_on(A, [(-e[0], e[1]), e], S2, every=1.5)
        W = Wall(A, o, S1, S2-.1); W.took += [(W.z(zb), 6.8), (W.z(zc), 2.6 if sd > 0 else 1.0)]
        W.door(*[W.z(z) for z in ((-30.8, -26.6, -17.0, -10.4) if sd > 0 else (5.8, 13.6, 22.6, 29.4))]); [W.put(W.z(z), S1+1.05, louvre, 1.6, 1.0, 6, w=1.8) for z in ((-28.8, -14.2) if sd > 0 else (8.4, 25.2))]; W.fill(72+sd, ('jbox', 'hose', 'stow', 'pipes', 'buoy', 'spares', 'lamp'), .35, .92); W.ports(1.35, 1.6); W.plates(1.8)
        for sg in (1, -1):
            ringseat(A, sg*9.23, S2, zb)
            for k in range(8): a = lerp(.3, pi-.3, k/7); knee(A, (sg*(9.23+2.05*math.sin(a)), zb-2.05*math.cos(a)), (sg*(9.23+2.95*math.sin(a)), zb-2.95*math.cos(a)), S2-.13, .7, .05, False)
            with A.at(T(sg*9.23, S1+.14, zb) @ RY(sg*pi/2)): A.door(0, 0, 2.11, 'z+', .7, 1.45)
            # the column under her upper dome, the ring of its platform on plate knees
            x, z = 9.225, zc; A.lathe([(COL+.1, 0), (COL+.1, .1), (COL, .18), (COL, 3.6), (1.9, 4.2)], sg*x, S1, z, 'y', 40, 'grey'); [A.tube([(sg*x+(COL+.005)*math.sin(a), v, z+(COL+.005)*math.cos(a)) for a in [2*pi*k/36 for k in range(36)]], .02, 4, 'grey', closed=True) for v in (S2+.8, S2+1.7)]
            with A.at(T(sg*x, 0, z) @ RY(sg*pi/2)): A.door(0, S2+.14, COL-.01, 'z+', .64, 1.45)
            with A.at(T(sg*x, 0, z) @ RY(sg*(pi/2+.9))): A.rungs(0, S2+.3, 12.0, COL, 'z+', .42, .33, .11)
            stair(A, (sg*8.2, S1, zb+(4.6 if sd > 0 else -5.0)), (sg*8.2, S2, zb+(2.6 if sd > 0 else -3.0)), .66) if 0 else stair(A, (sg*10.1, S1, zb+(5.6 if sd > 0 else -5.6)), (sg*10.1, S2, zb+(3.4 if sd > 0 else -3.4)), .66)
            z0 = -28.0 if sd > 0 else 23.6; mushroom(A, sg*5.9, S2, z0+(1.6 if sd < 0 else -1.4), .4, .95) if 0 else None; A.locker(sg*8.4, S2, -14.8 if sd > 0 else 10.2, 1.5, .95, .6, sg*pi/2, 'grey'); ready_box(A, sg*8.5, S2, -12.0 if sd > 0 else 7.2, 1.3, .9, .55, sg*pi/2); hosereel(A, sg*8.2, S2, -17.2 if sd > 0 else 12.8, sg*pi/2, .4, .62)


# ---- the next: blockhouses under her domes ----------------------------------------------------------------------------------------------------------------
A3 = [(2.0, -39.9), (6.3, -32.4), (6.3, -25.3), (5.45, -25.2), (5.45, -18.2), (6.9, -18.1), (7.5, -17.4), (7.5, -11.4), (6.9, -10.7), (5.45, -10.6), (5.45, G-.55)]
F3 = [(5.45, G+.55), (5.45, 5.7), (6.9, 5.8), (7.5, 6.4), (7.5, 12.4), (6.9, 13.1), (5.45, 13.2), (5.45, 20.1), (6.4, 20.2), (6.4, 27.3), (2.0, 34.9)]


def dome_floor(A, sg, x, z, wall):
    """The round platform an upper dome turns on and the bridge of deck that ties it to the house: `wall` x of the house there."""
    r = 2.95; a0 = math.acos(max(-1, min(1, (x-wall-.4)/r))); v = 12.2; o = [(wall, z-r*.98), *[(x+r*math.sin(t), z-r*math.cos(t)) for t in [lerp(-.35, pi+.35, i/24) for i in range(25)]], (wall, z+r*.98)]; deck_plate(A, side(o, sg), v, .14); lines_on(A, side([(a-(a-x)*.03, b-(b-z)*.03) for a, b in o[1:-1]], sg), v, every=1.3); ringseat(A, sg*x, v, z, 2.05)
    for k in range(9): a = lerp(-.1, pi+.1, k/8); knee(A, (sg*(x+1.6*math.sin(a)), z-1.6*math.cos(a)), (sg*(x+2.8*math.sin(a)), z-2.8*math.cos(a)), v-.14, 1.1, .05, True)


def third_deck(out):
    A = P('Third_Deck'); out.append(A)
    for o, sd in ((A3, 1), (F3, -1)):
        A.prism(M(o), S2-.02, S3-.06, 'grey', top=False, bottom=False); d = outset(o, .15); deck_plate(A, M(d), S3, .12); q = [(x*.985, z) for x, z in d]; e = q[0] if sd > 0 else q[-1]; skip = 1.6
        run = [p for p in q]; [lines_on(A, side(run[a:b], sg), S3, every=1.5) for sg in (1, -1) for a, b in (((0, 5), (5, 9)) if sd > 0 else ((2, 6), (7, 11)))]; lines_on(A, [(-e[0], e[1]), e], S3, every=1.4)
        W = Wall(A, o, S2, S3-.1); W.door(*[W.z(z) for z in ((-31.0, -27.6, -20.0, -14.6, -8.6) if sd > 0 else (4.4, 9.4, 15.2, 18.6, 25.4))]); [W.put(W.z(z), S2+1.1, louvre, 1.4, 1.0, 6, w=1.6) for z in ((-22.4, -12.8) if sd > 0 else (7.6, 23.0))]; W.fill(75+sd, ('jbox', 'hose', 'pipes', 'stow', 'lamp', 'spares'), .3, .92); W.ports(1.4, 1.5); W.plates(1.7)
    for sg in (1, -1):
        dome_floor(A, sg, 9.25, 1.89, 5.4); dome_floor(A, sg, 9.2, -6.75, 5.4)
        stair(A, (sg*6.4, S2, 16.6), (sg*6.4, S3, 14.2), .6); stair(A, (sg*6.4, S2, -21.6), (sg*6.4, S3, -19.2), .6)
        mushroom(A, sg*5.6, S3, 22.4, .38, .95); mushroom(A, sg*4.6, S3, 29.2, .4, 1.0); mushroom(A, sg*5.4, S3, -27.4, .38, .95); mushroom(A, sg*4.8, S3, -33.4, .4, 1.0); lookout(A, sg*5.8, S3, 25.6, sg*pi/2); lookout(A, sg*5.7, S3, -30.6, sg*1.9)
    for z in (32.84, -37.69): ringseat(A, 0, S3, z) 


# ---- the upper block's foot: her long walls, her domes' decks ----------------------------------------------------------------------------------------------------
A4 = [(1.2, -33.2), (2.2, -32.4), (4.4, -28.4), (4.4, -18.5), (2.85, -18.0), (2.85, -10.6), (4.4, -10.4), (4.4, G-.55)]
F4 = [(2.85, G+.55), (2.85, 13.0), (4.4, 13.4), (4.4, 23.8), (3.9, 25.6), (2.2, 27.4), (1.0, 28.2)]
AD = [(2.0, -34.0), (3.6, -32.4), (4.6, -29.2), (4.6, -23.6), (4.6, -10.0), (4.6, -4.4), (4.6, G-.5)]
FD = [(4.5, G+.5), (4.5, 6.4), (4.6, 14.0), (4.6, 24.0), (4.1, 26.4), (2.3, 28.7), (.9, 29.2)]


def fourth_deck(out):
    A = P('Fourth_Deck'); out.append(A)
    for o, d, sd in ((A4, AD, 1), (F4, FD, -1)):
        A.prism(M(o), S3-.02, S4-.06, 'grey', top=False, bottom=False); deck_plate(A, M(d), S4, .13); q = [(x*.98, z) for x, z in d]; [lines_on(A, side(q, sg), S4, every=1.5) for sg in (1, -1)]; e = q[0] if sd > 0 else q[-1]; lines_on(A, [(-e[0], e[1]), e], S4, every=1.2)
        W = Wall(A, o, S3, S4-.1); W.door(*[W.z(z) for z in ((-25.6, -20.2, -8.8, -3.2) if sd > 0 else (3.0, 11.4, 16.8, 21.6))]); [W.put(W.z(z), S3+1.1, louvre, 1.4, 1.0, 6, w=1.6) for z in ((-23.0, -6.2) if sd > 0 else (6.0, 19.4))]; W.fill(78+sd, ('jbox', 'hose', 'pipes', 'stow', 'lamp', 'buoy'), .3, .92); W.ports(1.4, 1.5); W.plates(1.7)
        for sg in (1, -1): [knee(A, (sg*2.85, z), (sg*4.45, z), S4-.13, .8, .05, True) for z in ((-16.6, -14.4, -12.2) if sd > 0 else (2.2, 4.4, 6.6, 8.8, 11.0))]
    [ringseat(A, 0, S4+.12-.001, z, 2.05) for z in (25.4, -30.24)]; [A.lathe([(2.4, 0), (2.4, .12), (0, .12)], 0, S4-.0, z, 'y', 48, 'grey') for z in (25.4, -30.24)]
    # the low splinter screens that sweep back from her domes to her conning towers
    for sg in (1, -1): low_screen(A, side([(4.45, 15.4), (4.45, 22.6)], sg), S4, 1.15); low_screen(A, side([(4.45, -27.4), (4.45, -21.8)], sg), S4, 1.15)


# ---- her two conning drums and the tall blocks behind them -------------------------------------------------------------------------------------------------------
CF, CA = 17.35, -23.75


def drum(p, z, y0, y1, r, face):
    """An armoured conning tower: a round drum, its slits under their lids, pipes and grab rails round it, ladders up either shoulder, the periscopes on its roof."""
    p.lathe([(r+.12, 0), (r+.12, .12), (r, .22), (r, y1-y0-.1), (r-.08, y1-y0), (0, y1-y0)], 0, y0, z, 'y', 64, 'grey')
    n = max(2, int((y1-y0)/1.4))
    for i in range(1, n): v = lerp(y0, y1, i/n); p.tube([((r+.05)*math.sin(a), v+.07*math.cos(9*a), z+(r+.05)*math.cos(a)) for a in [2*pi*k/72 for k in range(72)]], .028, 5, 'grey', closed=True)
    for v in (y1-1.0, lerp(y0, y1, .42)):
        for a in (-1.9, -1.1, -.38, .38, 1.1, 1.9):
            with p.at(T(0, v, z) @ RY(face+a)): p.box(.72, .3, .16, 0, 0, r+.04, .03, 'grey'); p.cube(.52, .1, .03, 0, 0, r+.13, 'black'); p.box(.84, .05, .3, 0, .18, r+.1, .01, 'grey')
    for a in (1.45, -1.45):
        with p.at(T(0, 0, z) @ RY(face+a)): p.rungs(0, y0+.4, y1+.1, r, 'z+', .42, .32, .13)
    with p.at(T(0, 0, z) @ RY(face)): p.box(.4, .9, .3, 0, (y0+y1)/2+.4, r+.12, .04, 'grey'); p.tube([(0, y0+.1, r+.06), (0, (y0+y1)/2, r+.06)], .05, 6, 'grey')
    for x, c, h in ((1.35, 1.2, .85), (-1.35, 1.2, .85), (1.75, .2, .6), (-1.75, .2, .6), (.6, -1.5, .7), (-.6, -1.5, .7)):
        with p.at(T(0, y1, z) @ RY(face)): p.lathe([(.26, 0), (.24, .3), (.15, .4), (.14, h), (0, h)], x, 0, c, 'y', 14, 'grey'); p.box(.28, .28, .3, x, h+.1, c, .03, 'grey'); p.cube(.18, .14, .02, x, h+.12, c+.16, 'glass')
    with p.at(T(0, y1, z) @ RY(face)): p.box(1.3, .42, 1.1, 0, .2, .35, .06, 'grey'); p.cube(.8, .14, .02, 0, .26, .91, 'glass'); p.push(T(0, .42, .35) @ RX(-pi/2)); uf.lid(p, .7, .7, .05, ((1, .2), (1, -.2)), -1); p.pop()


A5 = [(2.8, -21.3), (2.8, G-.55)]; F5 = [(2.75, G+.55), (2.75, 15.2)]
WK = 4.25                                                                            # how far the walkways round her upper blocks stand out


def blocks(out):
    A = P('Upper_Block'); out.append(A)
    for o, y1, sd in ((A5, S6, 1), (F5, S7, -1)):
        A.prism(M(o), S4-.02, y1-.06, 'grey', top=False, bottom=False); W = Wall(A, o, S4, S5-.1)
        W.door(*[W.z(z) for z in ((-19.6, -12.6, -3.0) if sd > 0 else (2.4, 7.4, 13.6))]); [W.put(W.z(z), S4+1.05, louvre, 1.5, 1.1, 7, w=1.7) for z in ((-15.4, -8.0) if sd > 0 else (5.0, 10.6))]; W.fill(81+sd, ('jbox', 'hose', 'pipes', 'stow', 'lamp', 'buoy'), .3, .92); W.ports(1.4, 1.5); W.plates(1.8, laps=(S4+1.0,))
        V = Wall(A, o, S5, S6-.1); V.door(*[V.z(z) for z in ((-18.0, -10.0) if sd > 0 else (4.4, 12.2))]); V.fill(84+sd, ('jbox', 'hose', 'pipes', 'loop', 'lamp', 'spares'), .3, .92); V.ports(1.4, 1.5); V.plates(1.8, laps=(S5+1.1,))
        if sd < 0: U = Wall(A, o, S6, S7-.1); U.door(U.z(7.8)); U.took += [(U.z(13.4), 3.6)]; U.fill(87, ('jbox', 'hose', 'pipes', 'stow'), .3, .92); U.ports(1.4, 1.5); U.plates(1.8, laps=(S6+1.0,))
        # the walkway round each, its brackets, the ladders between
        z0, z1 = (-21.0, G-.5) if sd > 0 else (G+.5, 15.3); w = [(2.7, z0), (WK, z0+.4), (WK, z1-.4), (2.7, z1)]
        for sg in (1, -1):
            deck_plate(A, side(w, sg), S5, .1); lines_on(A, side([(x*.98, z) for x, z in w[1:3]], sg), S5, every=1.5); [knee(A, (sg*2.78, z), (sg*(WK-.05), z), S5-.1, .9, .05, True) for z in [lerp(z0+1.0, z1-1.0, k/7) for k in range(8)]]
            z = -13.6 if sd > 0 else 8.6; stair(A, (sg*3.55, S4, z-1.2), (sg*3.55, S5, z+1.0), .6); A.locker(sg*3.3, S5, z-3.6, 1.3, .9, .5, sg*pi/2, 'grey'); lookout(A, sg*3.8, S5, z+3.8, sg*pi/2)
        r = [(3.0, z0), (3.0, z1)] if sd > 0 else [(3.0, G+.5), (3.0, 15.0)]; deck_plate(A, M(r), y1, .12); q = [(x*.97, z) for x, z in M(r)]; rails(A, q, y1, holes=[(0, -6.2, 5.4), (0, CA, 3.4)] if sd > 0 else [(0, 17.0, 3.2)], every=1.5)
        [A.rungs(sg*2.82, S5+.3, y1+.3, -20.4 if sd > 0 else 1.2, 'x+' if sg > 0 else 'x-', .42, .33, .11) for sg in (1, -1)]
    A.box(1.7, .08, 1.5, 0, S5, G, .02, 'grey'); [lines_on(A, [(x, G-.7), (x, G+.7)], S5, every=.7) for x in (-.8, .8)]                    # the bridge over the gap between them
    C = P('Conning_Tower'); out.append(C); drum(C, CF, S4, 22.0, 2.68, 0); C = P('After_Conning'); out.append(C); drum(C, CA, S3+.01, 18.9, 2.68, pi)


# ---- her anti-aircraft directors on their posts ------------------------------------------------------------------------------------------------------------------------
def fifty6(p, x, y, z, a, k=.82):
    """A Mk 56 on its ring."""
    with p.at(T(x, y, z) @ RY(a) @ Matrix.Diagonal((k, k, k, 1))): mk56(p, 0, 0, 0)


def posts(out):
    A = P('Director_Posts'); out.append(A)
    for sg in (1, -1):
        for x, z, y1, a in ((5.55, 11.7, 14.4, .9), (5.55, -16.6, 14.4, 2.3)):
            A.lathe([(.86, 0), (.86, .1), (.68, .2), (.68, y1-S3-1.0), (.95, y1-S3-.5), (1.25, y1-S3-.1)], sg*x, S3, z, 'y', 30, 'grey'); o = [(x+1.75*math.sin(t), z+1.75*math.cos(t)) for t in [2*pi*k/8+pi/8 for k in range(8)]]; o = o if sg > 0 else [(-c, d) for c, d in o[::-1]]; deck_plate(A, o, y1, .12); lines_on(A, [(c*(1) , d) for c, d in o+[o[0]]], y1, h=1.0, every=1.1); fifty6(A, sg*x, y1, z, sg*a)
            [A.tube([(sg*x+.685*math.sin(t), v, z+.685*math.cos(t)) for t in [2*pi*k/24 for k in range(24)]], .018, 4, 'grey', closed=True) for v in (S3+.9, S3+1.6)]; A.push(T(sg*x, 0, z) @ RY(sg*2.2)); A.rungs(0, S3+.3, y1+.1, .69, 'z+', .4, .32, .1); A.pop(); A.box(1.2, .9, 1.6, sg*(x-1.4), y1-1.1, z, .05, 'grey') if 0 else [A.beam((sg*(x-.6), y1-.2, z+e), (sg*4.3, y1-.2, z+e), .1, .16, 'grey') for e in (-.5, .5)]
            deck_plate(A, side([(4.3, z-.55), (4.55, z-.55), (4.55, z+.55), (4.3, z+.55)], sg), y1-.01, .06) if 0 else None
        # amidships, abreast her gap: a house on a lattice, the director's round bridge on it
        x, z = 5.6, G-1.7; h0, h1 = 16.0, 18.2
        with A.at(T(sg*x, 0, 0)): lattice(A, (1.25, 1.45), (1.1, 1.3), S3, h0, 2, .09, z)
        b = [(x-1.75, z-1.5), (x+1.2, z-1.5), (x+1.7, z-1.0), (x+1.7, z+1.0), (x+1.2, z+1.5), (x-1.75, z+1.5)]; b0 = [(x-1.3, z-1.4), (x+1.0, z-1.4), (x+1.25, z-.9), (x+1.25, z+.9), (x+1.0, z+1.4), (x-1.3, z+1.4)]; f = lambda q, y: [(sg*c, y, d) for c, d in (q if sg > 0 else q[::-1])]; A.loft([f(b0, h0), f(b, h0+.9), f(b, h1)], 'grey'); deck_plate(A, side(outset(b, .1, True), sg), h1, .1); o = side(b, sg); lines_on(A, o+[o[0]], h1, every=1.1); fifty6(A, sg*x, h1, z, sg*pi/2, .9)
        A.door(sg*(x+1.71), h0+1.0-.35, z, 'x+' if sg > 0 else 'x-', .62, 1.3); A.rungs(sg*(x+1.71), h0+.95, h1+.9, z+.8, 'x+' if sg > 0 else 'x-', .4, .32, .11); [A.port(sg*(x+c), h0+1.5, z+1.5*s_, 'z+' if s_ > 0 else 'z-', .15) for c in (-.8, .3) for s_ in (1, -1)]
        for e in (-1.0, 1.0): A.beam((sg*(x-1.7), h1-.12, z+e), (sg*2.8, h1-.12, z+e), .12, .18, 'grey')
        deck_plate(A, side([(2.9, z-1.0), (x-1.7, z-1.0), (x-1.7, z+1.0), (2.9, z+1.0)], sg), h1, .07, 'dark'); [lines_on(A, [(sg*3.0, z+e), (sg*(x-1.7), z+e)], h1, every=1.0) for e in (-.95, .95)]


# ---- her bridge: a shut pilothouse round her conning tower, the open bridge over it -----------------------------------------------------------------------------------------------
P6 = [(4.0, 12.6), (4.0, 17.7), (1.55, 21.85), (.01, 21.9)]


def bridge(out):
    B = P('Bridge'); out.append(B); d = [(2.7, 11.4), (4.15, 11.6), (4.15, 17.8), (1.62, 22.05), (.01, 22.1)]; deck_plate(B, M(d), S6, .13); w = [(4.0, 15.4), (4.0, 17.7), (1.55, 21.85)]; full = w+[(-x, z) for x, z in reversed(w)]
    y0, y1 = S6, S7-.14; B.wall(full, y0-.02, y0+.78, .06); framed(B, Line(full), y0+.8, y1-y0-.96, .62, mull=.12, visor=.18, wipe=2); B.wall(full, y1-.18, y1, .06); B.prism([(x*.93, z-.2) for x, z in full], y0+.05, y1-.05, 'black', bottom=False, top=False); B.prism([(x*.96, z-.12) for x, z in full], y0+.03, y0+.05, 'dark', bottom=False)
    [B.tube([(x, h, z) for x, z in outset(full, .03)], .03, 5, 'grey') for h in (y0+.04, y0+.78, y1-.03)]; [stud(B, 0, 0, 0, .01, .01) for _ in ()]
    for sg in (1, -1):
        # the pilothouse's after wall and its door, the wing behind it open under the bridge above
        B.push(T(0, S6, 15.4) @ RY(pi)); B.wall([(-sg*2.7, 0), (-sg*4.0, 0)], 0, y1-S6, .06) if 0 else None; B.pop(); B.beam((sg*2.7, (y0+y1)/2, 15.4), (sg*4.0, (y0+y1)/2, 15.4), .06, y1-y0, 'grey'); B.door(sg*3.35, S6+.12, 15.37, 'z-', .66, 1.5)
        s = [(2.75, 11.45), (4.1, 11.62), (4.1, 15.4)]; screen(B, side(s, sg), S6-.13, S6+1.22, every=.9); pelorus(B, sg*3.5, S6, 14.2); signal12(B, sg*3.6, S6, 12.5, sg*pi/2, 1.2); [pillar(B, sg*3.95, S6, y1, z, .07) for z in (11.8, 13.6)]
        for z in (12.4, 14.4, 16.4): knee(B, (sg*2.72, z), (sg*4.05, z), S6-.13, 1.2, .06, True)
        for t in (.35, .8): q = (lerp(4.0, 1.55, t), lerp(17.7, 21.85, t)); c = (q[0]*.62, CF+(q[1]-CF)*.62); knee(B, (sg*c[0], c[1]), (sg*q[0]*.97, q[1]-.1), S6-.13, 1.2, .06, True)
        stair(B, (sg*3.4, S5, 13.4), (sg*3.4, S6, 11.6), .6)
    knee(B, (0, CF+2.66), (0, 21.8), S6-.13, 1.2, .06, True)


P7 = [(2.95, 10.6), (4.3, 10.9), (4.3, 17.85), (1.68, 22.15), (.01, 22.2)]


def open_bridge(out):
    B = P('Open_Bridge'); out.append(B); deck_plate(B, M(P7), S7, .13); s = P7[:-1]; full = s+[(-x, z) for x, z in reversed(s)]; screen(B, full, S7-.13, S7+1.4, every=.8); f = [(x*.99, z-.04) for x, z in full[1:-1]]
    # the glass of her wind screen in its frames over the plating
    ln = Line(f); n = int(ln.L/.95)
    for i in range(n+1):
        with B.at(ln.frame(ln.L*i/n, 0)): B.beam((0, S7+1.3, -.05), (0, S7+1.92, -.05), .05, .05, 'grey')
    B.tube([(x, S7+1.93, z) for x, z in f], .03, 5, 'grey')
    for i in range(n):
        a, b = ln.at(ln.L*i/n), ln.at(ln.L*(i+1)/n); m = ((a[0]+b[0])/2, (a[1]+b[1])/2); B.push(T(m[0], S7+1.66, m[1]) @ RY(ln.yaw(ln.L*(i+.5)/n))); B.cube(math.dist(a, b)-.09, .5, .02, 0, 0, -.05, 'glass'); B.pop()
    for sg in (1, -1):
        pelorus(B, sg*3.6, S7, 18.4); lookout(B, sg*3.7, S7, 16.6, sg*pi/2); lookout(B, sg*3.7, S7, 14.4, sg*pi/2); lookout(B, sg*2.3, S7, 20.4, sg*.6); flagbag(B, sg*3.5, S7, 12.4, 1.5); voice(B, sg*1.0, S7, 21.2); LAMPS.append((sg*3.45, S7+.02, 9.0, sg)); signal12(B, sg*3.75, S7, 11.3, sg*2.0, 1.2)
        deck_plate(B, side([(2.9, 7.6)]+[(3.45+1.35*math.sin(t), 9.0-1.35*math.cos(t)) for t in [lerp(.2, pi-.2, i/12) for i in range(13)]]+[(2.9, 10.4)], sg), S7+.004, .12); lines_on(B, side([(3.45+1.3*math.sin(t), 9.0-1.3*math.cos(t)) for t in [lerp(.25, pi-.25, i/12) for i in range(13)]], sg), S7, every=1.0); knee(B, (sg*2.75, 9.0), (sg*4.6, 9.0), S7-.12, 1.3, .06, True)
        for z in (12.0, 14.0, 16.0): knee(B, (sg*2.74, z), (sg*4.2, z), S7-.13, .7, .05, True) if z < 13 else None
        stair(B, (sg*3.4, S6, 13.6), (sg*3.4, S7, 11.6), .56) if 0 else B.rungs(sg*3.0, S6+.2, S7+1.0, 11.52, 'z-', .42, .33, .11)
    B.box(1.1, 1.0, .5, 0, S7+.5, 21.4, .04, 'grey'); B.cube(.7, .3, .03, 0, S7+.85, 21.14, 'glass')
    # her forward director behind the conning tower's roof
    tube_house(B, 14.0, S7, 21.6, .98, rings=(20.9,), door=None, rungs=pi-.8); fifty6(B, 0, 21.6, 14.0, 0, .92)


# ---- her fore tower ------------------------------------------------------------------------------------------------------------------------------------------------------------
TF = 7.95                                                                         # her tower's middle
LVF = [(S7-.05, 2.1, -3.35, 3.15, .8), (22.4, 2.1, -3.3, 3.1, .8), (28.9, 1.72, -2.35, 2.5, .8), (29.3, 1.68, -2.3, 2.45, .8), (32.2, 1.5, -1.65, 2.1, .85), (35.9, 1.32, -1.25, 1.65, .95)]


def fore_tower(out):
    B = P('Fore_Tower'); out.append(B); at = plated_tower(B, TF, LVF, laps=(22.4, 24.6, 26.8, 30.6, 34.0)); w = lambda v: at(v)[1]
    for sg in (1, -1):
        X = 'x+' if sg > 0 else 'x-'; B.door(sg*(w(S7+.8)+.0), S7+.12, TF-1.6, X, .7, 1.6)
        for v0, v1, z in ((S7+.3, 29.4, TF+1.5), (29.5, 32.4, TF-.6), (32.5, 36.2, TF+.4)):                     # rungs up her raked side, a pair of rails and their bars
            q = lambda v, e, o: (sg*(w(v)+o), v, z+e); n = int((v1-v0)/.33); [B.tube([q(v0, e, .13), q(v1, e, .13)], .02, 5, 'rail') for e in (-.2, .2)]; [B.rod(q(lerp(v0, v1, k/n), -.2, .13), q(lerp(v0, v1, k/n), .2, .13), .013, 4, 'rail') for k in range(n+1)]; [B.rod(q(lerp(v0, v1, k/5), e, -.02), q(lerp(v0, v1, k/5), e, .13), .015, 4, 'rail') for k in range(6) for e in (-.2, .2)]
        for v, z in ((21.6, TF+.2), (24.2, TF-1.0), (24.2, TF+.6), (26.6, TF-.6), (31.0, TF+.6), (34.4, TF+.6)): B.port(sg*(w(v)+.006), v, z, X, .16)
        for v, z in ((23.2, TF-2.0), (25.6, TF+.3), (27.6, TF+.9)): B.box(.16, .6, .5, sg*(w(v)+.06), v, z, .02, 'grey'); B.tube([(sg*(w(v+.3)+.06), v+.3, z), (sg*(w(v+1.5)+.05), v+1.5, z)], .02, 4, 'dark')
    for v in (22.0, 24.6, 27.0): z1 = TF+at(v)[3]; [B.port(e, v, z1+.006, 'z+', .16) for e in (-.7, .7)]
    B.box(1.2, .9, .3, 0, 25.8, TF+at(25.8)[3]+.1, .04, 'grey'); [B.cube(1.0, .05, .04, 0, 25.5+.14*k, TF+at(25.8)[3]+.27, 'dark') for k in range(5)]
    # her tower's walkway, the lookouts' deck above it with its arms aft to the mast
    y = 29.25; o = [(1.2, TF-3.4), (2.6, TF-2.7), (2.6, TF+2.6), (1.6, TF+3.8), (.01, TF+4.0)]; deck_plate(B, M(o), y, .1); lines_on(B, [(x*.97, z) for x, z in M(o)]+[(M(o)[0][0]*.97, M(o)[0][1])], y, every=1.2)
    for sg in (1, -1):
        [knee(B, (sg*w(y)*.98, TF+e), (sg*2.52, TF+e), y-.1, .9, .05, True) for e in (-1.8, 0, 1.8)]; knee(B, (sg*.6, TF+at(y)[3]-.02), (sg*.7, TF+3.75), y-.1, 1.0, .05, True); lookout(B, sg*2.1, y, TF+1.4, sg*pi/2); lookout(B, sg*2.1, y, TF-1.6, sg*pi/2)
    y = 32.2; o = [(1.35, TF-4.5), (2.7, TF-2.2), (2.7, TF+.9), (3.45, TF+2.0), (1.7, TF+4.2), (.01, TF+4.3)]; deck_plate(B, M(o), y, .13); c = [(x, z) for x, z in M(o)]; screen(B, c, y-.13, y+1.3, every=.85, closed=True)
    for sg in (1, -1):
        for e, xw in ((-1.4, 2.65), (.4, 2.65), (1.7, 3.2)): knee(B, (sg*w(y)*.97, TF+min(e, 1.3)), (sg*xw, TF+e), y-.13, 1.5, .06, True)
        knee(B, (sg*.7, TF+at(y)[3]-.02), (sg*.9, TF+4.1), y-.13, 1.4, .06, True); lookout(B, sg*2.5, y, TF+2.4, sg*.7); lookout(B, sg*2.2, y, TF-.2, sg*pi/2); lookout(B, sg*2.2, y, TF-1.8, sg*2.0); lookout(B, sg*1.2, y, TF+3.4, sg*.2); B.box(.75, .75, .7, sg*2.9, y+.9, TF+1.6, .05, 'grey') if 0 else None
        B.beam((sg*.55, y-.25, TF-1.4), (sg*.42, y-.25, 2.35), .16, .34, 'grey'); B.rod((sg*.8, y-2.4, TF-1.7), (sg*.5, y-.35, TF-4.2), .08, 7, 'grey')
        B.beam((sg*1.2, y+.4, TF-2.6), (sg*7.0, y+.7, TF-2.6), .12, .22, 'grey'); B.rod((sg*1.4, y-1.4, TF-1.6), (sg*4.6, y+.5, TF-2.6), .055, 7, 'grey'); B.lathe([(.06, 0), (.06, .9), (.1, .95), (.1, 1.15), (0, 1.2)], sg*6.6, y+.75, TF-2.6, 'y', 10, 'dark'); B.box(.5, .4, .35, sg*5.2, y+1.0, TF-2.6, .04, 'grey')      # her signal yard's arms
    mk54(B, 35.9, TF+.2, 1.4)


# ---- her funnel ------------------------------------------------------------------------------------------------------------------------------------------------------------------
FZ = -6.15


def funnel(out):
    p = P('Funnel'); out.append(p); y0, y1 = S6, 27.6; round_funnel(p, FZ, 2.12, 4.72, y0, y1, .72, (.8, 4.0), .62, pipes_=((pi-.32, .17, 1.4), (pi, .22, 1.8), (pi+.32, .17, 1.4), (.32, .14, 1.0), (-.32, .14, 1.0)), ladder='z+', whips=False, every=1.35)
    p.tube([(x*1.04, y0+.05, FZ+z*1.02) for x, z in oval(2.12, 4.72, 44, .72)], .07, 6, 'grey', closed=True)
    for sg in (1, -1):
        steam(p, [(sg*2.24, y0+.1, FZ+1.2), (sg*2.24, y1+1.2, FZ+1.2), (sg*2.2, y1+2.2, FZ+1.0)], .13, .4, 2.0, sec=9); p.rungs(sg*2.13, y0+.4, y1-.2, FZ-1.0, 'x+' if sg > 0 else 'x-', .42, .34, .13)
        for v, z in ((20.6, -2.6), (22.6, 2.4), (24.6, -2.4), (21.2, 1.9)): p.box(.18, .7, .55, sg*2.18, v, FZ+z, .02, 'grey'); p.tube([(sg*2.17, v+.35, FZ+z), (sg*2.17, v+1.8, FZ+z)], .022, 4, 'dark')
        # the horn's little stages on her fore side
        p.box(1.0, .06, .7, sg*.95, 25.4, FZ+4.95, .015, 'grey'); p.lathe([(.1, 0), (.1, .4), (.2, .7), (.2, .78), (0, .78)], sg*.95, 25.43, FZ+5.0, 'y', 14, 'brass')


# ---- her after tower -------------------------------------------------------------------------------------------------------------------------------------------------------------------
TA = -16.1


def after_control(out):
    C = P('After_Control'); out.append(C); cone_tower(C, S6, TA, 31.0, 2.35, 1.42, 6, pi); mk54(C, 31.0, TA, 1.42, -1); d = [(1.6, -21.2), (3.7, -19.4), (3.7, -12.6), (2.9, -11.6)]; deck_plate(C, M(d), S6+.006, .13)
    for sg in (1, -1):
        [knee(C, (sg*2.8, z), (sg*3.65, z), S6-.12, .8, .05, True) for z in (-19.0, -17.0, -15.0, -13.0)]; lines_on(C, side([(x*.98, z) for x, z in d[:3]], sg), S6, every=1.3); lookout(C, sg*3.1, S6, -18.4, sg*2.0); lookout(C, sg*3.1, S6, -14.2, sg*pi/2); pelorus(C, sg*2.4, S6, -19.8)
        # the lamps' round tubs hung on the shoulders of her after block
        x, z = 3.75, -11.4; tub(C, sg*x, S6+.012, z, 1.35, .95, *((-1.2, pi+1.2) if sg > 0 else (-pi-1.2, 1.2)), 26, .12); LAMPS.append((sg*x, S6+.03, z, sg)); knee(C, (sg*2.8, z), (sg*4.9, z), S6-.12, 1.3, .06, True); C.lathe([(1.33, -.12), (.5, -1.1), (0, -1.2)], sg*x, S6, z, 'y', 24, 'grey')
    # the platform half-way up her tower, a sight on either side of it
    y = 23.6; o = ring_of(0, TA, 2.75, n=36); deck_plate(C, o, y, .09); lines_on(C, o+[o[0]], y, every=1.2); [C.push(T(0, 0, TA) @ RY(2*pi*k/10)) or web(C, [(1.9, y-.09), (2.7, y-.09), (2.7, y-.17), (1.95, y-1.0)][::-1], .05) or C.pop() for k in range(10)]; [lookout(C, sg*2.35, y, TA-.4, sg*pi/2) for sg in (1, -1)]
    tube_house(C, -21.0+.35, S6, 19.3, .95, rings=(), door=None) ; fifty6(C, 0, 19.3, -20.65, pi, .92)
    for z in (19.6, 26.4, 28.6): r = lerp(2.35, 1.42, (z-S6)/(31.0-S6)); [C.port(e*r, z, TA, 'x+' if e > 0 else 'x-', .15) for e in (1, -1)]
    with C.at(T(0, 0, TA) @ RY(2.6)): C.door(0, S6+.12, 2.33, 'z+', .7, 1.6)


# ---- her masts -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
ZF, ZM = 2.35, -11.35


def masts(out):
    M1 = P('Foremast'); out.append(M1); pole_mast(M1, S7, ZF, 42.6, .4, .24, rungs='z-'); [M1.tube([(q*1.7, S7, ZF-1.9), (q*.16, 31.0, ZF-.05)], .15, 10, 'grey') for q in (1, -1)]; crosstree(M1, 42.6, ZF, -2.7, 2.4, 1.3, 3.4); yard(M1, 38.6, ZF, 6.6); yard_on(M1, 35.6, ZF, 3.4, .07, (.4, .75)); radar_sps6(M1, 0, 42.72, ZF+.9); pole_mast(M1, 42.68, ZF-1.9, 48.6, .16, .07, foot=False, rungs=None); yard_on(M1, 46.4, ZF-1.95, 2.2, .05, (.4, .75)); M1.box(.5, .7, .45, 0, 45.0, ZF-2.1, .04, 'grey'); radar_sg(M1, 0, 48.6, ZF-1.9, 0); [M1.box(.6, .9, .5, 0, v, ZF-.55, .04, 'grey') for v in (27.4, 34.2)]
    M1 = P('Mainmast'); out.append(M1); pole_mast(M1, S6, ZM, 41.4, .4, .24, rungs='z+'); crosstree(M1, 41.4, ZM, -2.4, 2.4, 1.25, 3.2); yard(M1, 36.8, ZM, 7.2); yard_on(M1, 33.6, ZM, 3.2, .07, (.4, .75)); radar_sps8(M1, 0, 41.52, ZM+.3, 3.6); M1.box(.6, .9, .5, 0, 31.0, ZM+.5, .04, 'grey')
    for q in (1, -1): M1.lathe([(.12, 0), (.12, .3), (.36, .5), (.42, .8), (.36, 1.1), (0, 1.25)], q*4.6, 36.9, ZM, 'y', 18, 'grey'); M1.lathe([(.1, 0), (.1, .5), (.2, .6), (.2, 1.1), (0, 1.15)], q*2.4, 36.9, ZM, 'y', 14, 'grey'); M1.rod((q*.3, 27.9, ZM+.1), (q*1.5, 27.9, FZ-2.4), .06, 6, 'grey')
    M1.tube([(0, 33.4, ZM+.2), (0, 31.4, FZ-2.6)], .07, 7, 'grey')


# ---- her boats, her waist, her quarterdeck -----------------------------------------------------------------------------------------------------------------------------------------------------------
def boats(out):
    B = P('Boats'); out.append(B)
    for sg in (1, -1):
        x, z = sg*9.2, -41.4; chocks(B, x, S1, z, 8.6, 2.6, 1.2, 0, .5); motor_boat(B, x, S1+.5, z, 0, 10.4, 2.8, 1.45)
        x, z = 14.7, -44.4; v = MD(x, z); chocks(B, sg*x, v, z, 8.0, 2.6, 1.0, 0, .45); open_boat(B, sg*x, v+.45, z, 9.6, 2.7, 1.15, 0, power=True, cover=sg < 0, inside=sg > 0)
        for z in (-29.6, -2.6): x = 15.6; v = MD(x, z); chocks(B, sg*x, v, z, 6.4, 2.1, .85, 0, .4); open_boat(B, sg*x, v+.4, z, 7.9, 2.2, .95, 0, cover=(z < -10) == (sg > 0), inside=(z < -10) != (sg > 0)); [davit(B, sg, sg*(ME(z+e)-.45), MD(ME(z+e)-.5, z+e), z+e, 1.1, 3.0) for e in (-3.2, 3.2)]


def waist(out):
    F = P('Waist'); out.append(F)
    SH.put(F, vents=((13.2, 40.6, .5, 1.2), (14.6, 34.6, .42, 1.05), (13.4, -22.2, .5, 1.2), (12.8, -36.0, .45, 1.1), (16.2, 13.4, .4, 1.0), (16.2, -18.6, .4, 1.0)), hatches=((14.8, 38.2, 1.0, 1.5), (13.4, 17.4, 1.0, 1.4), (13.6, -25.2, 1.0, 1.4), (13.0, -48.4, 1.0, 1.4)), hoses=((13.0, 30.6), (13.0, -33.0), (12.2, -.6)), reels=((13.2, 26.6), (13.4, -19.4), (13.2, -39.0), (12.2, 3.0)), geese=((12.0, 44.6), (16.4, -22.0)), rafts=((14.6, 43.0, -.1, 2), (15.8, -36.6, 0, 2)), boxes=((13.9, 29.0, -pi/2), (13.9, 25.4, -pi/2), (13.9, 21.8, -pi/2)), lockers=((12.4, 34.2, 1.6), (12.4, -31.0, 1.6)), guns=[q[:2] for q in OE[5:8]])
    for sg in (1, -1): trio(F, [(14.2, 19.6), (16.0, 19.7), (17.2, 20.6), (17.1, 24.0), (16.9, 30.0), (15.9, 31.0), (14.2, 31.1)], sg); [pit(F, sg*15.0, MD(15, z)+.35, z, sg*pi/2, 1.0, 1.1, 0, .35) for z in (34.0+1.4,)] if 0 else None
    SH.rails(F, (30.2, 14.6), (14.4, -56.4)); SH.gear(F, (34, 16, -8, -26, -48), (24, -34), nets=(6.0, -20.0), rafts=())


def quarterdeck(out):
    F = P('Quarterdeck'); out.append(F); SH.barbette(F, TT[2][0], TT[2][1], 6.35, 6.1); SH.barbette(F, TT[3][0], TT[3][1], 6.15, 6.0)
    SH.put(F, vents=((8.6, -66.6, .5, 1.2), (11.8, -64.2, .42, 1.05), (3.2, -65.6, .4, 1.0), (10.0, -88.0, .5, 1.2), (5.0, -90.2, .45, 1.1), (2.4, -112.0, .42, 1.05), (6.6, -94.6, .4, 1.0), (3.6, -101.0, .45, 1.1), (3.6, -106.6, .4, 1.0)), hatches=((12.4, -70.6, 1.0, 1.4), (10.8, -82.4, 1.0, 1.4), (3.4, -96.0, 1.1, 1.5), (4.0, -118.0, 1.0, 1.4)), mid=((-65.4, 1.0, 1.4), (-90.6, 1.1, 1.5), (-99.2, 1.1, 1.5), (-109.0, 1.1, 1.5), (-121.0, 1.0, 1.4)),
           hoses=((11.8, -74.6), (6.4, -114.4)), reels=((13.2, -67.4), (8.6, -92.0), (3.4, -122.4)), geese=((12.8, -78.4), (5.4, -124.0)), rafts=((13.0, -84.0, .08, 2), (11.6, -90.8, .1, 2)), boxes=((12.2, -51.2, 1.1), (10.6, -54.6, 1.1), (7.2, -98.4, 1.0), (5.8, -102.0, 1.0)), lockers=((9.6, -84.2, 1.6), (6.8, -110.0, 1.6)), guns=[q[:2] for q in OE[8:]])
    for sg in (1, -1): trio(F, [(9.6, -61.0), (11.2, -61.1), (12.9, -59.6), (16.0, -52.0), (15.9, -50.2), (15.0, -49.6)], sg); trio(F, [(5.0, -107.0), (6.6, -107.5), (8.2, -106.6), (11.0, -98.6), (10.9, -96.8), (9.6, -96.0)], sg); [pit(F, sg*2.2, MD(2.2, -104.0)+.35, -104.0, pi-sg*.6, 1.0, 1.1, 0, .35)]
    post_crane(F, 1, 0, -133.2, MD(0, -133.2), 2.4, 6.4, (7.2, 6.8), .5) if 0 else None
    SH.staffs(F, None, -140.0, hs=5.8); SH.rails(F, (-56.6, -139.6)); SH.gear(F, (-62, -80, -98, -118, -132), (-72, -110, -128), nets=(-74.0, -90.0), rafts=())


def rigging(out):
    w = P('Rigging'); out.append(w)
    for q in (-1, 1):
        for e in (.45, .75, .95): w.rod((q*6.6*e, 38.5, ZF), (q*3.4*lerp(.6, 1, e), S7+1.0, 12.6-e*2), .012, 3, 'rail')
        w.rod((q*.2, 42.3, ZF), (q*4.0, S5+.1, ZF-1.2), .02, 4, 'rail'); w.rod((q*.2, 41.0, ZM), (q*4.0, S5+.1, ZM-3.0), .02, 4, 'rail'); w.rod((q*.2, 41.0, ZM), (q*3.9, S5+.1, ZM+3.4), .02, 4, 'rail'); w.rod((q*6.4, 38.6, ZF), (q*7.0, 36.8, ZM), .012, 3, 'rail'); w.rod((q*4.2, 38.6, ZF), (q*4.4, 36.8, ZM), .012, 3, 'rail')
        a, b = Vector((q*7.0, 36.8, ZM)), Vector((q*2.4, S4+4.2, -39.0)); 
        n = 12; c = [(lerp(a.x, q*1.2, i/n), lerp(a.y, S3+3.6, i/n)-1.2*math.sin(pi*i/n), lerp(a.z, -40.6, i/n)) for i in range(n+1)]; [w.rod(c[i], c[i+1], .012, 3, 'rail') for i in range(n)]
        w.rod((q*.1, 42.4, ZF), (q*.1, 41.2, ZM), .014, 3, 'rail')
    whip9(w, 3.9, S5+.9, -19.0, 8.0); whip9(w, -3.9, S5+.9, -19.0, 8.0)
