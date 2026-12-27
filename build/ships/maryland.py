"""Steel Currents: Naval Battles. USS Maryland (BB-46) as she fought from Tarawa to the Surigao Strait: eight 16-inch in four
twin turrets, ten of her old 5-inch/51s left behind their shutters, eight open 5-inch/25s over them, her fore basket mast
still standing through her bridge, the after one gone and a plate tower in its place.

How her levels, her houses and her guns lie is off the Navy's photographs of her at Puget Sound and Pearl Harbor and a
detailed model of her looked at from every side. Metres from the middle of her length (z), her centreline (x, port) and
her waterline (y)."""
from usn_decks import *
from maryland_lines import L, STATIONS, STERN, f_, ZB
from usn_std import *
import usn_std as ud
from usn_late import dish

SH = Ship(L, f_, None); MD, ME, F_ = SH.MD, SH.ME, SH.F
S1 = 9.95                                                                         # the deck her open five-inch stand on, over her casemates
P1, P2, P3, P4, P5, P6 = 15.0, 16.85, 17.5, 21.4, 24.0, 31.3                       # her bridge: signal platform; front platform; flag deck; navigating bridge; directors' deck; the foot of her fore top
GL, AF, AL = 13.7, 16.1, 17.3                                                    # the galleries beside her fore funnel; the light guns' platform on her after tower; her searchlights' deck
TT = [(46.05, 7.95), (31.69, 11.5), (-41.36, 9.3), (-55.53, 5.55)]
CAS = [(9.17, 13.56, .55), (11.37, 2.38, .7), (11.37, -5.5, 2.35), (8.62, -15.23, 2.5)]
OPEN = [(6.22, 16.23, .5), (9.8, 8.68, .9), (10.56, 1.63, 1.2), (10.56, -4.9, 1.8)]
QUAD = [(7.1, 25.36, 7.98, 1.0), (8.45, -15.28, S1+.35, 1.8), (6.36, -22.76, 8.85, 1.9), (9.21, -28.02, 6.4, 1.9)]
OE = [(6.86, 33.1, None, 1.3), (6.86, 30.5, None, 1.3), (5.15, 17.3, P1, 1.1), (2.1, 18.2, P4, .5), (6.3, 12.4, P4, 1.4), (8.1, 9.7, P4, 1.6)]+[(5.55, z, GL, pi/2) for z in (.35, -2.13, -4.63, -7.1, -9.6)]+[(9.75, -9.0, S1, 1.6), (9.5, -11.0, S1, 1.6), (10.5, -35.5, None, 1.7), (8.6, -39.8, None, 1.8)]
MID = [(0, 68.5, None, 0), (0, 65.8, None, 0), (0, 25.3, P2, 0), (0, -32.5, AF, pi)]
at = lambda x, z, v: MD(x, z) if v is None else v
KINDS = {**ud.KINDS, 's25a': us.KINDS['s25'], **{k: uf.KINDS[k] for k in ('bof4', 'oer1')}}
SEATS = [(('t406c5', 't406c5', 't406c5p', 't406c5')[i], f'Turret_{i+1}', 0, v, z, 0 if i < 2 else pi) for i, (z, v) in enumerate(TT)]
SEATS += [('oer1', f'Oerlikon_M{i+1}', x, at(x, z, v)+.04, z, a) for i, (x, z, v, a) in enumerate(MID)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z, a) in enumerate(CAS): SEATS.append(('s51f', f'Casemate_{s}{i+1}', sg*x, MD(x, z)+.06, z, sg*a))
    for i, (x, z, a) in enumerate(OPEN): SEATS.append(('s25a', f'Five_{s}{i+1}', sg*x, S1+.05, z, sg*a))
    for i, (x, z, v, a) in enumerate(QUAD): SEATS.append(('bof4', f'Bofors_{s}{i+1}', sg*x, v+PED+.05, z, sg*a))
    for i, (x, z, v, a) in enumerate(OE): SEATS.append(('oer1', f'Oerlikon_{s}{i+1}', sg*x, at(x, z, v)+.04, z, sg*a))
SHEET = {'main': ['t406c5', 't406c5p'], 'sec': ['s51f'], 'names': ['No.1', 'No.2', 'No.3', 'No.4'], 'aa': [
    ('s25a', '5"/25 Mk 10', 127, 4.0, 7500, 'aa5', (-.26, 1.48), ['Her eight 5-inch/25 high-angle guns, four a side on the deck over her casemates.'], 'dp'),
    ('bof4', '40mm Bofors quad', 40, .24, 3600, 'quad', (-.26, 1.57), ['Eight quads: a pair before her bridge, a pair beside her after funnel, two', 'pairs abreast her after tower.']),
    ('oer1', '20mm Oerlikon', 20, .1, 1800, 'oer', None, ['Thirty-four single Oerlikons, from her forecastle round her bridge, along the', 'galleries beside her fore funnel and down to her quarterdeck.'])]}
FIT = dict(seed=46, dense=1.3, bridges=('Bridge', 'Navigating_Bridge', 'Fore_Top', 'After_Tower'))
VIEWS = {'bow': ((74, 30, 146), (0, 6, 20), 34), 'quarter': ((-78, 32, -146), (0, 6, -20), 34), 'port': ((262, 16, 0), (0, 11, 0), 43), 'stbd': ((-262, 16, 0), (0, 11, 0), 43), 'top': ((0, 270, 0), (0, 0, .01), 43), 'under': ((46, -18, -126), (0, -5, -72), 34),
         'bridge': ((36, 30, 58), (0, 17, 15), 40), 'bridgeaft': ((-38, 36, -18), (0, 18, 10), 40), 'fcsl': ((24, 20, 112), (0, 7, 74), 40), 'waist': ((44, 24, -24), (0, 11, -4), 44), 'waist2': ((-42, 24, 30), (0, 10, 6), 44), 'case': ((44, 14, 16), (9, 9, 6), 34),
         'after': ((36, 28, -58), (0, 11, -28), 42), 'quarterdeck': ((-32, 28, -98), (0, 6, -62), 42), 'stern': ((26, 18, -118), (0, 5, -84), 38), 'mast': ((40, 48, 44), (0, 34, 8), 36), 'nav': ((20, 28, 46), (0, 20, 14), 42), 'bows': ((40, 10, 122), (0, 4, 84), 28), 'mast2': ((30, 38, -50), (0, 24, -24), 40)}
LAMPS = []


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=36, up=7, across=12); H.crease = 40; out.append(H); dk(top, lambda z: 'deck' if z > 69 else 'wood'); dk(low, lambda z: 'wood')
    underwater(out); sides(out); forecastle(out); casemates(out); boat_deck(out); bridge(out); flag_deck(out); nav_bridge(out); directors(out); fore_top(out); funnels(out); galleries(out); after_well(out); after_tower(out); quarterdeck(out); rigging(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t406c5': 30, 't406c5p': 30})


def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); foot = table([(-50, -9.3), (-76.8, -9.28), (-78.4, -8.9), (-81.0, -7.0), (-82.6, -6.3), (-88.2, -6.15)]); w = table([(-50, .8), (-60, .7), (-72, .55), (-80, .45), (-88.2, .4)]); R = []
    for z in (-50, -55, -60, -65, -70, -74, -76.8, -78.4, -79.8, -81.0, -82.6, -85, -87, -88.2):
        h0, h1 = foot(z), L.y(L.k(f_(z)))+1.0; hh = [lerp(h0, h1, t) for t in (0, .04, .25, .5, .8, 1)]; q = [w(z)*.7]+[w(z)]*5; R.append([(a, h, z) for a, h in zip(q, hh)]+[(-a, h, z) for a, h in reversed(list(zip(q, hh)))])
    K.loft(R, 'hull'); rudder(K, [(-9.2, -85.6), (-6.3, -85.55), (-6.2, -88.4), (-2.9, -88.5)], [(-9.2, -93.7), (-6.3, -93.95), (-6.2, -93.95), (-2.9, -93.9)], 1.35); [K.cyl(.34, .5, 0, y, -88.3, 'y', 16, .03, 'hull') for y in (-3.9, -5.6)]
    for sg in (1, -1):
        for x0, y0, z0, x1, y1, z1, arms in ((7.0, -6.35, -61, 7.37, -6.98, -70.2, (-69.0,)), (2.5, -6.7, -72, 2.87, -7.08, -81.2, (-80.4,))):
            a, b = Vector((sg*x0, y0, z0)), Vector((sg*x1, y1, z1)); u = (b-a).normalized(); c = lambda z: a.lerp(b, (z-a.z)/(b.z-a.z)); K.tube([tuple(a), tuple(b)], .25, 18, 'hull'); K.tube([tuple(c(z0)+Vector((0, .6, 0))), tuple(c(z0-2.2)), tuple(c(z0-4.2)), tuple(c(z0-5.0))], .5, 18, 'hull')
            for z in arms:
                q = c(z); K.tube([tuple(q-u*.9), tuple(q-u*.7), tuple(q+u*.7), tuple(q+u*.9)], .46, 18, 'hull')
                for X in (x1-1.6, x1+.25):
                    e = Vector((sg*X, 0, z+.2)); e.y = next((v for v in [q.y+.02*k for k in range(500)] if L.half(e.z, v) > X), q.y+2.5)+.25; foil(K, q, e, 1.0, .17)
    bilge_keel(K, L, -32, 32, y=lambda z: -8.35, d=.7)


