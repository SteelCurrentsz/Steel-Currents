"""Steel Currents: Naval Battles. USS Des Moines (CA-134) as her class was completed in 1948: nine rapid-fire 8-inch in
three triples, twelve 5-inch in six twins, twenty 3-inch/50 in ten twins and eight Oerlikons, a long low bridge of two
glazed decks, two tall cones with her main battery's directors on them, one broad funnel between.

How her levels, her houses and her guns lie is off the Navy's photographs of her and the Salem and a detailed model of
the Salem looked at from every side. Metres from the middle of her length (z), her centreline (x, port) and her
waterline (y)."""
from usn_decks import *
from desmoines_lines import L, STATIONS, STERN, f_
from usn_late import *
import usn_late as ul

SH = Ship(L, f_); MD, ME, F_ = SH.MD, SH.ME, SH.F
S1, S3, S4, S5 = 10.0, 14.5, 16.85, 19.05                                           # her superstructure deck; her flag bridge; her navigating bridge; the open one over it
A3, A4 = 12.75, 14.2                                                              # aft: the deck her after 5-inch director stands on; the long roof before it
G0 = 10.25                                                                        # the floors of her 3-inch pits
TT = [(59.57, 8.05), (44.93, 10.85), (-55.88, 7.95)]
WING = [(8.9, 21.42, 0), (9.36, -25.53, pi)]
TR = [(7.145, 13.81, G0, pi/2), (7.92, 4.05, G0, pi/2), (8.4, -10.04, G0, pi/2), (6.36, -17.86, G0, pi/2), (4.7, -104.0, None, 2.7)]
OE = [(8.7, 36.8, None, 1.3), (8.7, 33.4, None, 1.4), (7.04, -35.48, None, 1.6), (8.6, -67.3, None, 1.9)]
at = lambda x, z, v: MD(x, z) if v is None else v
KINDS = {**ul.KINDS, **{k: uf.KINDS[k] for k in ('s38f', 'oer1')}}
SEATS = [('t203rf', f'Turret_{i+1}', 0, v, z, 0 if i < 2 else pi) for i, (z, v) in enumerate(TT)]+[('s38f', 'Five_F', 0, 12.3+RING, 31.88, 0), ('s38f', 'Five_A', 0, S1+RING, -42.81, pi)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z, a) in enumerate(WING): SEATS.append(('s38f', f'Five_{s}{i+1}', sg*x, MD(x, z)+RING+.05, z, a))
    for i, (x, z, v, a) in enumerate(TR): SEATS.append(('dp76f', f'Three_{s}{i+1}', sg*x, at(x, z, v)+.02, z, sg*a))
    for i, (x, z, v, a) in enumerate(OE): SEATS.append(('oer1', f'Oerlikon_{s}{i+1}', sg*x, at(x, z, v)+.03, z, sg*a))
SHEET = {'main': ['t203rf'], 'sec': ['s38f'], 'names': ['A', 'B', 'C'], 'aa': [
    ('dp76f', '3"/50 Mk 22', 76, 1.3, 6000, 'tri', (-.26, 1.48), ['Her ten twin 3-inch/50s: four a side about her superstructure and a pair on her fantail.'], 'dp'),
    ('oer1', '20mm Oerlikon', 20, .12, 1800, 'oer', None, ['Her eight single Oerlikons.'])]}
FIT = dict(seed=134, dense=1.3, bridges=('Bridge', 'Navigating_Bridge', 'Open_Bridge', 'After_Control'))
VIEWS = {'bow': ((74, 28, 164), (0, 7, 26), 32), 'quarter': ((-78, 30, -166), (0, 7, -26), 32), 'port': ((288, 16, 0), (0, 11, 0), 44), 'stbd': ((-288, 16, 0), (0, 11, 0), 44), 'top': ((0, 300, 0), (0, 0, .01), 43), 'under': ((40, -16, -138), (0, -4, -82), 34),
         'bridge': ((34, 28, 62), (0, 14, 18), 36), 'bridgeaft': ((-36, 34, -18), (0, 15, 12), 40), 'fcsl': ((22, 20, 122), (0, 7, 84), 40), 'waist': ((40, 24, -22), (0, 10, -2), 44), 'waist2': ((-40, 22, 24), (0, 10, -2), 44),
         'after': ((32, 26, -70), (0, 11, -30), 38), 'quarterdeck': ((-30, 28, -110), (0, 7, -72), 42), 'stern': ((24, 18, -136), (0, 7, -100), 38), 'mast': ((34, 44, 44), (0, 30, 6), 40), 'nav': ((18, 22, 48), (0, 15.5, 22), 36), 'house': ((36, 13, 26), (6, 9, 12), 40), 'fun': ((-28, 32, 14), (0, 17, -8), 42), 'tw': ((20, 30, 34), (0, 24, 14), 38)}
LAMPS = []


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=36, camber=.018, across=12, paint=lambda z: 'deck' if z > 76 else 'wood'); H.crease = 40; out.append(H)
    underwater(out); sides(out); forecastle(out); fore_house(out); long_house(out); bridge(out); nav_bridge(out); open_bridge(out); tubs(out); funnel(out); after_control(out); masts(out); decks_(out); rigging(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t203rf': 30, 's38f': 30})


def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); foot = table([(-38, -7.0), (-73, -7.0), (-75.2, -6.8), (-76.4, -5.9), (-78.2, -4.4)]); w = table([(-38, .7), (-55, .75), (-68, .6), (-78.2, .22)]); R = []
    for z in (-38, -43, -48, -53, -58, -63, -67, -70, -73, -75.2, -76.4, -78.2):
        h0, h1 = foot(z), L.y(L.k(f_(z)))+1.1; hh = [lerp(h0, h1, t) for t in (0, .03, .2, .5, .8, 1)]; q = [w(z)*.7]+[w(z)]*5; R.append([(a, h, z) for a, h in zip(q, hh)]+[(-a, h, z) for a, h in reversed(list(zip(q, hh)))])
    K.loft(R, 'hull'); rudder(K, [(-6.85, -91.9), (-4.4, -91.4), (-1.9, -91.0)], [(-6.85, -99.4), (-3.4, -99.53), (-1.0, -99.4)], .8); K.lathe([(.46, -2.4), (.46, -.6)], 0, 0, -94.6, 'y', 20, 'hull')
    for sg in (1, -1):
        for x0, y0, z0, x1, y1, z1, arms in ((7.9, -4.2, -52, 8.27, -4.72, -70.7, (-68.8, -60.4)), (4.5, -4.5, -62, 4.87, -4.89, -87.7, (-85.8, -76.4))):
            a, b = Vector((sg*x0, y0, z0)), Vector((sg*x1, y1, z1)); u = (b-a).normalized(); c = lambda z: a.lerp(b, (z-a.z)/(b.z-a.z)); K.tube([tuple(a), tuple(b)], .2, 16, 'hull'); K.tube([tuple(c(z0)+Vector((0, .5, 0))), tuple(c(z0-2.2)), tuple(c(z0-4.2)), tuple(c(z0-5.0))], .38, 18, 'hull')
            for z in arms:
                q = c(z); K.tube([tuple(q-u*.8), tuple(q-u*.6), tuple(q+u*.6), tuple(q+u*.8)], .37, 18, 'hull')
                for X in (x1-1.6, x1+.9):
                    e = Vector((sg*X, 0, z+.2)); e.y = next((v for v in [q.y+.02*k for k in range(500)] if L.half(e.z, v) > X), q.y+2.5)+.25; foil(K, q, e, .85, .14)
    bilge_keel(K, L, -30, 36, y=lambda z: -5.9, d=.85)


