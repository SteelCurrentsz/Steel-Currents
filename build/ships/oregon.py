"""Steel Currents: Naval Battles. USS Oregon, the Tillman's faster sister as she steamed in the nineteen-fifties: ten 18-inch/48 in five twin turrets, two forward and three aft, sixteen 5-inch/54 in
eight twins, ten quadruple Bofors, thirty-six Oerlikons; the Iowas' bridge, towers and funnels, a tall lattice mast over her fore funnel and a raked tripod behind her second for the new radars, two
boat cranes between them.

She was never built. What she shares with the Tillman is in superbb.py, shifted to where she has it; her hull is the same lines a little finer and shallower; how it is put together is off a detailed model
of her cut level by level. Metres: +z her bow, +x to port, her water-line at nought."""
import superbb as sb
from superbb import *
import superbb_lines as lin
from usn_decks import Ship

L, f_, STATIONS, STERN, g_ = lin.ship(-10.5, 6.7, .977); L.f = f_; CAM = .018
SH = Ship(L, f_, CAM); MD, ME, F_ = SH.MD, SH.ME, SH.F
DY, DF, DA, DN = 1.12, 2.8, 9.45, 9.0                                                  # how far she has the Tillman's blocks up, her bridge forward, her after house and her second funnel forward
N1, NW, N5 = L1+DY, 14.45, L5+DY
TT = [(80.05, 7.92), (58.49, 10.83), (-39.58, 9.42), (-68.4, 11.48), (-85.48, 8.2)]; RB = 5.85
LOW, UPP = [(15.85, 35.48, 1), (16.0, -21.96, -1)], [(10.93, 21.1, 1), (10.6, -2.5, -1)]
SF = [(x, z+DF, v+DY, a) for x, z, v, a in QF]; SA = [(x, z+DA, v+DY, a) for x, z, v, a in QA]; QS = (5.25, -143.1, 2.8)
O2 = [(11.7, 62.68, .9), (13.15, 59.86, .9), (14.6, 57.03, .95), (16.0, 54.2, 1.0), (17.1, 27.76, pi/2), (17.1, 24.59, pi/2), (17.1, 21.41, pi/2), (16.6, -40.0, 2.0), (16.6, -43.2, 2.0), (16.6, -46.4, 2.1), (16.5, -49.5, 2.1)]
O1 = [(7.3, 22.0, L3+DY+.02, pi/2), (7.3, 18.8, L3+DY+.02, pi/2), (6.5, 8.95, NW, pi/2), (6.5, 5.85, NW, pi/2)]+[(10.3, z, N1, pi/2) for z in (-11.05, -14.53, -18.0)]
SEATS = [('t457t', f'Turret_{i+1}', 0, v, z, pi if i > 1 else 0) for i, (z, v) in enumerate(TT)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z, d) in enumerate(LOW): SEATS.append(('s54f', f'Five_{s}{i+1}', sg*x, MD(x, z)+RING, z, 0 if d > 0 else pi))
    for i, (x, z, d) in enumerate(UPP): SEATS.append(('s54f', f'Five_{s}{i+3}', sg*x, N1+RING, z, 0 if d > 0 else pi))
    for i, (x, z, v, a) in enumerate(SF+SA): SEATS.append(('bof4', f'Bofors_{s}{i+1}', sg*x, v+PED+.05, z, sg*a))
    SEATS.append(('bof4', f'Bofors_S{s}', sg*QS[0], MD(*QS[:2])+.06+PED+.05, QS[1], sg*QS[2]))
    for i, (x, z, a) in enumerate(O2): SEATS.append(('oer2', f'Twin_{s}{i+1}', sg*x, MD(x, z)+.03, z, sg*a))
    for i, (x, z, v, a) in enumerate(O1): SEATS.append(('oer1', f'Oerlikon_{s}{i+1}', sg*x, v+.03, z, sg*a))
