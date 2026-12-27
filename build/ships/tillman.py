"""Steel Currents: Naval Battles. USS Tillman, modernized: the battleship of Senator Tillman's question, "how big can you build one?", answered in 1945. Sixteen 24-inch/50 in four quadruple turrets,
twenty 5-inch/54 in ten twins, twenty-one quadruple Bofors, sixty Oerlikons; the Iowas' bridge, towers and funnels on three hundred metres of hull, two catapults and a crane on her quarterdeck.

She was never built. Her numbers and her gun plan are off the Bureau's design studies of 1916 and 1917, her upperworks off the Navy's own practice of 1945 (superbb.py), how the two are put together off
detailed models of her cut level by level. Metres: +z her bow, +x to port, her water-line at nought."""
import superbb as sb
from superbb import *
import superbb_lines as lin
from usn_decks import Ship

L, f_, STATIONS, STERN, g_ = lin.ship(); L.f = f_; CAM = .018
SH = Ship(L, f_, CAM); MD, ME, F_ = SH.MD, SH.ME, SH.F
TT = [(77.59, 6.85), (55.55, 9.92), (-50.92, 9.91), (-74.28, 6.84)]; RB = 6.55
LOW, UPP = [(16.2, 32.85, 1), (16.35, 3.39, 1), (16.35, -25.85, -1)], [(11.18, 18.13, 1), (10.85, -11.8, -1)]
QDK = [(3.95, 103.2, .3), (14.3, -96.6, 2.2), (5.4, -142.6, 2.8)]
O2 = [(12.0, 60.75, .9), (13.45, 57.86, .9), (14.95, 54.97, .95), (16.4, 52.08, 1.0), (17.55, 24.99, pi/2), (17.55, 21.74, pi/2), (17.55, 18.49, pi/2), (16.9, -44.82, 2.1), (15.25, -47.56, 2.1), (13.5, -50.3, 2.1)]
O1 = [(7.3, 19.2, L3+.02, pi/2), (7.3, 16.0, L3+.02, pi/2)]+[(11.1, z, 9.3, pi/2) for z in (9.37, 6.13, 2.88, -.37)]+[(10.3, z, L1, pi/2) for z in (-20.55, -24.11, -27.67)]+[(11.85, -41.73, L1, 2.0)]
SEATS = [('t610qf' if i in (1, 2) else 't610q', f'Turret_{i+1}', 0, v, z, pi if i > 1 else 0) for i, (z, v) in enumerate(TT)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z, d) in enumerate(LOW): SEATS.append(('s54f', f'Five_{s}{i+1}', sg*x, MD(x, z)+RING, z, 0 if d > 0 else pi))
    for i, (x, z, d) in enumerate(UPP): SEATS.append(('s54f', f'Five_{s}{i+4}', sg*x, L1+RING, z, 0 if d > 0 else pi))
    for i, (x, z, v, a) in enumerate(QF+QW+QA): SEATS.append(('bof4', f'Bofors_{s}{i+1}', sg*x, v+PED+.05, z, sg*a))
    for i, (x, z, a) in enumerate(QDK): SEATS.append(('bof4', f'Bofors_D{s}{i+1}', sg*x, MD(x, z)+.06+PED+.05, z, sg*a))
    for i, (x, z, a) in enumerate(O2): SEATS.append(('oer2', f'Twin_{s}{i+1}', sg*x, MD(x, z)+.03, z, sg*a))
    for i, (x, z, v, a) in enumerate(O1): SEATS.append(('oer1', f'Oerlikon_{s}{i+1}', sg*x, v+.03, z, sg*a))
SEATS.append(('bof4', 'Bofors_Mid', 0, MD(0, -108.6)+.06+PED+.05, -108.6, pi))
SHEET = {'main': ['t610q', 't610qf'], 'sec': ['s54f'], 'names': ['A', 'B', 'X', 'Y'], 'aa': [
    ('bof4', '40mm Bofors', 40, .24, 3600, 'quad', (-.26, 1.57), ['Her twenty-one quads: a pair in her bows, fourteen about her', 'upperworks, five round her quarterdeck.']),
    ('oer2', '20mm Oerlikon twin', 20, .1, 1800, 'oer2', None, ['Twenty twin Oerlikons in the screens along her weather deck.']),
    ('oer1', '20mm Oerlikon', 20, .1, 1800, 'oer', None, ['Twenty singles in the galleries of her upperworks.'])]}