def sides(out):
    F = P('Hull_Fittings'); out.append(F); SH.side(F, -108.0, 108.6, ports=((40, 98, 3.6, 1.75), (-100, -46, 4.2, 1.8), (56, 92, 7.0, 4.2)), steps=(80, 34, -34, -92), guard=((-84, -72),), stem=(-6.4, -5, -3, -1, 1, 3, 5, 7, 9), cable=(4.6, -100, 98), strakes=((3.4, -58, 54), (-.6, -58, 54)))
    SH.numbers(out, '134', (96.4, 5.4, 1.3), (-100.0, 4.4, .95))
    for sg in (1, -1):                                                              # the sponsons her wing five-inch's rings overhang on
        for x, z in ((8.9, 21.42), (9.36, -25.53)):
            o = [(ME(z)-.25, z-3.7), (x+2.9, z-2.4), (x+2.9, z+2.4), (ME(z)-.25, z+3.7)]; y1 = MD(9, z); F.prism(side(o, sg), y1-.14, y1+.005, 'grey'); F.loft([[(sg*a, y1-.14, b) for a, b in o], [(sg*(L.half(b, y1-2.2)-.05), y1-2.2, lerp(b, z, .3)) for a, b in o]], 'grey', caps=False); F.tube([(sg*a, y1, b) for a, b in o], .05, 5, 'grey')


def forecastle(out):
    F = P('Forecastle'); out.append(F); anchor(F, L, 99.6, 6.7, 1.08); SH.tackle(F, 97.2, 84.6, (93.4, 89.0), (2.7, 82.6), 1.0, 1.9, .072, 1.0); SH.staffs(F, 108.6, None, 6.4); SH.breakwater(F, 75.6, 6.0, 3.0)
    n = 24; o = [(ME(z)-.04, z) for z in [lerp(100.5, 108.8, i/n) for i in range(n+1)]]; q = o+[(-x, z) for x, z in reversed(o)]; F.wall(q, lambda a, b: MD(a, b)-.05, lambda a, b: MD(a, b)+lerp(.12, 1.05, min(1, (b-100.5)/3.4)), .04); F.tube([(a, MD(a, b)+lerp(.12, 1.05, min(1, (b-100.5)/3.4)), b) for a, b in q], .05, 6, 'grey')
    for x, z, yw in ((0, 93.0, 0), (0, 80.6, 0)): pass
    SH.put(F, vents=((2.4, 78.6, .5, 1.15), (4.6, 72.2, .4, 1.0), (5.8, 66.6, .45, 1.1), (6.4, 53.2, .42, 1.05), (7.6, 49.6, .36, .95), (5.6, 40.9, .4, 1.0), (3.6, 71.0, .3, .8), (9.2, 30.2, .4, 1.0), (7.9, 28.4, .34, .9)), hatches=((5.0, 69.4, 1.0, 1.4), (7.2, 56.4, 1.0, 1.4), (7.4, 45.6, 1.0, 1.4), (9.0, 27.6, .95, 1.3)), mid=((103.6, .85, 1.0), (91.0, .9, 1.2), (79.6, 1.0, 1.4), (72.0, 1.0, 1.4)),
           hoses=((5.6, 74.0), (7.6, 52.0), (7.6, 41.8)), reels=((4.2, 86.6), (6.6, 62.6), (9.2, 25.8)), geese=((3.2, 99.0), (6.0, 70.4), (8.4, 40.0)), rafts=((6.6, 59.8, -.08, 2), (8.0, 47.6, -.06, 2)), boxes=((7.2, 35.2, None), (7.0, 38.8, None)), vanes=((6.2, 64.6),), lockers=((5.2, 76.4, 1.4), (6.7, 50.6, 1.2)), guns=[OE[i][:2] for i in (0, 1)])
    SH.screens(F, [(7.3, 31.8), (9.0, 31.9), (9.75, 32.7), (9.6, 37.4), (8.9, 38.3), (7.4, 38.2)])
    pit(F, 0, 10.9, 96.4, 0, 1.0, 1.1, 1.35) if 0 else [pit(F, sg*2.9, MD(3, 88.2)+1.7, 88.2, sg*.5, .95, 1.05, 1.7) for sg in (1, -1)]
    SH.rails(F, (100.2, 25.6)); SH.gear(F, (98.4, 86.0, 68.6, 52.6, 38.8), (94.4, 74.6, 56.8, 43.0), nets=(63.6, 54.6)); SH.barbette(F, TT[0][0], TT[0][1], 3.98); SH.barbette(F, TT[1][0], TT[1][1], 3.98, 4.15)


# ---- the block under her fore five-inch, between her second turret and her bridge -----------------------------------------------------------
HF = [(6.5, 26.6), (6.5, 34.4), (4.95, 40.2), (4.4, 40.6), (.01, 41.0)]


