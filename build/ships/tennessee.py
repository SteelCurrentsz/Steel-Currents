"""Steel Currents: Naval Battles. USS California (BB-44) as she came back from Puget Sound in 1944 and fought at Saipan, Guam and
the Surigao Strait: twelve 14-inch in four triples, sixteen 5-inch/38 in eight twins, a tower and one funnel in place of
her two basket masts, ten quadruple Bofors round her, a great blister down each side. (Her class id is `tennessee`.)

How her levels, her houses and her guns lie is off the Navy's photographs of her and of her sister in 1943 to 1945 and a
detailed model of her looked at from every side. Metres from the middle of her length (z), her centreline (x, port) and
her waterline (y)."""
from usn_decks import *
from tennessee_lines import L, STATIONS, STERN, f_, ZB
from usn_std import *
import usn_std as ud

SH = Ship(L, f_, None); MD, ME, F_ = SH.MD, SH.ME, SH.F
FD, S1 = 8.0, 11.0                                                              # her forecastle deck at her side; the deck on her houses
P1, P2, P3, P4, P5, P6 = 15.95, 16.8, 18.95, 21.1, 25.9, 32.0                       # her bridge: navigating bridge; the quad before it; the director's deck over it; her tower's gallery; her open bridge; the tower's head
GL, A1, A2, A3 = 13.75, 11.3, 15.4, 18.1                                          # the light guns' galleries abreast her funnel; abaft it: the light guns' deck, the after quad's, the lamps'
ZM, ZN = 4.6, -12.5                                                               # her masts
TT = [(46.0, 8.95), (32.6, 12.58), (-40.34, 9.6), (-53.35, 5.97)]
FIVE = [(14.75, 12.1, FD, .1), (14.65, 2.2, S1, .1), (14.55, -6.0, S1, pi), (14.45, -15.7, FD, pi)]
QUAD = [(9.3, 15.13, 12.6, .5), (9.6, 10.6, 13.5, 1.0), (6.58, -13.0, 12.6, 2.1), (12.6, -35.76, None, 1.9)]
OE = [(2.1, 69.2, 8.85, .2), (8.56, 26.2, None, .8), (10.88, 24.05, None, .8), (7.55, 25.5, 11.15, 1.1), (8.5, 23.2, 11.15, 1.1), (9.47, 20.8, 11.15, 1.1), (10.3, 18.4, 11.15, 1.1), (5.5, 11.2, P1+.1, 1.4)]+[(8.95, z, GL, pi/2) for z in (4.12, 1.6, -.93, -3.45)]+[(9.2, -16.1, 11.6, 1.6), (9.2, -18.6, 11.6, 1.6), (14.7, -21.9, 6.3, 1.6), (11.6, -22.6, 8.35, 2.6), (4.4, -25.5, A1, 1.6), (4.4, -28.2, A1, 1.7), (10.1, -39.2, None, 1.8), (3.7, -91.0, 5.7, 2.4)]
MID = [(0, 72.6, None, 0)]
at = lambda x, z, v: MD(x, z) if v is None else v
KINDS = {**ud.KINDS, **{k: uf.KINDS[k] for k in ('s38f', 'bof4', 'oer1')}}
SEATS = [('t356c5p' if i == 2 else 't356c5', f'Turret_{i+1}', 0, v, z, 0 if i < 2 else pi) for i, (z, v) in enumerate(TT)]
SEATS += [('oer1', 'Oerlikon_M1', 0, MD(0, 72.6)+.04, 72.6, 0), ('bof4', 'Bofors_Fore', 0, P2+PED+.05, 25.17, 0), ('bof4', 'Bofors_After', 0, A2+PED+.05, -30.07, pi)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z, v, a) in enumerate(FIVE): SEATS.append(('s38f', f'Five_{s}{i+1}', sg*x, v+RING+(.04 if v == FD else 0), z, sg*a if a < 3 else a))
    for i, (x, z, v, a) in enumerate(QUAD): SEATS.append(('bof4', f'Bofors_{s}{i+1}', sg*x, at(x, z, v)+PED+.05+(.06 if v is None else 0), z, sg*a))
    for i, (x, z, v, a) in enumerate(OE): SEATS.append(('oer1', f'Oerlikon_{s}{i+1}', sg*x, at(x, z, v)+.04, z, sg*a))
SHEET = {'main': ['t356c5', 't356c5p'], 'sec': ['s38f'], 'names': ['No.1', 'No.2', 'No.3', 'No.4'], 'aa': [
    ('bof4', '40mm Bofors quad', 40, .26, 3400, 'quad', (-.26, 1.57), ['Ten quads: one before her bridge, two a side abreast it, two abaft her funnel,', 'one on her after house and a pair on her quarterdeck.']),
    ('oer1', '20mm Oerlikon', 20, .1, 1800, 'oer', None, ['Forty-one single Oerlikons, from her forecastle to her stern.'])]}
FIT = dict(seed=44, dense=1.3, bridges=('Bridge', 'Navigating_Bridge', 'Tower', 'After_Tower'))
VIEWS = {'bow': ((74, 30, 146), (0, 6, 20), 34), 'quarter': ((-78, 32, -146), (0, 6, -20), 34), 'port': ((262, 16, 0), (0, 11, 0), 43), 'stbd': ((-262, 16, 0), (0, 11, 0), 43), 'top': ((0, 270, 0), (0, 0, .01), 43), 'under': ((46, -18, -126), (0, -5, -72), 34),
         'bridge': ((36, 32, 60), (0, 17, 13), 40), 'bridgeaft': ((-38, 36, -32), (0, 18, 2), 40), 'fcsl': ((24, 20, 112), (0, 7, 74), 40), 'waist': ((44, 24, -30), (0, 12, -8), 44), 'waist2': ((-42, 24, 30), (0, 11, 6), 44), 'case': ((46, 15, 14), (8, 11, 4), 36),
         'after': ((36, 28, -58), (0, 12, -24), 42), 'quarterdeck': ((-32, 28, -98), (0, 6, -62), 42), 'stern': ((26, 18, -118), (0, 5, -84), 38), 'mast': ((36, 46, 44), (0, 32, 2), 38), 'nav': ((18, 26, 46), (0, 20, 14), 42), 'bows': ((40, 10, 122), (0, 4, 84), 28), 'mast2': ((30, 34, -46), (0, 21, -16), 40), 'tower': ((24, 34, 26), (0, 27, 4), 36)}
LAMPS = []


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=36, up=7, across=12); H.crease = 40; out.append(H); dk(top, lambda z: 'deck' if z > 76 else 'wood'); dk(low, lambda z: 'wood')
    underwater(out); sides(out); forecastle(out); house1(out); blocks(out); house2(out); bridge(out); nav_bridge(out); director_deck(out); trunk(out); open_bridge(out); tower_(out); funnel(out); galleries(out); after_house(out); after_tower(out); quarterdeck(out); rigging(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t356c5': 30, 't356c5p': 30, 's38f': 30})


def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); foot = table([(-50, -9.2), (-76.6, -9.18), (-78.2, -8.8), (-81.0, -6.9), (-82.6, -6.15), (-88.0, -5.95)]); w = table([(-50, .8), (-60, .7), (-72, .55), (-80, .45), (-88.0, .4)]); R = []
    for z in (-50, -55, -60, -65, -70, -74, -76.6, -78.2, -79.8, -81.0, -82.6, -85, -87, -88.0):
        h0, h1 = foot(z), L.y(L.k(f_(z)))+1.0; hh = [lerp(h0, h1, t) for t in (0, .04, .25, .5, .8, 1)]; q = [w(z)*.7]+[w(z)]*5; R.append([(a, h, z) for a, h in zip(q, hh)]+[(-a, h, z) for a, h in reversed(list(zip(q, hh)))])
    K.loft(R, 'hull'); rudder(K, [(-9.1, -85.7), (-6.1, -85.6), (-6.0, -88.3), (-2.8, -88.4)], [(-9.1, -94.0), (-6.1, -94.4), (-6.0, -94.4), (-2.9, -94.3)], 1.35); [K.cyl(.34, .5, 0, y, -88.1, 'y', 16, .03, 'hull') for y in (-3.7, -5.4)]
    for sg in (1, -1):
        for x0, y0, z0, x1, y1, z1, arms in ((6.4, -6.0, -61, 6.9, -6.83, -72.2, (-71.0,)), (2.5, -6.3, -73, 2.85, -6.75, -81.6, (-80.6,))):
            a, b = Vector((sg*x0, y0, z0)), Vector((sg*x1, y1, z1)); u = (b-a).normalized(); c = lambda z: a.lerp(b, (z-a.z)/(b.z-a.z)); K.tube([tuple(a), tuple(b)], .25, 18, 'hull'); K.tube([tuple(c(z0)+Vector((0, .6, 0))), tuple(c(z0-2.2)), tuple(c(z0-4.2)), tuple(c(z0-5.0))], .5, 18, 'hull')
            for z in arms:
                q = c(z); K.tube([tuple(q-u*.9), tuple(q-u*.7), tuple(q+u*.7), tuple(q+u*.9)], .46, 18, 'hull')
                for X in (x1-1.6, x1+.25):
                    e = Vector((sg*X, 0, z+.2)); e.y = next((v for v in [q.y+.02*k for k in range(500)] if L.half(e.z, v) > X), q.y+2.5)+.25; foil(K, q, e, 1.0, .17)
    bilge_keel(K, L, -26, 26, y=lambda z: -8.2, d=.7)


