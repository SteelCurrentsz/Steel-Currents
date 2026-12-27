"""Steel Currents: Naval Battles. USS New Mexico (BB-40) as she was in 1942, her basket masts eight years gone: twelve 14-inch in four long
triples, twelve 5-inch/51s in and over her casemates, eight open 5-inch/25s at her deck's edge, the solid tower of her
bridge with its galleries and its drummed directors, one funnel with her lamps about it, her cranes and boats abaft it.

How her levels, her houses and her guns lie is off the Navy's photographs of her and her sisters and a detailed model of
her looked at from every side. Metres from the middle of her length (z), her centreline (x, port) and her waterline (y)."""
from usn_decks import *
from newmexico_lines import L, STATIONS, STERN, f_, ZB
from usn_std import *
import usn_std as ud

SH = Ship(L, f_, None); MD, ME, F_ = SH.MD, SH.ME, SH.F
S1 = 10.6                                                                         # the deck her open guns stand on, over her casemates
P1, P2, P3, P4, P5 = 14.0, 16.45, 18.45, 20.8, 25.5                                 # her bridge: signal deck; the walk round it; navigating bridge; upper bridge; directors' deck
A1, A2, A3 = 12.65, 15.2, 17.4                                                    # her after tower: the light guns' deck; directors' deck; the rangefinder's stage
ZM, ZF = -17.9, 8.8                                                               # her mainmast; the post her fore control station stands on
TT = [(46.1, 8.6), (32.4, 12.2), (-41.46, 9.65), (-55.5, 6.25)]
CAS = [(6.0, 24.9, .4), (8.75, 13.7, .5), (11.3, 2.85, .8), (11.35, -4.93, 2.3), (8.85, -15.0, 2.6)]
OPEN = [(9.9, 10.3, .9), (11.15, 2.3, 1.2), (11.05, -4.6, 1.9), (8.75, -10.9, 2.1)]
OE = [(1.35, 18.9, P2, .4), (5.3, 16.3, P1, 1.05), (2.3, -16.2, A3+.05, .7), (.95, -17.3 if 0 else -16.6, 20.1, .4), (8.5, -19.1, A1+.75, 1.5), (3.3, -23.5, A2+.75, 2.3)]
KINDS = {**{k: ud.KINDS[k] for k in ('t356c6', 's51f', 's51o')}, 's25a': us.KINDS['s25'], 'oer1': uf.KINDS['oer1']}
SEATS = [('t356c6', f'Turret_{i+1}', 0, v, z, 0 if i < 2 else pi) for i, (z, v) in enumerate(TT)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z, a) in enumerate(CAS): SEATS.append(('s51f', f'Casemate_{s}{i+1}', sg*x, MD(x, z)-.02, z, sg*a))
    SEATS.append(('s51o', f'Deck_{s}1', sg*5.9, S1+.2, 24.9, sg*.5))
    for i, (x, z, a) in enumerate(OPEN): SEATS.append(('s25a', f'Five_{s}{i+1}', sg*x, S1+.05, z, sg*a))
    for i, (x, z, v, a) in enumerate(OE): SEATS.append(('oer1', f'Oerlikon_{s}{i+1}', sg*x, v+.04, z, sg*a))
SHEET = {'main': ['t356c6'], 'sec': ['s51f', 's51o'], 'names': ['No.1', 'No.2', 'No.3', 'No.4'], 'aa': [
    ('s25a', '5"/25 Mk 10', 127, 4.0, 7500, 'aa5', (-.26, 1.48), ['Her eight 5-inch/25 high-angle guns, four a side at the edge of the deck over her casemates.'], 'dp'),
    ('oer1', '20mm Oerlikon', 20, .1, 1800, 'oer', None, ['Twelve single Oerlikons, on her bridge and about her after tower.'])]}
FIT = dict(seed=40, dense=1.3, bridges=('Bridge', 'Navigating_Bridge', 'After_Tower'))
VIEWS = {'bow': ((74, 30, 146), (0, 7, 20), 34), 'quarter': ((-78, 32, -146), (0, 7, -20), 34), 'port': ((262, 16, 0), (0, 11, 0), 43), 'stbd': ((-262, 16, 0), (0, 11, 0), 43), 'top': ((0, 270, 0), (0, 0, .01), 43), 'under': ((46, -18, -126), (0, -5, -72), 34),
         'bridge': ((32, 30, 54), (0, 18, 14), 40), 'bridgeaft': ((-34, 36, -20), (0, 18, 6), 40), 'fcsl': ((24, 20, 112), (0, 7, 74), 40), 'waist': ((42, 28, -30), (0, 12, -4), 44), 'waist2': ((-42, 24, 34), (0, 10, 8), 44), 'case': ((42, 13, 16), (9, 9, 6), 36),
         'after': ((34, 28, -52), (0, 12, -22), 42), 'quarterdeck': ((-32, 28, -98), (0, 6, -62), 42), 'stern': ((26, 18, -118), (0, 5, -84), 38), 'mast': ((26, 40, 36), (0, 28, 11), 38), 'nav': ((18, 26, 42), (0, 19.5, 14), 40), 'bows': ((40, 10, 122), (0, 4, 84), 28), 'mast2': ((-26, 32, -48), (0, 18, -20), 40)}
LAMPS = []


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=36, up=7, across=12); H.crease = 40; out.append(H); dk(top, lambda z: 'deck' if z > 72 else 'wood'); dk(low, lambda z: 'wood')
    underwater(out); sides(out); forecastle(out); casemates(out); gun_deck(out); bridge(out); galleries(out); director_deck(out); funnel(out); boats(out); after_well(out); after_tower(out); quarterdeck(out); rigging(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t356c6': 30})


def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); foot = table([(-50, -9.1), (-77.6, -9.08), (-79.0, -8.4), (-80.2, -7.0), (-82.0, -6.0), (-88.4, -5.75)]); w = table([(-50, .8), (-60, .7), (-72, .55), (-80, .45), (-88.4, .4)]); R = []
    for z in (-50, -55, -60, -65, -70, -74, -77.6, -79, -80.2, -82, -84, -86, -87.4, -88.4):
        h0, h1 = foot(z), L.y(L.k(f_(z)))+1.0; hh = [lerp(h0, h1, t) for t in (0, .04, .25, .5, .8, 1)]; q = [w(z)*.7]+[w(z)]*5; R.append([(a, h, z) for a, h in zip(q, hh)]+[(-a, h, z) for a, h in reversed(list(zip(q, hh)))])
    K.loft(R, 'hull'); rudder(K, [(-8.8, -86.0), (-5.9, -86.0), (-5.75, -88.7), (-2.7, -88.8)], [(-8.8, -94.3), (-5.9, -94.5), (-5.75, -94.5), (-2.7, -94.2)], 1.4); [K.cyl(.34, .5, 0, y, -88.6, 'y', 16, .03, 'hull') for y in (-3.6, -5.1)]
    for sg in (1, -1):
        for x0, y0, z0, x1, y1, z1, arms in ((7.2, -5.8, -59.5, 7.75, -6.31, -69.7, (-68.6,)), (2.9, -6.1, -72.5, 3.27, -6.5, -81.7, (-80.7,))):
            a, b = Vector((sg*x0, y0, z0)), Vector((sg*x1, y1, z1)); u = (b-a).normalized(); c = lambda z: a.lerp(b, (z-a.z)/(b.z-a.z)); K.tube([tuple(a), tuple(b)], .25, 18, 'hull'); K.tube([tuple(c(z0)+Vector((0, .6, 0))), tuple(c(z0-2.2)), tuple(c(z0-4.0)), tuple(c(z0-4.7))], .5, 18, 'hull')
            for z in arms:
                q = c(z); K.tube([tuple(q-u*.9), tuple(q-u*.7), tuple(q+u*.7), tuple(q+u*.9)], .46, 18, 'hull')
                for X in (x1-1.6, x1+.25):
                    e = Vector((sg*X, 0, z+.2)); e.y = next((v for v in [q.y+.02*k for k in range(500)] if L.half(e.z, v) > X), q.y+2.5)+.25; foil(K, q, e, 1.0, .17)
    bilge_keel(K, L, -28, 30, y=lambda z: -8.0, d=.7)