def fore_house(out):
    A = P('Deckhouse_Main'); out.append(A); o = chamfer(HF, .3); A.prism(M(o), lambda x, z: MD(x, z)-.06, S1-.05, 'grey', top=False, bottom=False); d = [(x+.13 if x > .1 else x, z+(.13 if z > 39 else -.15 if z < 27 else 0)) for x, z in o]; deck_plate(A, M(d), S1, .12)
    W = Wall(A, o[:-1], 7.2, S1-.1); W.door(W.z(28.4), W.z(33.4), W.z(38.6)); W.ladder(W.z(30.8)); W.put(W.z(36.2), 8.5, louvre, 1.3, 1.0, 6, w=1.5); W.fill(61, ('jbox', 'hose', 'stow', 'pipes', 'buoy', 'spares', 'lamp'), .35, .92); W.ports(1.45, 1.6); W.plates(1.8)
    A.push(T(0, 0, 26.45) @ RY(pi)); [(A.push(T(x, 7.3, 0)), A.door(0, 0, 0, 'z+', .7, 1.6), A.pop()) for x in (-4.0, 4.0)]; [(A.push(T(x, 8.6, 0)), stow(A, 1.0, .8, .3), A.pop()) for x in (-5.5, 5.5)]; A.pop()
    # the drum her fore five-inch stands on, the round walk about it
    z = 31.88; A.lathe([(2.55, 0), (2.55, 1.6), (3.5, 2.18), (3.55, 2.2), (3.55, 2.3), (0, 2.3)], 0, S1, z, 'y', 52, 'grey'); ring_(A, 0, 12.3, z); lines_on(A, ring_of(0, z, 3.48, .35, 2*pi-.35, 34), 12.3, every=1.25)
    for k in range(12):
        with A.at(T(0, 0, z) @ RY(2*pi*k/12+.2)): strap(A, .1, 1.5, 0, S1+.8, 2.55, .02); web(A, [(2.5, 12.15), (3.45, 12.15), (3.45, 12.05), (2.5, 11.3)][::-1], .05)
    for sg in (1, -1):
        with A.at(T(0, 0, z) @ RY(sg*2.2)): A.rungs(0, S1+.2, 13.2, 3.56, 'z+', .42, .33, .11)
        oer_x, zz = 4.95, 28.2; pit(A, sg*oer_x, S1+.9, zz, sg*1.2, 1.35, 1.15, .9); floats_box(A, sg*4.9, S1, 36.0, sg); floats_box(A, sg*5.2, S1, 32.6, sg)
        mushroom(A, sg*3.2, S1, 38.6, .4, 1.0); mushroom(A, sg*3.6, S1, 28.6, .34, .85); hosereel(A, sg*1.6, S1, 27.4, 0, .4, .6); stair(A, (sg*7.6, MD(7.6, 28.0), 27.2), (sg*6.2, S1, 27.2), .7) if 0 else None
    h = [(sg*4.95, 28.2, 1.4) for sg in (1, -1)]; rails(A, [(x*.985, w) for x, w in M(d)], S1, holes=h+[(0, 41.0, 3.2)], every=1.6)


def floats_box(A, x, y, z, sg):
    """Net floats in their long open basket on legs."""
    A.box(1.2, .8, 2.9, x, y+.95, z, .03, 'grey'); [A.cube(.03, .78, .06, x+sg*.62, y+.95, z+e, 'grey') for e in (-1.3, -.65, 0, .65, 1.3)]; [A.beam((x+a, y, z+e), (x+a, y+.56, z+e), .07, .07, 'grey') for a in (-.5, .5) for e in (-1.2, 1.2)]
    A.box(1.0, .16, 2.7, x, y+1.4, z, .06, 'canvas'); [A.box(1.04, .1, .12, x, y+1.46, z+e, .03, 'canvas') for e in (-.9, -.3, .3, .9)]


# ---- the long house her funnel and her towers stand in ----------------------------------------------------------------------------------------
H1 = [(2.35, -48.0), (3.0, -47.3), (3.0, -46.2), (4.2, -44.6), (4.2, -42.0), (2.5, -39.9), (2.45, -10.4)]
H2 = [(2.45, 1.5), (2.45, 25.4), (1.7, 26.4), (.01, 26.5)]


def long_house(out):
    A = P('Deckhouse_Long'); out.append(A); q = [(2.45, -10.4), (2.45, 1.5)]; A.prism(M(q), lambda x, z: MD(x, z)-.06, 12.0, 'grey', bottom=False); W = Wall(A, q, 7.2, 11.95); W.took += [(W.z(-10.0), 3.0)]; W.door(W.z(-4.4), W.z(.6)); W.put(W.z(-6.6), 8.7, stow, 1.4, .9, w=1.6); W.fill(62, ('pipes', 'hose', 'jbox', 'duct', 'spares'), .3, .9); W.ports(1.45, 1.6); W.plates(1.8, laps=(9.6,)); [lines_on(A, [(sg*2.38, -2.2), (sg*2.38, 1.5)], 12.0, every=1.2) for sg in (1, -1)]
    # forward: up to her flag bridge in one wall
    o = chamfer(H2, .3); A.prism(M(o), lambda x, z: MD(x, z)-.06 if z < 26.55 else 7.1, S3-.05, 'grey', top=False, bottom=False); W = Wall(A, o[:-1], 7.2, S3-.1); W.took += [(W.z(13.8), 6.6), (W.z(4.05), 6.4)]; W.door(W.z(8.9), W.z(18.6), W.z(22.6)); W.ladder(W.z(24.6)); W.put(W.z(20.6), 8.7, louvre, 1.5, 1.2, 7, w=1.7); W.fill(63, ('pipes', 'hose', 'jbox', 'stow', 'duct', 'buoy'), .3, .92); W.ports(1.45, 1.5); W.plates(1.8, laps=(9.7, 12.1))
    V = Wall(A, [(2.45, 1.8), (2.45, 25.2)], 10.3, S3-.1); V.door(V.z(9.0), V.z(17.6)); V.took += [(V.z(20.4), .1)]; [V.put(V.z(z), 12.0, lambda p: hung_float(p, 1.45, 2.5), w=1.7) for z in (20.6, 22.9)]; V.ladder(V.z(24.7)) if 0 else None; V.fill(64, ('hose', 'jbox', 'stow', 'pipes', 'loop'), .3, .92); V.ports(1.4, 1.5)
    for x in (-.9, .9): A.port(x, 11.6, 26.5, 'z+', .17); A.port(x, 13.4, 26.5, 'z+', .17)
    A.push(T(0, S1+.12, 26.5)); A.door(0, 0, 0, 'z+', .7, 1.6); A.pop()
    # aft: from her funnel to her after five-inch
    o = chamfer(H1, .3); A.prism(M(o), lambda x, z: MD(x, z)-.06, S1-.05, 'grey', top=False, bottom=False); d = [(2.5, -48.3), (3.15, -47.4), (3.15, -46.3), (4.6, -44.8), (4.6, -41.0), (2.62, -39.6), (2.62, -30.8)]; deck_plate(A, M(d), S1, .12); W = Wall(A, o, 7.2, S1-.1); W.took += [(W.z(-17.9), 6.0), (W.z(-10.4), 1.5)]; W.door(W.z(-45.4), W.z(-36.4), W.z(-29.4), W.z(-23.4)); W.ladder(W.z(-33.6)); W.put(W.z(-31.4), 8.6, louvre, 1.6, 1.2, 7, w=1.8); W.put(W.z(-26.4), 8.5, spares, 3.0, 4, .06, w=3.2); W.fill(65, ('jbox', 'hose', 'stow', 'pipes', 'buoy', 'duct'), .35, .92); W.ports(1.45, 1.6); W.plates(1.8)
    ring_(A, 0, S1, -42.81); lines_on(A, [(-x*.98, z) for x, z in reversed(d[:6])]+[] if 0 else [(x*.98, z) for x, z in d[:6]], S1, every=1.4); lines_on(A, [(-x*.98, z) for x, z in d[:6]], S1, every=1.4); lines_on(A, [(-2.4, -48.2), (2.4, -48.2)], S1, every=1.3)
    B = P('Deckhouse_After'); out.append(B); o = [(1.2, -38.1), (2.45, -36.6), (2.45, -10.4)]; B.prism(M(o), S1-.06, A3-.05, 'grey', top=False, bottom=False); u = [(2.45, -31.0), (2.45, -10.4)]; B.prism(M(u), A3-.06, A4-.05, 'grey', top=False, bottom=False); deck_plate(B, M([(2.55, -31.1), (2.55, -10.3)]), A4, .11); W = Wall(B, u, S1, A4-.1); W.took += [(W.z(-24.3), 1.6)]; W.door(W.z(-28.8), W.z(-21.8), W.z(-14.2)); W.ladder(W.z(-13.0)); W.put(W.z(-26.4), 11.6, stow, 1.4, .8, w=1.6); W.put(W.z(-18.6), 11.7, louvre, 1.8, 1.4, 8, w=2.0); W.fill(66, ('hose', 'pipes', 'jbox', 'stow', 'loop'), .3, .92); W.ports(1.4, 1.5); W.plates(1.8, laps=(12.1,))
    V = Wall(B, [(1.2, -38.1), (2.45, -36.6), (2.45, -31.2)], S1, A3-.1); V.door(V.z(-35.6)); V.fill(67, ('hose', 'jbox', 'stow'), .3, .9); V.ports(1.4, 1.3); V.plates(1.5)
    [lines_on(B, [(sg*2.48, z0), (sg*2.48, z1)], A4, every=1.4) for sg in (1, -1) for z0, z1 in ((-30.9, -26.2), (-22.4, -10.6))]