def sides(out):
    F = P('Hull_Fittings'); out.append(F); SH.side(F, -92.6, 94.2, ports=((38, 80, 3.6, 1.35), (-86, -56, 4.0, 1.4)), steps=(76, 31.6, -26.0, -52, -80), guard=((58, 50), (-60, -68)), stem=(-8.6, -7, -4, -1, 1, 2.5, 4, 5.5, 7.2), cable=(6.9, 26, 82), strakes=((2.6, -70, 72),))
    SH.numbers(out, '44', (83.0, 5.2, 1.3), (-86.4, 2.8, .95))
    for sg in (1, -1):
        q = [(ZB, 8.1), (ZB-.3, 7.2), (ZB-.8, 6.5), (ZB-1.6, 5.9), (ZB-3.0, 5.45), (ZB, 5.4)]; F.add([(sg*(L.half(z, min(y, 7.9))-o), y, z) for o in (0, .1) for z, y in q], [(0, 1, 2, 3, 4, 5) if sg > 0 else (5, 4, 3, 2, 1, 0), (11, 10, 9, 8, 7, 6) if sg > 0 else (6, 7, 8, 9, 10, 11)]+[(i, i+6, (i+1) % 6+6, (i+1) % 6) for i in range(6)], 'grey')
        for z in (47, 39.4, 33.6, 27): F.tube([(sg*(L.half(z, 7.4)+.07), 7.6, z), (sg*(L.half(z, 6.0)+.09), 5.9, z), (sg*(L.half(z, 4.9)+.1), 5.2, z), (sg*(L.half(z, 4.2)+.1), 4.3, z)], .07, 6, 'grey')
        n = 40; F.tube([(sg*(L.half(z, 5.02)+.02), 5.04, z) for z in [lerp(18, 60, i/n) for i in range(n+1)]], .05, 6, 'grey')
        # her boat boom swung in along her side, her accommodation ladder in its davits
        q = [(sg*(L.half(z, 7.6)+.2), 7.62, z) for z in [lerp(4.6, 14.6, i/5) for i in range(6)]]; F.tube(q, .13, 10, 'wood'); [F.cube(.34, .1, .14, q[k][0]-sg*.12, 7.48, q[k][2], 'grey') for k in (0, 2, 5)]
        x = lambda z: sg*(L.half(z, 6.6)+.42); F.beam((x(3.0), 7.55, 3.0), (x(-1.6), 7.1, -1.6), .5, .1, 'wood'); [F.tube([(x(3.0)+e, 7.95 if e < 0 else 7.95, 3.0), (x(-1.6)+e, 7.5, -1.6)], .025, 5, 'rail') for e in (-.24, .24)]; [F.beam((sg*L.half(z, 7), 7.3, z), (x(z)+sg*.3, 7.0, z), .08, .1, 'grey') for z in (2.4, -1.0)]
    B = P('Break_Bulkhead'); out.append(B); w = ME(ZB+.1)-.05; B.prism([(w, ZB-.02), (-w, ZB-.02), (-w, ZB+.1), (w, ZB+.1)], 5.4, lambda x, z: MD(x, z)+.01, 'grey')


def forecastle(out):
    F = P('Forecastle'); out.append(F); anchor(F, L, 88.4, 6.3, 1.15); SH.tackle(F, 86.6, 61.4, (82.0, 77.4), (3.6, 63.4), 1.1, 2.6, .085, 1.15); SH.staffs(F, 94.3, None, 6.4); SH.breakwater(F, 60.2 if 0 else 57.2, 7.2, 2.4)
    SH.put(F, vents=((3.6, 80.0, .42, 1.0), (5.2, 65.0, .5, 1.15), (7.8, 52.4, .5, 1.2), (8.8, 45.6, .55, 1.25), (9.6, 37.8, .5, 1.15), (6.2, 38.6, .42, 1.05), (11.2, 34.6, .42, 1.05), (12.9, 21.6, .4, 1.0)), hatches=((3.9, 75.2, 1.0, 1.4), (6.0, 59.8, 1.1, 1.5), (9.9, 42.4, 1.1, 1.5), (13.4, 25.4, 1.0, 1.4)), mid=((89.4, .8, 1.1), (80.2, 1.0, 1.4), (65.4, 1.1, 1.6), (54.4 if 0 else 61.8, 1.0, 1.3)),
           hoses=((6.8, 56.0), (11.2, 38.2), (13.2, 29.8)), reels=((5.2, 72.0), (7.4, 49.2), (10.6, 47.4 if 0 else 45.0)), geese=((2.6, 90.0), (5.6, 77.0), (9.4, 50.6)), rafts=((8.9, 41.0 if 0 else 48.4 if 0 else 41.6, -.1, 2),), boxes=((3.2, 70.8, 0), (7.4, 28.0, .5), (10.0, 22.0, None)), vanes=((11.6, 31.4),), lockers=((8.2, 54.6, 1.5), (6.8, 61.4, 1.3)), guns=[OE[i][:2] for i in (1, 2)])
    # the guns between her chains: one in a screen on her deck, two behind it on a low platform
    oerlikon_seat(F, 0, MD(0, 72.6), 72.6); low_screen(F, [(1.5, 71.4), (1.8, 72.6), (1.5, 73.8), (.7, 74.5), (-.7, 74.5), (-1.5, 73.8), (-1.8, 72.6), (-1.5, 71.4)], MD)
    o = chamfer([(3.1, 67.9), (3.1, 70.0), (2.3, 70.8)], .3); F.prism(M([(.01, 67.9)]+o+[(.01, 70.8)]), 7.9, 8.85, 'grey', bottom=False); F.prism(M([(.01, 67.9)]+o+[(.01, 70.8)]), 8.85, 8.86, 'deck', bottom=False); screen(F, o+[(-x, z) for x, z in reversed(o)], 8.8, 10.2, every=.9); [oerlikon_seat(F, sg*2.1, 8.85, 69.2) for sg in (1, -1)]; ready_box(F, 0, 8.85, 68.5, 1.2, .85, .5, 0)
    SH.screens(F, [(7.9, 27.8), (9.2, 27.7), (10.6, 26.6), (12.1, 24.8), (12.3, 23.4), (11.9, 22.6)])
    SH.rails(F, (92.6, 15.0)); SH.gear(F, (87.4, 72.0, 53.4, 36.4, 20.0), (82.0, 66.0, 44.0, 28.4), nets=(63.6 if 0 else 56.0, 40.0)); SH.barbette(F, TT[0][0], TT[0][1], 4.8, 4.95); SH.barbette(F, TT[1][0], TT[1][1], 4.8, 4.95); z = TT[1][0]
    for k in range(16):
        a = 2*pi*(k+.5)/16
        if abs(math.remainder(a-pi, 2*pi)) < .5: continue
        with F.at(T(0, 0, z) @ RY(a)): (lambda k_: (F.push(T(0, 9.95, 4.81)), (hoserack, stow, spares_, pipes)[k_ % 4](F), F.pop()))(k)
    for sg in (1, -1): F.push(T(0, 0, z) @ RY(sg*1.25)); F.rungs(0, 8.3, 12.5, 4.81, 'z+', .42, .33, .12); F.pop()
    for v in (9.4, 11.0): F.tube([(4.82*math.sin(a), v, z+4.82*math.cos(a)) for a in [2*pi*i/60 for i in range(60)]], .03, 5, 'grey', closed=True)


def spares_(p): spares(p, 1.6, 3, .05)


# ---- the houses on her forecastle deck --------------------------------------------------------------------------------------------------------
H1 = [(10.1, -13.6), (10.1, -11.4), (12.9, -8.2), (12.9, 4.4), (12.4, 7.8), (10.9, 9.9), (10.9, 16.2), (10.2, 17.6), (4.3, 28.4)]
D1 = [(10.2, -13.7), (10.3, -11.3), (13.0, -8.25), (13.0, 4.5), (12.5, 7.9), (11.0, 10.0), (11.0, 16.3), (10.3, 17.7), (4.4, 28.5)]
LP = [(6.6, 16.5), (10.9, 16.5), (11.7, 18.2), (11.7, 20.9), (11.0, 23.2), (9.4, 25.2), (7.6, 27.2), (6.3, 27.4)]                                        # the light guns' platform before her bridge, port side aft to forward


def house1(out):
    A = P('Deckhouse_Main'); out.append(A); lo = lambda x, z: MD(x, z)-.08; A.prism(M(H1), lo, S1-.02, 'grey', top=False, bottom=False); deck_plate(A, M(D1), S1, .12)
    W = Wall(A, H1[4:], 8.15, S1-.1); W.door(W.z(13.4 if 0 else 8.8), W.z(19.4), W.z(25.0), w=.76); W.ladder(W.z(17.0)); W.put(W.z(22.4), 9.6, spares, 2.4, 4, .06, w=2.6); W.fill(441, ('stow', 'hose', 'pipes', 'jbox', 'buoy', 'pipes3', 'duct'), .4, .9); W.ports(1.6, 2.2); W.plates(1.9)
    W = Wall(A, H1[:3], 8.15, S1-.1); W.door(.32); W.fill(442, ('jbox', 'hose'), .3); W.plates(1.6)
    for sg in (1, -1):
        g = side(LP, sg); deck_plate(A, g, 11.15, .16); screen(A, side(LP[1:], sg), 10.7, 12.35, every=1.0); [knee(A, (sg*a, b), (sg*c, d), 11.0, .9, .05, True) for a, b, c, d in ((9.9, 18.2, 11.5, 18.9), (8.7, 20.4, 11.4, 21.6), (7.4, 22.8, 10.4, 24.0), (6.0, 25.2, 8.4, 26.2))]
        for i in (3, 4, 5, 6): x, z = OE[i][:2]; oerlikon_seat(A, sg*x, 11.15, z)
        for x, z in ((6.6, 23.6), (7.5, 21.6), (8.3, 19.4)): ready_box(A, sg*x, 11.15, z, 1.1, .85, .5, sg*1.15)
        for k in range(2): A.push(T(sg*(11.95+.36*k), 10.6, 19.6) @ RY(sg*pi/2)); A.tube(rr_(.75, 1.4, .6), .18, 8, 'canvas', closed=True); [A.beam((-.55, v, 0), (.55, v, 0), .05, .05, 'wood') for v in (-.8, -.27, .27, .8)] if k else None; A.pop()
        A.beam((sg*10.2, 9.5, 19.6), (sg*12.5, 9.5, 19.6), .9, .08, 'grey'); lines_on(A, [(sg*4.5, 28.3), (sg*6.2, 25.4)], S1, every=1.0); stair(A, (sg*12.2, MD(12, 18.6), 19.0) if 0 else (sg*12.0, MD(12, 13.0), 14.4), (sg*12.0, S1, 11.2), .7) if 0 else None
        mushroom(A, sg*11.7, S1, 6.6, .45, 1.1); mushroom(A, sg*4.4, S1, 24.6, .5, 1.15); hatch(A, sg*4.6, S1, 20.6, 1.0, 1.4); wire_reel(A, sg*4.9, S1, 17.2, 0)
    A.push(T(0, 0, 28.4)); [(A.push(T(x, 8.3, 0)), A.door(0, 0, 0, 'z+', .72, 1.6), A.pop()) for x in (-3.2, 3.2)]; A.pop()