def sides(out):
    F = P('Hull_Fittings'); out.append(F); SH.side(F, -92.8, 94.2, ports=((46, 80, 3.8, 1.5), (-86, -56, 4.2, 1.5)), steps=(74, 23.4, 8.6, -52, -80), guard=((22, 6), (-60, -68)), stem=(-8.6, -7, -4, -1, 1, 2.5, 4, 5.5, 6.8), cable=(3.0 if 0 else 6.3, -17, 80), strakes=())
    SH.numbers(out, '46', (82.6, 4.9, 1.3), (-86.0, 2.9, .95))
    for sg in (1, -1):
        q = [(ZB, 7.6), (ZB-.3, 6.7), (ZB-.9, 5.95), (ZB-1.9, 5.4), (ZB-3.5, 5.1), (ZB, 5.08)]; F.add([(sg*(L.half(z, min(y, 7.4))-o), y, z) for o in (0, .1) for z, y in q], [(0, 1, 2, 3, 4, 5) if sg > 0 else (5, 4, 3, 2, 1, 0), (11, 10, 9, 8, 7, 6) if sg > 0 else (6, 7, 8, 9, 10, 11)]+[(i, i+6, (i+1) % 6+6, (i+1) % 6) for i in range(6)], 'grey')
        for z in (39, 26, 9.4, -6.2, -17.4, -36, -50): F.tube([(sg*(L.half(z, 7.0)+.07), 7.2 if z > ZB else 4.9, z), (sg*(L.half(z, 5.0)+.08), 4.95, z), (sg*(L.half(z, 4.0)+.12), 4.05, z)], .07, 6, 'grey')          # the pipes that carry her wash clear of her blister
        n = 50; F.tube([(sg*(L.half(z, 3.0)+.01), 3.0, z) for z in [lerp(-64, 64, i/n) for i in range(n+1)]], .035, 5, 'grey')
    B = P('Break_Bulkhead'); out.append(B); w = ME(ZB+.1)-.05; B.prism([(w, ZB-.02), (-w, ZB-.02), (-w, ZB+.1), (w, ZB+.1)], 5.05, lambda x, z: MD(x, z)+.01, 'grey'); B.push(T(0, 0, ZB-.02) @ RY(pi)); [(B.push(T(x, 5.3, 0)), B.door(0, 0, 0, 'z+', .75, 1.6), B.pop()) for x in (-10.4, -6.6, 6.6, 10.4)]; [(B.push(T(x, 6.4, 0)), hoserack(B), B.pop()) for x in (-8.6, 8.6)]; B.pop()
    [B.stairs((sg*11.9, 5.2, -22.0), (sg*11.9, MD(11.9, ZB+.2), ZB+.1), .7) for sg in (1, -1)]


def forecastle(out):
    F = P('Forecastle'); out.append(F); anchor(F, L, 87.6, 5.7, 1.15); SH.tackle(F, 85.4, 59.4, (81.0, 74.0), (2.4, 57.0), 1.1, 1.8, .085, 1.15); SH.staffs(F, 94.3, None, 6.8); SH.breakwater(F, 62.2, 6.4, 2.6)
    SH.put(F, vents=((3.4, 78.4, .42, 1.0), (4.0, 61.0 if 0 else 63.8, .5, 1.15), (6.6, 56.0, .5, 1.2), (8.4, 48.2, .55, 1.25), (9.6, 38.6, .5, 1.15), (5.9, 38.0, .42, 1.05), (10.6, 24.8 if 0 else 28.6, .42, 1.05), (11.8, 17.6, .4, 1.0)), hatches=((3.8, 72.4, 1.0, 1.4), (7.2, 52.4, 1.1, 1.5), (9.4, 42.6, 1.1, 1.5), (10.9, 21.6, 1.0, 1.4)), mid=((88.6, .8, 1.1), (76.4, 1.0, 1.4), (56.6, 1.1, 1.6)),
           hoses=((6.0, 60.0), (10.0, 34.8), (11.6, 13.0)), reels=((5.0, 69.2), (7.4, 58.4), (10.2, 36.6)), geese=((2.4, 89.4), (5.4, 74.2), (8.4, 53.4)), rafts=((8.8, 45.2, -.1, 3), (8.4, 50.6 if 0 else 41.0, -.08, 2)), boxes=((1.9, 70.4, None), (8.9, 31.9, None)), vanes=((9.8, 37.0 if 0 else 46.6 if 0 else 24.0,),) if 0 else ((11.2, 32.0),), lockers=((6.9, 49.4, 1.5), (5.8, 64.4 if 0 else 66.4, 1.3)), guns=[OE[i][:2] for i in (0, 1)])
    for z in (68.5, 65.8): oerlikon_seat(F, 0, MD(0, z), z)
    low_screen(F, [(1.5, 63.9), (2.2, 64.9), (2.2, 69.2), (1.2, 70.4), (0, 70.7), (-1.2, 70.4), (-2.2, 69.2), (-2.2, 64.9), (-1.5, 63.9)], MD); SH.screens(F, [(6.2, 28.9), (7.8, 29.2), (8.35, 30.0), (8.35, 33.6), (7.8, 34.6), (6.2, 34.9)])
    SH.rails(F, (92.6, ZB+.3)); SH.gear(F, (86.4, 70.4, 53.4, 36.4, 21.0, 4.8, -12.0), (80.4, 62.0, 43.4, 27.6, 11.0, -1.2), nets=(66.0, 48.6)); SH.barbette(F, TT[0][0], TT[0][1], 4.75, 4.9); SH.barbette(F, TT[1][0], TT[1][1], 4.75, 4.9)
    # what hangs on her second barbette: paravanes, reels, net bags, the ladder up it
    z = TT[1][0]
    for k in range(16):
        a = 2*pi*(k+.5)/16
        if abs(math.remainder(a-pi, 2*pi)) < .7: continue
        with F.at(T(0, 0, z) @ RY(a)): (lambda k_: (F.push(T(0, 9.6, 4.76)), (hoserack, stow, spares_, pipes)[k_ % 4](F), F.pop()))(k)
    for sg in (1, -1): F.push(T(0, 0, z) @ RY(sg*1.25)); F.rungs(0, 7.8, 11.5, 4.76, 'z+', .42, .33, .12); F.pop()
    for v in (9.0, 10.4): F.tube([(4.77*math.sin(a), v, z+4.77*math.cos(a)) for a in [2*pi*i/60 for i in range(60)]], .03, 5, 'grey', closed=True)


def spares_(p): spares(p, 1.6, 3, .05)


# ---- her casemates -------------------------------------------------------------------------------------------------------------------------
def bay(c, a0, a1, r=1.56, n=9):
    """The hollow a casemate gun stands in: bearings about it from aft, by way of inboard, to forward."""
    x, z = c[:2]; return [(x+r*math.sin(a), z+r*math.cos(a)) for a in [lerp(a0, a1, i/n) for i in range(n+1)]]