# ---- her bridge: two glazed decks across its front --------------------------------------------------------------------------------------------------
D3 = [(4.35, 1.4), (5.5, 1.5), (5.5, 3.7), (4.35, 3.9), (4.35, 22.4), (1.75, 26.35), (1.55, 26.6), (.01, 26.6)]
D4 = [(3.4, 5.1), (4.3, 5.9), (4.3, 22.5), (1.75, 26.4), (.01, 26.6)]


def glazed(B, y, v):
    """The shut-in fore part of a bridge deck: a sill, deep windows all round its front, a roof's edge."""
    f = [(4.32, 22.5), (1.72, 26.42)]; full = f+[(-x, z) for x, z in reversed(f)]; back = [(4.32, 22.5), (-4.32, 22.5)]; B.prism(full, y-.02, y+.62, 'grey', top=False, bottom=False) if 0 else B.wall(full, y-.02, y+.74, .06); framed(B, Line(full), y+.76, v-y-.9, .62, mull=.12, visor=.16, wipe=2); B.wall(full, v-.16, v, .06); B.prism([(x*.95, z-.15) for x, z in full], y+.03, y+.05, 'dark', bottom=False); B.prism([(x*.93, z-.2) for x, z in full], y+.05, v-.05, 'black', bottom=False, top=False); B.prism(full, v-.03, v, 'grey', bottom=True)
    [B.tube([(x, h, z) for x, z in outset(full, .02)], .028, 5, 'grey') for h in (y+.02, y+.74, v-.02)]


def bridge(out):
    B = P('Bridge'); out.append(B); deck_plate(B, M(D3), S3, .13); s = [(2.6, 1.42)]+D3[1:5]; s = [(4.0, 1.42), (5.5, 1.5), (5.5, 3.7), (4.35, 3.9), (4.35, 22.4)]
    for sg in (1, -1):
        screen(B, side(s, sg), S3-.13, S3+1.25, every=.9); [knee(B, (sg*2.45, z), (sg*4.3, z), S3-.13, 1.5, .06, True) for z in (5.0, 7.4, 9.8, 12.2, 14.6, 17.0, 19.4, 21.8)]; knee(B, (sg*1.7, 25.4), (sg*2.3, 25.5), S3-.13, .8, .05, False); [B.rod((sg*2.5, 12.6, z), (sg*5.2, S3-.15, z), .07, 6, 'grey') for z in (1.9, 3.4)]
        signal12(B, sg*3.8, S3, 6.4, sg*pi/2, 1.6); flagbag(B, sg*3.6, S3, 9.4, 1.6); lookout(B, sg*3.8, S3, 12.6, sg*pi/2); lookout(B, sg*3.8, S3, 16.8, sg*pi/2); B.locker(sg*2.8, S3, 14.4, 1.3, .9, .5, sg*pi/2, 'grey'); hosereel(B, sg*2.8, S3, 18.6, 0, .4, .6); pelorus(B, sg*3.8, S3, 20.4); mk63(B, sg*4.7, S3, 2.6, sg*pi/2) if 0 else B.locker(sg*4.9, S3, 2.6, 1.2, .9, .6, sg*pi/2, 'grey')
        stair(B, (sg*3.4, S1+2.0, 1.0), (sg*3.4, S3, 3.0), .6) if 0 else B.rungs(sg*2.9, 12.1, S3+1.0, 1.36, 'z-', .42, .33, .11)
    glazed(B, S3, S4-.13); q = [(2.4, 5.4), (2.4, 22.6)]; B.prism(M(q), S3-.02, S4-.1, 'grey', top=False, bottom=False); W = Wall(B, q, S3, S4-.12); W.door(W.z(7.4), W.z(11.6), W.z(17.6), W.z(21.4)); W.put(W.z(14.4), S3+1.3, stow, 1.5, .8, w=1.6); W.fill(68, ('jbox', 'hose', 'pipes', 'lamp'), .3, .9); W.ports(1.45, 1.5); W.plates(1.7); B.push(T(0, S3, 5.4) @ RY(pi)); B.door(0, .14, 0, 'z+', .7, 1.6); B.pop()


