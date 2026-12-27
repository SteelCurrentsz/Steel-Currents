"""Steel Currents: Naval Battles. USS Texas (BB-35) as she was off Normandy, Iwo Jima and Okinawa: ten 14-inch in five twins, six 5-inch/51 in the
sponsons of her casemates, ten 3-inch/50, ten quadruple Bofors and forty-odd Oerlikons, a single tripod over a stack of
chevroned bridges, a tall round funnel, the many-windowed after control tower abaft it, a catapult on her third turret.

How her levels, her houses and her guns lie is off the ship herself, who lies in Texas still, the Navy's photographs of
her in 1944 and 1945 and a detailed model of her cut level by level. Metres from the middle of her length (z), her
centreline (x, port) and her waterline (y)."""
from usn_decks import *
from texas_lines import L, STATIONS, STERN, f_
from usn_std import *
import usn_std as ud

SH = Ship(L, f_, .014); MD, ME, F_ = SH.MD, SH.ME, SH.F
FL, S1, HB = 6.86, 8.85, 9.45                                                     # the floor of her casemates; the deck over them; the roof of her long house, her boats on it
P1, P2, P3, P4 = 11.65, 17.55, 20.55, 22.85                                       # her bridge: the deck her conning tower stands on; navigating bridge; upper bridge; director's deck
A1, A2, A3, A4 = 12.5, 15.0, 17.3, 19.9                                           # her after tower: lamps; walk; light guns; director
ZF, ZM = 21.7, -33.7                                                              # her tripod's upright leg; her after pole
TT = [(50.6, 8.72), (38.15, 11.57), (-20.37, 7.57), (-46.45, 9.9), (-58.91, 6.89)]
TK = ('t356t1', 't356t2', 't356t3', 't356t2', 't356t1')
CAS = [(11.44, 25.36, 1.1), (13.36, 16.53, 1.06), (13.07, 8.6, 1.99)]
QD = [(7.43, 32.1, 10.25, .78, 2.55), (7.27, 21.85, 11.75, 1.5, 2.55), (13.27, 7.63, 10.05, 1.75, 2.5), (9.6, -8.22, MD(9.6, -8.2)+.3, 1.7, 2.5), (2.65, -78.0, MD(2, -78)+.35, 2.6, 2.45)]
TH = [(10.11, 26.5, S1, .75), (11.18, 20.2, S1, 1.5), (14.05, 12.85, S1, 1.5), (9.17, -36.95, MD(9, -37), 1.7), (9.99, -46.1, MD(10, -46), 1.9)]
OE = [(7.08, 42.1, None, .7), (8.64, 38.8, None, .8), (10.8, -17.5, None, 1.6), (10.8, -21.2, None, 1.6), (10.0, -24.9, None, 1.6), (10.45, -28.5, None, 1.6), (10.95, -32.1, None, 1.6), (3.65, -35.6, A3, 1.3), (1.95, -40.4, A3, 2.5),
      (5.45, -37.4, 8.5, 1.5), (5.45, -39.8, 8.5, 1.7), (8.95, -58.9, None, 1.9), (8.05, -62.1, None, 2.0), (5.85, -64.4, None, 2.1), (5.44, -69.1, None, 2.2), (3.6, -72.3, None, 2.3)]
OE = [(x, z, MD(x, z)+.03 if v is None else v, a) for x, z, v, a in OE]
KINDS = {**{k: ud.KINDS[k] for k in ('t356t1', 't356t2', 't356t3', 's51f', 's76s')}, 'bof4': uf.KINDS['bof4'], 'oer1': uf.KINDS['oer1']}
SEATS = [(TK[i], f'Turret_{i+1}', 0, v, z, 0 if i < 2 else pi) for i, (z, v) in enumerate(TT)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z, a) in enumerate(CAS): SEATS.append(('s51f', f'Casemate_{s}{i+1}', sg*x, FL-.02, z, sg*a))
    for i, (x, z, v, a) in enumerate(TH): SEATS.append(('s76s', f'Three_{s}{i+1}', sg*x, v+.05, z, sg*a))
    for i, (x, z, v, a, r) in enumerate(QD): SEATS.append(('bof4', f'Quad_{s}{i+1}', sg*x, v+PED+.05, z, sg*a))
    for i, (x, z, v, a) in enumerate(OE): SEATS.append(('oer1', f'Oerlikon_{s}{i+1}', sg*x, v+.04, z, sg*a))
SHEET = {'main': ['t356t1', 't356t2', 't356t3'], 'sec': ['s51f'], 'names': ['No.1', 'No.2', 'No.3', 'No.4', 'No.5'], 'aa': [
    ('s76s', '3"/50 Mk 22', 76, 1.3, 6000, 'aa3', (-.17, 1.48), ['Her ten 3-inch/50, three a side over her casemates and two a side on her after deck.'], 'dp'),
    ('bof4', '40mm Bofors quad', 40, .24, 3600, 'quad', None, ['Ten quadruple Bofors: four a side from her bridge to her third turret, a pair at her stern.']),
    ('oer1', '20mm Oerlikon', 20, .1, 1800, 'oer', None, ['Thirty-two of her single Oerlikons, along her after deck and about her after tower. A dozen more',  'stand on the roofs of her second and fourth turrets and turn with them.'])]}
FIT = dict(seed=35, dense=1.3, bridges=('Bridge', 'Navigating_Bridge', 'After_Tower'))
VIEWS = {'bow': ((72, 30, 134), (0, 7, 20), 34), 'quarter': ((-76, 32, -134), (0, 7, -18), 34), 'port': ((250, 16, 0), (0, 11, 0), 42), 'stbd': ((-250, 16, 0), (0, 11, 0), 42), 'top': ((0, 260, 0), (0, 0, .01), 42), 'under': ((44, -18, -116), (0, -5, -66), 34),
         'bridge': ((30, 28, 62), (0, 18, 22), 38), 'bridgeaft': ((-32, 34, -12), (0, 18, 14), 40), 'fcsl': ((24, 20, 104), (0, 7, 64), 40), 'waist': ((40, 28, -32), (0, 11, -4), 42), 'waist2': ((-36, 24, 34), (0, 10, 10), 44), 'case': ((38, 13, 30), (10, 9, 16), 40),
         'after': ((32, 26, -66), (0, 12, -36), 42), 'quarterdeck': ((-30, 26, -98), (0, 6, -62), 42), 'stern': ((26, 18, -112), (0, 5, -78), 38), 'mast': ((24, 40, 50), (0, 32, 20), 32), 'nav': ((18, 27, 52), (0, 20, 24), 36), 'bows': ((40, 10, 112), (0, 3, 76), 30), 'tower': ((-24, 26, -22), (0, 15, -2), 40), 'mast2': ((-22, 32, -58), (0, 20, -36), 42), 'gun2': ((16, 22, 58), (0, 12, 37), 36), 'box': ((22, 11, -44), (6, 7.4, -39), 24), 'box2': ((24, 13, -10), (9, 8.4, -2), 24), 'aft2': ((-20, 14, -48), (0, 9, -36), 40), 'chev': ((10, 16, 46), (3, 12, 30), 44), 'gun3': ((20, 20, -38), (0, 9, -20), 40)}
LAMPS = []


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=44, camber=.014, across=12, paint=lambda z: 'deck' if z > 66 else 'wood'); H.crease = 40; out.append(H)
    underwater(out); sides(out); forecastle(out); sponsons(out); casemates(out); gun_deck(out); long_house(out); bridge(out); galleries(out); director_deck(out); foretop(out); funnel(out); control_tower(out); cranes(out); after_deck(out); after_tower(out); quarterdeck(out); rigging(out)
    return out, stand(out, SEATS, KINDS, crease_by={k: 30 for k in ('t356t1', 't356t2', 't356t3')})


def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); foot = table([(-48, -8.7), (-71.5, -8.68), (-72.6, -8.2), (-74.6, -6.6), (-77.0, -6.35), (-77.4, -6.3), (-80.2, -6.2)]); w = table([(-48, .8), (-60, .65), (-70, .5), (-78, .4), (-81, .36)]); R = []
    for z in (-48, -53, -58, -63, -67, -70, -71.5, -72.6, -73.6, -74.6, -76, -78, -80.2):
        h0, h1 = foot(z), L.y(L.k(f_(z)))+.9; hh = [lerp(h0, h1, t) for t in (0, .04, .25, .5, .8, 1)]; q = [w(z)*.7]+[w(z)]*5; R.append([(a, h, z) for a, h in zip(q, hh)]+[(-a, h, z) for a, h in reversed(list(zip(q, hh)))])
    K.loft(R, 'hull'); rudder(K, [(-8.66, -77.5), (-6.7, -77.4), (-6.45, -80.4), (-3.1, -80.5)], [(-8.66, -85.4), (-6.7, -85.75), (-6.45, -85.75), (-3.1, -85.5)], 1.12); [K.cyl(.3, .5, 0, y, -80.35, 'y', 16, .03, 'hull') for y in (-3.7, -5.6)]
    for sg in (1, -1):
        x0, y0, z0, x1, y1, z1 = 4.0, -4.9, -62.0, 4.49, -5.78, -78.3; a, b = Vector((sg*x0, y0, z0)), Vector((sg*x1, y1, z1)); u = (b-a).normalized(); c = lambda z: a.lerp(b, (z-a.z)/(b.z-a.z)); K.tube([tuple(a), tuple(b)], .28, 18, 'hull'); K.tube([tuple(c(z0)+Vector((0, .7, 0))), tuple(c(z0-2.4)), tuple(c(z0-5.0)), tuple(c(z0-6.0))], .55, 18, 'hull')
        for z in (-70.4, -77.2):
            q = c(z); K.tube([tuple(q-u*.9), tuple(q-u*.7), tuple(q+u*.7), tuple(q+u*.9)], .5, 18, 'hull')
            for X in ((x1-1.9, x1+.1) if z > -74 else (x1-2.6, x1-.6)):
                e = Vector((sg*X, 0, z+.2)); e.y = next((v for v in [q.y+.02*k for k in range(500)] if L.half(e.z, v) > X), q.y+2.5)+.25; foil(K, q, e, 1.05, .18)
    bilge_keel(K, L, -30, 34, y=lambda z: -7.7, d=.7)