CW = [(4.1, -18.4), (7.6, -18.4), (8.1, -17.6)]+bay(CAS[3], pi+.12, 2*pi+.5)+[(10.9, -12.4), (10.9, -7.35)]+bay(CAS[2], pi+.1, 2*pi+.55)+[(12.6, -3.7), (12.6, .55)]+bay(CAS[1], pi-.55, 2*pi-.1)+[(10.9, 4.25), (10.9, 11.6), (10.3, 12.15)]+bay(CAS[0], pi-.55, 2*pi-.2)+[(8.55, 15.4), (8.55, 21.2), (7.5, 22.7), (4.9, 27.2)]
D1 = [(4.2, -18.5), (7.4, -18.4), (9.2, -17.95), (10.5, -16.9), (11.15, -15.3), (11.0, -13.6), (10.95, -12.6), (11.0, -7.9), (12.0, -7.6), (12.85, -6.4), (13.0, -4.9), (12.8, -3.6), (12.8, .2), (13.05, 1.6), (12.8, 3.2), (11.5, 5.2), (11.7, 6.4), (12.2, 8.6), (11.7, 10.8), (11.0, 12.7), (10.3, 14.2), (9.6, 15.0), (8.95, 17.6), (8.0, 19.4), (7.0, 20.3), (5.0, 21.0), (4.3, 22.0)]


def casemates(out):
    A = P('Casemates'); out.append(A); A.prism(M(CW), lambda x, z: MD(x, max(z, ZB+.01))-.06, S1-.04, 'grey', top=False, bottom=False); L_ = Line(CW); L_.w = CW
    for sg in (1, -1):
        for c in CAS:                                                               # the sill and the lintel that stand out round each gun's shield
            x, z = c[:2]; lo = MD(x, z); f = [(x+1.62*math.sin(a), z+1.62*math.cos(a)) for a in [lerp(pi+.2, -.2, i/18) for i in range(19)]]
            for y0, y1 in ((lo-.02, lo+.2), (lo+2.06, S1-.04)): A.wall(side(f, sg), y0, y1, .07); A.tube([(sg*a, y1 if y0 < 8.5 else y0, b) for a, b in f], .045, 5, 'grey')
        n = 0
    for a, b in ((CW[2], CW[2]),): pass
    segs = [([(10.95, -12.35), (10.95, -7.4)], 81, ()), ([(12.65, -3.65), (12.65, .5)], 82, ()), ([(10.95, 4.3), (10.95, 11.55)], 83, (7.6,)), ([(8.6, 15.45), (8.6, 21.15)], 84, (18.0,)), ([(7.5, 22.75), (5.1, 26.9)], 85, ())]
    for o, sd, ld in segs:
        W = Wall(A, o, 7.62, S1-.08); [W.ladder(W.z(z), 1.0) for z in ld]; W.door(.62); W.fill(sd, ('spares', 'jbox', 'hose', 'pipes', 'stow', 'buoy', 'pipes3'), .25, .95); W.ports(1.5, 1.2); W.plates(1.3)
    A.push(T(0, 0, -18.4) @ RY(pi)); [(A.push(T(x, 7.75, 0)), A.door(0, 0, 0, 'z+', .72, 1.6), A.pop()) for x in (-6.0, 6.0)]; A.pop()


def boat_deck(out):
    A = P('Gun_Deck'); out.append(A); d = [(x if x > .1 else x, z) for x, z in D1]; deck_plate(A, M(d), S1, .2); 
    r = [(8.7, 18.6), (8.7, 21.3), (7.65, 22.9), (4.95, 27.4)]; deck_plate(A, M(r), S1-.03, .12); [lines_on(A, side([(8.6, 18.9), (8.6, 21.2), (7.55, 22.8), (5.2, 26.7)], sg), S1-.03, every=1.3) for sg in (1, -1)]
    for sg in (1, -1):
        screen(A, side(d[1:-2], sg), S1-.2, S1+1.25, every=1.0); L_ = Line(side(d[1:-2], sg))
        for z in (-9.0, -10.4, -2.0, 6.4, 12.0): x = max(a for a, b in d if abs(b-z) < 3.2); knee(A, (sg*(x-1.6), z), (sg*(x-.12), z), S1-.2, .8, .05, True)
        for x, z, _ in OPEN: A.lathe([(1.35, -.02), (1.35, .05), (0, .05)], sg*x, S1, z, 'y', 40, 'grey')
        for zz in (-6.3, -3.4, -1.9, .1, 3.2, 5.0, 11.2, 13.9): x = {-6.3: 8.3, -3.4: 8.3, -1.9: 8.2, .1: 8.2, 3.2: 8.2, 5.0: 8.0, 11.2: 8.1, 13.9: 5.4 if 0 else 8.4}[zz]; ready_box(A, sg*x, S1, zz, 1.2, .95, .6, sg*pi/2)
        for x, z, l in ((8.0, -8.2, 1.5), (6.9, -11.2, 1.4), (8.6, -7.0, 1.2)): A.locker(sg*x, S1, z, l, 1.0, .7, 0, 'grey')
        [mushroom(A, sg*x, S1, z, r, h) for x, z, r, h in ((5.1, -17.4, .62, 1.5), (6.6, -12.0, .6, 1.4), (5.3, 5.4, .45, 1.1), (4.0, 3.2, .4, 1.0), (3.6, -13.4, .4, 1.0))]; oerlikon_seat(A, sg*OE[11][0], S1, OE[11][1]); oerlikon_seat(A, sg*OE[12][0], S1, OE[12][1])
        x, z, v = QUAD[1][:3]; A.lathe([(2.2, -.4), (2.2, 0), (0, 0)], sg*x, v, z, 'y', 44, 'grey'); seat4(A, sg*x, v, z); lockers_(A, sg*x, v-.33, z, 2.7, 5, *((pi/2-.3, pi/2+1.9) if sg > 0 else (-pi/2-1.9, -pi/2+.3)))
        for z, l in ((-9.4, 2.6),): A.box(2.2, 1.7, l, sg*4.6, S1+.85, -11.8, .05, 'grey'); A.box(2.3, .08, l+.1, sg*4.6, S1+1.72, -11.8, .02, 'grey')
        hosereel(A, sg*7.4, S1, -16.9, sg*pi/2, .42, .66); wire_reel(A, sg*6.0, S1, 6.4, sg*.2); vent_goose(A, sg*7.2, S1, 3.8, 1.1, .14, 0)
    lines_on(A, [(7.4, -18.3), (4.2, -18.4), (-4.2, -18.4), (-7.4, -18.3)], S1, every=1.5); hatch(A, 0, S1, 3.9, 2.8, 2.6); hatch(A, 0, S1, -11.0, 1.6, 2.0); A.box(3.8, 1.3, 3.2, 0, S1+.65, -5.6, .06, 'grey'); launch(A, 0, S1+.55, -11.2 if 0 else -9.4, 6.0, 2.0, 1.0, 0, True) if 0 else None


# ---- the tower her bridge is built up on ------------------------------------------------------------------------------------------------------------------------
TA = [(6.0, 7.3), (6.0, 12.2), (3.55, 12.3), (3.55, 14.9)]; TF = [(3.55, 18.6), (3.55, 22.2), (2.4, 23.1), (.01, 23.15)]; TB = [(6.0, 7.3), (6.0, 12.2), (3.55, 12.3), (3.55, 22.2), (2.4, 23.1), (.01, 23.15)]
DP = [(3.5, 14.7), (6.6, 15.0), (7.1, 16.2), (7.1, 18.6), (6.4, 19.9), (3.5, 20.4)]