def sides(out):
    F = P('Hull_Fittings'); out.append(F); SH.side(F, -93.4, 94.0, ports=((44, 80, 3.6, 1.5), (-86, -56, 4.0, 1.5)), steps=(74, 22.8, -27.6, -52, -80), guard=((22.6, 8), (-60, -68)), stem=(-8, -6, -3, 0, 1.5, 3, 4.5, 6, 7.2), cable=(3.6, -66, 62), strakes=((5.6, 6, 34),))
    SH.numbers(out, '40', (83.4, 4.9, 1.3), (-87.0, 2.8, .95))
    for sg in (1, -1):
        q = [(ZB, 7.8), (ZB-.3, 6.9), (ZB-.8, 6.2), (ZB-1.6, 5.75), (ZB-3.0, 5.45), (ZB, 5.4)]; F.add([(sg*(L.half(z, min(y, 7.6))-o), y, z) for o in (0, .1) for z, y in q], [(0, 1, 2, 3, 4, 5) if sg > 0 else (5, 4, 3, 2, 1, 0), (11, 10, 9, 8, 7, 6) if sg > 0 else (6, 7, 8, 9, 10, 11)]+[(i, i+6, (i+1) % 6+6, (i+1) % 6) for i in range(6)], 'grey')
        # the round sponsons of the two guns a side she once had under her forecastle, plated up
        for z, r in ((39.3, 2.3), (58.6, 2.0)):
            x0 = L.half(z, 7.6)-r*.45; o = [(x0+r*math.sin(a), z-r*math.cos(a)) for a in [pi*i/20 for i in range(21)]]; F.prism(side(o, sg), 5.35, lambda x, zz: MD(min(abs(x), ME(zz)), zz)+.02, 'grey'); [F.tube([(sg*x, y, zz) for x, zz in outset(o, .01)], .035, 5, 'grey') for y in (5.45, 6.6)]; F.box(.06, 1.0, 1.1, sg*(x0+r-.02), 6.7, z, .02, 'grey')
        for z in (70, 50, 30, 12.6, -5.4, -30, -46): F.tube([(sg*(L.half(z, 5)+.07), 6.6 if 18 > z > ZB else 4.9, z), (sg*(L.half(z, 4.4)+.08), 4.5, z), (sg*(L.half(z, 3.2)+.1), 3.1, z), (sg*(L.half(z, 2.2)+.1), 2.2, z)], .07, 6, 'grey')
    B = P('Break_Bulkhead'); out.append(B); w = ME(ZB+.1)-.05; B.prism([(w, ZB-.02), (-w, ZB-.02), (-w, ZB+.1), (w, ZB+.1)], 5.4, lambda x, z: MD(x, z)+.01, 'grey'); B.push(T(0, 0, ZB-.02) @ RY(pi)); [(B.push(T(x, 5.6, 0)), B.door(0, 0, 0, 'z+', .75, 1.6), B.pop()) for x in (-9.4, -5.6, 5.6, 9.4)]; [(B.push(T(x, 6.7, 0)), fn(B), B.pop()) for x, fn in ((-7.4, hoserack), (7.4, hoserack), (-10.8, stow), (10.8, stow))]; B.pop()
    [B.stairs((sg*12.0, 5.55, -21.2), (sg*12.0, MD(12, ZB+.2), ZB+.1), .7) for sg in (1, -1)]


def forecastle(out):
    F = P('Forecastle'); out.append(F); anchor(F, L, 89.8, 6.3, 1.15); SH.tackle(F, 86.4, 60.8, (82.4, 75.6), (3.4, 64.6), 1.1, 1.8, .085, 1.15); SH.staffs(F, 94.3, None, 7.4); SH.breakwater(F, 62.6 if 0 else 57.6, 6.0, 2.4)
    SH.put(F, vents=((3.4, 78.6, .42, 1.0), (4.8, 66.6, .5, 1.15), (6.2, 56.0, .5, 1.2), (7.0, 43.0, .5, 1.2), (6.4, 38.8, .42, 1.05), (10.4, 28.2, .42, 1.05), (11.4, 19.0, .4, 1.0)), hatches=((3.6, 72.6, 1.0, 1.4), (5.4, 60.0, 1.1, 1.5), (7.6, 50.0, 1.1, 1.5), (9.6, 33.6, 1.0, 1.4)), mid=((89.6, .8, 1.1), (79.0, 1.0, 1.4), (68.0, 1.1, 1.6), (56.0, 1.0, 1.3)),
           hoses=((5.8, 62.6), (8.4, 40.6), (12.0, 15.6)), reels=((4.4, 70.2), (6.8, 53.0), (10.2, 24.6)), geese=((2.4, 90.0), (4.8, 75.4), (7.4, 47.4)), rafts=((8.2, 45.4, -.1, 2),), boxes=((8.2, 30.6, None),), vanes=((11.0, 32.6),), lockers=((6.6, 51.0, 1.5), (5.2, 64.4, 1.3)))
    SH.rails(F, (92.4, ZB+.3)); SH.gear(F, (86.6, 70.4, 53.4, 34.4, 21.0, -14.0), (81.4, 63.6, 48.6, 26.6, 8.6), nets=(66.6, 45.6 if 0 else 24.2)); SH.barbette(F, TT[0][0], TT[0][1], 4.75, 4.9); SH.barbette(F, TT[1][0], TT[1][1], 4.75, 4.9); z = TT[1][0]
    skirted(F, z, 4.76, 9.4, skip=lambda a: abs(math.remainder(a-pi, 2*pi)) < .7); [F.tube([(4.77*math.sin(a), v, z+4.77*math.cos(a)) for a in [2*pi*i/60 for i in range(60)]], .035, 5, 'grey', closed=True) for v in (8.8, 10.6, 11.9)]
    for sg in (1, -1):
        F.push(T(0, 0, z) @ RY(sg*1.25)); F.rungs(0, 8.0, 12.2, 4.76, 'z+', .42, .33, .12); F.pop(); F.push(T(0, 0, z) @ RY(sg*.62)); F.box(1.1, 4.0, .5, 0, 9.8, 4.9, .05, 'grey'); [F.box(1.2, .08, .6, 0, v, 4.92, .02, 'grey') for v in (8.6, 10.4, 11.7)]; F.pop()
        with F.at(T(0, 0, z) @ RY(sg*.98) @ T(0, 9.8, 4.95)): F.push(RZ(pi/2)); paravane(F, 0, 0, 0, pi/2); F.pop()