def blocks(out):
    """The houses at her side the middle five-inch stand on, flush with her plating."""
    A = P('Side_Houses'); out.append(A); zz = [lerp(-8.25, 4.4, i/8) for i in range(9)]; e = lambda z: L.half(z, 7.9)-.01
    for sg in (1, -1):
        o = side([(12.8, -8.25)]+[(e(z), z) for z in zz]+[(12.8, 4.4)], sg); A.prism(o, 7.7, S1-.02, 'grey', bottom=False, top=False); deck_plate(A, side([(12.8, -8.3)]+[(e(z)+.06, z) for z in zz]+[(12.8, 4.45)], sg), S1, .1); lines_on(A, side([(e(zz[0])-.05, -8.2)]+[(e(z)-.05, z) for z in zz]+[(e(4.4)-.05, 4.35)], sg), S1, every=1.5)
        for x, z, v, a in FIVE: ring_(A, sg*x, v+(.04 if v == FD else 0), z)
        for x, z, v, a in (FIVE[0], FIVE[3]):                                             # the sponsons the end pairs' rings lap out over
            h = L.half(z, 7.9); [knee(A, (sg*(h-.02), z+q), (sg*(x+2.3 if abs(q) < 1 else x+1.95), z+q), v+.06, .9, .06, False) for q in (-1.2, 0, 1.2)] if x+2.3 > h+.1 else None
        for z, fz in ((4.42, 1), (-8.27, -1)):
            A.push(T(sg*14.6, 0, z) @ RY(0 if fz > 0 else pi)); A.push(T(1.0*sg*fz, 8.3, 0)); A.door(0, 0, 0, 'z+', .72, 1.6); A.pop(); A.push(T(-.6*sg*fz, 9.7, 0)); hoserack(A); A.pop(); A.rungs(-1.35*sg*fz, 8.4, S1+.1, 0, 'z+', .42, .33, .11); A.pop()
        [(A.push(T(sg*(e(z)+.0), 9.9, z) @ RY(sg*pi/2)), A.port(0, 0, 0, 'z+', .16), A.pop()) for z in (-6.4, -3.8, -1.2, 1.4, 3.4)]; A.tube([(sg*(e(z)+.02), 8.05, z) for z in zz], .05, 6, 'grey')
        for z in (-7.0, -4.6, -2.0, .6, 3.0): x = e(z); A.push(T(sg*(x+.0), 0, z) @ RY(sg*pi/2)); strap(A, .12, S1-8.2, 0, 9.55, .0, .018); [stud(A, q, 8.3+.55*k, .024, .012, .011) for k in range(5) for q in (-.036, .036)]; A.pop()
        for z, r in ((-1.9, .45),): mushroom(A, sg*13.7, S1, z, r, 1.1)


# ---- the first level of her upper house: the legs of her quads' tubs, the midships house ------------------------------------------------------------------------
TB = [(2.99, 2.1), (2.99, 12.0), (2.99, 21.6), (1.5, 22.9)]


def house2(out):
    A = P('Deckhouse_Upper'); out.append(A); q = [(2.99, 1.98)]+TB[1:]; A.prism(M(q), S1-.04, P1-.08, 'grey', top=False, bottom=False); W = Wall(A, [(2.99, 12.4), (2.99, 21.4)], S1, P1-.12); W.door(W.z(14.4)); W.put(W.z(19.2), 14.6 if 0 else 13.4, louvre, 1.8, 2.2, 8, w=2.1); W.put(W.z(16.8), 13.0, spares, 2.0, 5, w=2.2); W.ladder(W.z(12.9)); W.ports(3.6, 2.0); W.plates(1.6, laps=(13.6,))
    for x in (-.8, .8): [A.port(x, y, 22.91, 'z+', .17) for y in (13.0, 14.8)]
    W = Wall(A, TB[2:], S1, P1-.1); W.plates(1.0); [(A.push(T(sg*2.25, 12.4, 22.28) @ RY(sg*.86)), louvre(A, 1.0, 1.4, 6), A.pop()) for sg in (1, -1)]
    for sg in (1, -1):
        # the house under her quads: a plate box athwart her, a lower one before it, the posts at its corners
        a = side(chamfer([(2.9, 8.5), (10.8, 8.5), (10.8, 11.9), (2.9, 11.9)], .15), sg); A.prism(a, S1-.02, 13.38, 'grey', bottom=False, top=False); a = side(chamfer([(6.1, 11.8), (9.3, 11.8), (9.3, 16.3), (6.1, 16.3)], .15), sg); A.prism(a, S1-.02, 12.48, 'grey', bottom=False, top=False)
        W = Wall(A, [(10.8, 8.6), (10.8, 11.8)], S1, 13.3) if sg > 0 else None
        if W: W.door(.5); W.fill(443, ('jbox', 'hose'), .2); W.plates(1.2); W = Wall(A, [(9.3, 12.0), (9.3, 16.2)], S1, 12.4); W.fill(444, ('stow', 'hose'), .3, .9); W.plates(1.2)
        for i, (x, z, v, _) in enumerate(QUAD[:2]): quad_pit(A, sg*x, z, v, 2.75, ((-pi/2-.1, D(42)), (-pi/2-.5, D(42)))[i], n=9, knees=(.5, 1.1, 1.7, 2.3)); [A.rod((sg*X, S1, Z_), (sg*X, v-.12, Z_), .085, 8, 'grey') for X, Z_ in (((11.2, 13.4), (11.2, 16.0), (7.4, 17.0)) if i == 0 else ((11.6, 12.4 if 0 else 9.0),))]
        stair(A, (sg*5.3, S1, 7.4), (sg*5.3, 13.4, 8.6) if 0 else (sg*4.6, S1+2.4, 8.6), .62) if 0 else None
    # the midships house round her funnel's foot
    A.prism(M([(10.1, -7.6), (10.1, 2.0)]), S1-.02, GL-.12, 'grey', top=False, bottom=False); A.prism(M([(10.1, -13.6), (10.1, -7.62)]), S1-.02, 12.25, 'grey', top=False, bottom=False); deck_plate(A, M([(10.0, -7.6), (10.0, 2.0)]), GL-.02, .12); W = Wall(A, [(10.1, -13.5), (10.1, -7.7)], S1, 12.2); W.door(W.z(-12.6), w=.72, h=.98 if 0 else 1.0); W.put(W.z(-10.0), 11.65, louvre, 1.9, .8, 5, w=2.1); W.plates(1.8); W = Wall(A, [(10.1, -7.5), (10.1, 1.9)], S1, GL-.2); W.door(W.z(-5.0), W.z(.6), w=.74); W.put(W.z(-2.4), 12.4, spares, 2.6, 5, w=2.8); W.ladder(W.z(-6.6)); W.fill(445, ('stow', 'hose', 'jbox', 'pipes', 'duct', 'lamp'), .3, .95); W.ports(1.55, 2.0); W.plates(1.8)
    A.push(T(0, 0, 2.02)); [(A.push(T(x, S1+.12, 0)), A.door(0, 0, 0, 'z+', .72, 1.6), A.pop()) for x in (-8.6, 8.6, -4.2, 4.2)]; [(A.push(T(x, 12.3, 0)), hung_float(A, 1.3, 2.4), A.pop()) for x in (-6.4, 6.4)]; A.pop()
    deck_plate(A, M([(10.15, -13.7), (10.15, -7.6)]), 12.35, .14); A.push(T(0, 0, -7.6) @ RY(pi)); [(A.push(T(x, 12.5, 0)), A.door(0, 0, 0, 'z+', .68, 1.15), A.pop()) for x in (-9.2, 9.2)]; A.pop()


# ---- her bridge: the navigating bridge, the quad before it ----------------------------------------------------------------------------------------------------------
D3 = [(2.9, 8.0), (4.4, 8.4), (5.1, 9.6), (7.0, 10.2), (7.1, 12.3), (5.0, 13.0), (4.4, 13.7), (4.4, 18.6), (3.5, 21.4), (2.7, 23.0)]