def sides(out):
    F = P('Hull_Fittings'); out.append(F); SH.side(F, -84.6, 84.0, ports=((36, 72, 3.4, 1.4), (-80, -50, 3.6, 1.4)), steps=(66, 43, -36, -52, -78), guard=((-14, -30), (-52, -62)), stem=(-7.6, -6, -4, -2, 0, 2, 4, 6, 7.5), cable=(4.45, -64, 4.6), strakes=((5.4, 30, 62),))
    SH.numbers(out, '35', (75.5, 5.0, 1.25), (-79.5, 3.2, .95))
    for sg in (1, -1):
        for z in (58, 48, 36, -12, -26, -40, -56): F.tube([(sg*(L.half(z, 4.9)+.07), 4.9, z), (sg*(L.half(z, 4.4)+.08), 4.4, z), (sg*(L.half(z, 3.2)+.1), 3.1, z), (sg*(L.half(z, 1.6)+.1), 1.6, z)], .07, 6, 'grey')
        # the chutes in the step of her blister, the bulwark of plate that stands along her deck there
        q = [(ME(z)-.02, z) for z in [lerp(-13.6, 5.2, i/12) for i in range(13)]]; low_screen(F, side(q, sg), MD, .95, 1.5, .5)
        for z in (-9.4, -3.2, 2.0): F.push(T(sg*(ME(z)-.0), MD(12, z)+.45, z) @ RY(sg*pi/2)); F.box(1.0, .5, .1, 0, 0, .06, .04, 'grey'); F.cube(.74, .28, .02, 0, 0, .125, 'black'); F.pop()


def forecastle(out):
    F = P('Forecastle'); out.append(F); anchor(F, L, 78.3, 6.3, 1.1); SH.tackle(F, 78.0, 58.6, (74.2, 69.2), (3.2, 62.4), 1.0, 1.5, .082, 1.1); SH.staffs(F, 83.7, None, 7.0)
    for sg in (1, -1):                                                           # the second hawse abaft it
        SH.on_side(F, sg, 73.4, 5.95, lambda: (F.lathe([(.74, -.12), (.74, .1), (.62, .2), (.46, .1), (.42, -.04), (0, -.04)], 0, 0, 0, 'z', 28, 'hull'), F.cyl(.42, .03, 0, 0, .0, 'z', 20, .005, 'black')))
        c = (7.86, 40.45); a = math.atan2(8.64-7.08, 38.8-42.1); o = capsule((7.08, 42.1), (8.64, 38.8), 1.55); low_screen(F, side(o+o[:1], sg), MD, 1.2, 1.1, .3)
        for x, z, v, _ in OE[:2]: oerlikon_seat(F, sg*x, v, z)
        ready_box(F, sg*7.3, MD(7, 39.8), 39.9, .9, .85, .45, sg*2.7)
        for z in (64, 52): x = ME(z)+.02; F.tube(bend([(sg*(x-.5), MD(x, z), z), (sg*(x-.5), MD(x, z)+1.9, z), (sg*(x+.3), MD(x, z)+2.4, z)], .4, 4), .07, 7, 'grey')
        # the accommodation ladder lashed along her rail
        k = [(ME(z)-.25, z) for z in (30.6, 40.4)]; F.beam((sg*k[0][0], MD(11, 31)+.35, 31.2), (sg*k[1][0], MD(11, 40)+.35, 40.2), .08, .22, 'wood'); F.beam((sg*k[0][0], MD(11, 31)+1.2, 31.2), (sg*k[1][0], MD(11, 40)+1.2, 40.2), .08, .22, 'wood'); [F.beam((sg*lerp(k[0][0], k[1][0], t), MD(11, 31+9*t)+.35, lerp(31.2, 40.2, t)), (sg*lerp(k[0][0], k[1][0], t), MD(11, 31+9*t)+1.2, lerp(31.2, 40.2, t)), .3, .05, 'wood') for t in [i/20 for i in range(21)]]
    SH.put(F, vents=((2.8, 70.4, .42, 1.0), (4.6, 63.6, .5, 1.1), (6.2, 57.0, .5, 1.2), (6.9, 47.0, .62, 1.35), (6.6, 44.6, .42, 1.05)), hatches=((3.2, 66.2, 1.0, 1.4), (5.6, 60.2, 1.1, 1.5), (7.4, 51.4, 1.1, 1.5), (9.6, 36.2, 1.0, 1.3)), mid=((80.4, .7, 1.0), (72.0, 1.0, 1.4), (65.0, 1.1, 1.6)), hoses=((6.4, 54.6), (10.2, 33.4)), reels=((4.2, 67.8), (7.6, 48.8)), geese=((2.2, 76.8), (5.4, 62.0), (8.6, 46.0)), rafts=((8.0, 49.0, -.1, 2),), lockers=((6.0, 55.8, 1.4), (4.6, 65.2, 1.2)))
    SH.rails(F, (83.0, 5.4)); SH.gear(F, (75.4, 61.0, 46.4, 34.0), (70.6, 55.6, 43.4), nets=(59.0, 50.0))
    for z, y in TT[:2]: SH.barbette(F, z, y, 4.6, 4.72)
    z = TT[1][0]; skirted(F, z, 4.61, 9.5, skip=lambda a: abs(math.remainder(a-pi, 2*pi)) < .9); [F.tube([(4.62*math.sin(a), v, z+4.62*math.cos(a)) for a in [2*pi*i/60 for i in range(60)]], .035, 5, 'grey', closed=True) for v in (8.6, 10.2, 11.2)]
    for sg in (1, -1): F.push(T(0, 0, z) @ RY(sg*1.3)); F.rungs(0, 7.4, 11.4, 4.61, 'z+', .42, .33, .12); F.pop(); F.push(T(0, 0, z) @ RY(sg*.75) @ T(0, 8.1, 4.7) @ RZ(pi/2)); paravane(F, 0, 0, 0, pi/2); F.pop()


def capsule(a, b, r, n=9):
    """The outline round two guns standing side by side."""
    d = math.atan2(b[0]-a[0], b[1]-a[1]); return ([(b[0]+r*math.sin(d+t), b[1]+r*math.cos(d+t)) for t in [lerp(-pi/2, pi/2, i/n) for i in range(n+1)]]+[(a[0]+r*math.sin(d+t), a[1]+r*math.cos(d+t)) for t in [lerp(pi/2, 3*pi/2, i/n) for i in range(n+1)]])[::-1]


# ---- the sponsons of her casemates ---------------------------------------------------------------------------------------------------------------------------------
SP = [(12.6, 5.3), (14.0, 5.5), (15.75, 7.3), (15.75, 16.4), (14.3, 20.3), (13.55, 25.6), (12.6, 28.4), (11.7, 29.9)]


def sponsons(out):
    A = P('Sponsons'); out.append(A)
    for sg in (1, -1):
        def row(y, k): return [(sg*lerp(L.half(z, y)-.12, max(x, L.half(z, y)-.12), k), y, z) for x, z in SP]
        rows = [row(2.55, 0), row(3.7, .55), row(4.9, 1), row(FL-.06, 1)]
        inner = lambda r, y: [(sg*(L.half(z, y)-.6), y, z) for x, z in reversed(SP)]
        A.loft([r+inner(r, r[0][1]) for r in rows], 'grey'); A.prism(side([(9.4, SP[0][1])]+SP+[(9.4, SP[-1][1])], sg), FL-.055, FL, 'grey', top='deck', bottom=False); [A.tube([(sg*(x+.01), y, z) for x, z in SP], .04, 5, 'grey') for y in (4.9, FL-.02)]


CW = [(5.9, 5.45), (12.7, 5.45)]+bay(CAS[2], pi-.12, 2*pi+.35)+[(15.55, 10.6), (15.6, 14.4)]+bay(CAS[1], pi-.55, 2*pi-.22)+[(13.4, 19.4), (13.0, 23.2)]+bay(CAS[0], pi-.4, 2*pi-.2)+[(11.75, 28.3), (11.35, 29.6), (4.5, 35.0)]
D1 = [(12.9, 5.3), (14.2, 5.5), (15.9, 7.2), (15.9, 16.4), (14.5, 19.6), (13.75, 25.8), (12.7, 28.6), (11.5, 30.0), (4.55, 35.2)]


def casemates(out):
    A = P('Casemates'); out.append(A); A.prism(M(CW), lambda x, z: FL-.02 if abs(x) > 9.4 and 5.3 < z < 29.9 else MD(x, z)-.06, S1-.04, 'grey', top=False, bottom=False)
    for sg in (1, -1):
        for x, z, a in CAS:
            f = [(x+1.62*math.sin(t), z+1.62*math.cos(t)) for t in [a+lerp(1.12, -1.12, k/18) for k in range(19)]]
            for y0, y1, e in ((FL-.04, FL+.68, FL+.68), (FL+1.76, S1-.04, FL+1.78)): A.wall(side(f, sg), y0, y1, .08); A.tube([(sg*p, e, q) for p, q in f], .055, 6, 'grey')
            for t in (a+1.12, a-1.12): A.beam((sg*(x+1.62*math.sin(t)), FL+.6, z+1.62*math.cos(t)), (sg*(x+1.62*math.sin(t)), FL+1.85, z+1.62*math.cos(t)), .12, .12, 'grey')
    for o, sd in (([(6.1, 5.42), (12.5, 5.42)], 351), ([(15.58, 10.8), (15.62, 14.2)], 352), ([(13.42, 19.5), (13.03, 23.1)], 353), ([(11.3, 29.65), (7.0, 33.05)], 354)):
        o = o if sd != 351 else [(12.5, 5.42), (6.1, 5.42)][::-1]; W = Wall(A, o, MD(9, 5.4) if sd == 351 else MD(8, 31) if sd == 354 else FL, S1-.08)
        if sd in (351, 354): W.door(.4)
        W.fill(sd, ('jbox', 'hose', 'stow', 'pipes', 'buoy'), .3, .9); W.ports(1.35 if sd in (352, 353) else 1.75, 1.5); W.plates(1.3)
    for sg in (1, -1): A.push(T(0, 0, 0)); A.rungs(sg*4.9, 7.0, S1+.1, 34.7, 'z+', .42, .33, .12); A.pop(); stair(A, (sg*9.6, MD(9.6, 3.6), 3.4), (sg*9.6, S1, 5.5), .66)