FIT = dict(seed=24, dense=1.3, bridges=('Bridge', 'Conning_Tower', 'Tower', 'Long_House', 'After_Control'), no=())
VIEWS = {'bow': ((108, 40, 226), (0, 8, 40), 32), 'quarter': ((-116, 44, -236), (0, 8, -40), 32), 'port': ((420, 24, 0), (0, 14, 0), 42), 'stbd': ((-420, 24, 0), (0, 14, 0), 42), 'top': ((0, 440, 0), (0, 0, .01), 42),
         'bridge': ((44, 34, 78), (0, 17, 28), 36), 'bridgeaft': ((-46, 40, -14), (0, 18, 18), 40), 'nav': ((22, 25, 64), (0, 17, 38), 36), 'house': ((40, 17, 34), (6, 12, 24), 40), 'tower': ((24, 38, 48), (0, 30, 21), 38), 'towerb': ((-24, 42, 2), (0, 34, 20), 40), 'fun': ((30, 32, -14), (0, 20, 6), 42), 'waist': ((36, 22, 8), (4, 11, -2), 48),
         'after': ((36, 30, -66), (0, 14, -26), 40), 'after2': ((-30, 24, -4), (0, 15, -26), 44), 'fcsl': ((30, 26, 150), (0, 8, 104), 42), 'tur': ((30, 22, 104), (0, 9, 70), 42), 'quarterdeck': ((-40, 32, -168), (0, 6, -104), 42), 'stern': ((32, 22, -186), (0, 6, -132), 38), 'under': ((56, -22, -178), (0, -6, -100), 34), 'bulb': ((40, -4, 176), (0, -3, 138), 28), 'side': ((64, 6, 40), (18, 2, 6), 44), 'wd': ((44, 18, 66), (13, 7, 40), 42)}