def bridge(out):
    B = P('Navigating_Bridge'); out.append(B); deck_plate(B, M(D3), P1, .13)
    for sg in (1, -1):
        x, z = OE[7][:2]; oerlikon_seat(B, sg*x, P1+.08, z); screen(B, side(D3[1:7], sg), P1-.13, P1+1.2, every=.85); lines_on(B, side(D3[6:], sg), P1, every=1.2); [knee(B, (sg*2.95, q), (sg*4.3, q), P1-.13, 1.2, .06) for q in (14.6, 17.0, 19.4)]; [knee(B, (sg*a, q), (sg*b, q), P1-.13, .9, .06, False) for a, b, q in ((3.0, 6.9, 10.6), (3.0, 6.9, 12.0))]
        pit(B, sg*5.35, P1+.25, 16.0, sg*1.0, 1.08, 1.15, 1.0); knee(B, (sg*3.0, 16.0), (sg*5.0, 16.0), P1-.2, 1.5, .07); signal12(B, sg*3.9, P1, 19.8, sg*1.0, 1.4); ready_box(B, sg*3.7, P1, 9.4, .95, .85, .45, pi); pelorus(B, sg*3.8, P1, 14.3)
        pit(B, sg*6.75, 15.5, 7.3, sg*pi/2, 1.12, 1.1, 1.75); B.lathe([(.62, 0), (.62, 13.7-S1)], sg*6.75, S1, 7.3, 'y', 24, 'grey'); [B.rod((sg*6.75, 12.2, 7.3), (sg*a, 11.0, b), .06, 6, 'grey') for a, b in ((5.4, 6.4), (8.1, 6.4))]
    # the quad on its platform out over her second turret
    c = 25.17; o = ring_of(0, c, 2.95, n=44); quad_pit(B, 0, c, P2, 2.95, (0, D(46)), h=1.35, n=9); q = [(2.6, 22.9), (2.3, 24.6), (1.5, 26.3)]; B.loft([[(x*k, y, 22.6+(z-22.6)*k2) for x, z in M([(2.7, 22.4)]+q)] for y, k, k2 in ((14.9, .8, .12), (15.8, .95, .62), (P2-.1, 1.06, 1.04))], 'grey'); [B.rod((sg*2.0, 13.4, 22.5), (sg*2.2, P2-.14, 26.2), .09, 8, 'grey') for sg in (1, -1)]
    # the pilothouse: a flat front with its windows, the bulwark round it
    N = P('Bridge'); out.append(N); w = [(3.2, 9.2), (3.2, 16.8), (2.5, 19.0), (1.2, 19.75)]; f = w[1:]; full = f+[(-x, z) for x, z in reversed(f)]; N.prism(M(w[:2]), P1-.02, P3-.1, 'grey', bottom=False, top=False); N.wall(full, P1, P1+1.1, .06); framed(N, Line(full), P1+1.12, .8, .62, mull=.1, visor=.2, wipe=2); N.wall(full, P1+1.94, P3-.1, .06); N.prism([(x*.93, z-.1) for x, z in full], P1+.02, P1+.05, 'dark', bottom=False); N.prism([(x*.55, z-1.6) for x, z in full], P1+.05, P3-.12, 'black', bottom=False, top=False)
    W = Wall(N, w[:2], P1, P3-.12); W.door(W.z(10.0), W.z(14.2), w=.68, h=1.5); W.fill(446, ('jbox', 'hose', 'pipes', 'stow'), .3, .9); W.ports(1.5, 1.4, .16); W.plates(1.5)
    [voice(N, sg*2.2, P1, 21.0) for sg in (1, -1)]; [lookout(N, sg*2.7, P1, 21.6, sg*.5) for sg in (1, -1)]


D4 = [(3.0, 8.9), (3.9, 9.2), (4.35, 10.2), (4.35, 16.4), (3.5, 18.8), (2.6, 20.4), (1.2, 21.0)]


def nav_bridge(out):
    """The deck of her forward heavy anti-aircraft director, over the pilothouse."""
    B = P('Director_Deck'); out.append(B); deck_plate(B, M(D4), P3, .14); s = D4[1:]; [screen(B, side(s, sg), P3-.5, P3+1.15, every=.85, deflect=False) for sg in (1, -1)]
    for sg in (1, -1):
        [knee(B, (sg*3.2, z), (sg*4.25, z), P3-.14, .8, .05) for z in (11.0, 13.2, 15.4)]; stair(B, (sg*5.9 if 0 else sg*3.72, P1, 12.4), (sg*3.72, P3, 10.2), .56) if 0 else None; B.locker(sg*3.5, P3, 12.2, 1.4, .9, .5, sg*pi/2, 'grey'); lookout(B, sg*3.6, P3, 16.4, sg*1.1); signal12(B, sg*3.7, P3, 9.9, sg*1.5, 1.3)
        mk51(B, sg*3.0, P3+.02, 11.2, sg*pi/2) if 0 else pelorus(B, sg*2.9, P3, 18.2)
    pit(B, 0, 19.2, 20.75, 0, 1.2, 1.15, .7)
    tube_house(B, 14.2, P3, 20.2, 1.5, rings=(19.6,), door=pi, rungs=2.2); mk37f(B, 0, 20.2, 14.2, 12, 1)


def director_deck(out):
    """Her two side directors on their columns abreast her funnel."""
    A = P('Side_Directors'); out.append(A); z = -.7
    for sg in (1, -1):
        x = sg*5.3; A.lathe([(1.45, 0), (1.45, .1), (1.2, .28), (1.2, 2.9), (1.32, 3.05)], x, GL, z, 'y', 40, 'grey'); [A.tube([(x+1.21*math.sin(a), GL+v, z+1.21*math.cos(a)) for a in [2*pi*i/36 for i in range(36)]], .03, 5, 'grey', closed=True) for v in (1.0, 2.0)]; mk37f(A, x, GL+3.05, z, 12, sg); A.push(T(x, 0, z) @ RY(sg*-pi/2)); A.rungs(0, GL+.3, GL+2.9, 1.2, 'z+', .42, .33, .11); A.pop()
        A.push(T(x, GL+.12, z) @ RY(pi)); A.door(0, 0, 1.2, 'z+', .62, 1.5); A.pop(); [knee(A, (x+q*1.19, z), (x+q*1.9, z), GL+.55, .5, .05, False) for q in ()]


# ---- the trunk of her tower and her funnel's foot in one ---------------------------------------------------------------------------------------------------------------
TR = [(1.3, -8.2), (2.2, -7.7), (2.6, -6.6), (2.68, -1.0), (2.95, .6), (2.95, 7.9), (2.1, 8.9)]


def trunk(out):
    B = P('Tower_Trunk'); out.append(B); casing(B, M(TR), GL-3.0, P4-.06, 1.5, (15.2, 17.2, 19.2)); W = Wall(B, [(2.95, .8), (2.95, 7.7)], P1, P4-.1); W.ladder(W.z(2.6)); W.door(W.z(6.4)); W.took += [(W.z(4.4), .5)]
    for y in (16.9 if 0 else 17.4, 19.6): W.put(W.z(5.2 if y > 18 else 4.4), y, lambda p: p.port(0, 0, .004, 0, .17), w=.4)
    for z in (3.4, 3.1): W.put(W.z(z), 18.4, pipes, 4.4, 1, .06, w=.2)
    W = Wall(B, [(2.62, -6.2), (2.67, -1.2)], S1+2.8, P4-.1); W.put(W.z(-4.8), 15.4, loop_duct, 1.7, 2.0, .24, w=2.4); W.put(W.z(-2.6), 16.2, stow, 1.3, .9, w=1.5)
    for sg in (1, -1):
        # the round-headed trunk up beside her funnel
        B.tube(bend([(sg*3.0, GL+.1, -5.8), (sg*3.0, 18.9, -5.8), (sg*2.6, 19.7, -5.8)], .7, 6), .3, 14, 'grey'); [B.tube([(sg*3.0, v-.04, -5.8), (sg*3.0, v+.04, -5.8)], .35, 14, 'grey') for v in (15.2, 17.2)]
        stair(B, (sg*3.75, P3, 9.7 if 0 else 10.0), (sg*3.75, P4, 7.6), .58); stair(B, (sg*3.75, P1, 11.8 if 0 else 8.6), (sg*3.75, P3-.0, 10.4), .56) if 0 else None


D5 = [(2.6, -2.0), (3.5, -1.5), (3.6, 3.0), (4.4, 4.6), (4.4, 7.7), (3.2, 9.5), (1.0, 9.9)]


def open_bridge(out):
    B = P('Tower_Gallery'); out.append(B); deck_plate(B, M(D5), P4, .14); f = D5[3:]; full = f+[(-x, z) for x, z in reversed(f)]; screen(B, full, P4-.14, P4+1.2, every=.85); [lines_on(B, side(D5[1:4], sg), P4, every=1.2) for sg in (1, -1)]
    for sg in (1, -1):
        [knee(B, (sg*2.95, z), (sg*(3.5 if z < 3.4 else 4.3), z), P4-.14, .8, .05) for z in (-.6, 1.4, 3.2, 5.2, 7.0)]; knee(B, (sg*1.2, 8.8), (sg*1.4, 9.8), P4-.14, .7, .05, False); lookout(B, sg*3.7, P4, 7.6, sg*1.0); lookout(B, sg*3.8, P4, 5.4, sg*1.4); pelorus(B, sg*1.7, P4, 9.2); B.locker(sg*3.2, P4, 1.6, 1.2, .8, .4, sg*pi/2, 'grey')
    # the house over it: flat fore plate, its sides leaning in as they climb
    lv = [(P4, 2.75, 8.1, .2), (23.6, 2.68, 8.1, .5), (P5-.1, 2.6, 8.1, 1.2)]; R = []
    for v, w, zf, za in lv: R.append([(x, v, z) for x, z in M([(w*.86, za), (w, za+.5), (w, zf-1.0), (w-.75, zf)])])
    B.loft(R, 'grey', caps=False); [B.tube([(x*1.004, y, z) for x, y, z in r], .025, 4, 'grey', closed=True) for r in R[:2]]
    W = Wall(B, [(2.7, 1.8), (2.68, 7.0)], P4, P5-.14); W.door(W.z(5.9)); W.ladder(W.z(3.3)); W.fill(447, ('jbox', 'hose', 'pipes'), .3, .8); W.ports(2.1, 1.3); W.plates(1.3)
    for x in (-1.2, 0, 1.2): B.port(x, 23.0, 8.11, 'z+', .19)
    framed(B, Line([(2.02, 8.16), (-2.02, 8.16)]), 24.2, .62, .58, mull=.09, visor=.18, wipe=1); [(B.push(T(sg*2.32, 24.5, 7.62) @ RY(sg*.64)), B.cube(.62, .56, .05, 0, 0, .02, 'glass'), [B.cube(.05, .66, .08, e, 0, .02, 'grey') for e in (-.33, .33)], [B.cube(.7, .05, .1, 0, e, .03, 'grey') for e in (-.31, .31)], B.pop()) for sg in (1, -1)]
    # the lamps' wings abaft it
    for sg in (1, -1):
        q = side([(2.4, -1.9), (4.4, -1.7), (4.9, -.9), (4.9, 1.0), (3.9, 2.0), (2.4, 2.3)], sg); deck_plate(B, q, 23.35, .1); lines_on(B, side([(2.6, -1.85), (4.35, -1.65), (4.82, -.85), (4.82, .95), (3.85, 1.93), (2.7, 2.2)], sg), 23.35, every=1.1); [knee(B, (sg*2.6, z), (sg*4.7, z), 23.25, 1.6, .06) for z in (-.8, 1.0)]; LAMPS.append((sg*3.9, 23.37, .1, sg))
        whip9(B, sg*4.1, P4+1.2, 4.6, 6.2)
    # her open bridge on its roof
    o = [(2.4, 2.0), (3.0, 2.6), (3.0, 6.4), (3.4, 8.2), (3.1, 9.9), (2.0, 10.9)]; deck_plate(B, M(o), P5, .14); f = o[1:]; full = f+[(-x, z) for x, z in reversed(f)]; screen(B, full, P5-.14, P5+1.25, every=.8, deflect=True); [knee(B, (sg*1.6, 8.12), (sg*1.9, 10.6), P5-.14, 1.3, .06, True) for sg in (1, -1)]; [knee(B, (0, 8.12), (.01, 10.7), P5-.14, 1.3, .06, True)]
    for sg in (1, -1): lookout(B, sg*2.6, P5, 8.6, sg*.9); lookout(B, sg*1.5, P5, 10.1, sg*.3); voice(B, sg*.7, P5, 10.1); signal12(B, sg*2.6, P5, 5.0, sg*1.4, 1.2); knee(B, (sg*2.6, 4.4), (sg*2.95, 4.4), P5-.14, .5, .05, False)
    pelorus(B, 0, P5, 10.0)