def gun_deck(out):
    A = P('Gun_Deck'); out.append(A); deck_plate(A, M(D1), S1, .16)
    for sg in (1, -1):
        lines_on(A, side([(12.8, 5.36), (14.1, 5.56), (15.0, 6.4)], sg), S1, every=1.5); lines_on(A, side([(13.7, 25.6), (12.62, 28.5), (11.42, 29.9), (9.6, 31.4)], sg), S1, every=1.5); lines_on(A, side([(7.0, 5.36), (10.6, 5.36)], sg), S1, every=1.5)
        for i in range(3):                                                       # the three-inch guns' bulwarks at her deck's edge
            x, z, v, a = TH[i]; r = 2.45; o = [(x+r*math.sin(t), z+r*math.cos(t)) for t in [lerp(pi+.1, .15, k/16) for k in range(17)]]; o = [(min(p, 15.8 if z < 17 else 13.6 if z < 24 else 13.3), q) for p, q in o]; low_screen(A, side(o, sg), S1, 1.15, 1.05, .3); A.lathe([(1.15, -.02), (1.15, .05), (0, .05)], sg*x, S1, z, 'y', 36, 'grey')
        for x, z, a in ((8.6, 10.4, pi/2), (8.6, 12.2, pi/2), (8.6, 14.0, pi/2), (10.7, 16.3, .75), (8.9, 26.9, .9), (9.6, 23.4, 1.5)): ready_box(A, sg*x, S1, z, 1.3, 1.0, .75, sg*a)
        for x, z, r, h in ((10.6, 10.6, .45, 1.1), (7.6, 17.6, .42, 1.0), (12.2, 23.2, .4, .95), (9.8, 6.8, .4, 1.0)): mushroom(A, sg*x, S1, z, r, h)
        A.locker(sg*7.2, S1, 7.4, 1.8, 1.0, .7, sg*pi/2, 'grey'); hosereel(A, sg*7.4, S1, 15.6, sg*pi/2, .42, .66); hatch(A, sg*11.2, S1, 14.2, 1.0, 1.3)
        x, z, v, a, r = QD[0]; quad_pit(A, sg*x, z, v, r, (-pi/2+.5, D(44)), base=S1-2.0, n=8); x, z, v, a, r = QD[2]; quad_pit(A, sg*x, z, v, r, (-pi/2, D(44)), base=S1-.05, n=8)
        A.push(T(sg*(QD[0][0]+0), 0, QD[0][1]) @ RY(sg*2.6)); A.rungs(0, S1, QD[0][2]+1.3, 2.57, 'z+', .4, .33, .1); A.pop()


# ---- her long house and what stands on its roof ------------------------------------------------------------------------------------------------------------------------------
def long_house(out):
    A = P('Long_House'); out.append(A); q = [(3.35, -11.0), (5.95, -6.9), (5.95, 16.8)]; A.prism(M(q), lambda x, z: MD(x, z)-.06, HB, 'grey', bottom=False, top='deck'); W = Wall(A, q[1:], 6.2, HB-.04); W.took = [(W.z(5.0), 20)] if 0 else []
    W = Wall(A, [(5.95, -6.8), (5.95, 5.1)], 6.25, HB-.04); W.door(W.z(-5.6), W.z(1.2)); W.fill(361, ('jbox', 'hose', 'stow', 'pipes', 'float', 'buoy', 'boom'), .3, .95); W.ports(1.9, 1.6); W.plates(1.5, laps=(8.0,)); W = Wall(A, q[:2], 6.2, HB-.04); W.door(.75); W.fill(362, ('jbox', 'hose', 'stow'), .3, .9); W.ports(1.9, 1.4); W.plates(1.3)
    A.push(T(0, 0, -11.0) @ RY(pi)); A.push(T(-1.0, MD(0, -11)+.12, 0)); A.door(0, 0, 0, 'z+', .8, 1.65); A.pop(); [A.port(x, 8.1, 0, 'z+', .17) for x in (-2.4, .6, 2.4)]; A.push(T(1.6, 7.2, 0)); hoserack(A); A.pop(); A.pop()
    for sg in (1, -1):
        lines_on(A, side([(5.88, -6.8), (5.88, -5.4)], sg), HB, every=1.4); lines_on(A, side([(5.88, 2.6), (5.88, 5.2)], sg), HB, every=1.4); stair(A, (sg*6.6, MD(6, -11), -11.2), (sg*4.7, HB, -9.0), .66); lines_on(A, side([(3.4, -10.9), (4.0, -9.9)], sg), HB, every=1.2)
        chocks(A, sg*4.1, HB, -1.5, 6.4, 1.8, .9, 0, .5); open_boat(A, sg*4.1, HB+.5, -1.5, 7.6, 2.1, 1.0, 0)
        # the uptakes' and the galley's trunks with their floats stacked on them
        for x0, x1, z0, z1, h, sd in ((5.9, 8.0, 5.95, 9.2, 11.75, 363), (3.15, 5.4, 3.4, 9.1, 11.95, 364)):
            A.prism(side([(x0, z0), (x1, z0), (x1, z1), (x0, z1)], sg), S1-.05 if x0 > 5 else HB-.03, h, 'grey', bottom=False); (lambda W: (W.fill(sd, ('jbox', 'hose', 'stow', 'duct'), .3, .9), W.plates(1.2)))(Wall(A, [(x1, z0+.05), (x1, z1-.05)], S1 if x0 > 5 else HB, h-.03)) if sg > 0 else None; A.push(T(sg*(x0+x1)/2, 0, z1)); A.push(T(0, h-1.1, 0)); louvre(A, (x1-x0)*.7, 1.2, 6); A.pop(); A.pop()
        floats(A, sg*6.95, 11.77, 7.6, 0, 3, 1.7, 2.9); A.rungs(sg*6.2, S1, 11.9, 9.2, 'z+', .4, .33, .1)
    A.prism(M([(1.95, -.2), (1.95, 1.9)]), HB-.03, 12.2, 'grey', bottom=False); floats(A, 0, 12.22, .85, 0, 3, 1.5, 2.9); W = Wall(A, [(1.95, -.1), (1.95, 1.8)], HB, 12.15); W.door(.4); W.plates(1.0)
    A.prism(M([(1.75, 8.8), (1.75, 10.4)]), HB-.03, 11.3, 'grey', bottom=False); [floats(A, q*.95, 11.32, 9.6, pi/2 if 0 else 0, 3, 1.5, 2.5) for q in (1, -1)]
    A.prism(M([(3.1, 12.2), (3.1, 15.5)]), HB-.03, 12.7, 'grey', bottom=False); W = Wall(A, [(3.1, 12.3), (3.1, 15.1)], HB, 12.65); W.door(.3); W.fill(365, ('jbox', 'hose', 'pipes'), .3, .9); W.plates(1.1); [floats(A, q*1.7, 12.72, 13.4, 0, 2, 1.6, 2.4) for q in (1, -1)]
    for sg in (1, -1): mushroom(A, sg*2.6, HB, -7.4, .5, 1.2); mushroom(A, sg*1.0, HB, -9.4, .42, 1.0); ready_box(A, sg*2.8, HB, -6.1, .9, .85, .5, 0); hosereel(A, sg*3.9, HB, 11.0, sg*pi/2, .42, .66); ready_box(A, sg*5.0, HB, 13.6, 1.4, .95, .6, sg*pi/2)