def bridge(out):
    B = P('Bridge'); out.append(B); B.prism(M(TA), S1-.06, 12.95, 'grey', bottom=False); B.prism(M(TF), S1-.06, 12.95, 'grey', bottom=False); B.prism(M(chamfer(TB, .2)), 12.9, P2-.04, 'grey', top=False); B.prism(M([(3.0, 15), (3.0, 18.5)]), 12.86, 12.93, 'dark')
    W = Wall(B, TA[:2], S1, 14.8); W.door(W.z(9.6)); W.ladder(W.z(11.4)); W.put(W.z(8.1), 12.0, stow, 1.0, .9, w=1.1); W.fill(86, ('jbox', 'hose', 'pipes'), .3, .9); W.ports(3.4, 1.4); W.plates(1.5)
    W = Wall(B, [(3.55, 12.4), (3.55, 22.1)], 12.95, 14.9); W.took += [(W.z(17.4), .1)]; W.fill(87, ('jbox', 'hose', 'stow', 'buoy'), .4, .9); W.plates(1.6); W = Wall(B, TF[:3], S1, 12.9); W.door(W.z(19.6)); W.fill(88, ('jbox', 'hose', 'stow'), .3, .9); W.plates(1.3); W = Wall(B, TA[2:], S1, 12.9); W.door(W.z(13.4)); W.plates(1.2)
    B.push(T(0, 0, 7.3) @ RY(pi)); [(B.push(T(x, S1+.12, 0)), B.door(0, 0, 0, 'z+', .72, 1.6), B.pop()) for x in (-3.4, 3.4)]; [(B.push(T(x, y, 0)), fn(B), B.pop()) for x, y, fn in ((-1.6, 11.2, hoserack), (1.6, 11.2, stow), (-4.6, 12.6, hung_float), (4.6, 12.6, hung_float), (0, 13.6, pipes))]; [B.port(x, y, 0, 'z+', .17) for x in (-2.4, 2.4, -5, 5) for y in (14.6,)]; B.pop()
    for x in (-1.4, 0, 1.4): [B.port(x, y, 23.16, 'z+', .17) for y in (11.6, 14.2)]
    for sg in (1, -1):
        for k in range(3): B.push(T(sg*(3.72+.34*k), 14.35, 21.4) @ RY(sg*pi/2)); B.tube(rr_(.68, 1.3, .5), .17, 8, 'canvas', closed=True); [B.beam((-.5, v, 0), (.5, v, 0), .05, .05, 'wood') for v in (-.7, 0, .7)] if k == 2 else None; B.pop()
        # her signal platform on its struts
        deck_plate(B, side(DP, sg), P1, .12); screen(B, side(DP[1:-1], sg), P1-.12, P1+1.15, every=.9); screen(B, side(DP[:2], sg), P1-.12, P1+1.15, every=.9); [B.rod((sg*3.5, 12.0, z), (sg*6.4, P1-.14, z), .08, 7, 'grey') for z in (15.4, 17.4, 19.4)]; [knee(B, (sg*3.55, z), (sg*6.9, z), P1-.12, .5, .05, False) for z in (16.4, 18.4)]; oerlikon_seat(B, sg*OE[2][0], P1, OE[2][1]); signal12(B, sg*6.4, P1, 19.0, sg*1.2, 1.5); ready_box(B, sg*4.0, P1, 15.6, .95, .85, .45, 0); B.rungs(sg*3.9, S1+.3, P1+1.1, 20.55, 'z+', .42, .33, .1)
        B.box(1.0, 2.4, 2.2, sg*6.5, 16.1, 11.0, .06, 'grey'); B.push(T(sg*7.0, 15.9, 11.0) @ RY(sg*pi/2)); louvre(B, 1.3, 1.1, 6); B.pop(); B.beam((sg*6.0, 14.4, 11.0), (sg*6.9, 14.95, 11.0), .1, .5, 'grey')
    # the ladders and the landings up her after face
    for y0, y1, x0, x1 in ((S1, 12.4, -1.6, .6), (12.4, 14.9, .8, -1.4), (14.9, P3, -1.4, .8)): deck_plate(B, [(-2.2, 7.3), (2.2, 7.3), (2.2, 5.9), (-2.2, 5.9)][::1], y1, .07, 'dark') if y1 < P3 else None; lines_on(B, [(-2.15, 7.2), (-2.15, 5.95), (2.15, 5.95), (2.15, 7.2)], y1, h=.9, every=1.1) if y1 < P3 else None; [B.beam((q*2.0, y1-.1, 5.95), (q*2.0, y1-1.0, 7.28), .06, .08, 'grey') for q in (1, -1)] if y1 < P3 else None; B.push(T(0, 0, 6.55) @ RY(pi/2)); B.stairs((0, y0, x0), (0, y1, x1), .6); B.pop()


# ---- her flag deck, her conning tower, the light platform before it -----------------------------------------------------------------------------------------------------
D3 = [(7.1, 4.6), (7.1, 11.7), (5.5, 13.3), (3.7, 17.0), (4.3, 19.4), (4.3, 22.2)]
D2 = [(4.3, 21.6), (4.35, 22.4), (3.95, 23.4), (3.95, 25.5), (1.85, 25.9), (1.6, 26.7), (.9, 27.2), (.01, 27.3)]


def flag_deck(out):
    B = P('Flag_Deck'); out.append(B); deck_plate(B, M(D3), P3, .14); s = D3
    for sg in (1, -1):
        screen(B, side(D3, sg), P3-.14, P3+1.35, every=.95); [B.rod((sg*6.0, 15.4, z), (sg*6.95, P3-.16, z), .07, 6, 'grey') for z in (8.0, 9.6)]; [B.rod((sg*x, 14.6, 7.3), (sg*x, P3-.16, 4.9), .09, 7, 'grey') for x in (5.6, 2.6)]; pit(B, sg*6.75, P3+.55, 13.2, sg*pi/2, 1.02, 1.1, 1.6); knee(B, (sg*5.6, 12.6), (sg*6.7, 13.1), P3-.2, .9, .06, False)
        flagbag(B, sg*6.3, P3, 9.4, 1.6); signal12(B, sg*6.4, P3, 6.6, sg*pi/2, 1.6); lookout(B, sg*6.5, P3, 11.4, sg*pi/2); B.locker(sg*4.6, P3, 6.2, 1.5, .95, .6, 0, 'grey'); LAMPS.append((sg*5.4, P3+.02, 5.6, sg)) if 0 else None; pelorus(B, sg*3.9, P3, 20.6); lookout(B, sg*3.95, P3, 18.9, sg*pi/2)
        # her signal lamps' brackets out abaft the deck
        B.beam((sg*5.6, P3-.1, 4.6), (sg*5.6, P3-.1, 1.9), .18, .2, 'grey'); B.rod((sg*5.6, 15.4, 7.2), (sg*5.6, P3-.2, 2.2), .06, 6, 'grey'); deck_plate(B, side([(5.0, 1.6), (6.2, 1.6), (6.2, 4.6), (5.0, 4.6)], sg), P3+.02, .06, 'dark'); LAMPS.append((sg*5.6, P3+.03, 2.4, sg)); lines_on(B, side([(6.15, 4.6), (6.15, 1.65), (5.05, 1.65), (5.05, 4.6)], sg), P3+.02, h=.9, every=1.1)
    screen(B, [(-7.1, 4.6), (-6.25, 4.6)], P3-.14, P3+1.35, every=.8); screen(B, [(-4.95, 4.6), (4.95, 4.6)], P3-.14, P3+1.35, every=1.0); screen(B, [(6.25, 4.6), (7.1, 4.6)], P3-.14, P3+1.35, every=.8)
    q = chamfer([(2.7, 7.2), (2.7, 9.8), (5.2, 9.9), (5.2, 11.4), (3.0, 16.6)], .2); B.prism(M(q), P3-.02, 19.85, 'grey', bottom=False); W = Wall(B, q, P3, 19.8); W.door(W.z(8.4), W.z(13.4)); W.fill(89, ('jbox', 'hose', 'pipes', 'stow'), .3, .9); W.ports(1.55, 1.3); W.plates(1.5); B.push(T(0, P3, 7.2) @ RY(pi)); B.door(0, .14, 0, 'z+', .7, 1.6); [B.port(x, 1.6, 0, 'z+', .16) for x in (-1.6, 1.6)]; B.pop()
    B.prism(M([(3.4, 17.6), (3.4, 22.1), (2.35, 23.0), (.01, 23.05)]), P2-.05, P3-.1, 'grey', top=False, bottom=False)
    # her conning tower: an oval of thick plate, its slits, its lid
    o = [(3.45*math.cos(a), 20.8+2.3*math.sin(a)) for a in [2*pi*i/48 for i in range(48)]]; B.loft([[(x*k, y, 20.8+(z-20.8)*k) for x, z in o] for k, y in ((1, P3-.05), (1, 19.75), (.99, 19.85), (.93, 19.93))][::1], 'grey'); B.tube([(x*1.005, 18.0, z) for x, z in o], .04, 5, 'grey', closed=True)
    for i in range(12): a = 2*pi*(i+.5)/12; x, z = 3.45*math.cos(a), 20.8+2.3*math.sin(a); B.push(T(x, 19.15, z) @ RY(math.atan2(math.cos(a)/3.45, math.sin(a)/2.3))); B.cube(.7, .13, .05, 0, 0, .01, 'dark'); B.box(.9, .05, .1, 0, .12, .03, .01, 'grey'); B.pop()
    for q in (1, -1): B.lathe([(.2, 0), (.2, .7), (.27, .75), (.27, 1.05), (0, 1.1)], q*1.4, 19.9, 21.4, 'y', 18, 'grey'); B.cube(.26, .16, .02, q*1.4, 20.8, 21.68, 'glass')
    # the platform before it
    deck_plate(B, M(D2), P2, .13); s = D2[:-1]; full = s+[(-x, z) for x, z in reversed(s)]; screen(B, full, P2-.13, P2+1.3, every=.85, deflect=False); oerlikon_seat(B, 0, P2, 25.3)
    for sg in (1, -1): [B.rod((sg*a, 14.4, 23.0), (sg*b, P2-.15, c), .08, 7, 'grey') for a, b, c in ((2.0, 3.4, 25.2), (1.0, 1.2, 26.4))]; pit(B, sg*3.7, P2+.7, 23.1, sg*.9, .95, 1.05, 1.0); ready_box(B, sg*2.2, P2, 24.0, .95, .85, .45, 0); [knee(B, (sg*2.4, 23.0), (sg*3.8, z), P2-.13, .8, .05, False) for z in (24.6,)]; pelorus(B, sg*2.9, P2, 25.1)