def nav_bridge(out):
    N = P('Navigating_Bridge'); out.append(N); deck_plate(N, M(D4), S4, .12); s = D4[:3]
    for sg in (1, -1):
        screen(N, side(s, sg), S4-.12, S4+1.25, every=.9, deflect=False); [knee(N, (sg*2.4, z), (sg*4.25, z), S4-.12, .8, .05, True) for z in (7.0, 9.6, 12.2, 14.8, 17.4, 20.0)]
        pelorus(N, sg*3.7, S4, 21.0); lookout(N, sg*3.8, S4, 18.4, sg*pi/2); lookout(N, sg*3.8, S4, 13.0, sg*pi/2); signal12(N, sg*3.6, S4, 8.2, sg*pi/2, 1.6); LAMPS.append((sg*3.5, S4+.02, 10.6, sg)); N.locker(sg*2.75, S4, 15.6, 1.2, .9, .45, sg*pi/2, 'grey'); N.rungs(sg*2.9, S3+.3, S4+.1, 5.05, 'z-', .42, .33, .11); hosereel(N, sg*2.8, S4, 19.6, 0, .36, .55)
    screen(N, [(-3.4, 5.1), (3.4, 5.1)], S4-.12, S4+1.25, every=.9); glazed(N, S4, S5-.1)
    q = [(2.35, 6.8), (2.35, 22.6)]; N.prism(M(q), S4-.02, S5-.1, 'grey', top=False, bottom=False); W = Wall(N, q, S4, S5-.12); W.door(W.z(9.0), W.z(16.6), W.z(20.6)); W.ladder(W.z(12.0)); W.put(W.z(14.0), S4+1.2, jboxes, 3, 5, w=.9); W.fill(69, ('jbox', 'hose', 'stow', 'pipes'), .3, .9); W.ports(1.4, 1.5); W.plates(1.7)


D5 = [(2.45, 6.6), (2.45, 11.4), (2.6, 15.4), (3.3, 15.5), (3.25, 21.9), (2.2, 23.5), (.01, 23.6)]


def open_bridge(out):
    B = P('Open_Bridge'); out.append(B); deck_plate(B, M([(x if z < 21 else x+.0, z) for x, z in D5]), S5, .11); s = D5[1:]; full = s+[(-x, z) for x, z in reversed(s) if x > .02]; screen(B, full, S5-.11, S5+1.45, every=.85, deflect=True); [lines_on(B, [(sg*2.38, 6.7), (sg*2.38, 11.3)], S5, every=1.1) for sg in (1, -1)]; lines_on(B, [(-2.38, 6.66), (2.38, 6.66)], S5, every=1.1)
    for sg in (1, -1): pelorus(B, sg*1.9, S5, 22.2); lookout(B, sg*2.6, S5, 20.6, sg*pi/2); lookout(B, sg*2.6, S5, 17.6, sg*pi/2); voice(B, sg*.8, S5, 22.8); [knee(B, (sg*2.35, z), (sg*3.2, z), S5-.11, .7, .05, False) for z in (16.2, 18.6, 21.0)]; whip9(B, sg*2.3, S5+1.4, 14.2, 6.0); lookout(B, sg*2.0, S5, 13.2, sg*pi/2)
    B.box(1.0, 1.0, .5, 0, S5+.5, 22.8, .04, 'grey')
    tube_house(B, 18.3, S5, 21.95, 1.68, rings=(20.6,), door=pi, rungs=pi-.8, ports_=((pi/2, 20.8), (-pi/2, 20.8))); mk37f(B, 0, 21.95, 18.3, 0, 0); dish(B, 0, 25.55, 18.6, .9); B.lathe([(.3, 0), (.3, .1), (.16, .2), (.14, 1.4), (.22, 1.45), (0, 1.5)], 0, 23.95, 18.2, 'y', 16, 'grey'); [B.rod((q*.7, 23.95, 17.6), (q*.1, 25.2, 18.2), .04, 5, 'grey') for q in (1, -1)]
    cone_tower(B, S5, 10.1, 27.4, 1.72, 1.4, 6, pi); mk54(B, 27.4, 10.1, 1.4); [(deck_plate(B, side([(1.5, 9.3), (2.5, 9.4), (2.5, 10.8), (1.5, 10.9)], sg), 22.6, .07, 'dark'), lines_on(B, side([(1.55, 9.35), (2.42, 9.45), (2.42, 10.75), (1.55, 10.85)], sg), 22.6, h=.85, every=.9), knee(B, (sg*1.5, 10.1), (sg*2.4, 10.1), 22.52, .9, .05, False), mk63(B, sg*2.0, 22.6, 10.1, sg*pi/2) if 0 else lookout(B, sg*2.0, 22.6, 10.1, sg*pi/2)) for sg in (1, -1)]
    for sg in (1, -1): B.beam((sg*2.4, S5+1.0, 6.7), (sg*2.0, 21.4, 3.2), .09, .12, 'grey'); B.beam((sg*2.4, S5+.05, 6.7), (sg*2.0, 21.3, 3.2), .06, .08, 'grey')
    deck_plate(B, M([(2.1, 2.9), (2.1, 4.9)]), 21.4, .07, 'dark'); lines_on(B, [(2.05, 4.85), (2.05, 2.95), (-2.05, 2.95), (-2.05, 4.85)], 21.4, h=.85, every=1.1); radar_sg(B, 0, 21.4, 3.9, pi)


# ---- the pits of her 3-inch guns ----------------------------------------------------------------------------------------------------------------------
T1 = [(3.0, 9.9), (4.2, 10.4), (7.6, 10.4), (9.3, 11.1), (10.2, 12.7), (10.35, 14.2), (9.8, 15.7), (9.2, 16.3), (7.8, 16.4), (7.8, 17.3), (5.8, 17.4), (3.4, 18.2)]
T2 = [(3.4, 1.5), (7.0, .6), (9.3, .6), (9.4, 1.5), (10.9, 1.6), (11.4, 4.0), (10.9, 6.7), (9.3, 7.4), (6.8, 7.4), (3.4, 6.8)]
T3 = [(5.0, -12.8), (6.8, -13.3), (9.3, -13.4), (10.9, -12.7), (11.4, -10.0), (10.9, -7.4), (9.3, -6.7), (6.8, -6.6), (5.0, -7.0)]
T4 = [(2.9, -21.4), (7.7, -21.4), (7.7, -20.5), (9.2, -20.4), (10.1, -18.8), (10.2, -16.9), (9.4, -15.2), (7.8, -14.5), (2.9, -14.5)]