# ---- her bridge ---------------------------------------------------------------------------------------------------------------------------------------------------------
def bridge(out):
    B = P('Bridge'); out.append(B); q = [(7.5, 18.6), (7.5, 21.5), (2.35, 30.5)]; B.prism(M(q), S1-.02, P1-.1, 'grey', bottom=False, top=False); W = Wall(B, q[:2], S1, P1-.14); W.door(.4); W.plates(1.2); W = Wall(B, q[1:], S1, P1-.14); W.door(.72); W.fill(371, ('jbox', 'hose', 'stow', 'pipes'), .3, .9); W.ports(1.9, 1.6); W.plates(1.4)
    B.push(T(0, 0, 18.6) @ RY(pi)); [(B.push(T(x, S1+.12, 0)), B.door(0, 0, 0, 'z+', .75, 1.6), B.pop()) for x in (-5.6, -1.2, 5.6)]; [B.port(x, 10.7, 0, 'z+', .17) for x in (-3.4, 3.4)]; B.pop()
    deck_plate(B, M([(4.0, 16.4), (9.1, 16.4), (9.1, 18.7), (2.45, 30.65)]), P1, .13)
    for sg in (1, -1):
        lines_on(B, side([(4.1, 16.5), (9.02, 16.5), (9.02, 18.7), (8.75, 19.2)], sg), P1, every=1.3); [B.rod((sg*x, S1, z), (sg*x, P1-.13, z), .1, 8, 'grey') for x, z in ((8.8, 16.7), (5.6, 16.7), (8.7, 18.8))]
        x, z, v, a, r = QD[1]; quad_pit(B, sg*x, z, v, r, (-pi/2-.2, D(46)), n=8, knees=(1.0, 1.7, 2.4), floor=.16); [B.rod((sg*(x+e), S1, z+f), (sg*(x+e), v-.16, z+f), .11, 8, 'grey') for e, f in ((1.7, -1.0), (1.7, 1.2), (.4, 2.0))]
        # the slanted houses beside her conning tower, floats on them
        with B.at(T(sg*5.05, 0, 28.75) @ RY(sg*1.05)): B.prism([(1.6, -1.0), (1.6, .95), (-1.6, .95), (-1.6, -1.0)], S1-.02, 12.0, 'grey', bottom=False); floats(B, 0, 12.02, 0, pi/2, 3, 1.5, 2.7); B.push(T(.5, S1+.12, .95)); B.door(0, 0, 0, 'z+', .7, 1.55); B.pop(); B.push(T(-.8, 10.2, .95)); hoserack(B); B.pop(); [B.port(x, 11.3, .95, 'z+', .16) for x in (-.8, .5)]
        B.box(3.6, 1.5, 1.0, sg*7.1, P1+.78, 16.0 if 0 else 17.2, .04, 'grey'); B.box(3.7, .06, 1.1, sg*7.1, P1+1.56, 17.2, .02, 'grey'); [B.cube(.03, 1.3, .03, sg*7.1+e, P1+.75, 17.71, 'dark') for e in (-1.2, 0, 1.2)]
        pit(B, sg*4.95, 13.3, 26.6, sg*.6, 1.15, 1.2, 1.6); stair(B, (sg*4.0, P1, 24.0), (sg*3.4, 14.6, 21.9), .6); stair(B, (sg*3.4, 14.6, 21.0), (sg*3.4, P2, 18.6), .6); deck_plate(B, side([(2.85, 20.9), (4.0, 20.9), (4.0, 22.0), (2.85, 22.0)], sg), 14.6, .08, 'dark'); lines_on(B, side([(3.94, 20.95), (3.94, 21.95)], sg), 14.6, every=.9); [B.rod((sg*3.9, P1, z), (sg*3.9, 14.52, z), .06, 6, 'grey') for z in (21.0, 21.9)]; ready_box(B, sg*6.2, P1, 19.6 if 0 else 24.4, .95, .85, .45, sg*1.05) if 0 else None
    # her conning tower: the plated house at its foot, the armour over it
    q = [(4.6, 26.15), (2.3, 30.45)]; B.prism(M(q), P1-.02, 13.05, 'grey', bottom=False); W = Wall(B, q, P1, 13.0); W.fill(372, ('hose', 'stow'), .3, .8); W.plates(1.2); h = [(1.6, 26.05), (2.75, 26.35), (3.4, 27.1), (3.55, 27.9), (3.4, 28.6), (2.6, 29.35), (1.0, 30.25), (.4, 30.42)]; ring = [(x, z) for x, z in h]+[(-x, z) for x, z in reversed(h)]
    B.loft([[(x*k, y, 28+(z-28)*k) for x, z in ring] for k, y in ((1, 13.0), (1, 15.85), (.985, 16.0), (.93, 16.1))], 'grey'); [B.tube([(x*1.004, v, 28+(z-28)*1.004) for x, z in ring], .035, 5, 'grey', closed=True) for v in (13.1, 14.4)]; ln = Line([(x, z) for x, z in h])
    for t in (.9, 2.4, 3.6, 4.9):
        for sg in (1, -1):
            x, z = ln.at(t); 
            with B.at(T(sg*x, 15.2, z) @ RY(sg*ln.yaw(t))): B.cube(.62, .13, .05, 0, 0, 0, 'dark'); B.box(.8, .05, .1, 0, .12, .03, .01, 'grey')
    for x, z in ((1.5, 28.6), (-1.5, 28.6), (0, 29.2)): B.lathe([(.12, 0), (.12, .55), (.18, .6), (.18, .85), (0, .9)], x, 16.08, z, 'y', 14, 'grey')
    # the tower under her bridge
    T_ = [(2.78, 15.25), (2.78, 21.3)]; B.prism(M(T_), HB-.02, P2-.12, 'grey', bottom=False, top=False); W = Wall(B, T_, P1, P2-.16); W.door(W.z(17.8), W.z(20.6)); W.fill(373, ('jbox', 'hose', 'stow', 'pipes', 'duct'), .3, .95); W.ports(3.9, 1.5); W.plates(1.4, laps=(14.6,))
    B.push(T(0, 0, 15.25) @ RY(pi)); [(B.push(T(x, v, 0)), fn(B), B.pop()) for x, v, fn in ((1.6, 14.4, duct), (-1.6, 14.0, hoserack), (0, 15.4, lambda p: pipes(p, 1.6, 3)))]; B.rungs(-.6, 12.8, P2, 0, 'z+', .42, .33, .11); B.pop(); B.box(1.5, 3.4, 1.9, .9, 14.4, 14.3, .05, 'grey'); B.push(T(.9, 15.0, 13.35) @ RY(pi)); louvre(B, 1.1, 1.4, 7); B.pop()
    for sg in (1, -1):
        for z0, x1, z1 in ((22.6, 4.3, 24.6), (23.8, 2.5, 26.8)): B.rod((sg*2.6, P1, z0+.6), (sg*2.6, P2-.13, z0+.6), .13, 10, 'grey'); B.rod((sg*2.6, 15.7, z0+.6), (sg*x1, P2-.13, z1), .08, 7, 'grey')
        [knee(B, (sg*2.7, z), (sg*4.5, z), P2-.13, 1.1, .05) for z in (17.2, 19.4)]


# ---- the galleries --------------------------------------------------------------------------------------------------------------------------------------------------------------
W2 = [(2.0, 14.5), (3.2, 14.5), (4.5, 16.2), (4.6, 18.6), (4.6, 23.7), (5.45, 24.35), (5.45, 26.0), (4.05, 26.4), (.65, 30.05)]
W3 = [(1.9, 16.7), (4.0, 16.8), (4.95, 17.6), (4.95, 21.6)]+around((4.35, 22.8), 1.2, .55, 2.6, 9)+[(4.15, 24.25), (.65, 29.25)]