# ---- her navigating bridge --------------------------------------------------------------------------------------------------------------------------------------------------
D4 = [(5.9, 7.2), (6.4, 7.9), (9.25, 7.95), (9.3, 9.7), (8.9, 10.9), (8.0, 11.5), (7.7, 12.8), (6.9, 13.6), (5.3, 13.9), (5.25, 14.8), (4.0, 15.0), (3.95, 16.6), (3.4, 18.2), (2.3, 19.3), (.9, 19.8), (.01, 19.85)]
PH = [(5.2, 7.4), (5.2, 11.6), (3.5, 14.6), (3.5, 16.6), (2.7, 18.0), (.9, 18.7), (.01, 18.75)]


def nav_bridge(out):
    N = P('Navigating_Bridge'); out.append(N); y0 = 19.85
    # the pilot house under it, windows all round its fore part
    deck_plate(N, M([(x+.35, z+(.35 if z > 17 else 0)) for x, z in PH[:-1]]+[(.01, 19.1)]), y0+.05, .12); f = PH[3:-1]; full = f+[(-x, z) for x, z in reversed(f)]; N.wall(full, y0, y0+.7, .06); framed(N, Line(full), y0+.72, .62, .62, mull=.1, visor=.14, wipe=2); N.wall(full, P4-.24, P4-.1, .06); N.prism([(x*.92, z-.12) for x, z in full], y0+.05, P4-.12, 'black', bottom=False, top=False); q = PH[:4]; N.prism(M(q), y0, P4-.1, 'grey', top=False, bottom=False); W = Wall(N, q, y0, P4-.12); W.door(.3, .55, w=.65, h=1.35); W.ports(.95, 1.1); W.plates(1.3)
    deck_plate(N, M(D4), P4, .13); s = D4[:-1]; full = s+[(-x, z) for x, z in reversed(s)]; screen(N, full, P4-.13, P4+1.15, every=.85, deflect=True); lines_on(N, [(-5.85, 7.22), (5.85, 7.22)], P4, every=1.3)
    for sg in (1, -1):
        for i in (3, 4, 5): oerlikon_seat(N, sg*OE[i][0], P4, OE[i][1])
        for x, z in ((8.7, 8.4), (8.6, 10.6), (7.3, 12.6)): N.rod((sg*x, S1 if 0 else P3+1.2 if x < 7.2 else 17.6, z), (sg*x, P4-.14, z), .09, 8, 'grey') if x < 7.2 else N.rod((sg*6.95, P3+.4, min(z, 11.2)), (sg*x, P4-.14, z), .08, 7, 'grey')
        [knee(N, (sg*5.2, z), (sg*x, z), P4-.13, .8, .06, True) for x, z in ((9.0, 9.2), (7.9, 11.4))]; signal12(N, sg*8.8, P4, 8.4, sg*pi/2, 1.5); pelorus(N, sg*4.7, P4, 14.4); lookout(N, sg*3.6, P4, 17.2, sg*1.0); ready_box(N, sg*3.7 if 0 else sg*7.0, P4, 9.0, .95, .85, .45, sg*pi/2); N.locker(sg*4.9, P4, 11.6, 1.2, .9, .5, sg*pi/2, 'grey')
    h = [(3.2, 12.2), (3.2, 16.6)]; N.prism(M(h), P4-.02, P5-.08, 'grey', bottom=False); W = Wall(N, h, P4, P5-.12); W.door(W.z(13.4)); W.fill(90, ('jbox', 'hose', 'pipes', 'stow'), .3, .9); W.ports(1.6, 1.3); W.plates(1.4); [N.port(x, P4+1.55, 16.6, 'z+', .17) for x in (-2.2, -.8, .8, 2.2)]
    a = [(2.1, 4.9), (2.1, 7.5)]; N.prism(M(a), P4-.1, 23.75, 'grey'); W = Wall(N, a, P4, 23.7); W.door(W.z(6.4)); W.fill(91, ('jbox', 'hose'), .3, .9); W.plates(1.3); N.push(T(0, P4, 4.9) @ RY(pi)); [N.port(x, 1.4, 0, 'z+', .16) for x in (-1.2, 1.2)]; N.pop(); [N.rod((sg*1.6, 19.4, 7.2), (sg*1.6, P4-.12, 5.1), .08, 7, 'grey') for sg in (1, -1)]; N.lathe([(.14, 0), (.14, .5), (.26, .55), (.26, .85), (0, .9)], 0, 23.75, 6.0, 'y', 16, 'grey')


# ---- the deck of her directors ------------------------------------------------------------------------------------------------------------------------------------------------------
def lobe(x, z, r, a0, a1, n=10): return [(x+r*math.sin(a), z+r*math.cos(a)) for a in [lerp(a0, a1, i/n) for i in range(n+1)]]


D5 = [(1.0, 6.75), (2.0, 7.2)]+lobe(4.7, 9.3, 2.6, 2*pi-3.9+.9, 2*pi-pi/2-3.0 if 0 else 1.95, 8)[:1]+lobe(4.7, 9.3, 2.6, 3.7, 1.95, 8)+[(8.1, 8.6), (8.3, 9.3), (8.1, 10.1)]+lobe(4.7, 9.3, 2.6, 1.25, .2, 6)+[(4.6, 12.6), (3.4, 14.4), (3.3, 16.4), (1.6, 18.2), (.9, 18.9), (.01, 18.95)]


def directors(out):
    D = P('Director_Deck'); out.append(D); d = [p for i, p in enumerate(D5) if i != 2]; deck_plate(D, M(d), P5, .13); s = d[:-1]; full = s+[(-x, z) for x, z in reversed(s)]; screen(D, full, P5-.13, P5+1.15, every=.9)
    for sg in (1, -1):
        for x, z in ((6.4, 8.0), (6.4, 10.6), (3.2, 7.6)): D.rod((sg*x, P4, z), (sg*x, P5-.14, z), .1, 8, 'grey')
        D.lathe([(1.9, 0), (1.9, .12), (1.2, .3), (1.2, .75), (1.5, .85), (0, .85)], sg*4.7, P5, 9.3, 'y', 34, 'grey'); us.mk33(D, sg*4.7, P5+1.0, 9.3); lookout(D, sg*7.4, P5, 9.3, sg*pi/2); [knee(D, (sg*2.9, z), (sg*3.25, z), P5-.13, .5, .05, False) for z in (13.4, 15.4)]; whip9(D, sg*3.1, P5+1.1, 14.8, 6.4)
    # the flare of plate under the front of it, her rangefinder over it, her armoured lookout post before the mast
    rangefinder(D, 0, P5, 16.7, 3.4, 0.0, .55); o = oval(1.0, 1.05, 26, .1); D.loft([[(x*k, y, 12.9+z*k) for x, z in o] for k, y in ((1, P5), (1, P5+1.7), (.85, P5+2.2), (.4, P5+2.4))], 'grey'); [D.port(x, P5+1.35, 13.93, 'z+', .13) for x in (-.35, .35)]