# ---- the tower over it, her main director ---------------------------------------------------------------------------------------------------------------------------------
def tower_(out):
    B = P('Tower'); out.append(B)
    def ring(v, w, zf, za, c=.45): return [(x, v, z) for x, z in M([(w-c*.8, za), (w, za+c), (w, zf-c), (w-c, zf)])]
    A_ = [(P5, 2.0, 8.6, 2.9), (28.2, 1.92, 8.4, 3.9), (28.25, 1.8, 8.35, 4.4), (30.2, 1.62, 8.25, 5.0), (P6, 1.45, 8.15, 5.6)]; R = [ring(*q) for q in A_]; B.loft(R, 'grey', caps=False); f = [table([(q[0], q[k]) for q in A_]) for k in (1, 2, 3)]
    for v in (27.0, 28.24, 29.4, 30.6): o = ring(v, f[0](v), f[1](v), f[2](v)); B.tube([(x*1.004, y, z) for x, y, z in o], .022, 4, 'grey', closed=True)
    for i in range(8): B.tube([tuple(R[k][i]) for k in range(5)], .028, 4, 'grey')
    B.door(0, P5+.12, 8.6, 'z+', .7, 1.55); [B.port(x, 27.0, 8.52, 'z+', .16) for x in (-1.15, 1.15)]; [B.cube(.5, .5, .06, x, 30.9, 8.24, 'glass') or B.cube(.62, .07, .14, x, 31.2, 8.26, 'grey') or B.cube(.62, .05, .1, x, 30.62, 8.26, 'grey') for x in (-.5, .5)]
    for sg in (1, -1):
        with B.at(T(sg*(f[0](27)+.03), P5+.12, 5.2) @ RY(sg*pi/2)): B.door(0, 0, 0, 'z+', .7, 1.55); B.port(-1.2, 1.5, 0, 'z+', .16)
        for v, z in ((29.2, 6.4), (31.1, 6.9), (29.2, 7.6)): B.push(T(sg*(f[0](v)+.02), v, z) @ RY(sg*pi/2) @ RX(-.09)); B.port(0, 0, 0, 'z+', .16); B.pop()
        B.tube([(sg*(f[0](P5+.2)+.12), P5+.2, 3.2), (sg*(f[0](31.8)+.1), 31.7, 7.4)], .06, 7, 'grey'); B.tube([(sg*(f[0](28.3)+.1), 28.3, 8.0), (sg*(f[0](31.8)+.1), 31.8, 6.0)], .05, 6, 'grey'); B.push(T(sg*(f[0](28.6)+.02), 28.8, 5.4) @ RY(sg*pi/2)); jboxes(B, 2, 4); B.pop()
        # the small stages on its flanks with their lookouts
        q = side([(1.6, 6.0), (2.9, 6.2), (2.9, 7.9), (1.6, 8.1)], sg); deck_plate(B, q, 29.9, .08, 'dark'); lines_on(B, side([(1.7, 6.05), (2.84, 6.25), (2.84, 7.85), (1.7, 8.05)], sg), 29.9, h=.95, every=1.0); knee(B, (sg*1.65, 7.0), (sg*2.8, 7.0), 29.82, .9, .05); lookout(B, sg*2.3, 29.9, 7.0, sg*pi/2)
    cage(B, T(0, 0, 4.3) @ RY(pi) @ RX(-.2), 26.6, 31.6, hoops=False) if 0 else [B.tube([(-.2, v, f[2](v)-.02), (-.2, v, f[2](v)-.15), (.2, v, f[2](v)-.15), (.2, v, f[2](v)-.02)], .016, 4, 'rail') for v in [lerp(26.3, 31.8, i/16) for i in range(17)]]
    o = M([(1.7, 4.7), (2.1, 5.6), (2.1, 8.0), (1.5, 8.9)]); deck_plate(B, o, P6, .12); lines_on(B, [(x*.96, z) for x, z in o+[o[0]]], P6, every=1.1); [knee(B, (sg*1.45, 6.8), (sg*2.05, 6.8), P6-.12, .7, .05) for sg in (1, -1)]
    tower(B, [(P6, 1.15, 6.9), (P6+.5, 1.1, 6.9), (P6+.55, 1.1, 6.9)]); us.mk34(B, 0, P6+.55, 6.9, 1)
    # her foremast on its back, the air search set on its head, the topmast stepped abaft
    M_ = P('Foremast'); out.append(M_); pole_mast(M_, 27.6, 3.0, 37.4, .34, .26, foot=False, rungs='z-'); M_.beam((0, 28.0, 3.0), (0, 28.0, 4.6), .5, .3, 'grey'); M_.beam((0, 31.6, 3.0), (0, 31.6, 5.6), .3, .24, 'grey'); [M_.rod((q*1.3, P5+.1, 2.9), (q*.12, 33.4, 3.0), .09, 8, 'grey') for q in (1, -1)]
    crosstree(M_, 37.3, 3.0, -2.6, 1.7, 1.2, 2.6); radar_sc_(M_, 0, 37.45, 3.6); M_.beam((0, 36.9, 3.0), (0, 36.9, .9), .22, .3, 'grey'); pole(M_, (0, 36.6, 1.0), (0, 48.0, 1.0), table([(36, .16), (48, .08)])); M_.rungs(0, 37.8, 47.6, .86, 'z-', .36, .34, .1); yard(M_, 41.6, .82, 5.2); yard_on(M_, 45.4, .84, 2.0, .05, (.4, .7)); M_.lathe([(.45, 0), (.45, .05), (0, .05)], 0, 48.0, 1.0, 'y', 18, 'grey'); radar_sg(M_, 0, 48.05, 1.0, 0)


def radar_sc_(p, x, y, z):
    """Her air search set: a flat frame of dipoles before its wire screen on a turning drum."""
    p.lathe([(.42, 0), (.42, .1), (.26, .2), (.26, .9), (.36, 1.0), (0, 1.0)], x, y, z, 'y', 22, 'grey'); w, h, b = 2.3, 1.1, y+1.1
    p.tube([(x-w, b, z), (x+w, b, z), (x+w, b+2*h, z), (x-w, b+2*h, z)], .05, 6, 'grey', closed=True); [p.rod((x+e*w, b, z), (x+e*w, b+2*h, z), .022, 5, 'grey') for e in [lerp(-1, 1, i/10) for i in range(1, 10)]]; [p.rod((x-w, b+2*h*t, z), (x+w, b+2*h*t, z), .022, 5, 'grey') for t in (.17, .34, .5, .67, .84)]; p.beam((x, y+.9, z-.05), (x, b+2*h, z-.05), .14, .12, 'grey'); [p.rod((x, y+1.0, z-.1), (x+e*w*.7, b+h*1.6, z-.05), .035, 5, 'grey') for e in (1, -1)]
    for e in (-.83, -.5, -.17, .17, .5, .83):
        for t in (.25, .75): p.rod((x+e*w, b+2*h*t, z), (x+e*w, b+2*h*t, z+.42), .02, 5, 'grey'); p.rod((x+e*w-.32, b+2*h*t, z+.42), (x+e*w+.32, b+2*h*t, z+.42), .024, 5, 'dark')