def box_dir(p, x, y, z, yaw):
    """A director in its box: the round stand, the plated house that turns on it, its hood, its sights."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(.95, 0), (.95, .1), (.8, .16), (.78, 1.0), (.95, 1.1), (.95, 1.18), (0, 1.18)], ax='y', seg=30, mat='grey'); p.bolts(18, .86, 0, .1, 0, r=.02); o = chamfer([(.62, -.92), (.62, .92), (-.62, .92), (-.62, -.92)], .14); p.loft([[(a, v, b) for a, b in o] for v in (1.2, 2.55)]+[[(a*.9, 2.68, b*.93) for a, b in o]], 'grey'); [p.tube([(a, v, b) for a, b in o], .025, 5, 'grey', closed=True) for v in (1.24, 2.5)]
        for q in (1, -1): p.box(.5, .4, .3, q*.32 if 0 else 0, 2.0, q*.95, .03, 'grey') if q > 0 else None; p.lathe([(.16, 0), (.16, .36), (.2, .4), (.2, .52), (0, .54)], q*.6, 1.95, .35, 'x' if q > 0 else '-x', 14, 'grey')
        p.cube(.36, .18, .03, 0, 2.0, 1.12, 'glass'); p.push(RY(pi)); p.door(0, 1.24, .92, 'z+', .56, 1.15); p.pop()


def galleries(out):
    N = P('Navigating_Bridge'); out.append(N); deck_plate(N, M(W2), P2, .13); f = W2[4:]; full = f+[(-x, z) for x, z in reversed(f)]; screen(N, full, P2-.13, P2+1.5, every=.8, deflect=True); lines_on(N, [(-3.1, 14.56), (3.1, 14.56)], P2, every=1.3)
    for sg in (1, -1):
        lines_on(N, side([(x-.06, z) for x, z in W2[2:5]], sg), P2, every=1.3); c = (5.55, 15.0); o = ring_of(sg*c[0], c[1], 1.6, n=30); deck_plate(N, o, P2+.02, .1); r = [(sg*(c[0]+1.55*math.sin(a)), c[1]-1.55*math.cos(a)) for a in [lerp(-.75, pi+.55, i/18) for i in range(19)]]; lines_on(N, r, P2+.02, every=1.1); box_dir(N, sg*c[0], P2+.02, c[1], sg*pi/2)
        for a in (0, 1.2, 2.4, 3.6, 4.8): N.rod((sg*4.45, 14.2, 15.9), (sg*(c[0]+1.3*math.sin(a)), P2-.08, c[1]+1.3*math.cos(a)), .055, 6, 'grey')
        [knee(N, (sg*2.8, z), (sg*(x-.1), z), P2-.13, .95, .05) for z, x in ((24.6, 5.4), (25.8, 5.4))]
        pelorus(N, sg*4.85, P2, 25.2); lookout(N, sg*3.5, P2, 26.3, sg*.8); voice(N, sg*2.2, P2, 27.6); signal12(N, sg*4.0, P2, 22.9, sg*pi/2, 1.35); stair(N, (sg*3.7, P2, 22.4), (sg*3.7, P3, 20.2), .58); hung = T(sg*4.62, P2+.62, 20.8) @ RY(sg*pi/2); N.push(hung); buoy(N); N.pop(); flagbag(N, sg*3.4, P2, 16.9, 1.5)
    # her pilothouse, its windows round the front of it
    q = [(2.8, 17.4), (2.8, 25.95), (.5, 29.1)]; N.prism(M(q), P2-.02, P3-.12, 'grey', bottom=False, top=False); W = Wall(N, [(2.8, 17.5), (2.8, 23.2)], P2, P3-.16); W.door(W.z(18.6), W.z(22.6)); W.fill(374, ('jbox', 'hose', 'stow', 'pipes'), .3, .95); W.ports(1.75, 1.4); W.plates(1.3); W = Wall(N, q[1:], P2, P2+1.5); W.fill(375, ('stow',), .3, .7); W.plates(1.1)
    g = [(2.82, 23.6), (2.82, 25.96), (.51, 29.13)]
    for sg in (1, -1): framed(N, Line(side(g, sg)) if sg > 0 else Line([(-x, z) for x, z in reversed(g)]), P2+1.62, .82, .64, mull=.1, visor=.16, wipe=2)
    framed(N, Line([(.51, 29.13), (-.51, 29.13)]), P2+1.62, .82, .5, mull=.1, visor=.16, wipe=2); N.push(T(0, 0, 17.4) @ RY(pi)); [(N.push(T(x, P2+.12, 0)), N.door(0, 0, 0, 'z+', .72, 1.6), N.pop()) for x in (-1.5, 1.5)]; N.port(0, 19.4, 0, 'z+', .17); N.pop()
    # the upper bridge
    deck_plate(N, M(W3), P3, .13); f = W3[4:]; full = f+[(-x, z) for x, z in reversed(f)]; screen(N, full, P3-.13, P3+1.4, every=.8, deflect=True); lines_on(N, [(-1.8, 16.76), (1.8, 16.76)], P3, every=1.3)
    for sg in (1, -1):
        lines_on(N, side([(x-.06, z) for x, z in W3[:4]], sg), P3, every=1.2); [knee(N, (sg*2.8, z), (sg*(x-.1), z), P3-.13, .9, .05) for z, x in ((18.2, 4.8), (20.2, 4.8), (22.4, 5.3), (24.0, 4.2))]; mk51(N, sg*4.4, P3, 22.8, -sg*1.2); lookout(N, sg*3.2, P3, 24.7, sg*.9); lookout(N, sg*2.1, P3, 26.3, sg*.6); pelorus(N, sg*1.1, P3, 27.8); signal12(N, sg*4.4, P3, 18.6, sg*pi/2, 1.35); stair(N, (sg*3.3, P3, 20.8), (sg*2.75, P4, 19.0), .52)
        [N.rod((sg*4.5, P2, z), (sg*4.5, P3-.13, z), .07, 7, 'grey') for z in (18.4, 21.4)]
    q = [(2.05, 17.7), (2.05, 23.75), (.65, 26.0)]; N.prism(M(q), P3-.02, P4-.1, 'grey', bottom=False, top=False); W = Wall(N, q[:2], P3, P4-.14); W.door(W.z(18.4), h=1.5); W.fill(376, ('jbox', 'hose', 'stow'), .3, .9); W.ports(1.55, 1.3); W.plates(1.2); W = Wall(N, q[1:], P3, P4-.14); W.fill(377, ('stow',), .3, .6); W.plates(1.1)
    for sg in (1, -1): g = q[1:]; framed(N, Line(side([(x+.02, z+.02) for x, z in g], sg)) if sg > 0 else Line([(-x-.02, z+.02) for x, z in reversed(g)]), P3+1.25, .6, .6, mull=.1, visor=.12, wipe=1)


ARC = [(2.25*math.sin(t), 24.6-2.25*math.cos(t)) for t in [lerp(pi*.62, pi*.985, i/9) for i in range(10)]]
W4 = [(2.4, 17.55), (2.4, 18.9), (3.1, 19.7), (3.1, 22.7)]+ARC


def director_deck(out):
    D_ = P('Director_Deck'); out.append(D_); deck_plate(D_, M(W4), P4, .13); full = W4+[(-x, z) for x, z in reversed(W4)]; screen(D_, full, P4-.13, P4+1.2, every=.85); lines_on(D_, [(-2.3, 17.6), (2.3, 17.6)], P4, every=1.1)
    for sg in (1, -1): [knee(D_, (sg*2.05, z), (sg*(x-.1), z), P4-.13, .8, .05) for z, x in ((20.4, 3.05), (22.2, 3.05))]; lookout(D_, sg*2.4, P4, 21.8, sg*pi/2); lookout(D_, sg*2.4, P4, 20.2, sg*pi/2)
    for t in (.7, .85, .99): x, z = 2.2*math.sin(pi*t), 24.6-2.2*math.cos(pi*t); [knee(D_, (sg*.5, 25.2), (sg*x, z), P4-.13, .7, .05) for sg in (1, -1)]
    # her main battery's director under its radar, on a drum
    D_.lathe([(1.3, 0), (1.3, .9), (0, .9)], 0, P4, 24.7, 'y', 36, 'grey'); drum_dir(D_, 0, P4+.88, 24.7, 1.15, 2.1, .3, 0, True); us.radar_mk3(D_, 0, P4+3.35, 24.95, 1.85, .92)
    D_.prism(M([(1.35, 19.2), (1.35, 21.15)]), P4-.02, 27.1, 'grey', bottom=False); W = Wall(D_, [(1.35, 19.25), (1.35, 21.1)], P4, 27.0); W.door(.45); W.fill(378, ('jbox', 'hose'), .3, .8); W.ports(2.9, .9); W.plates(1.0, laps=(25.0,)); D_.push(T(0, 0, 19.2) @ RY(pi)); D_.rungs(.5, P4+.4, 27.2, 0, 'z+', .4, .33, .1); [D_.port(-.5, v, 0, 'z+', .16) for v in (24.4, 26.2)]; D_.pop()


OCT = [(.8, 18.85), (3.65, 20.0), (3.65, 22.35), (.8, 23.5)]


def foretop(out):
    m = P('Foremast'); out.append(m); at = tripod(m, ZF, P1, 30.6, ((4.87, HB, 15.75), (1.1, 31.0, 19.9)), .42, .36, .36)
    for sg in (1, -1):                                                           # the tubs that ride her legs
        for x, z, a in ((2.35, 18.2, 1.9), (1.45, 22.5, .7)): pit(m, sg*x, 26.4, z, sg*a, .78, 1.0, .5); m.rod((sg*(x-.2), 25.2, z), (sg*(1.9 if z < 20 else .3), 25.0, 18.75 if z < 20 else 21.7), .07, 7, 'grey'); m.beam((sg*x, 26.2, z), (sg*(1.8 if z < 20 else .2), 26.2, 18.8 if z < 20 else 21.8), .2, .14, 'grey')
        x, y, z = at(28.4); m.box(.36, .5, .36, sg*(x+.55), 28.6, z, .04, 'grey'); m.beam((sg*x, 28.5, z), (sg*(x+.5), 28.5, z), .08, .08, 'grey'); m.box(.3, .44, .3, sg*.6, 29.4, 22.0, .04, 'grey')
        # the lamp's stage on the leg over her gun deck
        x, y, z = at(12.4); c = (6.05, 17.4); o = ring_of(sg*c[0], c[1], 1.05, n=24); deck_plate(m, o, 12.95, .08, 'dark'); lines_on(m, o+[o[0]], 12.95, h=.95, every=.9); [m.rod((sg*x, 11.2, z-.1), (sg*(c[0]+e), 12.87, c[1]+g), .07, 7, 'grey') for e, g in ((-.5, -.6), (.5, .4), (-.6, .5))]; LAMPS.append((sg*c[0], 12.97, c[1], sg))
    o = [(1.5, 19.2), (1.5, 22.6)]; deck_plate(m, M(o), 27.9, .08, 'dark'); lines_on(m, M(o)+[M(o)[0]], 27.9, h=1.0, every=1.0)
    # the spotting top: two storeys of windows between broad bands of plate, an open lookout's gallery under a canopy over them
    p = P('Foretop'); out.append(p); R = lambda k: [(x*k, ZF-.5+(z-ZF+.5)*k) for x, z in M(OCT)]; c = lambda o: o+[o[0]]; lo = R(1.0); hi = R(.93)
    p.loft([[(x*k, y, 21.2+(z-21.2)*k) for x, z in lo] for k, y in ((.5, 30.2), (.98, 30.72))], 'grey', caps=False); deck_plate(p, lo, 30.8, .1)
    for y0, y1, o in ((30.7, 32.0, lo), (33.05, 34.35, lo)): p.wall(c(o), y0, y1, .05); [p.tube([(x, v, z) for x, z in o], .045, 5, 'grey', closed=True) for v in (y0+.02, y1)]; [p.beam((x*1.005, y0, z), (x*1.005, y1, z), .09, .09, 'grey') for x, z in o]
    L1 = Line(c(lo)); n = int(L1.L/.95)
    for i in range(n): x, z = L1.at(L1.L*(i+.5)/n); p.rod((x*.99, 31.9, z), (x*.99, 33.15, z), .05, 6, 'grey')
    deck_plate(p, lo, 33.15, .1); framed(p, Line(c(hi)), 34.4, .72, .62, mull=.08, visor=.16, wipe=0); p.wall(c(hi), 35.12, 35.85, .05); p.wall(c(hi), 34.2, 34.42, .05); deck_plate(p, R(.98), 35.9, .1); k = R(.72); p.wall(c(k), 35.9, 36.55, .045); p.tube([(x, 36.55, z) for x, z in k], .035, 5, 'grey', closed=True); L2 = Line(c(k)); n = 14
    for i in range(n): x, z = L2.at(L2.L*(i+.5)/n); p.rod((x, 36.5, z), (x, 37.4, z), .04, 6, 'grey')
    p.loft([[(x, y, 21.2+(z-21.2)*q) if 0 else (x*q, y, 21.2+(z-21.2)*q) for x, z in R(.8)] for q, y in ((1, 37.38), (1, 37.46), (.3, 37.8))], 'grey'); lines_on(p, c([(x*.98, z) for x, z in R(.98)]), 35.9, h=.9, every=1.3); p.prism(M([(1.5, 19.6), (1.5, 22.6)]), 30.8, 34.2, 'dark') if 0 else p.lathe([(.8, 30.8), (.8, 35.9)], 0, 0, 21.4, 'y', 20, 'grey')
    for x, z in ((1.9, 22.6), (-1.9, 22.6), (2.6, 21), (-2.6, 21)): p.box(.4, .8, .36, x, 31.2, z, .04, 'grey'); p.cube(.24, .16, .06, x, 31.72, z+.1, 'glass')
    p.rungs(0, 30.9, 35.8, 18.86, 'z-', .4, .34, .1); pole(m, (0, 33.4, 18.3), (0, 40.4, 18.3), table([(33, .16), (41, .09)])); [m.beam((0, v, 18.3), (0, v, 19.0), .2, .14, 'grey') for v in (33.6, 35.6)]; m.rungs(0, 36.2, 40.0, 18.2, 'z-', .34, .34, .09); radar_sg(m, 0, 40.4, 18.3, 0); crosstree(m, 38.6, 18.3, -1.0, 1.0, .7, 1.2)
    yard(m, 33.0, 18.1, 8.6); m.beam((-2.4, 33.0, 18.15), (2.4, 33.0, 18.15), .16, .2, 'grey'); [m.beam((sg*1.6, 33.0, 18.1), (sg*1.6, 33.0, 19.4), .1, .14, 'grey') for sg in (1, -1)]; [m.rod((sg*7.8, 33.0, 18.1), (sg*3.4, 32.0, 20.0), .05, 6, 'grey') for sg in (1, -1)]; m.rod((0, 37.7, 21.2), (0, 38.3, 21.2), .06, 7, 'grey'); usn_late_dish(m, 0, 38.4, 21.3)
    m.lathe([(.05, 0), (.1, -.05), (.15, -.3), (.22, -.42), (.2, -.42)], 0, 25.4, 18.8, 'y', 16, 'brass')


def usn_late_dish(p, x, y, z):
    from usn_late import dish
    dish(p, x, y, z, .55, 0.0, .1)


# ---- her funnel ---------------------------------------------------------------------------------------------------------------------------------------------------------------------
ZC = 5.2


def funnel(out):
    p = P('Funnel'); out.append(p); a = [(2.6, 2.45), (2.6, 7.85), (-2.6, 7.85), (-2.6, 2.45)]; p.loft([[(x, y, z) for x, z in a] for y in (HB-.02, 11.6)]+[[(x*.8, 12.5, ZC+(z-ZC)*.8) for x, z in a]], 'grey'); p.tube([(x, 11.6, z) for x, z in a], .05, 5, 'grey', closed=True); W = Wall(p, [(2.6, 2.5), (2.6, 3.3)], HB, 11.6)
    p.push(T(0, 10.6, 7.85)); louvre(p, 3.2, 1.4, 7); p.pop(); p.push(T(0, 10.6, 2.45) @ RY(pi)); louvre(p, 3.2, 1.4, 7); p.pop()
    round_funnel(p, ZC, 2.0, 2.0, 12.0, 21.5, 0, (.15, .3), 0, pipes_=((pi+.35, .26, .7), (pi, .26, .8), (pi-.35, .26, .7), (pi-.8, .16, .2)), ladder='z+', whips=False, every=1.2); [p.tube([(1.9*math.sin(b)*t, 22.75-.6*t**2, ZC+1.9*math.cos(b)*t) for t in (0, .4, .75, 1.05)], .035, 5, 'grey') for b in [2*pi*i/8 for i in range(8)]]
    g = ring_of(0, ZC, 2.75, n=36); i_ = g; deck_plate(p, g, 21.1, .07, 'dark') if 0 else None
    for v in (15.4, 18.6): p.tube([(2.035*math.sin(b), v, ZC+2.035*math.cos(b)) for b in [2*pi*i/36 for i in range(36)]], .05, 6, 'grey', closed=True)
    o = [(.5, ZC+2.0), (1.6, ZC+2.1), (1.7, ZC+3.0), (1.2, ZC+3.4)]; deck_plate(p, M(o), 20.2, .07, 'dark'); lines_on(p, M(o)[1:-1], 20.2, h=.95, every=1.0); [p.rod((sg*1.4, 20.13, ZC+3.1), (sg*1.0, 18.9, ZC+1.8), .06, 6, 'grey') for sg in (1, -1)]; pole(p, (0, 20.2, ZC+2.75), (0, 25.2, ZC+2.75), table([(20, .12), (26, .06)])); [p.lathe([(.1, 0), (.24, .1), (.24, .2), (.1, .3)], 0, v, ZC+2.75, 'y', 14, 'grey') for v in (22.4, 23.4, 24.4)]; [p.lathe([(.09, 0), (.09, .3), (.16, .5), (.16, .55), (0, .55)], sg*.8, 20.2, ZC+2.6, 'y', 14, 'brass') for sg in (1, -1)]
    [whip9(p, sg*1.5, 21.6, ZC-1.6, 5.4) for sg in (1, -1)]


# ---- the after control tower -----------------------------------------------------------------------------------------------------------------------------------------------------------
def control_tower(out):
    B = P('After_Control'); out.append(B); zc = -2.95; r4 = [(1.95, -4.9), (1.95, -1.0), (-1.95, -1.0), (-1.95, -4.9)]
    # its four legs, plated between into arches
    for x, z in r4: B.prism([(x*.99, z), (x*.99-math.copysign(.62, x), z), (x*.99-math.copysign(.62, x), z+(.6 if z < zc else -.6)), (x*.99, z+(.6 if z < zc else -.6))], HB-.02, 12.62, 'grey')
    for k in range(4):
        w = 1.93 if k % 2 == 0 else 1.95
        with B.at(T(0, 0, zc) @ RY(k*pi/2)): 
            o = [(-w, 12.6), (w, 12.6), (w, 11.0), (w-.5, 11.3), (w-1.0, 12.0), (-w+1.0, 12.0), (-w+.5, 11.3), (-w, 11.0)]; d = 1.985; B.add([(x, y, d+e) for e in (0, -.08) for x, y in o], [tuple(range(8))[::-1], tuple(range(8, 16))]+[(i, (i+1) % 8, (i+1) % 8+8, i+8) for i in range(8)], 'grey')
    B.prism([(.8, -3.75), (.8, -2.15), (-.8, -2.15), (-.8, -3.75)], HB-.02, 12.7, 'grey', bottom=False); B.push(T(0, HB+.12, -3.75) @ RY(pi)); B.door(0, 0, 0, 'z+', .7, 1.6); B.pop(); oc = [(1.15, -5.0), (3.65, -3.95), (3.65, -1.85), (1.15, -.85), (-1.15, -.85), (-3.65, -1.85), (-3.65, -3.95), (-1.15, -5.0)]; b0 = [(1.95, -4.93), (1.97, -4.0), (1.97, -1.9), (1.95, -.97), (-1.95, -.97), (-1.97, -1.9), (-1.97, -4.0), (-1.95, -4.93)]; cl = lambda o: o+[o[0]]
    B.loft([[(x, 12.55, z) for x, z in b0], [(lerp(a, c, .5), 14.1, lerp(b, d, .5)) for (a, b), (c, d) in zip(b0, oc)], [(x, 15.1, z) for x, z in oc], [(x, 16.0, z) for x, z in oc]], 'grey', caps=False); deck_plate(B, oc, 15.1, .08); [B.tube([(x*1.002, v, z) for x, z in oc], .035, 5, 'grey', closed=True) for v in (15.1, 16.0)]; B.tube([(x, 12.58, z) for x, z in b0], .05, 5, 'grey', closed=True)
    framed(B, Line(cl(oc)), 16.02, .95, .6, mull=.1, visor=.16, wipe=1); o2 = [(x*1.05, zc+(z-zc)*1.05) for x, z in oc]; deck_plate(B, o2, 17.2, .16); lines_on(B, cl([(x*.98, z) for x, z in o2]), 17.2, h=.95, every=1.2)
    r = 1.78; B.wall(ring_of(0, zc, r, 0, 2*pi, 40), 17.2, 18.75, .05, closed=True); [B.tube([(r*math.sin(a), v, zc+r*math.cos(a)) for a in [2*pi*i/36 for i in range(36)]], .035, 5, 'grey', closed=True) for v in (17.26, 18.75)]; [B.beam(((r+.02)*math.sin(a), 17.2, zc+(r+.02)*math.cos(a)), ((r+.02)*math.sin(a), 18.75, zc+(r+.02)*math.cos(a)), .07, .07, 'grey') for a in [2*pi*(i+.5)/12 for i in range(12)]]; rg = ring_of(0, zc, r, 0, 2*pi, 24); framed(B, Line(rg if rg[0] == rg[-1] else rg+[rg[0]]), 18.77, .85, .55, mull=.07, visor=.0, wipe=0)
    B.lathe([(r+.22, 0), (r+.22, .1), (.4, .55), (0, .6)], 0, 19.66, zc, 'y', 36, 'grey'); B.lathe([(.16, 0), (.12, .5), (0, .5)], 0, 20.2, zc, 'y', 14, 'grey'); us.radar_mk3(B, 0, 20.75, zc-.1, 3.0, .85)
    for sg in (1, -1):
        B.push(T(sg*3.66, 15.2, -2.9) @ RY(sg*pi/2)); B.box(1.9, .5, .42, 0, .0, .2, .06, 'grey'); [B.box(.05, .56, .48, x, 0, .2, .01, 'grey') for x in (-.6, 0, .6)]; B.pop(); [B.beam((sg*2.0, 12.7, z), (sg*3.6, 15.0, z), .1, .14, 'grey') for z in (-3.9, -1.9)]; B.push(T(sg*2.75, 14.0, -2.9) @ RY(sg*pi/2) @ RX(.6 if 0 else .0)); B.pop()
        B.rod((sg*1.9, HB+.2, -4.8), (sg*-1.9 if 0 else sg*1.9, 12.0, -1.1), .03, 5, 'grey')
    B.push(T(0, 0, -4.98) @ RY(pi)); B.rungs(1.4, HB+.4, 12.6, -.05, 'z+', .42, .33, .12); B.rungs(.6, 12.7, 16.0, .0, 'z+', .42, .33, .12); B.pop()


# ---- the cranes that handle her boats ---------------------------------------------------------------------------------------------------------------------------------------------------------
def bent_crane(p, sg, x, z, y0, yaw=pi):
    """A boat crane on a post: the winches on a round stage about it, a deep plated arm up and out to a knee, a long light arm on from there with a walk along it, two struts back to the post, a director's tub on its head."""
    X = sg*x; p.lathe([(.95, 0), (.95, .12), (.66, .45), (.64, 5.0), (.64, 9.5), (.72, 9.6), (.72, 9.9), (.58, 10.1), (.56, 10.8), (1.12, 11.5), (1.18, 11.6), (1.18, 11.7), (0, 11.7)], X, y0, z, 'y', 30, 'grey'); yt = y0+11.7; screen(p, ring_of(X, z, 1.18, .3, 2*pi-.3, 26), yt-.1, yt+1.1, every=1.0, plates=False); mk51(p, X, yt, z, -sg*1.4); [p.beam((X+.62*math.sin(a), yt-1.7, z+.62*math.cos(a)), (X+1.12*math.sin(a), yt-.2, z+1.12*math.cos(a)), .06, .06, 'grey') for a in [2*pi*i/8 for i in range(8)]]
    v = 11.6; o = ring_of(X, z, 1.7, n=30); deck_plate(p, o, v, .1, 'dark'); o2 = ring_of(X, z, 1.5, n=30); deck_plate(p, o2, v+1.5, .07, 'dark'); lines_on(p, o2+[o2[0]], v+1.5, h=.9, every=1.0); [p.rod((X+1.45*math.sin(a), v, z+1.45*math.cos(a)), (X+1.45*math.sin(a), v+1.45, z+1.45*math.cos(a)), .05, 6, 'grey') for a in [2*pi*i/8 for i in range(8)]]; [(p.push(T(X, v-.1, z) @ RY(a)), web(p, [(.62, -1.0), (.62, 0), (1.62, 0), (1.62, -.08)], .05), p.pop()) for a in [2*pi*i/8 for i in range(8)]]
    p.push(T(X, 0, z) @ RY(yaw+pi)); p.rungs(0, y0+.5, v-1.0, .64, 'z+', .42, .34, .12); p.rungs(0, v+1.8, yt+.9, .7, 'z+', .38, .34, .1); p.pop()
    with p.at(T(X, 0, z) @ RY(yaw)):
        for q, s_ in ((.75, 1), (-.75, 1)): p.cyl(.34, .8, q, v+.55, .9, 'x', 20, .03, 'grey'); [p.cyl(.46, .05, q+e, v+.55, .9, 'x', 20, .01, 'dark') for e in (-.42, .42)]
        p.box(.9, .9, .8, 0, v+.5, -1.0, .06, 'grey'); p.box(1.3, 1.3, 1.0, .0, v+1.5+.66, 1.35, .05, 'grey'); p.cube(.8, .4, .03, 0, v+2.4, 1.86, 'glass')
        a, k, e = (1.5, 12.0), (7.6, 16.9), (17.8, 18.3)
        for q in (.42, -.42):                                                    # the lower arm: two deep side plates
            p.add([(q+d, y, z_) for d in (-.04, .04) for z_, y in ((1.2, 11.75), (1.9, 11.7), (8.2, 16.4), (8.3, 17.3), (6.9, 17.35), (1.3, 12.9))], [(0, 1, 2, 3, 4, 5)[::-1], (6, 7, 8, 9, 10, 11)]+[(i, (i+1) % 6, (i+1) % 6+6, i+6) for i in range(6)], 'grey'); [p.tube([(q, y0_, z0_), (q, y1_, z1_)], .055, 6, 'grey') for z0_, y0_, z1_, y1_ in ((1.9, 11.7, 8.2, 16.4), (1.3, 12.9, 6.9, 17.35))]
        for t in (.1, .3, .5, .7, .9): p.beam((-.42, lerp(12.4, 16.9, t), lerp(1.6, 7.5, t)), (.42, lerp(12.4, 16.9, t), lerp(1.6, 7.5, t)), .12, .12, 'grey')
        g = [(7.2, 16.75, 17.35), (18.0, 18.15, 18.4)]
        for q in (.26, -.26): p.add([(q+d, y, z_) for d in (-.03, .03) for z_, y in ((7.2, 16.75), (18.0, 18.15), (18.0, 18.45), (7.2, 17.4))], [(0, 1, 2, 3)[::-1], (4, 5, 6, 7)]+[(i, (i+1) % 4, (i+1) % 4+4, i+4) for i in range(4)], 'grey')
        [p.beam((-.26, lerp(17.1, 18.3, t), lerp(7.4, 17.9, t)), (.26, lerp(17.1, 18.3, t), lerp(7.4, 17.9, t)), .08, .3, 'grey') for t in [i/11 for i in range(12)]]; [p.rod(((-1)**i*.26, lerp(17.35, 18.4, i/11), lerp(7.4, 17.9, i/11)), ((-1)**(i+1)*.26, lerp(17.35, 18.4, (i+1)/11), lerp(7.4, 17.9, (i+1)/11)), .03, 5, 'grey') for i in range(11)]
        for q in (.5, -.5): p.beam((q, yt-2.2, .4), (q*.7, 17.35, 7.2), .12, .2, 'grey'); p.rod((q, yt-2.2, 1.6), (q*.7, 15.2, 5.4), .04, 5, 'grey')
        lines_on(p, [(.3, 9.0), (.3, 17.6)], lambda x_, z_: lerp(17.55, 18.45, (z_-9)/9), h=.9, wires=1, every=1.6); p.cyl(.3, .5, 0, 18.7, 16.0, 'z', 16, .02, 'grey') if 0 else None; [p.lathe([(.3, -.12), (.3, .12)], 0, y, z_, 'x', 18, 'dark') for y, z_ in ((18.15, 17.9), (17.1, 7.8))]
        for z_, y, l in ((18.05, 18.0, 1.5), (7.9, 16.6, 1.6)): p.rod((.05, y, z_), (.05, y-l, z_), .02, 4, 'rail'); p.rod((-.05, y, z_), (-.05, y-l, z_), .02, 4, 'rail'); p.box(.26, .5, .3, 0, y-l-.2, z_, .05, 'dark'); p.tube([(0, y-l-.42, z_), (0, y-l-.66, z_), (0, y-l-.78, z_+.13), (0, y-l-.66, z_+.28)], .05, 6, 'dark')
        p.rod((.1, 17.8, 1.0), (.1, 17.5, 7.0), .018, 4, 'rail'); p.rod((-.1, v+.9, 1.0), (-.1, 16.9, 7.6), .018, 4, 'rail')