SHEET = {'main': ['t457t'], 'sec': ['s54f'], 'names': ['A', 'B', 'X', 'Y', 'Z'], 'aa': [
    ('bof4', '40mm Bofors', 40, .24, 3600, 'quad', (-.26, 1.57), ['Her ten quads: two pairs about her bridge, two pairs abaft her', 'second funnel, a pair on her fantail.']),
    ('oer2', '20mm Oerlikon twin', 20, .1, 1800, 'oer2', None, ['Twenty-two twin Oerlikons in the screens along her weather deck.']),
    ('oer1', '20mm Oerlikon', 20, .1, 1800, 'oer', None, ['Fourteen singles in the galleries of her upperworks.'])]}
FIT = dict(seed=18, dense=1.3, bridges=('Bridge', 'Conning_Tower', 'Tower', 'Long_House', 'After_Control'), no=())
VIEWS = {'bow': ((108, 40, 226), (0, 8, 40), 32), 'quarter': ((-116, 44, -236), (0, 8, -40), 32), 'port': ((420, 24, 0), (0, 14, 0), 42), 'stbd': ((-420, 24, 0), (0, 14, 0), 42), 'top': ((0, 440, 0), (0, 0, .01), 42),
         'bridge': ((44, 34, 78), (0, 17, 28), 36), 'mast': ((34, 48, 46), (0, 38, 16), 46), 'mast2': ((-38, 40, -30), (0, 32, -4), 48), 'waist': ((40, 24, 26), (4, 12, 8), 48), 'waist2': ((-36, 26, 0), (0, 12, 6), 50),
         'after': ((36, 30, -56), (0, 14, -16), 40), 'fcsl': ((30, 26, 150), (0, 8, 104), 42), 'tur': ((28, 24, 108), (0, 10, 74), 42), 'tura': ((30, 26, -110), (0, 10, -76), 42), 'quarterdeck': ((-40, 32, -168), (0, 6, -108), 42), 'stern': ((32, 22, -186), (0, 6, -132), 38), 'under': ((56, -22, -178), (0, -6, -100), 34), 'side': ((62, 7, 30), (16, 3, 8), 44)}