# ---- her casemates -----------------------------------------------------------------------------------------------------------------------------------------
CW = [(9.0, -17.95), (9.0, -16.7)]+bay(CAS[4], pi+.15, 2*pi+.55)[1:]+[(11.1, -12.1), (11.1, -6.6)]+bay(CAS[3], pi+.2, 2*pi+.35)+[(12.55, -3.0), (12.55, 1.2)]+bay(CAS[2], pi-.35, 2*pi-.2)+[(11.0, 4.8), (11.0, 11.2)]+bay(CAS[1], pi-.55, 2*pi-.15)+[(8.4, 15.6), (8.4, 22.2)]+bay(CAS[0], pi-.6, 2*pi-.15)+[(5.6, 26.9), (4.1, 29.1)]


def casemates(out):
    A = P('Casemates'); out.append(A); A.prism(M(CW), lambda x, z: MD(x, max(z, ZB+.01))-.06, S1-.04, 'grey', top=False, bottom=False)
    for sg in (1, -1):
        for i, c in enumerate(CAS):
            x, z = c[:2]; lo = MD(x, z); f = [(x+1.62*math.sin(a), z+1.62*math.cos(a)) for a in [lerp(pi/2+1.35, pi/2-1.35, k/18) for k in range(19)]]
            for y0, y1, e in ((lo-.04, lo+.68, lo+.68), (lo+2.0, S1-.04, lo+2.02)): A.wall(side(f, sg), y0, y1, .08); A.tube([(sg*a, e, b) for a, b in f], .055, 6, 'grey')
            for a in (pi/2+1.35, pi/2-1.35): A.beam((sg*(x+1.62*math.sin(a)), lo+.6, z+1.62*math.cos(a)), (sg*(x+1.62*math.sin(a)), lo+2.1, z+1.62*math.cos(a)), .12, .12, 'grey')
    for o, sd, ld in (([(11.15, -11.9), (11.15, -6.8)], 401, ()), ([(12.6, -2.9), (12.6, 1.1)], 402, (-1.0,)), ([(11.05, 5.0), (11.05, 11.0)], 403, ()), ([(8.45, 15.9), (8.45, 22.0)], 404, (20.6,))):
        W = Wall(A, o, 7.85, S1-.08); [W.ladder(W.z(z), 1.0) for z in ld]; W.door(.35); W.fill(sd, ('spares', 'jbox', 'hose', 'pipes', 'stow', 'buoy', 'pipes3'), .25, .95); W.ports(1.6, 1.4); W.plates(1.3)
    for sg in (1, -1): stair(A, (sg*9.3, MD(9.3, 23.4), 24.0), (sg*8.0, S1, 21.6), .62)
    A.push(T(0, 0, -17.95) @ RY(pi)); [(A.push(T(x, 7.95, 0)), A.door(0, 0, 0, 'z+', .72, 1.6), A.pop()) for x in (-6.6, 6.6)]; [(A.push(T(x, 9.2, 0)), pipes(A, 1.6, 3), A.pop()) for x in (-4.8, 4.8, -8.0, 8.0)]; A.pop()


D1 = [(9.1, -18.05), (9.15, -16.9)]+around(CAS[4], 2.15, .75, 2.5, 8)+[(11.2, -12.4), (11.2, -7.0)]+around(CAS[3], 2.2, .75, 2.4, 8)+[(12.65, -2.6), (12.65, .8)]+around(CAS[2], 2.2, .75, 2.5, 8)+[(11.1, 5.2), (11.1, 7.4), (12.0, 8.6), (12.0, 11.2)]+around(CAS[1], 2.15, .95, 2.6, 8)+[(8.5, 16.1), (8.5, 22.3)]+around(CAS[0], 2.2, .8, 2.7, 8)+[(4.2, 29.2)]


def gun_deck(out):
    A = P('Gun_Deck'); out.append(A); deck_plate(A, M(D1), S1, .16)
    for sg in (1, -1):
        lines_on(A, side([(x-.08 if x > 5 else x, z) for x, z in D1[:-1]], sg), S1, every=1.5)
        for x, z, _ in OPEN: A.lathe([(1.35, -.02), (1.35, .05), (0, .05)], sg*x, S1, z, 'y', 40, 'grey'); [ready_box(A, sg*(x-2.7), S1, z+e, 1.2, .95, .6, sg*pi/2) for e in (-.8, .8)]
        A.lathe([(1.0, -.02), (1.0, .2), (0, .2)], sg*5.9, S1, 24.9, 'y', 34, 'grey'); ready_box(A, sg*4.2, S1, 25.6, 1.2, .95, .6, sg*.5)
        for x, z, r, h in ((7.4, 5.6, .45, 1.1), (6.6, 20.8, .42, 1.05), (6.9, .6, .4, 1.0), (6.9, -13.6, .5, 1.2), (5.4, 2.8, .36, .9)): mushroom(A, sg*x, S1, z, r, h)
        A.locker(sg*7.6, S1, -6.9, 1.9, 1.0, .8, sg*pi/2, 'grey'); A.locker(sg*7.6, S1, -9.1, 1.9, 1.0, .8, sg*pi/2, 'grey'); hosereel(A, sg*6.4, S1, 13.4, sg*pi/2, .42, .66)
        # the ventilator's box beside her funnel, the bent trunk out of it
        A.push(T(sg*4.35, S1, -1.2) @ RY(sg*.35)); A.box(2.0, 2.9, 2.0, 0, 1.45, 0, .06, 'grey'); A.box(2.1, .08, 2.1, 0, 2.92, 0, .02, 'grey'); [(A.push(RY(k*pi/2) @ T(0, 1.6, 1.0)), louvre(A, 1.3, 1.5, 8), A.pop()) for k in (0, 1, 3)]; A.tube(bend([(.4, 2.9, .2), (.4, 4.5, .2), (.4, 4.5, 1.6), (.4, 3.6, 1.6)], .5, 6), .3, 14, 'grey'); A.pop()
        for x, z, l in ((6.9, -3.4, 2.0), (6.8, 2.8, 1.8)): A.box(.9, .9, l, sg*x, S1+.45, z, .05, 'grey')
    lines_on(A, [(9.0, -17.95), (3.6, -17.95), (-3.6, -17.95), (-9.0, -17.95)], S1, every=1.5)


# ---- her bridge ---------------------------------------------------------------------------------------------------------------------------------------------------
TC = [(3.6, 8.7), (3.6, 13.9), (1.35, 17.1)]                                     # the tower's own plan, port side
DP = [(4.7, 14.7), (6.6, 14.9), (7.1, 15.8), (7.1, 17.8), (5.0, 19.6), (4.85, 20.8), (3.1, 24.1), (.01, 24.25)]