# ---- her funnel ---------------------------------------------------------------------------------------------------------------------------------------------------------------
def funnel(out):
    p = P('Funnel'); out.append(p); zc, hl, hw = -4.45, 3.7, 2.6; n = 52; Y1 = 26.0
    def pt(i, k=1.0, g=0.0):
        a = 2*pi*i/n; c, s = math.cos(a), math.sin(a); q = 2/3.2; return ((hw+g)*k*math.copysign(abs(c)**q, c), zc+(hl+g)*k*math.copysign(abs(s)**q, s))
    R = lambda v, k=1.0, g=0.0: [(x, v, z) for x, z in [pt(i, k, g) for i in range(n)]]
    p.loft([R(P4-.1), R(22.8), R(24.5), R(Y1)], 'grey', caps=False); [p.tube(R(v, 1.003), .024, 5, 'grey', closed=True) for v in (22.8, 24.5)]; ln = Line([(x, z) for x, _, z in R(0)][::-1]+[(R(0)[-1][0], R(0)[-1][2])])
    for i in range(14):
        with p.at(ln.frame(ln.L*(i+.5)/14, 0)): strap(p, .1, Y1-P4-.1, 0, (P4+Y1)/2, -.012, .02)
    # the skirt that flares out round its head and slopes in to its lid, the two uptakes in it
    p.loft([R(Y1-.05, 1, -.02), R(Y1-.06, 1, .5), R(Y1+.06, 1, .52), R(Y1+1.15, 1, .1), R(Y1+1.2, 1, 0)], 'grey', caps=False); top = R(Y1+1.2, 1, 0); p.add(top, [tuple(range(n))[::-1]], 'grey'); [web_(p, x, Y1-.06, z, 1 if x > 0 else -1) for x, z in [pt(i) for i in range(0, n, 26)]] if 0 else None
    for i in range(0, n, 4): x, z = pt(i); a = math.atan2(x/hw, (z-zc)/hl); p.push(T(x, Y1-.08, z) @ RY(a)); web(p, [(0, 0), (.46, 0), (.46, -.05), (0, -.55)][::-1], .035); p.pop()
    yl = Y1+1.2
    for z0, z1 in ((-7.35, -4.95), (-4.1, -1.7)):
        o = chamfer(M([(1.75, z0), (1.75, z1)]), .35); p.add([(x*s, yl+d, (z0+z1)/2+(z-(z0+z1)/2)*s) for s, d in ((1.06, -.05), (1.06, .45), (1.0, .45), (.98, .02)) for x, z in o], [(k*len(o)+i, k*len(o)+(i+1) % len(o), (k+1)*len(o)+(i+1) % len(o), (k+1)*len(o)+i) for k in range(3) for i in range(len(o))], 'grey'); p.prism([(x*.99, z) for x, z in o], yl+.02, yl+.05, 'black', bottom=False)
        for i in range(1, 7): x = lerp(-1.75, 1.75, i/7); p.beam((x, yl+.38, z0), (x, yl+.38, z1), .05, .16, 'dark')
        p.beam((-1.75, yl+.36, (z0+z1)/2), (1.75, yl+.36, (z0+z1)/2), .05, .16, 'dark')
        # the cowl that stands round the fore half of each and dies away along its sides
        zm = (z0+z1)/2-.3; m = 16; e = [(1.86*math.sin(a), zm+(z1+.12-zm)*math.cos(a)**.6 if math.cos(a) > 1e-6 else zm) for a in [lerp(-pi/2, pi/2, i/m) for i in range(m+1)]]; hh = [.05+1.0*max(0, (z-zm)/(z1+.12-zm))**.7 for _, z in e]
        for o, f in ((0, 1), (.05, -1)): V = [(x*(1-o/1.8), yl+.4, z-o) for x, z in e]+[(x*(.97-o/1.8), yl+.42+h, z-o-.42*h) for (x, z), h in zip(e, hh)]; F_l = [(i, i+1, m+2+i, m+1+i) for i in range(m)]; p.add(V, F_l if f < 0 else [q[::-1] for q in F_l], 'grey')
        p.tube([(x*.97, yl+.42+h, z-.42*h-.02) for (x, z), h in zip(e, hh)], .045, 6, 'grey'); [p.beam((q*.9, yl+.42, z1+.2), (q*.86, yl+1.3, z1-.2), .05, .1, 'grey') for q in (-1, 0, 1)]
    for sg in (1, -1):
        for z, h, r in ((-4.55, 28.6, .1), (-1.35, 28.4, .09), (-7.6, 28.2, .08)): p.tube([(sg*.9, yl, z), (sg*.9, h, z), (sg*.9, h+.2, z-.12)], r, 9, 'grey')
        steam(p, [(sg*(hw+.16), P4+.2, -3.2), (sg*(hw+.16), Y1-.2, -3.2)], .1, .3, 1.7, sec=9); steam(p, [(sg*(hw+.14), P4+.2, -5.4), (sg*(hw+.14), 24.4, -5.4)], .08, .3, 1.7, sec=8); p.lathe([(.09, 0), (.09, .3), (.16, .5), (.16, .55), (0, .55)], sg*.6, 24.0, -.35, 'y', 14, 'brass')
        # the walk round it
        q = [pt(i) for i in range(n)]; q = [r for r in q if r[0] > -.01 and r[1] < -1.0]; q.sort(key=lambda r: math.atan2(r[0], -(r[1]-zc))); o = [(x+(.95 if x > 1 else .95*x), z-(1.0 if x < 1.6 else .6 if x < 2.4 else 0)) for x, z in q]; k = side(q, sg); g = side(o, sg); deck_plate(p, g+k[::-1], P4, .07, 'dark'); lines_on(p, [(x*.985, z+.03) for x, z in g], P4, every=1.2)
        for x, z in q[2::4]: a = math.atan2(x/hw, (z-zc)/hl); p.push(T(sg*x, P4-.07, z) @ RY(sg*a)); web(p, [(0, 0), (.8, 0), (.8, -.06), (0, -.7)][::-1], .04); p.pop()
        whip9(p, sg*3.45, P4+.1, -6.4, 6.4)
    p.rungs(0, P4+.3, Y1-.1, zc-hl, 'z-', .42, .34, .13); p.box(1.8, .06, .7, 0, 23.98, -.4, .015, 'grey')


# ---- the light guns' galleries abreast it, the pits abaft ---------------------------------------------------------------------------------------------------------------------------
GQ = [(3.8, -5.6), (8.6, -5.6), (9.8, -5.3), (10.3, -4.4), (10.3, 5.4), (9.6, 6.5), (8.4, 6.8), (3.8, 6.8)]


def galleries(out):
    A = P('Light_Gun_Galleries'); out.append(A)
    for sg in (1, -1):
        g = side(GQ, sg); deck_plate(A, g, GL, .12); s = GQ[1:-1]; a = [(x+.0, z) for x, z in s]; b = [(x+(.42 if x > 10 else .3), z+(.2 if z > 5 else -.2 if z < -4 else 0)) for x, z in s]; m = len(s)
        # its bulwark leans outboard as it climbs
        for o, f in ((0, 1), (.04, -1)): V = [(sg*(x-o), GL-.35, z) for x, z in a]+[(sg*(x-o), GL+1.05, z) for x, z in b]; F_l = [(i, i+1, m+i+1, m+i) for i in range(m-1)]; A.add(V, F_l if (f > 0) != (sg > 0) else [q[::-1] for q in F_l], 'grey')
        A.tube([(sg*x, GL+1.05, z) for x, z in b], .06, 7, 'grey'); ln = Line(side(a, sg)); n = 14
        for i in range(n+1):
            with A.at(ln.frame(ln.L*(.02+.96*i/n), GL)): web(A, [(-.05, 0), (-.5, 0), (-.5, .05), (.2, .95), (.24, .95)], .035)
        for i in range(8, 12): x, z = OE[i][:2]; oerlikon_seat(A, sg*x, GL, z); ready_box(A, sg*7.0, GL, z+.4, 1.1, .85, .45, sg*pi/2)
        for z in (-4.2, 5.6, 3.4): knee(A, (sg*(10.1 if z < 2 else 6.2), z), (sg*(10.3 if z < 2 else 10.2), z), GL-.12, .6, .06, True) if z > 2 else None
        for x, z in ((9.9, 3.2), (9.9, 6.2), (5.2, 6.4)): A.rod((sg*x, S1, z), (sg*x, GL-.12, z), .085, 8, 'grey')
        A.beam((sg*3.0, GL-.2, 6.6), (sg*9.9, GL-.2, 6.6), .12, .2, 'grey'); lines_on(A, [(sg*8.4, 6.75), (sg*7.9, 6.75)], GL, every=1.0) if 0 else None; stair(A, (sg*8.0, S1, 7.7 if 0 else 8.2), (sg*8.0, GL, 6.6), .62) if 0 else None
        pit(A, sg*4.75, 14.6, -7.1, sg*pi/2, 1.18, 1.1, 2.2); A.rungs(sg*4.75, 12.6, 15.6, -8.3, 'z-', .4, .33, .1)
        x, z, v = QUAD[2][:3]; quad_pit(A, sg*x, z, v, 2.8, (pi/2+.9, D(42)), n=9, floor=.3); [A.rod((sg*a, S1, b), (sg*a, v-.28, b), .085, 8, 'grey') for a, b in ((8.3, -14.6), (4.6, -14.8))]
        for a, b, r, h in ((9.4, -10.6, .45, 1.1), (3.6, -9.8, .42, 1.0), (9.2, -8.6, .36, .9)): mushroom(A, sg*a, 12.35, b, r, h)