LAMPS = []
RUNS = [(6.6, -39.7), (7.25, -39.6), (7.25, -5.7), (13.85, -5.6), (13.85, .9), (8.1, 1.0), (8.1, 11.2), (6.4, 11.6), (6.4, 17.9), (13.95, 18.0), (13.95, 24.2), (11.0, 24.3), (11.0, 45.0), (8.4, 49.6), (5.4, 53.4)]
LIP = [(6.6, -40.6), (7.6, -39.9), (7.6, -21.4), (11.55, -20.3), (11.55, -9.2), (11.55, -5.8), (14.0, -5.7), (14.0, 1.05), (9.6, 1.1), (9.6, 17.8), (14.1, 17.9), (14.1, 24.3), (11.15, 24.4), (11.15, 45.1), (8.5, 49.7), (5.5, 53.5)]


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=44, camber=CAM, across=12, paint=lambda z: 'deck' if z > 112 else 'wood'); H.crease = 38; out.append(H); sb.LAMPS.clear()
    underwater(out, L, g_, .977); sides(out); forecastle(out)
    sb.L1 = N1; lower(out); sb.L1 = L1
    up = lambda dz, *fs: (lambda o: ([f(o) for f in fs], shift(o, DY, dz), out.extend(o)))([])
    up(DF, fore_house, long_house, bridge, tower, lambda o: funnel(o, 'Fore_Funnel', 7.7, 16.4, 2.5, L1, 22.9, 3.9), side_directors); up(DN, lambda o: funnel(o, 'After_Funnel', -17.2, -8.7, 2.45, L1, 21.9, 3.9)); up(DA, after)
    amidships(out); lattice_mast(out); tripod_mast(out); weather_guns(out); quarterdeck(out); rigging(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t457t': 30, 's54f': 30})


def sides(out):
    F = P('Hull_Fittings'); out.append(F); SH.side(F, -148.6, 149.0, ports=((66, 136, 4.6, 1.9), (-140, -92, 5.0, 1.7), (104, 134, 7.4, 4.6)), steps=(116, 46, 1, -58, -128), guard=((70, 82), (-90, -102)), stem=(-4.6, -3, -1, 1, 3, 5, 7, 9, 10.7), cable=(4.9, -138, 136), strakes=((2.6, -70, 60),))


def forecastle(out):
    F = P('Forecastle'); out.append(F); anchor(F, L, 135.6, 7.7, 1.55); SH.tackle(F, 134.0, 113.4, (128.6, 123.2, 118.4), (3.6, 110.8), 1.5, 1.9, .105, 1.35); SH.staffs(F, 148.4, None, 7.0); SH.breakwater(F, 95.0, 9.4, 4.2, 1.1)
    SH.put(F, vents=((4.6, 128.0, .42, 1.0), (4.8, 121.0, .46, 1.05), (6.4, 98.4, .55, 1.2), (5.4, 91.6, .55, 1.25), (9.2, 87.0, .5, 1.15), (12.0, 72.4, .5, 1.15), (9.8, 68.0, .55, 1.25), (14.4, 47.0, .46, 1.1), (12.8, 40.4, .46, 1.1), (7.2, 104.6, .5, 1.1)), hatches=((5.4, 116.0, 1.0, 1.4), (8.4, 83.6, 1.1, 1.5), (11.0, 76.0, 1.1, 1.5), (13.6, 43.0, 1.0, 1.4), (4.6, 102.0, 1.1, 1.5)), mid=((141.0, 1.0, 1.3), (131.0, 1.0, 1.4), (107.6, 1.1, 1.5), (102.4, 1.1, 1.6), (69.6, 1.0, 1.4)),
           hoses=((8.6, 94.4), (12.2, 80.0), (15.2, 49.6)), reels=((10.0, 84.6), (6.6, 108.6), (8.2, 71.0)), geese=((3.6, 124.0), (11.8, 79.0), (15.0, 45.0)), rafts=((11.4, 90.4, .14, 2), (13.6, 69.8, .1, 2), (15.0, 40.6, .06, 1)), boxes=((10.8, 58.6, .5), (12.2, 55.6, .5)), vanes=((8.0, 101.6),))
    SH.rails(F, (148.6, 64.4), (51.0, 29.8), step=2.0); SH.gear(F, (138.0, 121.0, 103.0, 88.0, 72.0, 48.0), (131.0, 112.0, 94.0, 78.0, 46.0), nets=(109.0, 82.0, 75.0)); [SH.barbette(F, z, v-.02, RB, 6.05) for z, v in TT[:2]]
    for sg in (1, -1): put(F, T(0, 0, TT[1][0]) @ RY(sg*1.9), P.rungs, 0, MD(0, 58)+.3, TT[1][1]-.3, RB, 'z+', .42, .33, .11); put(F, T(0, 0, TT[1][0]) @ RY(sg*.8), lambda p: [put(p, T(x, 8.4, RB), pipes, 1.6, 2) for x in (0, 1.4)])
    # her accommodation ladders, stowed along her side
    for sg in (1, -1):
        for z0 in (64.0,): x = lambda z: ME(z)+.28; a, b = (sg*x(z0), 7.0, z0), (sg*x(z0-12), 6.75, z0-12); [F.beam((a[0], a[1]+e, a[2]), (b[0], b[1]+e, b[2]), .06, .16, 'grey') for e in (0, .75)]; [F.beam(tuple(Vector(a).lerp(Vector(b), i/26)+Vector((0, 0, 0))), tuple(Vector(a).lerp(Vector(b), i/26)+Vector((0, .75, 0))), .05, .12, 'wood') for i in range(27)]; [F.beam((sg*(x(z)-.6), 6.9, z), (sg*(x(z)+.1), 6.9, z), .08, .1, 'grey') for z in (z0-2, z0-10)]


def lower(out):
    A = house1(out, MD, RUNS, [(x, z) for x, z, _ in UPP], LIP)
    for sg in (1, -1):
        for x, z, _ in LOW: bb.ring_(A, sg*x, MD(x, z)-.03, z); A.tube([(sg*x+2.42*math.sin(t), MD(x, z)+.04, z+2.42*math.cos(t)) for t in [2*pi*i/40 for i in range(40)]], .04, 5, 'grey', closed=True)
        q = [(8.4, -20.3), (11.0, -20.25), (11.42, -19.8), (11.42, -9.6), (11.0, -9.2), (8.4, -9.2)]; screen(A, side(q, sg), N1-.1, N1+1.2, every=1.0); [oerlikon_seat(A, sg*10.3, N1, z) for z in (-11.05, -14.53, -18.0)]; [ready_box(A, sg*11.0, N1, z, 1.1, .8, .42, sg*pi/2) for z in (-12.8, -16.3)]
        [post(A, sg*11.1, MD(11, z)-.03, N1-.12, z) for z in (-19.6, -14.8, -9.8)]; [post(A, sg*9.3, MD(9, z)-.03, N1-.12, z) for z in (2.6, 7.4, 12.2, 16.4)]
        lines_on(A, side([(7.5, -39.8), (7.5, -22.4)], sg), N1, every=1.6); lines_on(A, side([(11.45, -8.9), (11.45, -5.9)], sg), N1, every=1.4); lines_on(A, side([(13.9, -5.6), (13.9, .9), (9.7, 1.0)], sg), N1, every=1.4); lines_on(A, side([(9.5, 3.4), (9.5, 17.6)], sg), N1, every=1.6); lines_on(A, side([(14.0, 18.2), (14.0, 24.2), (11.3, 24.3)], sg), N1, every=1.4); lines_on(A, side([(11.05, 26.0), (11.05, 45.0), (8.4, 49.6), (6.2, 52.7)], sg), N1, every=1.6)
        [stair(A, (sg*a, MD(a, z0), z0), (sg*a, N1, z1), .74) for a, z0, z1 in ((12.4, 26.7, 24.5), (12.2, 3.3, 1.1))]; [A.locker(sg*x, N1, z, 1.7, .95, .6, sg*pi/2, 'grey') for x, z in ((10.2, 35.4), (6.8, -24.4), (8.9, 14.6))]; us.hosereel(A, sg*8.8, N1, 29.4, sg*pi/2, .42, .75); [mushroom(A, sg*x, N1, z, r, h) for x, z, r, h in ((5.2, -31.0, .46, 1.1), (3.2, -30.8, .42, 1.0), (10.0, 26.6, .4, 1.0), (4.6, 51.2, .42, 1.0))]
        raft_flat(A, sg*5.6, N1+.3, -27.4, 1.5, 2.6, .19); hatch(A, sg*2.6, N1, -32.4, 1.0, 1.3)


def amidships(out):
    """The block between her funnels, a deck higher than the Tillman's; her two boat cranes, her launches on their skids under them."""
    A = P('Boat_Deck_House'); out.append(A); q = [(2.6, .4), (7.5, .5), (8.05, 1.1), (8.05, 10.6), (7.4, 11.3), (6.4, 11.4), (6.4, 13.0), (2.6, 13.1)]; A.prism(M(q), N1-.02, NW-.1, 'grey', top=False, bottom=False); deck_plate(A, M([(3.8, .2), (7.7, .3), (8.25, 1.0), (8.25, 10.7), (7.5, 11.5), (6.6, 11.6), (6.6, 13.2)]), NW, .12)
    W = Wall(A, q[2:4], N1, NW-.1); W.door(W.z(3.4), W.z(8.6)); W.fill(83, ('stow', 'pipes', 'hose', 'jbox', 'spares', 'duct', 'lamp', 'buoy'), .35, .6); W.ports(1.4, 1.9, .17); W.ports(3.7, 1.9, .17); W.plates(2.2)
    for sg in (1, -1):
        A.tube([(sg*(x+.01), 11.7, z) for x, z in q[1:7]], .03, 5, 'grey'); lines_on(A, side([(7.6, .4), (8.15, 1.0), (8.15, 3.6)], sg), NW, every=1.2); g = [(8.12, 4.0), (8.12, 10.7), (7.45, 11.4)]; screen(A, side(g, sg), NW-.1, NW+1.2, every=1.0); [oerlikon_seat(A, sg*6.5, NW, z) for z in (8.95, 5.85)]; [ready_box(A, sg*4.8, NW, z, 1.2, .85, .5, sg*pi/2) for z in (8.6, 5.6)]
        [mushroom(A, sg*x, NW, z, r, h) for x, z, r, h in ((3.6, 2.2, .4, 1.0), (6.0, 2.6, .36, .95), (2.6, 11.8, .4, 1.0))]; us.raft_flat(A, sg*2.4, NW+.3, 7.2, 1.5, 2.7, .19); stair(A, (sg*9.0, N1, 14.4), (sg*7.4, NW, 11.4), .66) if sg < 0 else stair(A, (sg*4.8, N1, -3.6), (sg*4.8, NW, .3), .66)
        C = P('Boat_Crane'+('_P' if sg > 0 else '_S')); out.append(C); post_crane(C, sg, 9.7, 14.0, N1, 14.6, 20.6, (12.6, 18.4), pi+sg*-.12, None, .55)
        # a motor launch over a pulling boat on her skids, a whaleboat outboard of them
        B = P('Boats'+('_P' if sg > 0 else '_S')); out.append(B); x, z = 13.6, 11.4; v = MD(x, z)
        for e in (-3.6, 0, 3.6): B.beam((sg*(x-1.5), v+.35, z+e), (sg*(x+1.5), v+.35, z+e), .14, .16, 'wood'); [B.beam((sg*(x+q_), v, z+e), (sg*(x+q_), v+.4, z+e), .12, .12, 'grey') for q_ in (-1.3, 1.3)]
        us.launch(B, sg*x, v+.45, z, 11.6, 3.1, 1.65, 0, cover=sg < 0, cabin=sg > 0); x = 16.6; chocks(B, sg*x, MD(x, 5), 5.4, 7.9, 2.2, .95, 0, .45); open_boat(B, sg*x, MD(x, 5)+.45, 5.4, 7.9, 2.2, .95, cover=sg > 0, inside=sg < 0)
        [us.vent_goose(B, sg*x_, MD(x_, z_), z_, 1.0, .14, 0) for x_, z_ in ((9.8, -8.0), (14.8, -14.6), (15.0, 31.0))]; [mushroom(B, sg*x_, MD(x_, z_), z_, r, h) for x_, z_, r, h in ((16.6, -9.0, .45, 1.1), (9.6, -26.6, .5, 1.15), (14.0, -30.6, .46, 1.1), (16.4, -2.0, .42, 1.0), (9.4, 8.0, .45, 1.1))]
        us.hosereel(B, sg*16.8, MD(16.8, -27.6), -27.6, sg*pi/2, .44, .8); hatch(B, sg*13.8, MD(14, -34.0), -34.0, 1.1, 1.5); hatch(B, sg*12.0, MD(12, -8.0), -8.0, 1.0, 1.4); [put(B, T(sg*16.7, MD(16.7, z_), z_), lambda p: (raft_flat(p, 0, .25, 0, 1.7, 3.2, .21), raft_flat(p, 0, .68, 0, 1.7, 3.2, .21))) for z_ in (-32.4, -5.6)]
    SH.rails(A, (19.4, -37.8), step=2.0); SH.gear(A, (32.0, 12.0, -6.0, -29.0), (30.4, 0.0, -16.0, -35.0), nets=(-11.6,))


def lattice_mast(out):
    """Her foremast: four legs over her fore funnel, their two after feet on its gallery, braced in bays, a broad stage on their heads for the big radars."""
    N = P('Foremast'); out.append(N); top = 44.6; gy = 25.2; A_ = [(1.5, N5, 20.6), (1.7, gy, 11.6)]; B_ = [(1.25, top, 18.6), (1.25, top, 14.2)]; leg = lambda i, v: (lambda a, b: Vector((lerp(a[0], b[0], (v-a[1])/(b[1]-a[1])), v, lerp(a[2], b[2], (v-a[1])/(b[1]-a[1])))))(A_[i], B_[i]); S = lambda p, s: (p.x*s, p.y, p.z)
    for s in (1, -1): [N.tube([S(leg(i, A_[i][1]), s), S(leg(i, top), s)], (.17, .15)[i], 12, 'grey') for i in (0, 1)]; [N.lathe([(.4, 0), (.4, .05), (.24, .12), (.24, .3)], s*A_[i][0], A_[i][1], A_[i][2], 'y', 16, 'grey') for i in (0, 1)]
    lv = [28.4, 32.6, 36.8, 40.8, top-.1]
    for k, v in enumerate(lv):
        for s in (1, -1): N.rod(S(leg(0, v), s), S(leg(1, v), s), .09, 8, 'grey')
        for i in (0, 1): N.rod(S(leg(i, v), 1), S(leg(i, v), -1), .08, 8, 'grey')
        if k:
            u = lv[k-1]
            for s in (1, -1): a, b = (0, 1) if k % 2 else (1, 0); N.rod(S(leg(a, u), s), S(leg(b, v), s), .075, 7, 'grey')
            for i in (0, 1): s = 1 if (k+i) % 2 else -1; N.rod(S(leg(i, u), s), S(leg(i, v), -s), .06, 7, 'grey')
    for s in (1, -1): N.rod(S(leg(0, N5+2), s), S(leg(1, 28.4), s), .075, 7, 'grey'); N.rod((s*1.25, 40.8, 14.8), (s*2.5, top-.2, 12.0), .07, 7, 'grey'); N.rod((s*1.25, 40.8, 18.2), (s*2.4, top-.2, 20.4), .07, 7, 'grey')
    [N.rod((-1.2, v, lerp(20.6, 18.6, (v-N5)/(top-N5))+.26), (-.8, v, lerp(20.6, 18.6, (v-N5)/(top-N5))+.26), .016, 4, 'rail') for v in [N5+.4+.33*i for i in range(int((top-N5-.5)/.33))]]; [N.tube([(x, N5+.2, 20.86), (x, top, 18.86)], .022, 5, 'rail') for x in (-1.2, -.8)]
    o = [(1.1, 9.8), (2.7, 11.4), (2.7, 20.2), (1.8, 21.4)]; [N.beam((-2.7 if 11.2 < z < 20.4 else -1.5, top, z), (2.7 if 11.2 < z < 20.4 else 1.5, top, z), .1, .2, 'grey') for z in [9.9+1.42*i for i in range(9)]]; [N.beam((x, top, 10.0), (x, top, 21.3), .1, .22, 'grey') for x in (-1.2, 1.2)]; deck_plate(N, M(o), top+.16, .06, 'dark'); lines_on(N, [(x*.97, 15.6+(z-15.6)*.98) for x, z in M(o)+[(1.1, 9.8)]], top+.16, h=.95, wires=2, every=1.3)
    N.lathe([(.7, 0), (.7, .1), (.42, .3), (.36, 1.5), (.5, 1.6), (0, 1.62)], 0, top+.16, 15.4, 'y', 24, 'grey'); bb.radar_sps6(N, 0, top+1.7, 15.4, 5.4, 1.7); us.radar_sg(N, 0, top+1.2, 20.2, 0); N.lathe([(.24, 0), (.24, 1.0), (0, 1.05)], 0, top+.16, 20.2, 'y', 16, 'grey'); pole_mast(N, top+.16, 10.9, 55.4, .17, .07, False); [N.rod((s*1.4, top+.2, 13.4), (0, top+4.6, 10.95), .05, 6, 'grey') for s in (1, -1)]
    for s in (1, -1): N.beam((s*2.6, top, 13.0), (s*5.6, top+.1, 13.0), .09, .14, 'grey'); N.rod((s*1.3, 41.4, 14.2), (s*4.6, top, 13.0), .06, 7, 'grey'); [whip9(N, s*x, top+.1, 13.0, h) for x, h in ((5.5, 6.0), (3.9, 3.0))]
    yard(N, 37.2, 19.5, 8.2, .11); [N.lathe([(.05, 0), (.05, .8), (.3, .84), (.3, .88), (0, .9)], s*6.6, 37.3, 19.5, 'y', 12, 'dark') for s in (1, -1)]


def tripod_mast(out):
    """Her mainmast: a pole abaft her second funnel, two legs raked up to it from the funnel's gallery, its stage and the height finder on it."""
    X = P('Mainmast'); out.append(X); zp, top = -10.6, 40.8; gy = 24.2; pole_mast(X, A1+DY, zp, top, .3, .24); H = Vector((0, top-.4, zp+.2)); F0 = lambda s: Vector((s*1.7, gy, -1.6))
    for s in (1, -1): X.tube([tuple(F0(s)), tuple(H)], .14, 12, 'grey'); X.lathe([(.34, 0), (.34, .05), (.2, .12), (.2, .3)], s*1.7, gy, -1.6, 'y', 16, 'grey'); [X.rod(tuple(F0(s).lerp(H, t)), (0, u, zp), .06, 7, 'grey') for t, u in ((.02, gy+.3), (.3, 29.2), (.3, 24.6), (.58, 34.0), (.58, 29.4), (.8, 34.4))]
    for t in (.15, .3, .45, .58, .72): a, b = F0(1).lerp(H, t), F0(-1).lerp(H, t); X.rod(tuple(a), tuple(b), .05, 6, 'grey')
    [X.rod(tuple(F0(s).lerp(H, t)), tuple(F0(-s).lerp(H, t+.15)), .045, 6, 'grey') for s, t in ((1, .0), (-1, .15), (1, .3), (-1, .43))]; crosstree(X, top, zp, -4.6, 1.8, 1.3, 3.0); [X.rod((s*.5, top-.1, zp-4.2), (0, top-3.2, zp), .06, 7, 'grey') for s in (1, -1)]
    bb.radar_sps8(X, 0, top+.12, zp-2.9); pole_mast(X, top, zp+.6, 50.6, .15, .07, False); o = ring_of(0, zp+.6, .75, n=16); deck_plate(X, o, 45.0, .06, 'dark'); lines_on(X, [(x*.95, zp+.6+(z-zp-.6)*.95) for x, z in o+[o[0]]], 45.0, h=.8, wires=2, every=.8); [X.rod((math.cos(a)*.7, 44.95, zp+.6+math.sin(a)*.7), (0, 44.2, zp+.6), .03, 5, 'grey') for a in (0, pi/2, pi, 3*pi/2)]; [X.tube([(-.5, v, zp+.6), (.5, v, zp+.6)], .03, 5, 'grey') for v in (47.6, 48.6, 49.6)]
    yard(X, 41.2, zp+1.7, 5.6, .08); X.tube([(0, 35.2, zp), (0, 36.4, zp-5.4)], .07, 8, 'grey'); X.rod((0, 39.0, zp), (0, 36.3, zp-5.2), .014, 4, 'rail')


def weather_guns(out):
    A = P('Weather_Guns'); out.append(A)
    for sg in (1, -1):
        SH.hung_quad(A, sg, *QS[:2], r=2.72, gap=(-pi/2+.5, D(44)), deep=3.0)
        for x, z, _ in O2: oerlikon_seat(A, sg*x, MD(x, z), z)
        low_screen(A, side([(9.6, 62.6), (10.7, 64.6), (11.9, 64.8), (13.1, 64.1), (17.4, 55.4), (17.5, 53.8), (16.6, 52.6), (14.4, 52.2)], sg), MD); low_screen(A, side([(15.2, 29.6), (17.9, 29.6), (18.35, 29.1), (18.35, 20.1), (17.9, 19.6), (15.2, 19.6)], sg), MD); low_screen(A, side([(15.0, -38.2), (17.5, -38.3), (17.8, -38.8), (17.45, -51.0), (17.0, -51.5), (14.6, -51.4)], sg), MD)
        [ready_box(A, sg*x, MD(x, z), z, 1.2, .85, .5, sg*a) for x, z, a in ((10.7, 59.6, 1.1), (12.7, 55.4, 1.1), (15.6, 26.2, pi/2), (15.6, 23.0, pi/2), (15.2, -41.6, 1.6), (15.1, -44.8, 1.6), (15.0, -48.0, 1.6))]; pit(A, sg*3.0, MD(3, -138.8)+1.9, -138.8, sg*2.8, 1.0, 1.1, 1.95)


def quarterdeck(out):
    F = P('Quarterdeck'); out.append(F); [SH.barbette(F, z, v-.02, RB, 6.05) for z, v in TT[2:]]; F.lathe([(RB+.02, N1), (RB+.02, N1+.06), (RB, N1+.1)], 0, 0, TT[2][0], 'y', 60, 'grey')
    for sg in (1, -1): put(F, T(0, 0, TT[3][0]) @ RY(sg*1.3), P.rungs, 0, MD(0, -68)+.3, TT[3][1]-.3, RB, 'z+', .42, .33, .11); put(F, T(0, 0, TT[3][0]) @ RY(sg*2.2), lambda p: [put(p, T(x, 8.6, RB), pipes, 1.7, 2) for x in (0, 1.4)])
    SH.put(F, vents=((9.4, -47.6, .55, 1.25), (9.0, -57.0, .5, 1.15), (12.0, -60.8, .55, 1.25), (12.8, -73.0, .5, 1.15), (8.8, -78.4, .5, 1.2), (8.0, -92.6, .55, 1.25), (5.0, -98.0, .5, 1.15), (8.6, -103.0, .46, 1.05), (3.4, -112.0, .46, 1.05), (6.0, -119.0, .4, .9), (2.6, -131.6, .4, .95)),
           hatches=((11.6, -55.0, 1.1, 1.5), (10.6, -68.0, 1.1, 1.5), (11.6, -84.0, 1.1, 1.5), (5.4, -103.0, 1.0, 1.4), (4.2, -124.4, 1.0, 1.4)), mid=((-99.6, 1.2, 1.7), (-106.0, 1.2, 1.7), (-115.6, 1.0, 1.4), (-122.8, 1.1, 1.5), (-134.6, 1.0, 1.4)), hoses=((13.6, -64.0), (10.8, -93.0), (7.2, -110.0)), reels=((13.4, -58.6), (8.2, -98.0), (5.6, -129.0)),
           geese=((13.0, -79.6), (8.8, -106.6), (3.2, -119.4)), rafts=((14.0, -61.2, -.06, 2), (12.4, -88.4, -.1, 2)), boxes=((2.4, -109.6, 1.2), (6.4, -114.4, None)))
    for sg in (1, -1):                                                                    # her men's big floats in a row down either side of her quarterdeck
        for z in [-108.4-2.35*i for i in range(6)]+[-127.6, -130.0, -132.4]: x = ME(z)-2.5; put(F, T(sg*x, MD(x, z)+.28, z) @ RY(sg*(pi/2-.12)), raft_flat, 0, 0, 0, 1.75, 3.3, .23)
        bitt(F, sg*4.6, MD(4.6, -137.6), -137.6, 0, .2, .7, 1.0); F.box(1.3, 1.1, .9, sg*3.0, MD(3, -128)+.55, -128.0, .05, 'grey')
    z = -141.0; F.lathe([(.6, 0), (.6, .12), (.36, .24), (.36, .9), (.62, 1.0), (.62, 1.14), (0, 1.16)], 0, MD(0, z), z, 'y', 24, 'grey'); us.lattice_crane(F, 0, MD(0, -146.4)+.03, -146.4, 0.0, 11.0, 12.6)
    SH.rails(F, (-52.6, -139.4), step=2.0); SH.gear(F, (-56.0, -73.0, -90.0, -107.0, -134.8), (-60.0, -80.0, -104.0, -125.0), nets=(-69.0, -96.0)); SH.staffs(F, None, -149.2, hs=6.8); o = [(ME(z)-.12, z) for z in (-146.4, -147.6, -148.6, -149.3, -149.75)]; lines_on(F, o+[(-x, z) for x, z in o[::-1]], lambda x, z: MD(x, z)-.01, every=1.6)


def rigging(out):
    w = P('Rigging'); out.append(w)
    for q in (-1, 1):
        for x0, x1 in ((7.8, 5.4), (5.2, 3.6)): a, b = (q*x0, 37.25, 19.5), (q*x1, 41.25, -8.9); wire(w, egg(w, a, b, 2), egg(w, b, a, 2), .6, .013, 12, sec=4)
        wire(w, (q*.9, 44.6, 21.2), (q*.8, 11.5, 144.0), 2.6, .013, 18); stay(w, (q*4.0, L3+DY+1.2, -26.6), (q*.2, 36.0, -10.6), .016)
        for t in (.36, .5, .64, .78, .92): wire(w, (q*8.2*t, 37.15, 19.5), (q*(2.6+2.0*t), N5+.9, 17.7-.9*t), 0, .009)
        wire(w, (0, 44.8, -10.0), (q*.5, 10.0, -147.0), 2.0, .013, 16)