def cranes(out):
    A = P('Cranes'); out.append(A)
    for sg in (1, -1):
        bent_crane(A, sg, 9.5, 5.2 if 0 else 4.3, MD(9.5, 4.3)-.03, pi-sg*.0)
        x, z = 11.3, -1.2; chocks(A, sg*x, MD(x, z), z, 6.0, 1.8, .9, 0, .5); open_boat(A, sg*x, MD(x, z)+.5, z, 7.2, 1.9, .95, 0)
        # the small house on her deck abaft the crane, a sight's tub on it
        x0, x1, z0, z1, h = 7.6, 9.6, -3.9, -.3, 9.3; v = MD(9, -2); A.prism(side([(x0, z0), (x1, z0), (x1, z1), (x0, z1)], sg), v-.06, h, 'grey', bottom=False); (lambda W: (W.door(.3), W.fill(381, ('hose', 'jbox', 'stow'), .3, .9), W.ports(2.0, 1.5), W.plates(1.1)))(Wall(A, [(x1, z0+.05), (x1, z1-.05)], v, h-.03)) if sg > 0 else None; pit(A, sg*8.7, h+.25, -2.9, sg*1.5, 1.1, 1.15, .25); floats(A, sg*8.6, h+.02, -1.1, pi/2, 3, 1.2, 1.9)