LAMPS = []
RUNS = [(4.4, -45.3), (13.4, -42.9), (13.4, -39.7), (7.4, -39.6), (7.4, -15.1), (14.1, -15.0), (14.1, -8.6), (8.4, -8.5), (8.4, 9.4), (6.6, 9.6), (6.6, 14.9), (14.3, 15.0), (14.3, 21.3), (11.2, 21.4), (11.2, 42.0), (8.8, 46.5), (5.6, 50.2)]
LIP = [(4.4, -45.4), (13.55, -43.0), (13.55, -39.6), (11.75, -30.0), (11.75, -18.8), (11.75, -15.2), (14.25, -15.1), (14.25, -8.5), (9.9, -8.4), (9.9, 9.3), (9.9, 14.8), (14.45, 14.9), (14.45, 21.4), (11.35, 21.5), (11.35, 42.1), (8.9, 46.6), (5.7, 50.3)]


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=44, camber=CAM, across=12, paint=lambda z: 'deck' if z > 112 else 'wood'); H.crease = 38; out.append(H); sb.LAMPS.clear()
    underwater(out, L, g_); sides(out); forecastle(out); lower(out); fore_house(out); long_house(out); bridge(out); tower(out); funnel(out, 'Fore_Funnel', 7.7, 16.4, 2.5, L1, 22.9, 3.9); side_directors(out); waist(out); funnel(out, 'After_Funnel', -17.2, -8.7, 2.45, L1, 21.9, 3.9)
    after(out); masts(out); weather_guns(out); boats(out); quarterdeck(out); rigging(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t610q': 30, 't610qf': 30, 's54f': 30})


def sides(out):
    F = P('Hull_Fittings'); out.append(F); SH.side(F, -148.6, 149.0, ports=((66, 136, 4.6, 1.9), (-140, -84, 5.0, 1.7), (104, 134, 7.4, 4.6)), steps=(116, 46, 1, -62, -128), guard=((70, 82), (-84, -96)), stem=(-6, -4, -2, 0, 2, 4, 6, 8, 9.6), cable=(3.9, -138, 136), strakes=((1.7, -70, 60),))


def forecastle(out):
    F = P('Forecastle'); out.append(F); anchor(F, L, 135.6, 6.6, 1.55); SH.tackle(F, 134.0, 113.4, (128.6, 123.2, 118.4), (3.6, 110.8), 1.5, 1.9, .105, 1.35); SH.staffs(F, 148.4, None, 7.0); SH.breakwater(F, 96.6, 9.6, 4.2, 1.1)
    SH.put(F, vents=((4.6, 128.0, .42, 1.0), (4.8, 121.0, .46, 1.05), (7.4, 100.0, .55, 1.2), (5.4, 93.0, .55, 1.25), (9.4, 88.0, .5, 1.15), (13.0, 70.4, .5, 1.15), (10.6, 65.0, .55, 1.25), (15.0, 44.6, .46, 1.1), (13.2, 38.4, .46, 1.1), (4.2, 66.6, .4, 1.0)), hatches=((5.4, 116.0, 1.0, 1.4), (8.4, 84.6, 1.1, 1.5), (11.6, 74.0, 1.1, 1.5), (14.6, 40.6, 1.0, 1.4), (6.4, 90.0, 1.1, 1.5)), mid=((141.0, 1.0, 1.3), (131.0, 1.0, 1.4), (107.6, 1.1, 1.5), (99.4, 1.1, 1.6)),
           hoses=((9.0, 96.0), (12.8, 78.0), (15.8, 48.0)), reels=((10.6, 84.0), (6.6, 108.6), (8.4, 66.0)), geese=((3.6, 124.0), (12.4, 81.0), (16.0, 43.0)), rafts=((12.0, 86.8, .12, 2), (14.6, 67.4, .1, 2), (16.0, 37.8, .06, 1)), boxes=((6.6, 99.2, .4), (12.6, 63.2, .5), (10.9, 58.4, .5)), vanes=((8.6, 104.0),))
    SH.rails(F, (148.6, 41.0), step=2.0); SH.gear(F, (138.0, 121.0, 103.0, 86.0, 69.0, 47.0), (131.0, 112.0, 93.0, 76.0, 45.0), nets=(109.0, 80.0, 72.0)); [SH.barbette(F, z, v-.02, RB, 6.75) for z, v in TT[:2]]
    for sg in (1, -1): put(F, T(0, 0, TT[1][0]) @ RY(sg*1.9), P.rungs, 0, L1+.3, TT[1][1]-.3, RB, 'z+', .42, .33, .11); put(F, T(0, 0, TT[1][0]) @ RY(sg*.8), lambda p: [put(p, T(x, 7.4, RB), pipes, 1.6, 2) for x in (0, 1.4)])
    [mushroom(F, sg*2.2, MD(2, 112.0), 109.2, .4, .95) for sg in (1, -1)]


def lower(out):
    A = house1(out, MD, RUNS, [(x, z) for x, z, _ in UPP], LIP)
    for sg in (1, -1):
        for x, z, _ in LOW: bb.ring_(A, sg*x, MD(x, z)-.03, z); A.tube([(sg*x+2.42*math.sin(t), MD(x, z)+.04, z+2.42*math.cos(t)) for t in [2*pi*i/40 for i in range(40)]], .04, 5, 'grey', closed=True)
        # the gallery of light guns abreast her after funnel, the pair by X's barbette
        q = [(8.6, -29.7), (11.2, -29.7), (11.62, -29.3), (11.62, -19.2), (11.2, -18.8), (8.6, -18.8)]; screen(A, side(q, sg), L1-.1, L1+1.2, every=1.0); [oerlikon_seat(A, sg*10.3, L1, z) for z in (-20.55, -24.11, -27.67)]; [ready_box(A, sg*11.2, L1, z, 1.1, .8, .42, sg*pi/2) for z in (-22.3, -25.9)]
        [post(A, sg*11.3, MD(11, z)-.03, L1-.12, z) for z in (-29.0, -24.2, -19.4)]; [post(A, sg*9.6, MD(9, z)-.03, L1-.12, z) for z in (-6.4, -1.4, 6.0, 12.6)]
        screen(A, side([(9.9, -43.75), (13.35, -42.85), (13.45, -42.7), (13.45, -40.0), (13.3, -39.75), (10.4, -39.6)], sg), L1-.1, L1+1.2, every=1.0); oerlikon_seat(A, sg*11.85, L1, -41.73); ready_box(A, sg*9.6, L1, -41.4, 1.1, .8, .42, sg*pi/2)
        lines_on(A, side([(11.7, -30.2), (13.3, -39.2)], sg), L1, every=1.5); lines_on(A, side([(11.65, -18.5), (11.65, -15.2)], sg), L1, every=1.4); lines_on(A, side([(14.15, -14.9), (14.15, -8.6), (10.0, -8.45)], sg), L1, every=1.4); lines_on(A, side([(14.35, 15.2), (14.35, 21.3), (11.4, 21.4)], sg), L1, every=1.4); lines_on(A, side([(11.27, 23.0), (11.27, 42.0), (8.85, 46.5), (6.3, 49.7)], sg), L1, every=1.6)
        [stair(A, (sg*a, MD(a, z0), z0), (sg*b, L1, z1), .74) for a, b, z0, z1 in ((12.7, 12.7, 23.7, 21.5), (12.5, 12.5, -6.3, -8.5), (10.2, 10.2, -46.6, -43.6))]; [A.locker(sg*x, L1, z, 1.7, .95, .6, sg*pi/2, 'grey') for x, z in ((10.4, 32.6), (9.4, -34.6), (9.2, 6.0))]; us.hosereel(A, sg*8.8, L1, 26.6, sg*pi/2, .42, .75); [mushroom(A, sg*x, L1, z, r, h) for x, z, r, h in ((8.8, -36.6, .46, 1.1), (4.2, -41.6, .42, 1.0), (9.0, 12.6, .4, 1.0), (10.2, 23.8, .4, 1.0), (5.0, -40.0, .4, 1.0))]
        raft_flat(A, sg*9.2, L1+.3, -32.4, 1.5, 2.6, .19); hatch(A, sg*4.8, L1, -43.6, 1.0, 1.3); [us.raft_flat(A, sg*5.0, L1+.3, z, 1.4, 2.4, .18) for z in (-36.6,)]


def weather_guns(out):
    A = P('Weather_Guns'); out.append(A)
    for sg in (1, -1):
        SH.deck_quad(A, sg, *QDK[0][:2], r=2.72, gap=(-pi/2-.6, D(42))); SH.deck_quad(A, sg, *QDK[1][:2], r=2.72, gap=(-pi/2, D(42))); SH.hung_quad(A, sg, *QDK[2][:2], r=2.72, gap=(-pi/2+.5, D(44)), deep=3.0)
        for x, z, _ in O2: oerlikon_seat(A, sg*x, MD(x, z), z)
        low_screen(A, side([(9.9, 60.6), (11.0, 62.6), (12.2, 62.9), (13.4, 62.2), (18.0, 53.2), (18.0, 51.6), (17.0, 50.4), (14.8, 50.0)], sg), MD); low_screen(A, side([(15.6, 26.9), (18.4, 26.9), (18.85, 26.4), (18.85, 17.1), (18.4, 16.6), (15.6, 16.6)], sg), MD); low_screen(A, side([(15.2, -42.9), (17.6, -43.2), (18.2, -44.4), (14.9, -51.6), (13.2, -52.1), (11.6, -51.2)], sg), MD)
        [ready_box(A, sg*x, MD(x, z), z, 1.2, .85, .5, sg*a) for x, z, a in ((11.0, 57.4, 1.1), (13.0, 53.2, 1.1), (16.0, 23.4, pi/2), (16.0, 20.1, pi/2), (13.8, -45.4, 2.1), (12.3, -48.0, 2.1))]
        pit(A, sg*6.9, MD(6.9, 108.2)+1.9, 107.4, sg*.4, 1.0, 1.1, 1.95); pit(A, sg*11.4, MD(11.4, -92.4)+1.9, -92.6, sg*2.4, 1.0, 1.1, 1.95); pit(A, sg*3.0, MD(3, -138.4)+1.9, -138.4, sg*2.8, 1.0, 1.1, 1.95)
    v = MD(0, -108.6)+.06; quad_pit(A, .001, -108.6, v, 2.72, (0, D(42)), base=v-.6, h=1.3, n=9)
    for a in (-1.4, -.7, .7, 1.4, 2.1, 2.8, -2.1, -2.8): put(A, T(0, v, -108.6) @ RY(a), web, [(3.02, -.1), (2.82, 1.05), (2.74, 1.05), (2.74, -.1)], .05)


def boats(out):
    A = P('Boats'); out.append(A)
    for i, sg in enumerate((1, -1)):
        z = 11.0; x = 16.4; chocks(A, sg*x, MD(x, z), z, 7.9, 2.3, 1.0, 0, .45); (motor_boat(A, sg*x, MD(x, z)+.45, z, 0, 9.0, 2.5, 1.25) if i else open_boat(A, sg*x, MD(x, z)+.45, z, 9.0, 2.5, 1.0, cover=True, inside=False, oars=False))
        z = -13.4; x = 16.9; chocks(A, sg*x, MD(x, z), z, 7.9, 2.2, .9, 0, .45); open_boat(A, sg*x, MD(x, z)+.45, z, 7.9, 2.2, .9, cover=i == 0, inside=i == 1); [us.vent_goose(A, sg*x_, MD(x_, z_), z_, 1.0, .14, 0) for x_, z_ in ((12.0, -5.0), (15.2, -19.4), (12.6, 6.4), (15.0, 28.8))]; [mushroom(A, sg*x_, MD(x_, z_), z_, r, h) for x_, z_, r, h in ((17.6, -6.0, .45, 1.1), (11.8, 1.4, .5, 1.2), (10.0, -35.6, .5, 1.15), (14.6, -34.0, .46, 1.1), (17.0, -20.0, .42, 1.0))]
        us.hosereel(A, sg*17.4, MD(17.4, -31.6), -31.6, sg*pi/2, .44, .8); hatch(A, sg*14.4, MD(14, -36.6), -36.6, 1.1, 1.5); hatch(A, sg*12.2, MD(12, -2.6), -2.6, 1.0, 1.4); put(A, T(sg*17.3, MD(17.3, -36.4), -36.4), lambda p: (raft_flat(p, 0, .25, 0, 1.7, 3.2, .21), raft_flat(p, 0, .68, 0, 1.7, 3.2, .21)))
    SH.rails(A, (16.0, -42.4), (49.8, 27.6), step=2.0); SH.gear(A, (28.0, 9.0, -9.0, -33.0), (29.4, -2.0, -18.0, -39.0), nets=(-6.2,))


def quarterdeck(out):
    F = P('Quarterdeck'); out.append(F); [SH.barbette(F, z, v-.02, RB, 6.75) for z, v in TT[2:]]; F.lathe([(RB+.02, L1), (RB+.02, L1+.06), (RB, L1+.1)], 0, 0, TT[2][0], 'y', 60, 'grey')
    SH.put(F, vents=((9.6, -56.4, .55, 1.25), (12.6, -58.8, .5, 1.15), (9.0, -66.0, .55, 1.25), (13.8, -72.0, .5, 1.15), (8.8, -84.4, .5, 1.2), (5.0, -88.6, .55, 1.25), (12.6, -87.0, .46, 1.1), (4.6, -100.0, .5, 1.15), (3.4, -116.8, .46, 1.05), (6.2, -121.0, .4, .9), (2.6, -131.6, .4, .95)),
           hatches=((11.8, -64.0, 1.1, 1.5), (6.6, -92.6, 1.1, 1.5), (13.4, -80.0, 1.1, 1.5), (5.4, -104.6, 1.0, 1.4), (4.4, -126.4, 1.0, 1.4)), mid=((-90.6, 1.2, 1.7), (-98.6, 1.2, 1.7), (-102.4, 1.0, 1.4), (-119.8, 1.1, 1.5), (-134.6, 1.0, 1.4)), hoses=((14.6, -67.0), (12.2, -90.0), (7.0, -112.0)), reels=((15.4, -60.6), (8.6, -98.4), (5.6, -131.0)),
           geese=((14.2, -76.6), (9.6, -102.6), (3.2, -123.4)), rafts=((15.0, -63.6, -.06, 2), (13.4, -84.0, -.1, 2), (12.0, -101.8, -.16, 1)), boxes=((11.0, -96.6, None), (2.4, -112.6, 1.2)))
    for sg in (1, -1):                                                                    # the turntables her catapults swing on
        x, z = 9.2, -127.1; v = MD(x, z); F.lathe([(1.9, -.1), (1.9, .1), (1.75, .14), (1.6, .5), (1.6, 1.0), (1.75, 1.06), (1.75, 1.18), (0, 1.18)], sg*x, v, z, 'y', 44, 'grey'); F.bolts(28, 1.82, sg*x, v+.1, z, r=.03); [F.rod((sg*(x-3.0), MD(x-3, z_), z_), (sg*(x-3.0), MD(x-3, z_)+1.0, z_), .06, 8, 'grey') for z_ in (-116.6, -119.0)]
        F.box(1.3, 1.1, .9, sg*6.0, MD(6, -126)+.55, -125.4, .05, 'grey'); F.lathe([(.3, 0), (.3, .9), (.4, 1.0), (0, 1.02)], sg*2.2, MD(2.2, -121.6), -121.6, 'y', 18, 'grey'); bitt(F, sg*5.4, MD(5.4, -137.4), -137.4, 0, .2, .7, 1.0)
    z = -141.0; F.lathe([(.6, 0), (.6, .12), (.36, .24), (.36, .9), (.62, 1.0), (.62, 1.14), (0, 1.16)], 0, MD(0, z), z, 'y', 24, 'grey'); us.lattice_crane(F, 0, MD(0, -146.4)+.03, -146.4, 0.0, 11.0, 12.6)
    SH.rails(F, (-52.6, -93.4), (-99.8, -114.0), (-139.0, -139.8), step=2.0); SH.gear(F, (-56.0, -73.0, -90.0, -107.0, -134.0), (-60.0, -80.0, -103.0, -131.8), nets=(-69.0, -86.4)); SH.staffs(F, None, -149.2, hs=6.8); o = [(ME(z)-.12, z) for z in (-146.4, -147.6, -148.6, -149.3, -149.75)]; lines_on(F, o+[(-x, z) for x, z in o[::-1]], lambda x, z: MD(x, z)-.01, every=1.6)


def rigging(out):
    w = P('Rigging'); out.append(w); vf, zf, vm, zm = 38.6, 16.65, 33.6, -18.55
    for q in (-1, 1):
        for x0, x1 in ((7.0, 6.0), (4.6, 3.8)): a, b = (q*x0, vf+.05, zf), (q*x1, vm, zm); wire(w, egg(w, a, b, 2), egg(w, b, a, 2), .5, .013, 12, sec=4)
        wire(w, (q*.3, 41.2, 17.0), (q*.8, 10.4, 144.0), 2.6, .013, 18); stay(w, (q*3.6, L5+1.0, 10.0), (q*.2, 37.0, 17.0), .016); stay(w, (q*4.0, L3+1.2, -36.0), (q*.18, 32.4, -18.2), .016)
        for t in (.36, .5, .64, .78, .92): wire(w, (q*7.4*t, vf-.05, zf), (q*(2.6+2.0*t), L5+.9, 14.9-.9*t), 0, .009)
        wire(w, (0, 41.4, -19.2), (q*.5, 9.0, -147.0), 2.0, .013, 16)