def tubs(out):
    A = P('Gun_Pits'); out.append(A); top = G0+1.3
    for T_, (x, z, _, _), w0, w1, z0, z1 in ((T1, TR[0], 4.2, 8.8, 11.3, 16.2), (T2, TR[1], 6.3, 10.5, 1.6, 6.6), (T3, TR[2], 5.7, 10.5, -12.6, -7.5), (T4, TR[3], 4.2, 8.6, -20.3, -15.3)):
        o = chamfer(T_, .3); inner = 2 if T_ is T3 else 0
        for sg in (1, -1):
            deck_plate(A, side(o, sg), G0, .3); screen(A, side(o, sg), G0-.3, top, every=.95); b = side(chamfer([(w0, z0), (w1, z0), (w1, z1), (w0, z1)], .25), sg); A.prism(b, lambda a, c: MD(a, c)-.06, G0-.25, 'grey', top=False, bottom=False); A.lathe([(1.62, .0), (1.62, .04), (0, .04)], sg*x, G0, z, 'y', 40, 'grey')
            for e in (.15, .5, .85): zz = lerp(z0, z1, e); knee(A, (sg*w1, zz), (sg*(max(p[0] for p in T_)-.25), zz), G0-.3, 1.0, .06, True)
            for e in (.25, .75): xx = lerp(w0, w1, e); knee(A, (sg*xx, z1), (sg*xx, z1+.7), G0-.3, .6, .05, False); knee(A, (sg*xx, z0), (sg*xx, z0-.7), G0-.3, .6, .05, False)
            L_ = Line(side(o, sg)); [ready_box(A, *(lambda q: (q[0], G0, q[1]))((lambda a, c: (a-(a-sg*x)*.13, c-(c-z)*.13))(*L_.at(L_.L*t))), .95, .85, .45, math.atan2(L_.at(L_.L*t)[0]-sg*x, L_.at(L_.L*t)[1]-z)) for t in (.3, .42, .58, .7)]
        W = Wall(A, [(w1, z0+.3), (w1, z1-.3)], 7.2, G0-.4); W.door(1.1); W.put(3.2, 8.4, stow, 1.3, .9, w=1.4); W.plates(1.5); A.push(T(w0, 7.3, (z0+z1)/2) @ RY(-pi/2)); louvre(A, 1.4, 1.0, 6) if 0 else None; A.pop()
        for sg in (1, -1): A.push(T(sg*(w0+w1)/2, 7.25, z1)); A.door(0, 0, 0, 'z+', .7, 1.6); A.pop(); A.push(T(sg*(w0+w1)/2+.9, 8.3, z0) @ RY(pi)); hoserack(A); A.pop()
    for sg in (1, -1):
        stair(A, (sg*4.6, MD(4.6, 8.0), 7.8), (sg*4.6, G0, 10.2), .66); stair(A, (sg*4.4, MD(4.4, -13.0), -12.6), (sg*4.4, G0, -14.6) if 0 else (sg*4.4, G0, -14.9), .66) if 0 else A.rungs(sg*4.2, 7.4, G0+1.3, -14.42, 'z+', .42, .33, .11)
        # the Mk 56s on their columns before her after pits, the Mk 63s on posts, the little sights' tubs
        x, z = sg*6.5, -5.25; A.lathe([(1.7, 0), (1.7, .1), (1.52, .2), (1.52, 6.3), (1.75, 6.75), (1.75, 6.9), (0, 6.9)], x, 7.12, z, 'y', 40, 'grey'); [A.tube([(x+1.53*math.sin(a), v, z+1.53*math.cos(a)) for a in [2*pi*k/36 for k in range(36)]], .02, 4, 'grey', closed=True) for v in (9.0, 11.0, 13.0)]; mk56(A, x, 14.02, z, -1); A.push(T(x, 0, z) @ RY(sg*2.4)); A.rungs(0, 7.4, 14.2, 1.55, 'z+', .42, .33, .11); A.door(0, 0, 0, 'z+', .01, .01) if 0 else None; A.pop(); A.push(T(x, 7.25, z) @ RY(sg*pi/2)); A.door(0, 0, 1.5, 'z+', .66, 1.55); A.pop(); lines_on(A, ring_of(x, z, 1.7, n=22)+[ring_of(x, z, 1.7, n=22)[0]], 14.02, h=.9, every=1.0) if 0 else None
        for x_, z_, y0, v in ((6.5, 8.35, 7.12, 14.35), (3.35, -24.3, A4 if 0 else 7.12, 13.75)):
            x = sg*x_; A.lathe([(.62, 0), (.62, .08), (.44, .16), (.42, v-y0-1.0), (.62, v-y0-.7), (1.3, v-y0-.1)], x, y0, z_, 'y', 26, 'grey'); o = ring_of(x, z_, 1.42, n=26); deck_plate(A, o, v, .1); lines_on(A, o+[o[0]], v, h=.95, every=1.0); mk63(A, x, v, z_, sg*pi/2); A.box(.9, 1.0, .8, x, v-2.0, z_, .05, 'grey') if x_ > 5 else None; A.push(T(x, 0, z_) @ RY(sg*2.6)); A.rungs(0, y0+.4, v+.9, .5, 'z+', .4, .33, .1); A.pop()
        pit(A, sg*6.6, 12.5, 0, sg*pi/2, 1.0, 1.1, 5.3); pit(A, sg*3.6, 12.6, -14.0, sg*pi/2, 1.0, 1.1, .9); knee(A, (sg*2.45, -14.0), (sg*3.6, -14.0), 11.7, 1.4, .06)