# ---- her after house ---------------------------------------------------------------------------------------------------------------------------------------------------------------------
def after_house(out):
    A = P('Deckhouse_After'); out.append(A); q = [(13.2, -22.4), (13.2, ZB+.02)]; A.prism(M(q), 5.4, FD+.2, 'grey', bottom=False, top=False); deck_plate(A, M([(13.3, -22.5), (13.3, ZB+.05)]), FD+.3, .12); A.push(T(0, 0, -22.4) @ RY(pi)); [(A.push(T(x, 5.6, 0)), A.door(0, 0, 0, 'z+', .75, 1.6), A.pop()) for x in (-9.4, -5.2, 5.2, 9.4)]; [(A.push(T(x, 6.9, 0)), fn(A), A.pop()) for x, fn in ((-7.4, hoserack), (7.4, hoserack), (-3.8, stow), (3.8, stow), (-11.4, jboxes), (11.4, jboxes))]; A.pop()
    h = [(9.1, -20.0), (9.1, -13.6)]; A.prism(M(h), 8.0, 11.44, 'grey', bottom=False, top=False); deck_plate(A, M([(9.2, -20.1), (9.2, -13.7)]), 11.56, .14); W = Wall(A, h, 8.2, 11.4); W.door(W.z(-19.0), W.z(-14.6)); W.put(W.z(-16.9), 9.9, louvre, 1.7, 1.3, 7, w=1.9); W.fill(448, ('stow', 'hose', 'jbox', 'pipes'), .3, .9); W.ports(1.6, 1.6); W.plates(1.5)
    A.push(T(0, 0, -20.0) @ RY(pi)); [(A.push(T(x, 8.45, 0)), A.door(0, 0, 0, 'z+', .72, 1.6), A.pop()) for x in (-3.4, 3.4, -7.8, 7.8)]; [(A.push(T(x, 9.9, 0)), hung_float(A, 1.2, 2.2), A.pop()) for x in (-5.6, 5.6)]; A.pop()
    for sg in (1, -1):
        # the two light guns' eight-sided pit
        o = [(7.6, -20.6), (6.5, -19.4), (6.5, -15.4), (7.6, -14.2)]; e = [(10.4, -20.6), (11.4, -19.4), (11.4, -15.4), (10.4, -14.2)]; f = e[:]; g = side(o[::-1]+f, sg) if 0 else side(e+o[::-1], sg); deck_plate(A, g, 11.6, .16); screen(A, side([(7.6, -20.6)]+e+[(7.6, -14.2)]+[(6.5, -15.4), (6.5, -18.0)], sg), 11.44, 12.95, every=1.0); [knee(A, (sg*9.1, z), (sg*11.3, z), 11.44, 1.3, .06) for z in (-19.0, -17.4, -15.8)]
        for i in (12, 13): oerlikon_seat(A, sg*OE[i][0], 11.6, OE[i][1])
        ready_box(A, sg*7.3, 11.6, -17.2, 1.2, .85, .5, sg*pi/2); [(A.push(T(sg*5.2, 11.85+.42*k, -17.4)), raft_flat(A, 0, 0, 0, 1.4, 2.6, .2), A.pop()) for k in range(2)]
        # the guns outboard of the break: one in a pit in the angle of her side, one on the corner of the house abaft it
        x, z, v = OE[14][:3]; q = [(13.4, -23.4), (15.6, -23.4), (16.05, -22.8), (16.1, -20.5), (13.4, -20.5)]; A.prism(side(q, sg), 5.4, v-.02, 'grey', bottom=False); deck_plate(A, side(q, sg), v, .1); screen(A, side([(13.4, -23.4), (15.6, -23.4), (16.05, -22.8), (16.1, -20.5)], sg), v-.1, v+1.4, every=.8); oerlikon_seat(A, sg*x, v, z)
        x, z, v = OE[15][:3]; tub(A, sg*x, v, z, 1.5, 1.2, *((-1.5, 2.6) if sg > 0 else (-2.6, 1.5)), 26, .12, cone=.5); oerlikon_seat(A, sg*x, v, z)
        stair(A, (sg*2.9 if 0 else sg*6.6, FD+.3, -21.6), (sg*6.6, 11.56, -20.0), .62) if 0 else None; stair(A, (sg*8.4, MD(8.4, -25.0), -24.6), (sg*8.4, FD+.3, -22.4), .7); lines_on(A, [(sg*7.8, -22.4), (sg*2.2, -22.4)], FD+.3, every=1.3); mushroom(A, sg*11.6, FD+.2, -18.4, .45, 1.1); mushroom(A, sg*10.6, FD+.2, -20.9 if 0 else -14.6 if 0 else -19.9, .4, 1.0)
    # the narrow house behind it, up through the light guns' deck
    q = [(1.15, -29.4), (2.09, -28.0), (2.09, -20.0)]; A.prism(M(q), 5.4, A2-.12, 'grey', bottom=False); W = Wall(A, q, 5.5, A1-.2); W.door(W.z(-24.0)); W.fill(449, ('jbox', 'hose', 'stow'), .3, .9); W.ports(1.6, 1.6); W.plates(1.5); W = Wall(A, q, A1, A2-.2); W.door(W.z(-21.6)); W.put(W.z(-24.4), 13.4, hung_float, 1.1, 1.6, w=1.7); W.fill(450, ('jbox', 'hose', 'pipes'), .3, .9); W.ports(2.6, 1.5); W.plates(1.5)
    o = [(1.6, -32.2), (3.9, -31.0), (5.3, -28.7), (5.3, -21.8), (2.0, -20.1)]; deck_plate(A, M(o), A1, .13); s = o[:-1]
    for sg in (1, -1):
        screen(A, side(o[1:-1], sg), A1-.5, A1+1.15, every=1.0); [oerlikon_seat(A, sg*OE[i][0], A1, OE[i][1]) for i in (16, 17)]; [knee(A, (sg*2.05, z), (sg*5.2, z), A1-.13, 1.4, .06) for z in (-27.6, -24.4)]; [pillar(A, sg*4.9, a, A1-.13, z, .09) for a, z in ((5.5, -28.6), (5.5, -22.8))]; ready_box(A, sg*2.7, A1, -26.8, 1.0, .85, .45, sg*pi/2); stair(A, (sg*3.6, FD+.3, -21.9), (sg*3.6, 11.3, -20.3) if 0 else (sg*4.4, FD+.3, -20.9), .6) if 0 else None
    screen(A, [(-3.9, -31.0), (-1.6, -32.2), (1.6, -32.2), (3.9, -31.0)][::-1], A1-.5, A1+1.15, every=1.0)
    # the after quad over it
    o = [(1.2, -32.9), (2.4, -32.0), (2.9, -30.6), (2.9, -27.4), (2.05, -26.4)]; deck_plate(A, M(o), A2, .13); q = [(-2.05, -26.6)]+[(-x, z) for x, z in reversed(o[:4])]+o[:4]+[(2.05, -26.6)]; screen(A, q[::-1], A2-.45, A2+1.35, every=.9); seat4(A, 0, A2, -30.07); [knee(A, (sg*1.4, -29.0), (sg*2.2, -31.8), A2-.13, 1.4, .06) for sg in (1, -1)]; [knee(A, (sg*2.05, -28.0), (sg*2.85, -28.0), A2-.13, .7, .05) for sg in (1, -1)]; [ready_box(A, sg*2.2, A2, -28.0, .9, .85, .42, sg*pi/2) for sg in (1, -1)]