# ---- her basket mast and her fore top ---------------------------------------------------------------------------------------------------------------------------------------------------
def fore_top(out):
    p = P('Fore_Top'); out.append(p); z = 9.85; R = basket(p, 0, z, P3, 33.6, 2.15, 1.5, 20, .95, .06, 10); hx = lambda r, a=0: [(r*math.sin(t), z+r*math.cos(t)) for t in [2*pi*(i+.5)/12+a for i in range(12)]]
    n = 26
    for i in range(n): y = lerp(P5+.5, P6-.1, i/(n-1)); q = R(y); p.tube([(-.2, y, z-q-.05), (-.2, y, z-q-.18), (.2, y, z-q-.18), (.2, y, z-q-.05)], .014, 4, 'rail')
    for v0, v1, r in ((P6, P6+1.3, 2.15), (P6+2.4, P6+3.8, 2.1)):
        deck_plate(p, hx(r)[::1], v0, .1); p.wall(hx(r)+[hx(r)[0]], v0-.1, v1, .05); p.tube([(a, v1, b) for a, b in hx(r)], .05, 5, 'grey', closed=True); p.tube([(a, v0-.06, b) for a, b in hx(r)], .05, 5, 'grey', closed=True)
        for a, b in hx(r+.03): p.beam((a, v0-.1, b), (a, v1, b), .07, .05, 'grey')
    for a, b in hx(2.05): p.rod((a, P6+1.3, b), (a, P6+2.32, b), .05, 6, 'grey'); p.rod((a, P6+3.8, b), (a, P6+4.5, b), .05, 6, 'grey')
    framed(p, Line(hx(1.95)+[hx(1.95)[0]]), P6+3.82, .62, .55, mull=.07, visor=0, wipe=0); deck_plate(p, hx(2.2), P6+4.56, .1); p.lathe([(1.62, 0), (1.62, .06), (0, .06)], 0, P6+4.56, z, 'y', 30, 'grey'); [p.rod((1.55*math.sin(a), P6+4.6, z+1.55*math.cos(a)), (1.5*math.sin(a), P6+5.75, z+1.5*math.cos(a)), .045, 6, 'grey') for a in [2*pi*i/10 for i in range(10)]]; p.lathe([(1.62, P6+5.72), (1.68, P6+5.8), (.3, P6+6.2), (0, P6+6.2)], 0, 0, z, 'y', 30, 'grey')
    us.dir19(p, 0, P6+4.62, z) if 0 else p.lathe([(.3, 0), (.3, .5), (.42, .6), (.42, .9), (0, .95)], 0, P6+4.6, z, 'y', 18, 'grey'); radar_sg(p, 0, P6+6.2, z, 0)
    for sg in (1, -1): p.box(.5, .9, .5, sg*2.3, P6+2.9, z+.4, .04, 'grey'); p.beam((sg*2.0, P6+2.3, z), (sg*6.4, P6+2.3, z-.6), .12, .14, 'grey'); p.rod((sg*1.9, P6+.8, z), (sg*4.6, P6+2.24, z-.4), .05, 6, 'grey'); [p.lathe([(.05, 0), (.05, .5), (.09, .52), (.09, .7), (0, .74)], sg*x, P6+2.36, z-.6*x/6.4, 'y', 10, 'dark') for x in (4.2, 6.2)]; [p.rod((sg*x, P6+2.24, z-.6*x/6.4), (sg*x, P6+1.95, z-.6*x/6.4), .03, 5, 'grey') for x in (3.4, 4.6, 5.8)]
    # the stage abaft it, her air search radar's drum, her topmast
    deck_plate(p, [(1.1, 4.0), (1.1, 8.0), (-1.1, 8.0), (-1.1, 4.0)], P6+5.72, .08, 'dark'); lines_on(p, [(1.05, 7.8), (1.05, 4.05), (-1.05, 4.05), (-1.05, 7.8)], P6+5.72, h=.95, every=1.2); [p.rod((sg*.8, P6+4.0, 7.9), (sg*.8, P6+5.66, 5.2), .07, 6, 'grey') for sg in (1, -1)]; deck_plate(p, [(1.4, 4.0), (1.4, 7.9), (-1.4, 7.9), (-1.4, 4.0)], P6, .07, 'dark'); lines_on(p, [(1.35, 7.8), (1.35, 4.05), (-1.35, 4.05), (-1.35, 7.8)], P6, h=.95, every=1.2); [p.rod((sg*1.0, P6-1.8, 8.4), (sg*1.0, P6-.08, 5.0), .07, 6, 'grey') for sg in (1, -1)]
    us.radar_sk(p, 0, P6+5.74, 6.9, 3.6) if 0 else radar_sc(p, 0, P6+5.74, 6.9)
    pole_mast(p, P6-2.6, 4.3, 46.4, .2, .09, foot=False, rungs='z-'); [p.beam((0, y, 4.3), (0, y, 5.0), .3, .2, 'grey') for y in (P6-.1, P6+5.6)]; yard(p, 41.2, 4.1, 5.0); yard_on(p, 44.6, 4.12, 2.0, .05, (.4, .7)); p.lathe([(.4, 0), (.4, .05), (0, .05)], 0, 45.0, 4.3, 'y', 16, 'grey')


def radar_sc(p, x, y, z):
    """Her air search set: a flat frame of dipoles before its wire screen on a turning drum."""
    p.lathe([(.42, 0), (.42, .1), (.26, .2), (.26, 1.1), (.36, 1.2), (0, 1.2)], x, y, z, 'y', 22, 'grey'); w, h, b = 2.3, 1.25, y+1.35
    p.tube([(x-w, b, z), (x+w, b, z), (x+w, b+2*h, z), (x-w, b+2*h, z)], .05, 6, 'grey', closed=True); [p.rod((x+e*w, b, z), (x+e*w, b+2*h, z), .022, 5, 'grey') for e in [lerp(-1, 1, i/10) for i in range(1, 10)]]; [p.rod((x-w, b+2*h*t, z), (x+w, b+2*h*t, z), .022, 5, 'grey') for t in (.17, .34, .5, .67, .84)]; p.beam((x, y+1.1, z-.05), (x, b+2*h, z-.05), .14, .12, 'grey'); [p.rod((x, y+1.2, z-.1), (x+e*w*.7, b+h*1.6, z-.05), .035, 5, 'grey') for e in (1, -1)]
    for e in (-.83, -.5, -.17, .17, .5, .83):
        for t in (.25, .75): p.rod((x+e*w, b+2*h*t, z), (x+e*w, b+2*h*t, z+.42), .02, 5, 'grey'); p.rod((x+e*w-.32, b+2*h*t, z+.42), (x+e*w+.32, b+2*h*t, z+.42), .024, 5, 'dark')


# ---- her funnels ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def funnels(out):
    p = P('Fore_Funnel'); out.append(p); z = -2.45; p.lathe([(2.95, 0), (2.95, .15), (2.75, 1.0), (1.75, 2.15), (1.66, 2.3)], 0, S1, z, 'y', 48, 'grey'); [p.beam((2.96*math.sin(a), S1, z+2.96*math.cos(a)), (2.78*math.sin(a), S1+1.0, z+2.78*math.cos(a)), .08, .05, 'grey') for a in [2*pi*i/16 for i in range(16)]]
    round_funnel(p, z, 1.62, 1.62, S1+2.2, 20.7, 0, (.35, 1.2), .5, pipes_=((pi-.5, .15, 1.0), (2.1, .1, .5)), ladder='z-', whips=False, every=1.1); steam(p, [(.5, S1+2.0, -.55), (.5, 17.9, -.6)], .12, .4, 1.6, sec=10); steam(p, [(-.5, S1+2.0, -.55), (-.5, 17.4, -.6)], .1, .3, 1.4, sec=10)
    p = P('After_Funnel'); out.append(p); z = -17.25; p.lathe([(2.45, 0), (2.45, .15), (2.3, 1.2), (1.72, 2.6), (1.66, 2.8)], 0, S1, z, 'y', 48, 'grey')
    round_funnel(p, z, 1.62, 1.62, S1+2.7, 20.7, 0, (.35, 1.1), .5, pipes_=((.4, .1, .6),), ladder='z+', whips=False, every=1.1); steam(p, [(.0, S1+.4, -19.15), (.0, 19.6, -19.15), (.0, 20.6, -19.7)], .24, .5, 1.6, sec=14)