def bridge(out):
    B = P('Bridge'); out.append(B); q = chamfer([(4.6, 14.9), (7.0, 15.2), (7.0, 17.7), (4.9, 18.4), (4.9, 20.0)], .3); B.prism(M(q), S1-.02, P1-.1, 'grey', bottom=False, top=False); W = Wall(B, [(4.9, 18.4), (4.9, 19.95)], S1, P1-.14); W.plates(.9); W = Wall(B, [(7.0, 15.4), (7.0, 17.5)], S1, P1-.14); W.door(.5); W.plates(1.0)
    for sg in (1, -1): B.push(T(sg*6.0, 0, 18.06) @ RY(sg*.32)); B.port(0, 12.4, 0, 'z+', .17); [(B.push(T(-.7*sg, 11.8, .02)), hoserack(B), B.pop())]; B.pop()
    B.push(T(0, 0, 14.9) @ RY(pi)); [(B.push(T(x, S1+.12, 0)), B.door(0, 0, 0, 'z+', .72, 1.6), B.pop()) for x in (-4.2, 4.2)]; B.pop()
    # her conning tower: eight flat plates below, the round lid of armour over them
    o = [(3.2*math.cos(a), 22.1+1.95*math.sin(a)) for a in [2*pi*(i+.5)/8 for i in range(8)]]; B.prism(o, S1-.02, P1-.1, 'grey', bottom=False); ov = [(3.25*math.cos(a), 22.1+1.95*math.sin(a)) for a in [2*pi*i/48 for i in range(48)]]; B.loft([[(x*k, y, 22.1+(z-22.1)*k) for x, z in ov] for k, y in ((1, P1-.05), (1, 16.5), (.98, 16.62), (.92, 16.7))], 'grey'); [B.tube([(x*1.004, v, z) for x, z in ov], .035, 5, 'grey', closed=True) for v in (15.0,)]
    for i in range(10): a = 2*pi*(i+.5)/10; x, z = 3.25*math.cos(a), 22.1+1.95*math.sin(a); B.push(T(x, 15.9, z) @ RY(math.atan2(math.cos(a)/3.25, math.sin(a)/1.95))); B.cube(.6, .13, .05, 0, 0, .0, 'dark'); B.box(.8, .05, .1, 0, .12, .03, .01, 'grey'); B.pop()
    for x, z in ((1.6, 22.4), (-1.6, 22.4), (.5, 23.2), (-.5, 23.2)): B.lathe([(.12, 0), (.12, .5), (.18, .54), (.18, .8), (0, .84)], x, 16.68, z, 'y', 14, 'grey')
    for x in (-.8, .8): B.box(.5, 1.6, .5, x, 12.2, 24.15, .04, 'grey')
    # the signal deck, a bulwark before the conning tower, rails abaft
    deck_plate(B, M(DP), P1, .13); f = [(4.95, 19.7), (4.8, 20.8), (3.05, 24.05)]
    for sg in (1, -1):
        screen(B, side(f, sg), P1-.5, P1+1.35, every=.9); lines_on(B, side([(4.75, 14.75), (6.55, 14.95), (7.04, 15.85), (7.04, 17.75), (5.05, 19.5)], sg), P1, every=1.1); x, z = OE[1][:2]; oerlikon_seat(B, sg*x, P1, z); ready_box(B, sg*4.4, P1, 15.6, .95, .85, .45, 0); signal12(B, sg*6.4, P1, 17.4, sg*1.2, 1.4); [knee(B, (sg*4.9, zz), (sg*6.6, zz), P1-.13, .7, .05, False) for zz in (18.4,)]; flagbag(B, sg*4.0, P1, 18.9, 1.5)
    screen(B, [(3.05, 24.05), (-3.05, 24.05)], P1-.5, P1+1.35, every=.9)
    # the tower
    B.prism(M(TC), S1-.02, P5-2.1, 'grey', bottom=False, top=False); W = Wall(B, TC[:2], S1, P2-.12); W.door(W.z(10.0)); W.put(W.z(12.0), 14.6, louvre, 1.6, 1.4, 7, w=1.8); W.fill(405, ('jbox', 'hose', 'stow', 'pipes'), .3, .9); W.ports(3.2, 1.6); W.plates(1.4, laps=(13.4,)); W = Wall(B, TC[:2], P2, P3-.12); W.door(W.z(9.6), h=1.5); W.fill(406, ('jbox', 'hose', 'stow'), .3, .9); W.ports(1.4, 1.5); W.plates(1.4); W = Wall(B, TC[1:], P2, P3-.12); W.door(.3, h=1.5); W.ports(1.4, 1.3); W.plates(1.3)
    B.push(T(0, 0, 8.7) @ RY(pi)); [(B.push(T(x, v+.12, 0)), B.door(0, 0, 0, 'z+', .7, 1.55), B.pop()) for x, v in ((-2.0, S1), (2.0, P2), (-2.0, P3), (2.0, P4))]; [B.port(x, v, 0, 'z+', .17) for x in (-2.6, 2.6) for v in (14.8, 17.9 if 0 else 19.9 if 0 else 22.4)]; [(B.push(T(x, v, 0)), fn(B), B.pop()) for x, v, fn in ((2.0, 12.4, hoserack), (0, 13.6, duct), (-2.0, 17.6, stow))]; B.rungs(1.0, 14.6, 25.4, 0, 'z+', .42, .33, .11); B.pop()


# ---- the galleries about it -----------------------------------------------------------------------------------------------------------------------------------------
D2 = [(4.7, 6.8), (4.7, 13.2), (3.9, 15.0), (3.2, 19.2), (2.4, 20.3)]
GA = [(4.95, 6.95), (5.05, 10.4), (6.5, 10.5), (6.6, 12.1), (5.6, 12.5), (1.95, 17.7), (1.2, 18.1)]


def galleries(out):
    N = P('Navigating_Bridge'); out.append(N); deck_plate(N, M(D2), P2, .12); [lines_on(N, side(D2, sg), P2, every=1.3) for sg in (1, -1)]; lines_on(N, [(4.65, 6.85), (1.4, 6.85)], P2, every=1.2); lines_on(N, [(-1.4, 6.85), (-4.65, 6.85)], P2, every=1.2)
    for sg in (1, -1):
        x, z = OE[0][:2]; oerlikon_seat(N, sg*x, P2, z); [knee(N, (sg*3.6, zz), (sg*4.65, zz), P2-.12, .9, .05) for zz in (9.4, 11.4, 13.2)]; [N.rod((sg*4.5, S1, zz), (sg*4.5, P2-.12, zz), .085, 8, 'grey') for zz in (7.0,)]; stair(N, (sg*3.0, P1, 19.4), (sg*3.0, P2, 17.6), .58); ready_box(N, sg*2.6, P2, 16.3, .95, .85, .45, sg*.95)
        for zz, x0, x1 in ((7.2, 4.5, 4.8), (10.8, 4.4, 6.2), (12.0, 4.4, 6.3)): N.rod((sg*x0, P2, zz), (sg*x1, P3-.14, zz), .075, 7, 'grey')
    for v, nm in ((P3, 0), (P4, 1)):
        deck_plate(N, M(GA), v, .14); f = GA; full = f+[(-x, z) for x, z in reversed(f)]; screen(N, full, v-.14, v+1.32, every=.85, deflect=True); lines_on(N, [(-4.9, 7.0), (4.9, 7.0)], v, every=1.3)
        for sg in (1, -1):
            [knee(N, (sg*3.6, zz), (sg*x, zz), v-.14, .85, .05) for zz, x in ((8.2, 4.9), (9.8, 4.95), (11.4, 6.4))]; pelorus(N, sg*5.8, v, 11.4); lookout(N, sg*3.6, v, 14.6, sg*.95); lookout(N, sg*4.4, v, 9.6, sg*pi/2); voice(N, sg*.6, v, 17.6); signal12(N, sg*4.4, v, 7.9, sg*pi/2, 1.35) if nm == 0 else None
            if not nm: stair(N, (sg*4.3, P3, 10.4), (sg*4.3, P4, 8.4), .56)
        # the windows of the houses inside them
        W = Wall(N, [(3.62, 8.9), (3.62, 13.8)], v, v+2.1); W.door(W.z(9.8), h=1.5); W.fill(407+nm, ('jbox', 'stow', 'hose'), .3, .9)
        g = [(3.64, 11.4), (3.64, 13.92), (1.37, 17.14)]
        for sg in (1, -1): framed(N, Line(side(g, sg)) if sg > 0 else Line([(-x, z) for x, z in reversed(g)]), v+1.3, .72, .62, mull=.1, visor=.12, wipe=2)
        framed(N, Line([(1.37, 17.14), (-1.37, 17.14)]), v+1.3, .72, .62, mull=.1, visor=.12, wipe=2)
    # the lookouts' stage abaft it on its strut
    for sg in (1, -1): q = side([(1.6, 4.7), (2.9, 4.7), (3.1, 5.4), (3.1, 7.1), (1.6, 7.1)], sg); deck_plate(N, q, P4, .1, 'dark'); lines_on(N, side([(1.65, 4.75), (2.85, 4.75), (3.05, 5.4), (3.05, 7.0)], sg), P4, every=1.0); N.rod((sg*2.4, 18.4, 7.0), (sg*2.4, P4-.1, 5.0), .07, 7, 'grey'); signal12(N, sg*2.4, P4, 5.4, pi, 1.35)