def after_tower(out):
    B = P('After_Tower'); out.append(B); q = [(1.75, -26.2), (2.05, -25.6), (2.05, -14.4), (1.6, -14.0)]; B.prism(M([(2.05, -23.1)]+q[2:]), A1+.2, A3-.1, 'grey', bottom=False, top=False); B.prism(M(q[:2]+[(2.05, -23.08)]), A1+.2, 16.8, 'grey', bottom=False, top=False); deck_plate(B, M([(1.8, -26.3), (2.12, -25.65), (2.12, -23.1)]), 16.86, .1); W = Wall(B, [(2.05, -23.0), (2.05, -14.5)], 11.6, A3-.14); W.door(W.z(-18.6), W.z(-15.2)); W.ladder(W.z(-20.2)); W.put(W.z(-16.9), 16.6, duct, 1.1, 1.6, .7, w=1.3); W.put(W.z(-21.8), 16.4, louvre, 1.5, 1.3, 7, w=1.7); W.fill(451, ('jbox', 'hose', 'pipes', 'buoy', 'stow', 'pipes3'), .3, .9); W.ports(4.9, 1.9); W.plates(1.6, laps=(14.6,))
    B.push(T(0, 0, -14.0)); [(B.push(T(0, y, 0)), B.door(0, 0, 0, 'z+', .7, 1.6), B.pop()) for y in (11.8, 15.4)]; [B.port(x, 14.4, 0, 'z+', .17) for x in (-1.0, 1.0)]; B.pop()
    # the shelf of plate and the walk along its flanks
    for sg in (1, -1): deck_plate(B, side([(2.05, -17.6), (3.0, -17.4), (3.0, -14.4), (2.05, -14.0)], sg), 15.35, .08, 'dark'); lines_on(B, side([(2.1, -17.55), (2.94, -17.35), (2.94, -14.45), (2.1, -14.05)], sg), 15.35, every=1.1); [knee(B, (sg*2.05, z), (sg*2.9, z), 15.27, .6, .05) for z in (-17.0, -15.8, -14.8)]
    # the lamps' deck
    o = [(1.6, -23.2), (2.7, -22.4), (2.7, -20.4), (2.35, -19.6), (2.35, -16.6), (3.3, -15.4), (3.3, -12.9), (2.6, -12.3), (.8, -12.0)]; deck_plate(B, M(o), A3, .13); lines_on(B, [(x*.97, z) for x, z in o]+[(-x*.97, z) for x, z in reversed(o)], A3, every=1.2)
    for sg in (1, -1): LAMPS.append((sg*2.45, A3+.02, -13.5, sg)); knee(B, (sg*1.9, -14.0), (sg*2.6, -12.4), A3-.13, 1.4, .06); knee(B, (sg*2.05, -21.4), (sg*2.65, -21.4), A3-.13, .6, .05); lookout(B, sg*2.1, A3, -17.6, sg*pi/2); B.rod((sg*3.0, 15.4, -14.6), (sg*3.1, A3-.14, -13.2), .06, 6, 'grey')
    tube_house(B, -21.4, A3-.05, 19.15, 1.45, rings=(18.7,), door=None, rungs=pi/2); mk37f(B, 0, 19.15, -21.4, 12, -1); pit(B, 0, 17.2, -24.6, pi, 1.3, 1.15, 0, .36)
    # her after main director's tower: a cone of plate, its fore side the steeper
    def ring(v, w, zf, za, c=.4): return [(x, v, z) for x, z in M([(w-c*.8, za), (w, za+c), (w, zf-c), (w-c, zf)])]
    A_ = [(A3, 1.6, -14.4, -18.5), (20.2, 1.5, -14.9, -18.4), (22.6, 1.35, -15.4, -18.2)]; R = [ring(*q) for q in A_]; B.loft(R, 'grey', caps=False); f = [table([(q[0], q[k]) for q in A_]) for k in (1, 2, 3)]; [B.tube([tuple(R[k][i]) for k in range(3)], .028, 4, 'grey') for i in range(8)]
    for v in (19.2, 20.4, 21.6): o = ring(v, f[0](v), f[1](v), f[2](v)); B.tube([(x*1.004, y, z) for x, y, z in o], .022, 4, 'grey', closed=True)
    for sg in (1, -1):
        [(B.push(T(sg*(f[0](v)+.01), v, z) @ RY(sg*pi/2) @ RX(-.06)), B.port(0, 0, 0, 'z+', .16), B.pop()) for v, z in ((21.4, -16.0), (21.4, -17.2))]; B.tube([(sg*(f[0](18.3)+.1), 18.3, -14.9), (sg*(f[0](22.4)+.1), 22.4, -17.6)], .05, 6, 'grey'); B.tube([(sg*(f[0](18.3)+.1), 18.3, -18.0), (sg*(f[0](22.4)+.1), 22.4, -15.9)], .05, 6, 'grey'); B.push(T(sg*(f[0](19)+.02), A3+.12, -16.6) @ RY(sg*pi/2)); B.door(0, 0, 0, 'z+', .62, 1.5); B.pop()
        q = side([(.5, -18.2), (.5, -19.5), (1.7, -19.5), (1.9, -18.0), (1.3, -17.6)], sg); deck_plate(B, q[::-1], 20.6, .07, 'dark'); lines_on(B, side([(.55, -19.45), (1.65, -19.45), (1.85, -18.0)], sg), 20.6, h=.95, every=1.0); knee(B, (sg*1.1, -18.3), (sg*1.1, -19.4), 20.53, .6, .05)
    B.push(T(0, 0, -18.4) @ RY(pi)); B.rungs(0, A3+.3, 22.8, .05, 'z+', .42, .33, .12); B.pop(); o = M([(1.5, -18.8), (1.9, -18.0), (1.9, -15.6), (1.5, -14.9)]); deck_plate(B, o, 22.7, .12); lines_on(B, [(x*.96, z) for x, z in o+[o[0]]], 22.7, every=1.0); tower(B, [(22.7, 1.1, -16.8), (23.1, 1.05, -16.8), (23.15, 1.05, -16.8)]); us.mk34(B, 0, 23.15, -16.8, -1)
    m = P('Mainmast'); out.append(m); pole_mast(m, 14.2, ZN, 37.0, .34, .18, foot=False, rungs='z+'); m.beam((0, 14.8, ZN), (0, 14.8, -14.1), .4, .4, 'grey'); m.beam((0, A3-.2, ZN), (0, A3-.2, -13.2), .5, .2, 'grey'); m.side([(-14.6, 20.7), (-14.6, 21.5), (ZN, 21.6), (ZN, 21.0)], .12, 0, [[(c+.2*math.cos(a), 21.1+.2*math.sin(a)) for a in [2*pi*i/10 for i in range(10)]] for c in (-14.0, -13.3)], mat='grey')
    [m.rod((q*2.6, A3, -12.6), (q*.12, 26.4, ZN), .08, 8, 'grey') for q in (1, -1)]; crosstree(m, 36.9, ZN, -1.4, 1.4, .9, 1.6); yard(m, 31.4, ZN-.35, 6.0); radar_sg(m, 0, 37.05, ZN, pi); m.rod((0, 37, ZN-.9), (0, 41.6, ZN-.9), .05, 6, 'grey')


# ---- her quarterdeck -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def quarterdeck(out):
    F = P('Quarterdeck'); out.append(F); SH.barbette(F, TT[2][0], TT[2][1], 4.8, 4.95); SH.barbette(F, TT[3][0], TT[3][1], 4.8, 4.95); z = TT[2][0]
    for k in range(16):
        a = 2*pi*(k+.5)/16
        with F.at(T(0, 0, z) @ RY(a)): (lambda k_: (F.push(T(0, 7.1, 4.81)), (stow, hoserack, spares_, pipes)[k_ % 4](F), F.pop()))(k)
    for sg in (1, -1):
        SH.deck_quad(F, sg, *QUAD[3][:2], r=2.72, gap=(-pi/2+.3, D(44)))
        # the light gun's screen against it, the sight's pit, her boats on their skids, the king post that hoists them
        low_screen(F, side([(8.4, -40.6), (9.4, -41.2), (11.2, -40.9), (12.0, -39.8), (12.0, -38.6)], sg), MD); oerlikon_seat(F, sg*10.1, MD(10.1, -39.2), -39.2); pit(F, sg*8.3, 7.2, -35.0, sg*pi/2, 1.25, 1.1, 1.75)
        for x, l, cv in ((6.4, 7.6, sg > 0), (8.7, 7.4, sg < 0)): chocks(F, sg*x, MD(x, -27.6)+.9, -27.6, 6.4, 2.0, .9, 0, .4); open_boat(F, sg*x, MD(x, -27.6)+1.3, -27.6, l, 2.0, .95, 0, cover=cv, inside=not cv)
        for z_ in (-29.8, -25.4): F.beam((sg*5.2, 6.28, z_), (sg*9.9, 6.28, z_), .16, .2, 'grey'); [F.rod((sg*x, 5.4, z_), (sg*x, 6.2, z_), .08, 7, 'grey') for x in (5.4, 7.6, 9.8)]
        x, z_ = 10.35, -24.75; F.lathe([(.55, 0), (.55, .1), (.36, .3), (.32, .5), (.3, 6.2), (.36, 6.25), (.36, 6.5), (0, 6.6)], sg*x, 5.42, z_, 'y', 22, 'grey'); F.tube(bend([(sg*x, 11.4, z_), (sg*x, 12.2, z_-.6), (sg*(x-1.6), 12.4, z_-5.6)], .4, 4), .2, 12, 'grey'); wire(F, (sg*(x-1.6), 12.3, z_-5.5), (sg*(x-1.6), 8.2, z_-5.5), 0, .016); F.box(.24, .4, .2, sg*(x-1.6), 8.0, z_-5.5, .04, 'dark'); F.push(T(sg*x, 0, z_) @ RY(sg*pi/2)); F.rungs(0, 6.0, 11.6, .31, 'z+', .38, .34, .1); F.pop()
        v = 5.7; x, z_ = OE[19][:2]; tub(F, sg*x, v, z_, 1.9, 1.3, *((-1.4, 2.8) if sg > 0 else (-2.8, 1.4)), 30, .14, cone=1.6); oerlikon_seat(F, sg*x, v, z_); ready_box(F, sg*2.6, MD(2.6, -88.9), -88.8, 1.0, .85, .45, 0)
    SH.put(F, vents=((4.4, -33.2, .5, 1.15), (6.2, -46.6, .5, 1.2), (10.4, -46.0, .5, 1.15), (8.6, -58.8, .55, 1.25), (7.0, -64.6, .5, 1.15), (4.4, -71.6 if 0 else -68.0, .42, 1.0), (13.0, -27.2, .42, 1.05), (3.0, -86.6, .4, 1.0)), hatches=((12.6, -30.4, 1.0, 1.4), (9.4, -50.4, 1.1, 1.5), (5.6, -61.8, 1.1, 1.5), (5.6, -74.4, 1.0, 1.4)), mid=((-64.8, 1.2, 1.7), (-88.0, .9, 1.2)), hoses=((11.4, -43.6), (9.2, -61.0), (9.0, -66.2)), reels=((10.6, -53.4), (7.4, -70.0), (4.6, -84.4)), geese=((7.4, -48.4), (8.0, -62.4 if 0 else -66.8), (3.6, -70.6)),
           rafts=((9.6, -55.8, .05, 3), (3.4, -34.6 if 0 else -61.4, 0, 2)), boxes=((9.7, -37.4 if 0 else -33.2, None),), lockers=((8.0, -52.6, 1.5), (6.4, -66.0, 1.4)))
    SH.rails(F, (-23.8, -88.8)); SH.gear(F, (-28.6, -46.6, -61.4, -78.0), (-31.8, -57.6, -72.6, -84.6), nets=(-68.4, -49.0)); SH.staffs(F, None, -92.7, hs=6.2)
    v = MD(0, -79.8); F.lathe([(2.0, -.1), (2.0, .14), (1.8, .22), (0, .22)], 0, v, -79.8, 'y', 44, 'grey'); F.bolts(30, 1.9, 0, v+.14, -79.8, r=.03); us.stern_crane(F, 0, MD(0, -90.8)+.02, -90.8, 0.0, 10.4, 8.0)


def rigging(out):
    w = P('Rigging'); out.append(w)
    for q in (-1, 1):
        a, b = (q*4.6, 41.6, .8), (q*5.2, 31.4, -12.9); wire(w, egg(w, a, b, 2), egg(w, b, a, 2), .3, .012, 8, sec=4)
        wire(w, (q*.2, 33.4, 8.0), (q*.4, 8.7, 92.0), 2.2, .013, 16); wire(w, (q*.2, 31.4, -12.9), (q*.12, 14.3, -90.6), .5, .013, 14); stay(w, (q*3.4, P4+1.0, -1.2), (q*.15, 40.6, 1.0), .015); stay(w, (q*2.6, A3, -20.6), (q*.15, 30.6, ZN), .015)
        for t in (.5, .68, .85): wire(w, (q*5.2*t, 41.5, .8), (q*(2.6+1.4*t), P4+.1 if 0 else 23.4, -1.0), 0, .009)