# ---- her funnel -------------------------------------------------------------------------------------------------------------------------------------------
def funnel(out):
    p = P('Funnel'); out.append(p); z = -6.2; q = chamfer([(2.45, -10.3), (2.45, -2.1)], .5); c = M(q); casing(p, c, 11.9, 17.6, 1.2, (13.6, 15.6)); p.prism(c, 17.55, 17.6, 'grey', bottom=False); p.tube([(x, 17.6, w) for x, w in c], .05, 5, 'grey', closed=True); round_funnel(p, z, 2.38, 4.0, 17.6, 23.2, .8, (.7, 1.9), .5, pipes_=((pi-.35, .16, 1.2), (pi, .2, 1.6), (pi+.35, .16, 1.2), (.4, .12, .8), (-.4, .12, .8)), ladder='z+', whips=False, every=1.3)
    for sg in (1, -1):
        [(p.push(T(sg*2.45, 13.2, w) @ RY(sg*pi/2)), louvre(p, 1.8, 1.6, 9), p.pop()) for w in (-8.4, -6.0, -3.6)]; p.rungs(sg*2.46, 12.2, 17.7, -9.7, 'x+' if sg > 0 else 'x-', .42, .33, .11); [p.box(.9, .06, .7, sg*(2.75), 20.6, w, .015, 'grey') for w in ()]
        steam(p, [(sg*2.6, 12.1, -2.7), (sg*2.6, 17.9, -2.7), (sg*2.52, 22.4, -4.2)], .1, .4, 2.0, sec=9)
    o = M([(1.3, -2.0), (1.9, -1.7), (1.9, -.6), (1.2, .1)]); deck_plate(p, o, 22.6, .08, 'dark'); lines_on(p, [(x*.97, w) for x, w in o[1:-1]], 22.6, h=.9, every=1.0) if len(o) > 3 else None; [knee(p, (sg*.9, -2.2), (sg*1.1, -.2), 22.5, 1.4, .06) for sg in (1, -1)]; [(p.lathe([(.1, 0), (.1, .5), (.2, .75), (.2, .85), (0, .85)], sg*.7, 22.62, -1.1, 'y', 14, 'brass')) for sg in (1, -1)]


# ---- her after directors ---------------------------------------------------------------------------------------------------------------------------------------
D7 = [(1.2, -38.4), (3.55, -35.2), (3.6, -31.6), (3.2, -31.0), (2.4, -30.9)]


def after_control(out):
    C = P('After_Control'); out.append(C); deck_plate(C, M(D7), A3, .12); s = D7[:-1]; full = [(x, z) for x, z in reversed(s)]+[(-x, z) for x, z in s]; screen(C, full[::-1], A3-.12, A3+1.3, every=.85)
    for sg in (1, -1): [knee(C, (sg*2.4, z), (sg*3.45, z), A3-.12, 1.1, .05, True) for z in (-35.4, -33.6, -32.0)]; lookout(C, sg*2.9, A3, -33.0, sg*pi/2); pelorus(C, sg*2.7, A3, -34.8); floats_box(C, sg*0+sg*3.0 if 0 else sg*1.6, A4, -20.2, sg); C.locker(sg*1.9, A4, -29.8, 1.2, .9, .5, sg*pi/2, 'grey'); lookout(C, sg*2.0, A4, -23.0, sg*pi/2); mushroom(C, sg*1.7, A4, -16.2, .36, .9); vent_goose(C, sg*1.8, A4, -12.4, 1.0, .13, 0)
    tube_house(C, -34.75, A3, 15.65, 1.72, rings=(14.6,), door=.5, rungs=-.6, ports_=((pi/2, 14.9), (-pi/2, 14.9))); C.push(T(0, 15.65, -34.75) @ RY(pi)); mk37f(C, 0, 0, 0, 0, 0); dish(C, 0, 3.6, .3, .9); C.lathe([(.3, 0), (.3, .1), (.16, .2), (.14, 1.4), (.22, 1.45), (0, 1.5)], 0, 2.0, -.1, 'y', 16, 'grey'); [C.rod((q*.7, 2.0, -.7), (q*.1, 3.25, -.1), .04, 5, 'grey') for q in (1, -1)]; C.pop()
    cone_tower(C, A4, -27.5, 21.4, 1.76, 1.36, 4, 0.0); mk54(C, 21.4, -27.5, 1.36, -1)


# ---- her masts ---------------------------------------------------------------------------------------------------------------------------------------------------------
ZF, YF, ZM, YM = 1.0, 33.8, -17.6, 33.4; K1 = .055


def masts(out):
    M_ = P('Foremast'); out.append(M_)
    with M_.at(shear(K1, 12.0)):
        pole_mast(M_, 12.0, ZF, YF, .42, .28, rungs='z-'); yard(M_, 29.4, ZF-.4, 6.4); crosstree(M_, YF, ZF, -2.6, 2.6, 1.15, 3.2); yard_on(M_, 26.0, ZF-.4, 3.0, .07, (.4, .7)); M_.box(.55, .8, .45, 0, 22.0, ZF-.6, .03, 'grey')
        [M_.tube([(q*1.9, 12.02, ZF+2.6 if 0 else ZF-2.4), (q*.2, 24.6, ZF-.1)], .13, 9, 'grey') for q in (1, -1)]
    zt = ZF-K1*(YF-12.0); radar_sps6(M_, 0, YF+.1, zt+1.4); pole_mast(M_, YF+.08, zt-1.6, 41.0, .17, .08, foot=False, rungs=None); radar_sg(M_, 0, 41.0, zt-1.6, 0); yard_on(M_, 38.6, zt-1.8, 2.4, .05, (.4, .7)); M_.box(.45, .6, .45, 0, 36.4, zt-2.0, .04, 'grey')
    M_ = P('Mainmast'); out.append(M_)
    with M_.at(shear(.02, A4)): pole_mast(M_, A4, ZM, YM, .42, .26, rungs='z+'); crosstree(M_, YM, ZM, -2.2, 2.2, 1.1, 3.0); yard(M_, 28.6, ZM-.4, 4.4); M_.box(.55, .8, .45, 0, 23.0, ZM+.6, .03, 'grey')
    radar_sps8(M_, 0, YM+.1, ZM-.4+.9); pole_mast(M_, YM+.08, ZM-1.9, 38.6, .14, .07, foot=False, rungs=None); yard_on(M_, 37.0, ZM-2.05, 1.8, .045, (.4, .7)); M_.rod((0, 24.8, ZM-.2), (0, 27.4, ZM-5.0), .07, 7, 'grey')