D5 = [(4.0, 8.4), (4.35, 9.0), (4.35, 10.9), (3.9, 11.4), (3.9, 14.1), (1.5, 17.3)]


def director_deck(out):
    D = P('Director_Deck'); out.append(D); w = [(3.8, 8.7), (3.8, 14.0), (1.45, 17.2)]; D.loft([[(x*k, y, 12+(z-12)*k2) for x, z in M(w)] for y, k, k2 in ((22.2, .955, .99), (23.4, 1, 1), (P5-.1, 1, 1))], 'grey', caps=False); W = Wall(D, w[:2], 23.4, P5-.12); W.ports(1.1, 1.3); W.plates(1.3); W = Wall(D, w[1:], 23.4, P5-.12); W.ports(1.1, 1.2); W.plates(1.2)
    framed(D, Line([(1.47, 17.22), (-1.47, 17.22)]), 24.1, .7, .6, mull=.1, visor=.14, wipe=1); deck_plate(D, M(D5), P5, .14)
    for sg in (1, -1):
        lines_on(D, side(D5, sg), P5, every=1.2); LAMPS.append((sg*3.75, P5+.02, 9.9, sg)); drum_dir(D, sg*2.75, P5, 12.9, 1.2, 2.2, .4, sg*.8); D.tube([(sg*(3.85), 23.6, 9.0), (sg*3.75, 22.4, 9.0)], .05, 5, 'grey')
    lines_on(D, [(-3.95, 8.45), (3.95, 8.45)], P5, every=1.2); D.prism(M([(1.5, 8.9), (1.5, 14.6)]), P5, 27.4, 'grey', bottom=False); W = Wall(D, [(1.5, 9.0), (1.5, 14.5)], P5, 27.35); W.door(W.z(10.0), h=1.5) if 0 else None; W.fill(409, ('jbox', 'hose', 'stow'), .3); W.plates(1.3); drum_dir(D, 0, 27.4, 13.0, 1.45, 2.5, .5, 0, True)
    o = ring_of(0, 17.8, 1.35, n=26); deck_plate(D, o, P5+.02, .1); lines_on(D, o+[o[0]], P5+.02, h=.95, every=.9); rangefinder(D, 0, P5+.02, 17.9, 3.4, 0.0, .55); [web(D, [(0, 0), (1, 0), (0, -1)], .01) for _ in ()]; D.push(T(0, P5-.1, 17.2)); web(D, [(-.0, -1.6), (-.0, 0), (1.8, 0), (1.8, -.12)][::1], .08); D.pop(); D.beam((0, P5-.1, 17.2), (0, P5-1.7, 17.22), .3, .1, 'grey'); D.rod((0, P5-1.6, 17.25), (0, P5-.12, 18.9), .1, 8, 'grey')
    # the post abaft it, the control station on its head, the pole beside
    m = P('Foremast'); out.append(m); pole(m, (0, P5, ZF), (0, 30.0, ZF), table([(25, .36), (30, .3)])); m.lathe([(.7, 0), (.7, .1), (.45, .3)], 0, P5, ZF, 'y', 22, 'grey'); [m.rod((q*1.4, P5, 10.6), (0, 28.8, ZF+.1), .09, 8, 'grey') for q in (1, -1)]; spot_box(m, 0, 30.2, ZF, 2.6, 2.6, 1); m.rungs(0, P5+.6, 30.0, ZF-.34, 'z-', .4, .34, .1)
    pole(m, (0, 23.6, 6.2), (0, 40.6, 6.2), table([(23, .17), (40.6, .07)])); [m.beam((0, v, 6.2), (0, v, 8.6), .22, .16, 'grey') for v in (P5+.0, 29.6)]; m.rod((0, 27.6, 6.3), (0, 29.5, 8.4), .06, 6, 'grey'); yard(m, 34.0, 6.0, 5.0); yard_on(m, 38.0, 6.04, 2.0, .05, (.4, .7)); m.rungs(0, 26.2, 40.0, 6.04, 'z-', .36, .34, .1); m.lathe([(.05, 0), (.1, -.05), (.15, -.3), (.22, -.42), (.2, -.42)], 0, 25.0, 6.7, 'y', 16, 'brass')


# ---- her funnel ----------------------------------------------------------------------------------------------------------------------------------------------------------------
ZC = -1.3