def galleries(out):
    A = P('Light_Gun_Galleries'); out.append(A); o = [(3.4, -11.3), (6.5, -11.3), (7.05, -10.7), (7.05, 1.0), (6.5, 1.8), (3.4, 1.8)]
    for sg in (1, -1):
        deck_plate(A, side(o, sg), GL, .14); screen(A, side(o, sg), GL-.14, GL+1.15, every=1.1)
        for z in (-10.6, -6.6, -2.6, 1.2):
            for x in (3.6, 6.8): A.rod((sg*x, S1, z), (sg*x, GL-.14, z), .1, 8, 'grey'); A.box(.34, .08, .34, sg*x, S1+.04, z, .02, 'grey')
            A.rod((sg*3.6, S1+.2, z), (sg*6.8, GL-.2, z), .05, 6, 'grey'); A.rod((sg*6.8, S1+.2, z), (sg*3.6, GL-.2, z), .05, 6, 'grey')
        for z0, z1 in ((-10.6, -6.6), (-2.6, 1.2)): A.rod((sg*6.8, S1+.2, z0), (sg*6.8, GL-.2, z1), .05, 6, 'grey'); A.rod((sg*6.8, S1+.2, z1), (sg*6.8, GL-.2, z0), .05, 6, 'grey')
        for i in range(6, 11): oerlikon_seat(A, sg*OE[i][0], GL, OE[i][1]); ready_box(A, sg*3.75, GL, OE[i][1]+(1.2 if i > 6 else -1.0), .95, .85, .42, sg*pi/2) if i % 2 == 0 else None
        A.rungs(sg*4.0, S1+.3, GL+1.0, 1.82, 'z+', .42, .33, .11); lines_on(A, [(sg*3.45, 1.6), (sg*3.45, -11.1)], GL, every=1.6) if 0 else None; pit(A, sg*7.6, GL+.2, -12.2, sg*pi/2, 1.0, 1.1, 3.75)
    [A.beam((-3.4, GL-.1, z), (3.4, GL-.1, z), .1, .14, 'grey') for z in (-10.6, -6.6)]; deck_plate(A, [(.4, -10.9), (3.4, -10.9), (3.4, -10.2), (-3.4, -10.2), (-3.4, -10.9)][::1] if 0 else [(3.45, -10.9), (3.45, -10.1), (-3.45, -10.1), (-3.45, -10.9)], GL, .06, 'dark'); [lines_on(A, [(3.4, z), (-3.4, z)], GL, every=1.6) for z in (-10.85, -10.15)]


# ---- abaft the break: the casing under her after funnel, her after quads -----------------------------------------------------------------------------------------------------------------------------------
def after_well(out):
    A = P('After_Well'); out.append(A); o = [(1.0, -22.8), (2.6, -22.0), (4.1, -20.4), (4.1, -18.35)]; A.prism(M(o), 5.05, S1-.04, 'grey', top=False, bottom=False); deck_plate(A, M([(1.1, -23.0), (2.7, -22.15), (4.25, -20.5), (4.25, -18.3)]), S1, .14); W = Wall(A, o, 5.2, S1-.1); W.door(1.2); W.fill(92, ('jbox', 'hose', 'pipes'), .3, .9); W.plates(1.3); A.box(4.0, 2.1, 2.0, 0, S1+1.05, -21.4, .06, 'grey'); [(A.push(T(sg*2.0, S1+1.0, -21.4) @ RY(sg*pi/2)), louvre(A, 1.4, 1.2, 7), A.pop()) for sg in (1, -1)]; [lines_on(A, [(sg*4.15, -18.5), (sg*4.15, -20.5), (sg*2.6, -22.05), (sg*1.0, -22.95)], S1, every=1.2) for sg in (1, -1)]
    for sg in (1, -1):
        x, z, v = QUAD[2][:3]; b = chamfer([(5.9, -24.5), (8.6, -24.5), (8.6, -22.2), (7.2, -22.1), (5.9, -23.4)], .25); A.prism(side(b, sg), 5.05, v-.05, 'grey', top=False, bottom=False); A.lathe([(1.6, -1.0), (2.72, -.1)], sg*x, v, z, 'y', 40, 'grey'); quad_pit(A, sg*x, z, v, 2.8, (-pi/2+.2, D(46)), n=8, knees=(pi/2, .5, 2.4)); A.push(T(sg*8.62, 5.2, -23.4) @ RY(sg*pi/2)); A.door(0, 0, 0, 'z+', .72, 1.6); A.pop()
        x, z, v = QUAD[3][:3]; quad_pit(A, sg*x, z, v, 2.85, (-pi/2+.4, D(46)), base=5.05, n=8); [(A.push(T(sg*x, v, z) @ RY(sg*pi/2+a)), web(A, [(3.2, -1.3), (2.9, .9), (2.84, .9), (2.84, -1.3)], .05), A.pop()) for a in (-1.6, -.9, -.3, .3, .9, 1.6)]
        # her king posts and their booms
        x, z = 5.85, -26.2; A.lathe([(.75, 0), (.75, .1), (.5, .3), (.44, .5), (.42, 9.5), (.36, 12.2), (.44, 12.3), (.44, 12.5), (0, 12.6)], sg*x, 5.1, z, 'y', 24, 'grey'); A.push(T(sg*x, 0, z) @ RY(sg*pi/2)); A.rungs(0, 6.0, 17.0, .42, 'z+', .4, .34, .1); A.pop(); q = [(sg*5.85, 8.2, -26.7), (sg*5.8, 8.3, -36), (sg*5.7, 8.1, -46.2)]; A.tube(q, .19, 12, 'grey'); A.lathe([(.32, -.2), (.32, .2)], sg*5.7, 8.1, -46.2, 'x', 14, 'grey'); A.lathe([(.34, 7.7), (.34, 8.5), (0, 8.5)], sg*x, 0, z, 'y', 20, 'grey'); [wire(A, (sg*x, 17.4, z-.2), (sg*5.72, 8.35, zz), 0, .014) for zz in (-45.8, -36.5)]; A.beam((sg*5.72, 5.1, -40.6), (sg*5.72, 8.0, -40.6), .14, .14, 'grey')
        chocks(A, sg*3.95, 5.12, -29.6, 6.4, 2.0, .9, 0, .4); open_boat(A, sg*3.95, 5.52, -29.6, 7.6, 2.1, .95, 0, cover=sg > 0, inside=sg < 0)