# ---- her decks aft, her boats, her quarterdeck -----------------------------------------------------------------------------------------------------------------------------
def decks_(out):
    F = P('Quarterdeck'); out.append(F); SH.barbette(F, *TT[2], 3.98)
    for sg in (1, -1):
        for x, z, a in WING: v = MD(x, z)+.05; F.lathe([(2.6, -.2), (2.6, 0), (0, 0)], sg*x, v, z, 'y', 48, 'grey'); ring_(F, sg*x, v, z)
        chocks(F, sg*9.9, MD(9.9, -2.8), -2.8, 6.4, 2.0, .9, 0, .4); open_boat(F, sg*9.9, MD(9.9, -2.8)+.4, -2.8, 7.9, 2.2, .95, 0, cover=sg < 0, inside=sg > 0); [davit(F, sg, sg*10.95, MD(10.9, z), z, .9, 2.7) for z in (-6.2, .6)]
        # her fantail's gun tubs, their sponsons over her quarters
        x, z = TR[4][:2]; v = MD(x, z); o = [(x+2.55*math.sin(a), z-2.55*math.cos(a)) for a in [lerp(-.9, 2.7, i/20) for i in range(21)]]; low_screen(F, side(o, sg), v, 1.3); F.lathe([(1.62, .0), (1.62, .05), (0, .05)], sg*x, v-.01, z, 'y', 40, 'grey'); w = ring_of(sg*x, z, 2.6, n=40); F.prism(w, v-.2, v+.004, 'grey'); F.lathe([(2.58, -.2), (1.5, -1.9), (0, -2.1)], sg*x, v, z, 'y', 40, 'grey')
        oerlikon_seat(F, sg*OE[2][0], MD(*OE[2][:2]), OE[2][1]); oerlikon_seat(F, sg*OE[3][0], MD(*OE[3][:2]), OE[3][1])
        # her crane's boom housed, her catapults' turntables, the slide of her hangar's hatch
        F.box(1.1, .9, 1.6, sg*3.4, MD(3.4, -100)+.45, -99.4, .05, 'grey')
    SH.screens(F, [(6.0, -37.0), (7.9, -37.1), (8.7, -36.2), (8.7, -34.7), (8.0, -33.9), (6.0, -33.9)], [(7.4, -68.8), (9.2, -68.8), (9.65, -68.0), (9.75, -66.6), (9.2, -65.8), (7.4, -65.8)])
    z0, z1, zr = -97.6, -84.6, -73.6; w = 2.9
    F.prism([(w, z0), (w, z1), (-w, z1), (-w, z0)], lambda x, z: MD(x, z)-.05, lambda x, z: MD(0, z)+.36, 'grey', bottom=False); F.tube([(x, MD(0, z)+.36, z) for x, z in ((w, z0), (w, z1), (-w, z1), (-w, z0))], .06, 6, 'grey', closed=True)
    for i in range(10): z = lerp(z0+.4, z1-.4, i/9); F.beam((-w+.1, MD(0, z)+.39, z), (w-.1, MD(0, z)+.39, z), .14, .06, 'grey')
    for x in (-w*.5, 0, w*.5): F.beam((x, MD(0, z0)+.38, z0+.15), (x, MD(0, z1)+.38, z1-.15), .1, .04, 'grey')
    for sg in (1, -1): F.beam((sg*(w+.16), MD(w, z0)+.1, z0), (sg*(w+.16), MD(w, zr)+.1, zr), .09, .2, 'grey'); [F.box(.3, .08, .24, sg*(w+.16), MD(w, z)+.04, z, .02, 'grey') for z in [lerp(z0+.3, zr-.3, i/16) for i in range(17)]]
    SH.turntable(F, 7.18, -85.2)
    SH.put(F, boxes=((6.6, -38.4, None), (8.0, -64.6, None), (3.2, -101.6, 0)), vents=((5.6, -40.6, .5, 1.15), (5.6, -47.6, .55, 1.25), (7.4, -45.8, .4, 1.0), (6.8, -30.6, .4, 1.0), (5.0, -28.6, .34, .9), (6.4, -62.6, .5, 1.15), (4.6, -66.4, .4, 1.0), (7.4, -77.0, .6, .95), (4.8, -73.6, .34, .9), (9.6, 9.2, .4, 1.0), (3.6, -.6, .4, 1.0), (4.0, -8.6, .34, .9), (9.4, -14.0, .4, 1.0)),
           hatches=((3.8, -33.6, 1.0, 1.4), (7.4, -51.0, 1.0, 1.4), (5.2, -70.2, 1.0, 1.4), (4.6, -3.0, 1.0, 1.4), (9.4, -17.6, .9, 1.4) if 0 else (9.6, -31.6, .9, 1.4)), mid=((-50.4, 1.0, 1.3), (-68.6, 1.0, 1.4), (-71.6, .9, 1.2)), hoses=((8.4, -42.6), (8.0, -59.8), (5.9, -99.4)), reels=((8.6, -53.8), (6.4, -75.4), (5.4, -96.4)), geese=((8.6, -48.6), (5.4, -79.6), (3.4, -99.8)), rafts=((8.8, -57.0, .04, 2), (8.4, -62.4, .05, 2), (9.4, -44.6, .03, 2)), lockers=((4.9, -61.6, 1.4), (6.4, -72.8, 1.2)))
    SH.rails(F, (16.6, -6.9), (-6.9, -21.0), (-30.0, -100.6)); SH.gear(F, (12.6, -20.0, -39.4, -60.6, -79.6, -98.4), (9.4, -46.6, -76.4, -95.4), nets=(-50.4, -70.4)); SH.staffs(F, None, -108.4, hs=5.4); zz = [-107.2, -107.9, -108.5, -108.9]; o = [(ME(z)-.12, z) for z in zz]; lines_on(F, o+[(-x, z) for x, z in o[::-1]], lambda x, z: MD(x, z)-.01, every=1.6)
    us.lattice_crane(F, 0, MD(0, -104.6)+.02, -104.6)


def rigging(out):
    w = P('Rigging'); out.append(w); zf = ZF-K1*17.4-.4; zm = ZM-.7
    for q in (-1, 1):
        for x0, x1 in ((6.0, 4.0), (3.8, 2.6)): a, b = (q*x0, 29.4, zf), (q*x1, 28.6, zm); wire(w, egg(w, a, b, 2), egg(w, b, a, 2), .35, .012, 8, sec=4)
        wire(w, (q*.2, 33.0, ZF-1.4), (q*.4, 10.4, 105.0), 1.6, .012, 14); wire(w, (q*.2, 32.6, ZM-.6), (q*.3, 8.6, -106.6), 1.5, .012, 14); stay(w, (q*2.3, A4+.05, -20.6), (q*.14, 31.0, ZM-.4), .014)
        for t in (.45, .6, .75, .9): wire(w, (q*6.4*t, 29.3, zf), (q*(3.8+.6*(t-.6)), S3+1.2, 4.4), 0, .009)