def funnel(out):
    p = P('Funnel'); out.append(p); hw, hl = 2.5, 3.0; n = 44; ov = lambda v, z0, z1, k=1.0: [(hw*k*math.cos(a), v, (z0+z1)/2+(z1-z0)/2*math.sin(a)) for a in [2*pi*i/n for i in range(n)]]
    p.loft([ov(S1-.02, -4.35, 4.2, 1.02), ov(11.6, -4.32, 3.75, 1.01), ov(16.1, -4.3, 1.75), ov(16.6, -4.3, 1.7)], 'grey', caps=False); [p.tube(ov(v, -4.32, lerp(4.2, 1.75, (v-S1)/(16.1-S1))+.01, 1.006), .03, 5, 'grey', closed=True) for v in (12.4, 14.4, 16.1)]
    for sg in (1, -1):
        for a in (.25, .9, -.6, -1.15): x = hw*1.015*math.cos(a); p.push(T(0, 0, 0)); z0, z1 = [lerp(-4.35, 4.2, .5+.5*math.sin(a)), lerp(-4.3, 1.75, .5+.5*math.sin(a))]; p.beam((sg*x, S1+.1, z0), (sg*x*.985, 16.1, z1), .03, .12, 'grey'); p.pop()
    round_funnel(p, ZC, hw, hl, 16.6, 25.2, 0, (.2, .5), 0, pipes_=((pi+.0, .28, -.6), (.35, .1, .7), (-.35, .1, .7), (pi-.5, .12, .5)), ladder='z+', whips=False, every=1.3)
    m = 6; [p.tube([(hw*.9*math.sin(a)*t, 25.95-.4*t**2, ZC+hl*.9*math.cos(a)*t) for t in (0, .4, .75, 1.05)], .035, 5, 'grey') for a in [2*pi*i/m for i in range(m)]]
    # the walk to it from her bridge; the lamps' gallery round it on its two boxes
    q = [(1.35, 6.8), (1.35, 3.2), (2.6, 1.9), (3.6, -.6), (3.4, -3.6), (2.0, -5.2)]
    for sg in (1, -1):
        k = [(x, z) for x, _, z in ov(0, -4.3, 1.72) if x > .01]; k.sort(key=lambda r: r[1]); deck_plate(p, side(k+[(.0, 1.74), (.0, 6.8)]+q, sg), P2-.02, .09, 'dark') if 0 else None
        s = [(1.3, 1.5), (2.3, .6), (2.55, -1.3), (2.3, -3.1), (1.4, -4.1)]; deck_plate(p, side([(1.4, -5.1), (3.3, -3.8), (3.65, -1.0), (2.7, 1.8), (1.4, 3.2), (1.4, 6.8), (.01, 6.8), (.01, 1.72)]+s, sg), P2, .09, 'dark'); lines_on(p, side([(1.45, -5.05), (3.25, -3.8), (3.6, -1.0), (2.65, 1.76), (1.35, 3.1), (1.35, 6.8)], sg), P2, every=1.2); [p.rod((sg*2.45, 15.0, zz), (sg*3.4, P2-.1, zz), .06, 6, 'grey') for zz in (-3.0, -.6)]
        v = 21.3; g = [(1.7, -4.9), (4.6, -4.4), (5.7, -3.4), (5.7, -2.2), (4.7, -1.4), (5.7, -.6), (5.7, .6), (4.7, 1.5), (1.7, 1.9)]; deck_plate(p, side(g+s[::1], sg), v, .1, 'dark'); lines_on(p, side(g, sg), v, every=1.1); LAMPS.append((sg*4.7, v+.02, -.05, sg)); LAMPS.append((sg*4.7, v+.02, -2.8, sg))
        h = [(1.6, -3.9), (4.2, -3.6), (4.6, -1.4), (4.2, .8), (1.6, 1.1)]; p.loft([[(sg*lerp(2.0, x, k), y, z) for x, z in (h if sg > 0 else h[::-1])] for y, k in ((18.0, .15), (19.3, .95), (v-.1, 1.0))], 'grey'); p.push(T(sg*4.42, 20.2, -2.4) @ RY(sg*1.4)); p.door(0, -.7, .02, 'z+', .6, 1.3); p.pop(); p.push(T(sg*4.44, 20.4, -.4) @ RY(sg*1.75)); p.port(0, 0, .02, 'z+', .16); p.pop()
        whip9(p, sg*3.5, P2+1.0, -3.4, 6.0)
    p.box(1.5, .06, .7, 0, 23.0, ZC+hl+.35, .015, 'grey'); [p.lathe([(.09, 0), (.09, .3), (.16, .5), (.16, .55), (0, .55)], s_*.5, 23.03, ZC+hl+.35, 'y', 14, 'brass') for s_ in (1, -1)]; p.box(1.2, 1.5, 1.1, 0, P2+.8, 4.4, .05, 'grey'); p.rod((0, P2+1.5, 4.4), (0, P2+3.0, 4.4), .05, 6, 'grey'); p.tube([(.5, P2+3.0, 4.4), (0, P2+3.5, 4.4), (-.5, P2+3.0, 4.4), (0, P2+2.5, 4.4)], .03, 5, 'grey', closed=True)


# ---- her boats and the cranes that handle them ------------------------------------------------------------------------------------------------------------------------------------
def boats(out):
    A = P('Boats'); out.append(A)
    for sg in (1, -1):
        # forward, on their high frames beside her bridge
        x = sg*6.4
        for zz in (5.2, 8.4, 11.6): [A.rod((x+e, S1, zz), (x+e, 13.1, zz), .07, 7, 'grey') for e in (-1.0, 1.0)]; A.beam((x-1.3, 13.2, zz), (x+1.3, 13.2, zz), .14, .2, 'grey'); [A.rod((x-s_, S1+.1, zz), (x+s_, 13.0, zz), .03, 5, 'grey') for s_ in (1, -1)]
        for e in (-1.0, 1.0): A.beam((x+e, 13.05, 4.6), (x+e, 13.05, 12.2), .1, .14, 'grey'); [A.rod((x+e, S1+.1 if k else 13.0, 5.2+3.2*i), (x+e, 13.0 if k else S1+.1, 8.4+3.2*i), .03, 5, 'grey') for i in (0, 1) for k in (0, 1)]
        open_boat(A, x, 13.3, 8.4, 10.4, 2.6, 1.15, 0, power=True); chocks(A, x, 14.3, 8.6, 6.5, 1.9, .8, 0, .45); open_boat(A, x, 14.75, 8.6, 8.0, 2.0, .9, 0)
        # abaft her funnel: a launch with a motor boat in her, a side
        x = sg*4.7; [A.beam((x-1.7, 11.45, zz), (x+1.7, 11.45, zz), .14, .2, 'grey') for zz in (-14.6, -10.8, -7.4)]; [A.rod((x+e, S1, zz), (x+e, 11.36, zz), .08, 7, 'grey') for zz in (-14.6, -10.8, -7.4) for e in (-1.4, 1.4)]
        open_boat(A, x, 11.56, -11.0, 13.6, 3.6, 1.7, 0, power=True); chocks(A, x, 12.7, -11.4, 9.4, 2.6, 1.0, 0, .7); motor_boat(A, x, 13.4, -11.4, 0, 11.4, 2.7, 1.35)
        # the pulling boats griped in outboard on their frames
        x, z = 12.75, -12.0
        for zz in (-13.8, -10.2): A.beam((sg*10.9, S1+.1, zz), (sg*14.3, S1+.1, zz), .14, .2, 'grey'); A.rod((sg*13.8, MD(13.6, zz), zz), (sg*13.8, S1, zz), .09, 8, 'grey'); A.rod((sg*11.2, 8.4, zz), (sg*13.8, S1, zz), .06, 6, 'grey'); e = 13.9; A.tube(bend([(sg*e, S1, zz-.5), (sg*e, 13.0, zz-.5), (sg*(e-.3), 13.6, zz-.5), (sg*(x), 13.7, zz-.5)], .5, 5), .08, 8, 'grey')
        chocks(A, sg*x, S1+.2, z, 5.6, 1.8, .8, 0, .3); open_boat(A, sg*x, S1+.5, z, 7.4, 1.9, .9, 0); post_crane(A, sg, 8.8, -2.7, S1, 15.9, 22.6, (10.6, 24.4), pi, r=.82)
    launch(A, 0, S1+.55, -11.6, 9.4, 2.6, 1.3, -.28, False, True); chocks(A, 0, S1, -11.6, 7.0, 2.0, .9, -.28, .5)


# ---- abaft the break ------------------------------------------------------------------------------------------------------------------------------------------------------------------
def cowl(p, x, y, z, r, h, yaw):
    """A tall ventilator with its head turned over: a round trunk, a deep hood with its mouth to one side."""
    p.lathe([(r+.12, 0), (r+.12, .12), (r, .2), (r, h-1.6)], x, y, z, 'y', 26, 'grey'); p.push(T(x, y+h-1.6, z) @ RY(yaw)); R = []
    for i in range(9): a = pi/2*i/8; c = (0, 1.05*r*math.sin(a)*1.1, 1.05*r*(1-math.cos(a))); k = lerp(1, 1.28, i/8); R.append([(r*k*math.cos(t), c[1]+r*k*math.sin(t)*math.sin(a), c[2]-r*k*math.sin(t)*math.cos(a)) for t in [2*pi*j/26 for j in range(26)]])
    p.loft(R, 'grey', caps=False); q = R[-1]; p.tube(q, .06, 6, 'grey', closed=True); p.add([(a, b, c-.3) for a, b, c in q], [tuple(range(26))], 'black'); p.pop(); [p.handwheel(.16, x+q_*(r+.14), y+1.4, z, ax='x', mat='dark') for q_ in (1, -1)]