# ---- her after deck -------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def after_deck(out):
    F = P('After_Deck'); out.append(F); SH.barbette(F, TT[2][0], TT[2][1], 4.6, 4.72); SH.barbette(F, TT[3][0], TT[3][1], 4.6, 4.72); SH.barbette(F, TT[4][0], TT[4][1], 4.6, 4.72)
    for sg in (1, -1):
        x, z, v, a, r = QD[3]; quad_pit(F, sg*x, z, v, r, (-pi/2+.3, D(46)), base=v-.8, n=8)
        for i in (3, 4):
            x, z, v, a = TH[i]; r = 2.45; o = [(x+r*math.sin(t), z+r*math.cos(t)) for t in [lerp(pi*1.55, -pi*.55, k/26) for k in range(27)]]; o = [(min(p, ME(q)-.22), q) for p, q in o]; low_screen(F, side(o, sg), MD, 1.2, 1.1, .3); F.lathe([(1.15, -.02), (1.15, .05), (0, .05)], sg*x, v, z, 'y', 36, 'grey'); [ready_box(F, sg*(x-1.75), v, z+e, .95, .85, .5, sg*pi/2) for e in (-.6, .6)]
        # the light guns along her side behind their screens
        def pocket(gs, w=1.35, f=1.35): return [(gs[0][0]-.5, gs[0][1]-f-.25)]+[(gs[0][0]+w*math.sin(t), gs[0][1]-f*math.cos(t)-.0) for t in (.5, .9, 1.3)]+[(g[0]+w, g[1]+e) for g in gs for e in (-.5, .5)]+[(gs[-1][0]+w*math.sin(t), gs[-1][1]+f*math.cos(t)) for t in (1.3, .9, .5)]+[(gs[-1][0]-.5, gs[-1][1]+f+.25)]
        for gs in ([OE[3], OE[2]], [OE[6], OE[5], OE[4]]): o = pocket(gs); o = [(min(p, ME(q)-.3), q) for p, q in o]; low_screen(F, side(o, sg), MD, 1.2, 1.1, .35); [oerlikon_seat(F, sg*x, v, z) for x, z, v, _ in gs]; [ready_box(F, sg*(ME((a_[1]+b_[1])/2)-1.0 if 0 else min(a_[0]+.7, 11.6)), a_[2], (a_[1]+b_[1])/2, .9, .85, .45, sg*pi/2) for a_, b_ in zip(gs, gs[1:])]
        # the house with two light guns on it beside her after tower
        x0, x1, z0, z1, h = 3.95, 6.6, -41.0, -36.4, 8.5; v = MD(5, -39); A = F; A.prism(side([(x0, z0), (x1, z0), (x1, z1), (x0, z1)], sg), v-.06, h-.1, 'grey', bottom=False, top=False); (lambda W: (W.door(.3), W.fill(382, ('hose', 'jbox', 'stow', 'duct'), .3, .95), W.ports(1.75, 1.5), W.plates(1.1)))(Wall(A, [(x1, z0+.05), (x1, z1-.05)], v, h-.13)) if sg > 0 else None; o = capsule((5.45, -37.3), (5.45, -39.9), 1.65); deck_plate(A, side(o[::-1], sg), h, .12); g = o[:]; screen(A, side(g+g[:1], sg), h-.12, h+1.2, every=.9); [oerlikon_seat(A, sg*x, h, z) for x, z in ((5.45, -37.4), (5.45, -39.8))]; ready_box(A, sg*4.5, h, -38.6, 1.0, .8, .4, sg*pi/2); A.push(T(sg*5.2, 0, z1)); A.rungs(0, v+.4, h+1.2, 0, 'z+', .42, .33, .12); A.pop()
        F.box(1.5, 1.5, 2.6, sg*4.6, MD(4, -29)+.72, -29.0, .05, 'grey'); F.box(1.6, .08, 2.7, sg*4.6, MD(4, -29)+1.48, -29.0, .02, 'grey'); F.push(T(sg*5.35, MD(4, -29)+.8, -29.0) @ RY(sg*pi/2)); louvre(F, 1.8, .9, 6); F.pop(); vent_goose(F, sg*2.7, MD(3, -31), -31.0, 1.5, .24, 0); vent_goose(F, sg*7.2, MD(7, -30.8), -30.8, 1.3, .2, 0)
        spar = [(ME(z)-.35, z) for z in (-20.0, -33.0)]; F.tube([(sg*spar[0][0], MD(12, -20)+.35, -20), (sg*spar[1][0], MD(12, -33)+.35, -33)], .11, 9, 'wood') if 0 else None
        x, z = 7.7, -14.5; mushroom(F, sg*x, MD(x, z), z, 1.0, 1.7); mushroom(F, sg*7.3, MD(7, -21.8), -23.0, .95, 1.6); mushroom(F, sg*8.2, MD(8, -18), -18.6, .6, 1.2)
    SH.put(F, vents=((8.6, -34.0, .5, 1.2), (6.6, -26.2, .42, 1.0), (7.9, -42.4, .5, 1.2)), hatches=((5.2, -14.0, 1.1, 1.6), (6.2, -25.0, 1.1, 1.5), (7.4, -44.6, 1.0, 1.4), (7.8, -31.8 if 0 else -39.4, 1.0, 1.3)), mid=((-26.6, 1.6, 1.8), (-30.2, 1.4, 2.2)), hoses=((8.2, -26.8), (7.6, -48.6)), reels=((6.0, -27.4), (8.4, -41.0 if 0 else -31.0)), lockers=((6.0, -33.0, 1.6), (3.0, -27.6, 1.2)))