# ---- the tower that stands where her after basket mast stood ------------------------------------------------------------------------------------------------------------------------------------------------
def after_tower(out):
    B = P('After_Tower'); out.append(B); o = [(2.45, -34.9), (2.45, -30.6), (2.5, -26.0)]; B.prism(M([(2.45, -34.9), (2.45, -30.5)]), 5.05, 7.7, 'grey', bottom=False); W = Wall(B, [(2.45, -34.9), (2.45, -30.6)], 5.15, 7.65); W.door(.5); W.fill(93, ('jbox', 'hose', 'stow'), .3, .9); W.plates(1.4); q = [(2.5, -30.6), (2.5, -26.0)]; B.prism(M(q), 5.05, AL-.05, 'grey', bottom=False); W = Wall(B, q, 5.15, AL-.1); W.door(W.z(-27.0)); W.ladder(W.z(-30.0)); W.fill(94, ('jbox', 'hose', 'pipes'), .5, .8); W.plates(1.5, laps=(8.0, 10.6, 13.2, 15.4)); W.ports(8.0, 1.5)
    for sg in (1, -1):
        for k in range(4): B.push(T(sg*(2.7+.36*k), 9.6, -27.6) @ RY(sg*pi/2)); B.tube(rr_(.95, 1.55, .6), .18, 8, 'canvas', closed=True); [B.beam((-.75, v, 0), (.75, v, 0), .05, .05, 'wood') for v in (-.9, -.3, .3, .9)] if k == 3 else None; B.pop()
        B.beam((sg*2.5, 7.8, -27.6), (sg*4.2, 7.8, -27.6), .8, .1, 'grey')
        w = [(2.5, -29.6), (4.9, -28.1), (4.9, -25.9), (2.5, -25.9)]; B.prism(side(w, sg), 14.0, AL-.04, 'grey'); W = Wall(B, [(4.9, -28.0), (4.9, -26.0)], 14.1, AL-.1); W.fill(95, ('jbox', 'hose'), .2, .9) if sg > 0 else None; W.plates(1.0) if sg > 0 else None; B.beam((sg*2.5, 12.4, -27.0), (sg*4.6, 14.0, -27.0), .12, .3, 'grey')
        LAMPS.append((sg*3.7, AL+.02, -26.7, sg)); LAMPS.append((sg*2.4, AL+.02, -24.0, sg)); [B.rod((sg*2.2, 14.4, -26.0), (sg*2.2, AL-.12, -23.4), .08, 7, 'grey')]; lookout(B, sg*4.3, AL, -28.0, sg*pi/2)
    B.push(T(0, 0, -26.0)); [(B.push(T(0, y, 0)), B.door(0, 0, 0, 'z+', .7, 1.6), B.pop()) for y in (5.2, 9.0)]; [B.port(x, y, 0, 'z+', .17) for x in (-1.4, 1.4) for y in (7.4, 11.2)]; B.pop(); B.push(T(0, 0, -30.6) @ RY(pi)); [B.port(x, y, 0, 'z+', .17) for x in (-1.4, 1.4) for y in (9.6, 12.8)]; B.push(T(0, 11.0, 0)); louvre(B, 1.6, 1.4, 8); B.pop(); B.pop()
    d = [(1.5, -30.4), (2.9, -30.3), (3.2, -29.4), (5.1, -28.3), (5.1, -25.4), (3.6, -23.0), (1.6, -22.7), (.01, -22.7)]; deck_plate(B, M(d), AL, .13); lines_on(B, [(x*.97, z) for x, z in d[1:-1]]+[(-x*.97, z) for x, z in reversed(d[1:-1])], AL, every=1.3)
    # the light guns' stand abaft it, her after main battery director on its drum
    e = [(1.6, -30.5), (2.6, -31.4), (2.6, -33.2), (1.5, -34.4), (.01, -34.5)]; deck_plate(B, M(e[::-1]), AF, .13); f = e[1:-1]; screen(B, ([(-x, z) for x, z in f]+[(x, z) for x, z in reversed(f)]), AF-.13, AF+1.25, every=.85); oerlikon_seat(B, 0, AF, -32.5); [B.rod((sg*1.6, 13.4, -30.6), (sg*2.0, AF-.14, -33.4), .09, 7, 'grey') for sg in (1, -1)]; [knee(B, (sg*2.4, -30.5), (sg*2.5, -32.6), AF-.13, 1.0, .06) for sg in (1, -1)]
    tube_house(B, -29.0, AL, 20.0, 1.4, rings=(18.9,), door=.0, rungs=pi/2, ports_=((pi/2+.7, 19.1), (-pi/2, 19.1))); B.lathe([(1.4, 19.7), (1.72, 19.95), (1.72, 20.1), (0, 20.1)], 0, 0, -29.0, 'y', 40, 'grey'); us.mk34(B, 0, 20.1, -29.0, -1)
    m = P('Mainmast'); out.append(m); z = -23.5; pole_mast(m, 13.9, z, 32.4, .34, .16, foot=False, rungs='z+'); m.beam((0, 14.2, z), (0, 14.2, -26.0), .4, .4, 'grey'); m.beam((0, AL-.2, z), (0, AL-.2, -26.0), .5, .2, 'grey'); [m.rod((q*2.0, AL, -25.6), (0, 24.6, z), .07, 7, 'grey') for q in (1, -1)]; crosstree(m, 28.7, z, -2.0, 2.2, 1.0, 2.2); yard(m, 28.2, z-.4, 6.2); m.lathe([(.5, 0), (.5, .06), (0, .06)], 0, 32.4, z, 'y', 18, 'grey'); radar_sg(m, 0, 32.45, z, pi); m.rod((0, 32.4, z-.4), (0, 35.6, z-.4), .04, 6, 'grey')


# ---- her quarterdeck -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def quarterdeck(out):
    F = P('Quarterdeck'); out.append(F); SH.barbette(F, TT[2][0], TT[2][1], 4.75, 4.9); SH.barbette(F, TT[3][0], TT[3][1], 4.75, 4.9); z = TT[2][0]
    for k in range(16):
        a = 2*pi*(k+.5)/16
        if abs(math.remainder(a, 2*pi)) < .5: continue
        with F.at(T(0, 0, z) @ RY(a)): (lambda k_: (F.push(T(0, 7.1, 4.76)), (stow, hoserack, spares_, pipes)[k_ % 4](F), F.pop()))(k)
    s_ = [(8.6, -42.0), (8.0, -40.9), (8.4, -38.2), (9.6, -37.6), (11.6, -37.0), (12.0, -35.6), (11.4, -34.2), (10.0, -33.6)]; s_ = [(7.2, -41.6), (9.6, -41.4), (10.1, -40.2), (9.9, -38.6), (10.6, -37.4), (11.8, -36.8), (12.05, -35.4), (11.4, -34.0), (9.6, -33.8)]; SH.screens(F, s_)
    SH.put(F, vents=((7.4, -33.0, .5, 1.15), (6.6, -36.2, .55, 1.3), (10.6, -45.0, .5, 1.15), (7.0, -47.6, .5, 1.2), (8.6, -52.6, .55, 1.25), (7.2, -60.6, .5, 1.15), (6.2, -66.6, .45, 1.1), (3.4, -70.2, .42, 1.0), (2.4, -86.0, .4, 1.0), (10.4, -21.0, .42, 1.05)), hatches=((10.8, -30.8, 1.0, 1.4), (9.2, -48.8, 1.1, 1.5), (5.2, -64.4, 1.1, 1.5), (5.6, -72.8, 1.0, 1.4)), mid=((-64.8, 1.2, 1.7), (-68.2, 1.1, 1.5), (-88.8, .9, 1.2)), hoses=((9.4, -43.2), (8.4, -57.8), (7.8, -67.4)), reels=((10.4, -50.4), (6.4, -70.0), (3.8, -84.4)), geese=((8.8, -46.6), (6.6, -62.8), (3.4, -69.0)), rafts=((9.4, -54.8, .05, 3), (7.8, -64.2, .06, 2), (11.6, -41.8 if 0 else -40.6 if 0 else -43.4, .02, 1)), boxes=((10.9, -32.6, None), (6.8, -43.4 if 0 else -37.8, None)), lockers=((8.2, -50.2, 1.5), (5.4, -61.6, 1.4)), guns=[OE[i][:2] for i in (13, 14)])
    SH.rails(F, (ZB-3.4, -91.6)); SH.gear(F, (-24.6, -46.6, -61.4, -78.0, -89.4), (-31.0, -56.0, -72.6, -84.6), nets=(-67.0, -47.8 if 0 else -51.6)); SH.staffs(F, None, -92.6, hs=6.6); o = [(ME(z)-.12, z) for z in (-91.6, -92.5, -93.2, -93.7)]; lines_on(F, o+[(-x, z) for x, z in o[::-1]], lambda x, z: MD(x, z)-.01, every=1.6)
    v = MD(0, -78.5); F.lathe([(2.0, -.1), (2.0, .14), (1.8, .22), (0, .22)], 0, v, -78.46, 'y', 44, 'grey'); F.bolts(30, 1.9, 0, v+.14, -78.46, r=.03); us.stern_crane(F, 0, MD(0, -90.4)+.02, -90.4, 0.0, 9.0, 8.0)
    for sg in (1, -1): F.tube([(sg*(ME(z)-1.6), MD(9, z)+.26, z) for z in [lerp(-48, -58.6, i/7) for i in range(8)]], .13, 9, 'wood'); [F.box(.5, .16, .24, sg*(ME(z)-1.6), MD(9, z)+.07, z, .03, 'grey') for z in (-49.4, -53.2, -57.2)]


def rigging(out):
    w = P('Rigging'); out.append(w)
    for q in (-1, 1):
        a, b = (q*4.4, 41.2, 4.0), (q*5.4, 28.2, -23.9); wire(w, egg(w, a, b, 2), egg(w, b, a, 2), .6, .012, 10, sec=4)
        wire(w, (q*.2, P6+3.0, 12.0), (q*.4, 8.2, 91.4), 2.2, .013, 16); wire(w, (q*.2, 28.6, -25.2), (q*.12, 14.2, -90.2), 1.2, .013, 14); stay(w, (q*4.0, AL+.05, -25.4), (q*.15, 27.8, -23.6), .015); stay(w, (q*6.6, P4+.02 if 0 else P3+1.3, 5.0), (q*.14, 39.6, 4.3), .015)
        for t in (.5, .68, .85): wire(w, (q*6.2*t, P6+2.2, 9.4), (q*(4.8+2*t), P3+1.35, 7.4), 0, .009)