def after_well(out):
    A = P('After_Well'); out.append(A)
    for sg in (1, -1):
        cowl(A, sg*6.25, MD(6.25, -25.4), -25.4, 1.0, 4.6, pi); mushroom(A, sg*5.7, MD(5.7, -31), -31.0, 1.0, 3.6); A.box(1.7, 2.9, 1.5, sg*6.0, MD(6, -35.5)+1.45, -35.3, .06, 'grey'); A.box(2.0, .8, 1.8, sg*6.0, MD(6, -35.5)+3.4, -35.3, .2, 'grey'); [(A.push(T(sg*6.0, 0, -35.3) @ RY(k*pi/2) @ T(0, 7.6, .78 if k % 2 == 0 else .88)), louvre(A, 1.1, 1.1, 6), A.pop()) for k in range(4)]
        # the king posts of her after booms, the booms down along her deck
        x, z = 8.2, -22.0; A.lathe([(.5, 0), (.5, .1), (.26, .3), (.22, 8.6), (.3, 8.7), (.3, 8.9), (0, 9.0)], sg*x, MD(x, z), z, 'y', 18, 'grey'); [A.lathe([(.18, -.14), (.18, .14)], sg*x, v, z-.36, 'x', 14, 'dark') for v in (11.4, 13.2)]; b = Vector((sg*6.7, 8.0, -40.0)); A.tube([(sg*x, 7.2, z-.3), tuple(Vector((sg*x, 7.2, z)).lerp(b, .5)), tuple(b)], .13, 10, 'grey'); [wire(A, (sg*x, 13.6, z-.2), tuple(Vector((sg*x, 7.2, z)).lerp(b, t)), 0, .015) for t in (.45, .98)]; A.beam((sg*6.75, MD(6.7, -39.4), -39.4), (sg*6.75, 7.8, -39.4), .12, .12, 'grey')
        x, z = 9.4, -29.6; A.box(2.6, .3, 2.2, sg*x, MD(x, z)+.12, z, .04, 'grey'); [A.lathe([(.62, -.9), (.62, -.82), (.4, -.78), (.4, .78), (.62, .82), (.62, .9)], sg*x+e, MD(x, z)+.95, z+q, 'x', 22, 'grey') for e, q in ((0, -.4), )]; A.box(.9, .8, .9, sg*(x+.9), MD(x, z)+.6, z+.7, .06, 'grey'); A.handwheel(.3, sg*(x-1.0), MD(x, z)+1.0, z+.6, ax='x', mat='dark')
        x, z = 11.8, -40.6; A.push(T(sg*x, MD(x, z)+.35, z) @ RY(-sg*.05)); [A.beam((e, 0, -3.8), (e, 0, 3.8), .08, .26, 'wood') for e in (-.42, .42)]; [A.beam((-.42, 0, lerp(-3.6, 3.6, i/15)), (.42, 0, lerp(-3.6, 3.6, i/15)), .2, .04, 'wood') for i in range(16)]; [A.cube(1.1, .3, .14, 0, -.24, e, 'grey') for e in (-2.6, 2.6)]; A.pop()                # the accommodation ladder lashed down
        floats(A, sg*3.4, MD(3.4, -28.6), -28.8, 0, 2)
    A.box(1.4, 1.6, 1.4, 0, MD(0, -32.3)+.8, -32.3, .05, 'grey'); A.push(T(0, 6.2, -31.6)); louvre(A, 1.0, 1.0, 6); A.pop(); hatch(A, 0, MD(0, -34.6), -35.0, 1.4, 1.4)