# ---- her after tower --------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def after_tower(out):
    B = P('After_Tower'); out.append(B); d = MD(0, -36)
    for sg in (1, -1): B.loft([[(sg*(lerp(3.0, 2.0, t)+a), lerp(d-.05, A1-.05, t), lerp(-34.5, -36.0, t)+b) for a, b in ((-.25, -.45), (.25, -.45), (.25, .45), (-.25, .45))][::sg] for t in (0, .33, .66, 1)], 'grey'); B.lathe([(.6, 0), (.6, .1), (.4, .1)], sg*3.0, d, -34.5, 'y', 18, 'grey')
    B.prism(M([(.55, -38.6), (.55, -37.5)]), d-.05, A1-.05, 'grey'); B.beam((-2.4, 9.3, -35.3), (2.4, 9.3, -35.3), .2, .3, 'grey'); [B.rod((sg*2.6, 8.6, -35.2), (0, 9.4, -37.6), .08, 7, 'grey') for sg in (1, -1)]; B.rungs(0, d+.4, A1, -38.6, 'z-', .42, .33, .12)
    t0 = [(2.0, -38.35), (2.7, -35.75)]; t1 = [(1.1, -38.25), (1.75, -35.9)]; B.loft([[(x, A1-.1, z) for x, z in M(t0)], [(x, A3-.1, z) for x, z in M(t1)]], 'grey', caps=False)
    # the lamps' stage
    o = [(.4, -38.4), (5.2, -38.35)]+[(5.0+1.4*math.sin(t), -36.95-1.4*math.cos(t)) for t in [pi/2*i/6 for i in range(1, 7)]]+[(6.4, -35.4)]+[(5.0+1.4*math.cos(t), -35.4+1.4*math.sin(t)) for t in [pi/2*i/6 for i in range(1, 7)]]+[(3.0, -34.0), (2.0, -34.7)]; deck_plate(B, M(o), A1, .12); s = o[1:]
    for sg in (1, -1):
        screen(B, side(s, sg), A1-.12, A1+1.15, every=.95); LAMPS.append((sg*4.9, A1+.02, -35.4, sg)); [knee(B, (sg*2.3, z), (sg*5.4, z), A1-.12, 1.6, .06) for z in (-37.6, -35.6)]; mk51(B, sg*5.2, A1, -37.3, -sg*1.6); ready_box(B, sg*3.3, A1, -37.9, 1.0, .85, .45, 0)
        with B.at(T(sg*2.36, 0, -37.05) @ RY(sg*(pi/2+.25))): B.push(T(.0, A1+.12, .02)); B.door(0, 0, 0, 'z+', .68, 1.55); B.pop()
    # the walk, the light guns' deck, the director's
    o = [(.6, -39.3), (2.6, -39.1), (2.9, -36.6), (2.9, -34.4), (.6, -34.1)]; deck_plate(B, M(o), A2, .1); [lines_on(B, side([(x-.05, z) for x, z in o[1:4]], sg), A2, every=1.0) for sg in (1, -1)]; lines_on(B, [(-2.55, -39.1), (2.55, -39.1)], A2, every=1.1); lines_on(B, [(2.8, -34.4), (-2.8, -34.4)], A2, every=1.1)
    o = chamfer([(2.6, -41.65), (3.3, -40.9), (4.9, -36.2), (4.7, -34.2)], .5); o = [(.3, -41.7)]+o+[(.3, -34.1)]; deck_plate(B, M(o), A3, .13); s = o[1:-1]; full = s+[(-x, z) for x, z in reversed(s)]; screen(B, full, A3-.13, A3+1.15, every=.95); screen(B, [(-s[0][0], s[0][1]), (s[0][0], s[0][1])], A3-.13, A3+1.15, every=.95)
    for sg in (1, -1):
        for i in (7, 8): x, z, v, _ = OE[i]; oerlikon_seat(B, sg*x, v, z)
        ready_box(B, sg*2.85, A3, -38.7, 1.2, .85, .45, sg*1.8); ready_box(B, sg*1.2, A3, -34.7, 1.1, .85, .45, 0); [knee(B, (sg*1.4, z), (sg*(x-.2), z), A3-.13, 1.3, .06) for z, x in ((-39.4, 3.6), (-37.6, 4.3), (-35.6, 4.7))]; stair(B, (sg*2.2, A2, -38.6), (sg*2.2, A3, -36.8), .5) if 0 else None
    n = 36; B.lathe([(1.65, A3), (1.65, A4)], 0, 0, -37.0, 'y', n, 'grey'); B.push(T(0, 0, -37.0) @ RY(.9)); B.door(0, A3+.12, 1.65, 'z+', .66, 1.55); B.pop(); [(B.push(T(0, 0, -37.0) @ RY(a)), B.port(0, A3+1.7, 1.65, 'z+', .16), B.pop()) for a in (-.7, 2.2, 3.9)]; B.push(T(0, 0, -37.0) @ RY(-1.6)); B.rungs(0, A3+.4, A4+1.2, 1.65, 'z+', .4, .33, .11); B.push(T(.8, A3+1.0, 1.6)); hoserack(B); B.pop(); B.pop()
    o = chamfer([(2.1, -39.75), (2.15, -36.4), (1.3, -34.6)], .4); o = [(.3, -39.8)]+o+[(.3, -34.55)]; deck_plate(B, M(o), A4, .12); s = o[1:-1]; full = s+[(-x, z) for x, z in reversed(s)]; screen(B, full, A4-.12, A4+1.15, every=.85); screen(B, [(-s[0][0], s[0][1]), (s[0][0], s[0][1])], A4-.12, A4+1.15, every=.85); drum_dir(B, 0, A4, -37.0, 1.12, 2.7, .9, pi, True); us.radar_mk3(B, 0, A4+3.0, -37.2, 1.5, .8); [lookout(B, sg*1.5, A4, -38.9, sg*2.2) for sg in (1, -1)]
    # the pole before it, the sets on its head
    m = P('Mainmast'); out.append(m); pole_mast(m, A1, ZM, 25.0, .26, .2, foot=True, rungs='z+'); [m.beam((0, v, ZM), (0, v, -34.6), .2, .2, 'grey') for v in (15.0-.3, A3-.3, A4-.2)]; o = [(.6, -36.0), (1.15, -35.3), (1.15, -33.6), (.6, -30.6)]; deck_plate(m, M(o), 25.05, .08, 'dark'); lines_on(m, M(o)+[M(o)[0]], 25.05, h=.9, every=1.0)
    for z1 in (-35.4, -31.6): [m.rod((0, 23.0, ZM), (q*.8, 24.95, z1), .06, 7, 'grey') for q in (1, -1)]
    us.radar_sk(m, 0, 25.6, -35.0, 5.0); pole(m, (0, 25.0, -31.3), (0, 33.6, -31.3), table([(25, .12), (34, .06)])); radar_sg(m, 0, 33.6, -31.3, 0); m.rungs(0, 25.4, 33.2, -31.22, 'z+', .34, .34, .09); yard(m, 23.2, ZM+.24, 4.6)


# ---- her quarterdeck ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def quarterdeck(out):
    F = P('Quarterdeck'); out.append(F); z = TT[3][0]; skirted(F, z, 4.61, 7.6, (stow, hoserack, spares_, pipes)); [F.tube([(4.62*math.sin(a), v, z+4.62*math.cos(a)) for a in [2*pi*i/60 for i in range(60)]], .035, 5, 'grey', closed=True) for v in (7.0, 8.4, 9.5)]
    for sg in (1, -1):
        F.push(T(0, 0, z) @ RY(sg*1.9)); F.rungs(0, 6.0, 9.8, 4.61, 'z+', .42, .33, .12); F.pop(); F.push(T(0, 0, z) @ RY(sg*.9) @ T(0, 8.0, 4.62)); hung_float(F, 1.3, 2.4); F.pop()
        a, b = OE[12][:2], OE[13][:2]; o = capsule(a, b, 1.5); low_screen(F, side(o+o[:1], sg), MD, 1.2, 1.1, .3); [oerlikon_seat(F, sg*OE[i][0], OE[i][2], OE[i][1]) for i in (11, 12, 13, 14, 15)]
        for i in (11, 14, 15): x, z_, v, _ = OE[i]; o = [(x+1.45*math.sin(t), z_+1.45*math.cos(t)) for t in [lerp(pi*1.02, -.1 if i != 11 else .2, k/14) for k in range(15)]]; o = [(min(p, ME(q)-.22), q) for p, q in o]; low_screen(F, side(o, sg), MD, 1.2, 1.1, .3)
        x, z_, v, a, r = QD[4]; quad_pit(F, sg*x, z_, v, r, (-pi/2+(1.35), D(50)), base=v-.75, n=7)
    SH.put(F, vents=((8.4, -52.6, .5, 1.2), (6.9, -54.6, .42, 1.0), (4.2, -66.4, .5, 1.15), (2.0, -74.4, .4, 1.0), (1.4, -82.2, .36, .9)), hatches=((9.8, -53.6, 1.0, 1.4), (2.4, -67.4, 1.1, 1.5), (7.0, -57.2 if 0 else -66.2, 1.0, 1.3)), mid=((-66.8, 1.1, 1.6), (-70.6, 1.2, 1.7), (-74.0, 1.0, 1.3)), hoses=((8.8, -55.4),), reels=((6.4, -56.6 if 0 else -52.4), (3.8, -70.2)), geese=((10.4, -51.0), (6.6, -66.8 if 0 else -67.6)), rafts=((8.6, -50.2, .05, 2),), lockers=((2.6, -64.9, 1.3),))
    SH.rails(F, (-13.8, -84.2)); SH.gear(F, (-30.0, -48.6, -56.6, -75.0, -83.0), (-34.6, -54.0, -67.0, -81.0)); SH.staffs(F, None, -85.6, hs=6.2); o = [(ME(z_)-.12, z_) for z_ in (-84.2, -85.4, -86.2)]; lines_on(F, o+[(-x, z_) for x, z_ in o[::-1]], lambda x, z_: MD(x, z_)-.01, every=1.4)


def rigging(out):
    w = P('Rigging'); out.append(w)
    for q in (-1, 1):
        a, b = (q*7.0, 33.0, 18.1), (q*4.0, 23.2, ZM+.3); wire(w, egg(w, a, b, 2), egg(w, b, a, 2), .8, .012, 12, sec=4); wire(w, egg(w, (q*5.0, 33.0, 18.1), (q*2.4, 23.2, ZM+.3), 2), (q*2.4, 23.2, ZM+.3), .9, .011, 12); wire(w, (q*.3, 33.0, 23.4), (q*.4, 8.6, 81.0), 2.0, .013, 16); stay(w, (q*4.2, A1+.2, -34.6), (q*.15, 24.6, ZM), .014); wire(w, (q*.2, 24.9, -35.8), (q*.2, 8.0, -84.0), 1.6, .012, 14)
        for t in (.45, .6, .75, .9): wire(w, (q*8.6*t, 32.95, 18.1), (q*(3.4+1.5*t), P2+1.0, 17.4), 0, .009)