# ---- her after tower --------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def after_tower(out):
    B = P('After_Tower'); out.append(B); q = [(1.2, -26.3), (3.15, -23.0), (3.15, ZB+.1)]; B.prism(M(q), 5.35, A2-.1, 'grey', bottom=False, top=False)
    W = Wall(B, q[1:], 5.5, S1-.1); W.door(.4); W.fill(411, ('jbox', 'hose', 'stow', 'pipes'), .3, .9); W.plates(1.3, laps=(8.0,)); W = Wall(B, q[1:], S1, A2-.14); W.door(.6); W.fill(412, ('jbox', 'hose', 'stow', 'duct'), .3, .9); W.ports(3.3, 1.4); W.plates(1.3, laps=(12.9,)); W = Wall(B, q[:2], 5.5, A2-.14); W.door(.5); W.ladder(W.L.L*.8); W.fill(413, ('jbox', 'hose', 'pipes3', 'float'), .3, .9); W.ports(6.0, 1.3); W.plates(1.4, laps=(8.0, 10.6, 12.9))
    [(B.push(T(0, v, -26.3) @ RY(pi)), B.port(x, 0, 0, 'z+', .17), B.pop()) for v in (8.0, 11.6, 14.4) for x in (-.6, .6)]
    # the light guns' deck: a bulwarked wing out to a round pit each side
    v = A1; c = (8.5, -19.1); o = [(2.0, -27.2), (4.1, -24.0), (6.9, -20.7)]+around(c, 2.15, -.85, pi+.25, 18)+[(6.7, -18.05)]; r_ = o+[(.01, -18.05), (.01, -27.2)]; deck_plate(B, M(o), v, .13); s = o[:-1]
    for sg in (1, -1):
        screen(B, side(s, sg), v-.13, v+1.3, every=.95); B.lathe([(1.3, 0), (1.3, .55), (0, .55)], sg*c[0], v, c[1], 'y', 30, 'grey') if 0 else None; B.lathe([(1.5, 0), (1.5, .7), (0, .7)], sg*c[0], v, c[1], 'y', 36, 'grey'); oerlikon_seat(B, sg*c[0], v+.71, c[1]); ready_box(B, sg*5.4, v, -20.2, 1.1, .85, .5, sg*.8)
        [B.rod((sg*3.15, 10.4 if 0 else 11.0, z), (sg*x, v-.14, z1), .09, 8, 'grey') for z, x, z1 in ((-22.4, 5.0, -22.4), (-20.4, 6.6, -20.0))]; [B.rod((sg*x, 5.4 if z < ZB else S1, z), (sg*x, v-.14, z), .1, 8, 'grey') for x, z in ((7.6, -20.4),)]
        A_ = T(sg*8.9, 0, -20.0); B.push(T(sg*(c[0]+.2), v-1.1, c[1]-2.25) @ RY(pi)); hung_float(B, 1.3, 2.4); B.pop(); stair(B, (sg*4.6, S1, -15.2 if 0 else -15.6), (sg*4.6, v, -17.8), .6) if 0 else None; stair(B, (sg*4.6, 5.5, -26.4), (sg*4.0, v if 0 else 9.0, -23.6), .6) if 0 else None
        # the shut directors on their pedestals, the round pits abaft them
        drum_dir(B, sg*3.1, A2, -20.6, 1.3, 2.9, .4, sg*1.3); x, z = OE[5][:2]; B.lathe([(.6, -2.0), (1.5, -.12), (1.5, 0), (0, 0)], sg*x, A2+.7, z, 'y', 30, 'grey'); g = ring_of(sg*x, z, 1.5, n=26); lines_on(B, g+[g[0]], A2+.7, h=1.0, every=.8); oerlikon_seat(B, sg*x, A2+.71, z)
    # the directors' deck, the core that goes on up
    o = [(1.3, -26.8), (3.4, -23.1), (4.4, -21.6), (4.4, -19.2), (3.6, -18.0)]; deck_plate(B, M(o), A2, .13); [lines_on(B, side([(x-.06, z) for x, z in o], sg), A2, every=1.2) for sg in (1, -1)]
    n = 9; k = [(1.5*math.sin(pi/2*i/n), -24.0-1.5*math.cos(pi/2*i/n)) for i in range(1, n+1)]+[(1.5, -18.5)]; B.prism(M(k), A2-.02, 19.85, 'grey', bottom=False); W = Wall(B, [(1.5, -23.9), (1.5, -18.6)], A2, 19.8); W.door(W.z(-19.4)); W.fill(414, ('jbox', 'hose', 'stow', 'pipes'), .3, .9); W.ports(3.4, 1.3); W.plates(1.3, laps=(17.6,)); deck_plate(B, M([(a*1.05, z) for a, z in k]), 19.9, .08); drum_dir(B, 0, 19.9, -23.6, 1.45, 2.4, .4, pi, True)
    c_ = -27.1; o = [(1.2, -24.6)]+[(1.75*math.sin(a), c_-1.75*math.cos(a)) for a in [lerp(pi*.62, .02, i/10) for i in range(11)]]; o = o[::-1]; deck_plate(B, M(o), A3, .11); f = o[1:]; lines_on(B, [(-x, z) for x, z in reversed(f)]+f, A3, every=1.1); rangefinder(B, 0, A3, c_, 3.6, pi, .55); [knee(B, (sg*.7, -25.4), (sg*.7, -28.4), A3-.11, 2.0, .07) for sg in (1, -1)]
    # the light guns' stages before the mast
    for v, o in ((A3, [(3.3, -18.1), (3.5, -16.2), (2.6, -14.9), (.9, -14.7)]), (20.05, [(1.3, -18.4), (2.2, -17.6), (2.2, -15.9), (1.3, -15.2)])): deck_plate(B, M(o), v, .1); lines_on(B, [(x*.97, z) for x, z in o]+[(-x*.97, z) for x, z in reversed(o)], v, every=1.1); [B.rod((sg*.9, v-1.9, -18.4), (sg*o[1][0]*.8, v-.1, -15.8), .08, 7, 'grey') for sg in (1, -1)]
    for i in (2, 3): x, z, v, _ = OE[i]; [oerlikon_seat(B, sg*x, v, z) for sg in (1, -1)]
    m = P('Mainmast'); out.append(m); pole_mast(m, A2, ZM, 42.0, .36, .13, foot=False, rungs='z+'); m.beam((0, 19.2, ZM), (0, 19.2, -18.6), .4, .3, 'grey'); [m.rod((q*2.8, A2, -19.0), (q*.14, 27.6, ZM), .08, 8, 'grey') for q in (1, -1)]; yard(m, 33.4, ZM-.32, 6.2); yard_on(m, 38.6, ZM-.28, 2.2, .05, (.4, .7)); m.beam((0, 28.4, ZM), (0, 30.4, -23.2), .1, .14, 'grey'); m.rod((0, 33.0, ZM), (0, 30.4, -23.1), .02, 4, 'grey'); radar_sg(m, 0, 42.0, ZM, 0); crosstree(m, 24.4, ZM, -1.3, 1.3, .8, 1.4)
    pole(m, (0, 19.9, -20.8), (0, 22.6, -20.8), table([(19, .36), (23, .32)])); spot_box(m, 0, 22.7, -20.8, 2.3, 2.3, -1)


# ---- her quarterdeck ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def quarterdeck(out):
    F = P('Quarterdeck'); out.append(F); SH.barbette(F, TT[2][0], TT[2][1], 4.75, 4.9); SH.barbette(F, TT[3][0], TT[3][1], 4.75, 4.9); z = TT[2][0]; skirted(F, z, 4.76, 7.2, (stow, hoserack, spares_, pipes)); [F.tube([(4.77*math.sin(a), v, z+4.77*math.cos(a)) for a in [2*pi*i/60 for i in range(60)]], .035, 5, 'grey', closed=True) for v in (6.4, 8.2, 9.3)]
    for sg in (1, -1): F.push(T(0, 0, z) @ RY(sg*1.7)); F.rungs(0, 5.8, 9.6, 4.76, 'z+', .42, .33, .12); F.pop()
    SH.put(F, vents=((9.6, -47.4, .5, 1.2), (7.0, -47.0, .42, 1.05), (8.6, -58.4, .55, 1.25), (6.6, -64.0, .5, 1.15), (4.4, -67.4, .42, 1.0), (2.6, -88.6, .4, 1.0)), hatches=((10.8, -33.6, 1.0, 1.4), (9.6, -52.0, 1.1, 1.5), (5.8, -61.4, 1.1, 1.5), (7.0, -68.6, 1.0, 1.4)), mid=((-64.0, 1.2, 1.7), (-67.0, 1.1, 1.5), (-87.6, .9, 1.2)), hoses=((10.6, -48.8), (8.6, -62.8)), reels=((10.0, -55.2), (6.2, -66.6)), geese=((7.8, -49.6), (7.6, -60.4)), rafts=((9.2, -44.8, .02, 2),), boxes=(), lockers=((7.8, -54.6, 1.5), (5.8, -58.8, 1.4)))
    SH.rails(F, (-20.8, -91.4)); SH.gear(F, (-28.0, -47.4, -61.4, -80.0, -90.0), (-31.0, -57.0, -69.6, -85.4), nets=(-65.2, -50.4)); SH.staffs(F, None, -93.2, hs=6.6); o = [(ME(z)-.12, z) for z in (-91.4, -92.6, -93.5, -94.1)]; lines_on(F, o+[(-x, z) for x, z in o[::-1]], lambda x, z: MD(x, z)-.01, every=1.6)
    v = MD(0, -78.7); F.lathe([(2.0, -.1), (2.0, .14), (1.8, .22), (0, .22)], 0, v, -78.7, 'y', 44, 'grey'); F.bolts(30, 1.9, 0, v+.14, -78.7, r=.03); us.stern_crane(F, 0, MD(0, -90.2)+.02, -90.2, 0.0, 9.0, 8.0)


def rigging(out):
    w = P('Rigging'); out.append(w)
    for q in (-1, 1):
        a, b = (q*4.6, 34.0, 6.0), (q*5.6, 33.4, -18.2); wire(w, egg(w, a, b, 2), egg(w, b, a, 2), .3, .012, 10, sec=4)
        wire(w, (q*.2, 29.8, 10.4), (q*.4, 8.4, 92.0), 2.2, .013, 16); wire(w, (q*.2, 33.2, -18.4), (q*.12, 14.3, -90.0), 1.2, .013, 14); stay(w, (q*4.3, A2, -20.0), (q*.15, 32.6, ZM), .015)
        for t in (.5, .68, .85): wire(w, (q*5.0*t, 33.9, 6.0), (q*(3.2+2*t), P4+1.35 if 0 else P4+1.0, 7.0), 0, .009)
