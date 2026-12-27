"""Steel Currents: Naval Battles. USS Brooklyn (CL-40) as she was in 1945: fifteen 6-inch in five triples, the
eight single 5-inch/25s she kept all her life, four quadruple Bofors and eighteen Oerlikons, a wedge-fronted bridge
under a flat open one, two funnels raked well aft, her aeroplanes' hangar under her quarterdeck.

Her hull is off the Navy's booklet of general plans of the Phoenix, her sister (wichita_lines.py). How her levels, her
houses and her guns lie is off photographs of her and detailed models of her sort looked at from every side. Metres
from the middle of her length (z), her centreline (x, port) and her waterline (y)."""
from usn_decks import *
from wichita_lines import L, STATIONS, STERN
import usn_cruiser as us
import wichita as sister

SH = Ship(L, L.f, .022); MD, ME, F_ = SH.MD, SH.ME, SH.F
S1, S2, S3, S4, S5 = 8.5, 10.95, 13.35, 16.0, 17.95                                  # her superstructure deck; the house over it; her bridge; the open bridge over that; the roof of the house on it
A2, A3 = 11.0, 13.55                                                              # aft: the deck over her after house; the one her after directors stand on
TT = [(57.86, 7.25, 0), (45.71, 9.1, 0), (33.65, 6.5, pi), (-44.68, 9.2, pi), (-55.0, 7.1, pi)]
FV = [(6.7, 15.9, 1.1), (6.75, 9.9, 1.3), (6.55, -18.9, 1.8), (6.55, -24.9, 2.0)]
QD = [(6.55, 2.43, 8.6, pi/2), (2.5, -32.0, 8.75, 2.75)]
OE = [(7.3, 28.6, None, .7), (7.2, 24.4, None, .8), (7.4, -3.0, None, 1.5), (7.4, -5.8, None, 1.6), (4.05, 21.5, 11.6, .8), (7.4, -42.2, None, 1.9), (7.3, -48.0, None, 2.0), (5.0, -85.4, None, 2.3)]
at = lambda x, z, v: MD(x, z) if v is None else v
KINDS = {'t152c3': us.KINDS['t152c3'], 's25': us.KINDS['s25'], **{k: uf.KINDS[k] for k in ('bof4', 'oer1')}}
SEATS = [('t152c3', f'Turret_{i+1}', 0, v, z, a) for i, (z, v, a) in enumerate(TT)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z, a) in enumerate(FV): SEATS.append(('s25', f'Five_{s}{i+1}', sg*x, S1+.02, z, sg*a))
    for i, (x, z, v, a) in enumerate(QD): SEATS.append(('bof4', f'Bofors_{s}{i+1}', sg*x, v+PED+.05, z, sg*a))
    for i, (x, z, v, a) in enumerate(OE): SEATS.append(('oer1', f'Oerlikon_{s}{i+1}', sg*x, at(x, z, v)+.03, z, sg*a))
SEATS += [('oer1', 'Oerlikon_F', 0, 11.75, 25.75, 0), ('oer1', 'Oerlikon_A', 0, S1+.03, -37.0, pi)]
SHEET = {'main': ['t152c3'], 'sec': ['s25'], 'names': ['1', '2', '3', '4', '5'], 'aa': [
    ('bof4', '40mm Bofors', 40, .26, 3400, 'quad', (-.26, 1.57), ['Her four quads: a pair abreast her fore funnel, a pair side by side abaft her after house.']),
    ('oer1', '20mm Oerlikon', 20, .12, 1800, 'oer', None, ['Eighteen single Oerlikons.'])]}
FIT = dict(seed=40, dense=1.3, bridges=('Bridge', 'Open_Bridge', 'After_Control'))
VIEWS = {'bow': ((64, 24, 138), (0, 6, 20), 32), 'quarter': ((-66, 26, -138), (0, 6, -20), 32), 'port': ((244, 14, 0), (0, 9, 0), 44), 'stbd': ((-244, 14, 0), (0, 9, 0), 44), 'top': ((0, 252, 0), (0, 0, .01), 43), 'under': ((34, -14, -112), (0, -3, -64), 34),
         'bridge': ((28, 24, 52), (0, 13, 16), 34), 'bridgeaft': ((-32, 28, -14), (0, 13, 12), 38), 'fcsl': ((16, 16, 98), (0, 7, 68), 40), 'waist': ((32, 20, -22), (0, 9, 0), 44), 'waist2': ((-32, 18, 22), (0, 9, 0), 44),
         'after': ((26, 22, -62), (0, 10, -26), 38), 'quarterdeck': ((-26, 26, -88), (0, 6, -56), 42), 'stern': ((20, 16, -116), (0, 6, -84), 38), 'mast': ((28, 34, 40), (0, 26, 8), 38), 'nav': ((16, 18, 40), (0, 14, 20), 36), 'house': ((30, 11, 26), (5, 8, 14), 40), 'fun': ((-22, 26, 14), (0, 15, -4), 42), 'lamps': ((20, 20, -14), (0, 14, -2), 36)}
LAMPS = []


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=34, camber=.022, across=12, paint=lambda z: 'wood' if -80 < z < 63.5 else 'deck'); H.crease = 40; out.append(H)
    sister.underwater(out); sides(out); forecastle(out); lower_house(out); upper_house(out); bridge(out); open_bridge(out); funnels(out); between(out); boats(out); after_house(out); after_control(out); masts(out); decks_(out); rigging(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t152c3': 30})


def sides(out):
    F = P('Hull_Fittings'); out.append(F); SH.side(F, -91.4, 91.9, ports=((40, 84, 3.4, 1.7), (-84, -38, 4.0, 1.75), (-30, 34, 5.2, 1.75), (46, 80, 6.8, 4.0)), steps=(66, 26, -30, -78), stem=(-6.5, -5, -3, -1, .5, 2, 4, 6, 8), cable=(3.6, -84, 82), strakes=((1.0, -38, 40),))
    SH.numbers(out, '40', (79.6, 4.8, 1.35), (-84.0, 4.2, .85))


def forecastle(out):
    F = P('Forecastle'); out.append(F); anchor(F, L, L.z(5.2), 6.0, 1.0); SH.tackle(F, 82.9, 70.6, (79.4, 75.2), (2.4, 69.6), .95, 1.7, .068, .92); SH.staffs(F, 91.6, None, 5.6); SH.breakwater(F, 64.6, 5.0, 2.4)
    SH.put(F, vents=((1.9, 67.6, .5, 1.15), (3.5, 65.8, .32, .9), (4.6, 53.6, .42, 1.05), (5.6, 50.6, .36, .95), (4.4, 40.6, .5, 1.15), (6.3, 37.6, .34, .9), (3.2, 61.4, .3, .8), (5.4, 27.6, .36, .95)), hatches=((3.9, 58.6, .95, 1.3), (5.4, 43.0, .95, 1.3), (6.2, 31.4, .95, 1.3)), mid=((87.0, .75, 1.0), (77.2, .85, 1.1), (66.4, .9, 1.2), (52.0, .95, 1.4), (39.8, .9, 1.2)),
           hoses=((4.6, 62.4), (6.4, 47.4), (6.6, 35.4)), reels=((3.2, 74.0), (5.4, 55.8)), geese=((2.6, 85.0), (5.0, 60.4)), rafts=((6.0, 50.0, -.08, 2), (6.9, 39.8, -.06, 2)), boxes=((5.2, 24.9, None), (5.5, 30.0, None)), vanes=((6.2, 45.0),), lockers=((4.8, 64.6, 1.2), (3.5, 38.0, 1.1)), guns=[OE[i][:2] for i in (0, 1)])
    SH.screens(F, [(5.6, 22.6), (7.4, 22.6), (8.35, 23.4), (8.35, 25.4), (7.6, 26.0)], [(5.8, 27.1), (7.4, 27.0), (8.2, 27.8), (8.0, 29.8), (7.2, 30.3), (5.8, 30.2)])
    SH.rails(F, (87.2, 19.4)); SH.gear(F, (84.0, 73.4, 57.0, 43.0, 21.4), (79.6, 63.0, 47.4), nets=(55.0, 34.0)); [SH.barbette(F, z, v, 2.75, r) for z, v, r in ((TT[0][0], TT[0][1], None), (TT[1][0], TT[1][1], 2.95), (TT[2][0], TT[2][1], None))]


# ---- her superstructure deck, from her bridge to her fore funnel ---------------------------------------------------------------------
HF = [(4.9, 7.4), (5.0, 18.6), (4.6, 20.6), (2.5, 24.2), (.01, 24.3)]


def lower_house(out):
    A = P('Deckhouse_Main'); out.append(A); o = chamfer(HF, .3); A.prism(M(o), lambda x, z: MD(x, z)-.06, S1-.05, 'grey', top=False, bottom=False)
    d = [(3.6, -6.0), (3.6, 6.2), (6.4, 6.5), (8.7, 8.4), (8.95, 10.0), (8.95, 16.4), (8.6, 18.0), (7.2, 19.0), (5.2, 20.6), (2.8, 24.5), (.01, 24.6)]; deck_plate(A, M(d), S1, .12)
    W = Wall(A, chamfer(HF[:-1], .3), 5.75, S1-.1); W.door(W.z(9.0), W.z(15.4), W.z(22.0)); W.ladder(W.z(18.2)); W.put(W.z(12.0), 7.0, louvre, 1.6, 1.0, 6, w=1.8); W.fill(41, ('jbox', 'hose', 'stow', 'pipes', 'buoy', 'spares'), .35, .9); W.ports(1.35, 1.7, .16); W.plates(1.8)
    # the waist under her boat deck
    b = [(3.3, -5.8), (3.3, 7.4)]; A.prism(M(b), lambda x, z: MD(x, z)-.06, S1-.1, 'grey', top=False, bottom=False); W = Wall(A, b, 5.75, S1-.1); W.door(W.z(-1.0), W.z(5.6)); W.fill(42, ('stow', 'hose', 'pipes', 'jbox', 'duct'), .35, .9); W.ports(1.35, 1.7, .16); W.plates(1.8)
    for sg in (1, -1):
        for z in (9.3, 11.4, 13.4, 15.4, 17.4): knee(A, (sg*4.95, z), (sg*8.6, z), S1-.12, 1.1, .06, True); pillar(A, sg*8.35, MD(8.3, z), S1-.1, z, .06)
        for x, z, _ in FV[:2]: A.lathe([(1.2, 0), (1.2, .02), (0, .02)], sg*x, S1, z, 'y', 32, 'grey')
        o = [(6.5, 6.6), (8.7, 8.4), (8.95, 10.0), (8.95, 16.4), (8.6, 18.0), (7.3, 18.9)]; screen(A, side([(x-.03, z) for x, z in o], sg), S1-.1, S1+1.05, every=.9)
        for z in (12.9,): ready_box(A, sg*8.3, S1, z, 1.5, .95, .55, sg*pi/2)
        ready_box(A, sg*5.0, S1, 7.4, 1.3, .9, .5, 0); ready_box(A, sg*5.1, S1, 18.4, 1.3, .9, .5, sg*pi/2); stair(A, (sg*4.0, MD(4, 4.0), 3.8), (sg*4.6, S1, 6.8), .66) if 0 else stair(A, (sg*5.6, MD(5.6, 4.0), 4.2), (sg*5.6, S1, 6.7), .66)
        mushroom(A, sg*4.7, S1, 12.6, .34, .85); mushroom(A, sg*3.2, S1, -4.4, .3, .8); hosereel(A, sg*4.3, S1, 21.0, 0, .38, .6)
        A.push(T(sg*1.4, 0, 24.3)); A.door(0, 5.95, 0, 'z+', .7, 1.55); A.pop()
        lines_on(A, side([(7.1, 19.1), (5.15, 20.7), (2.8, 24.4)], sg), S1, every=1.3); lines_on(A, side([(3.5, -5.9), (3.5, -.6)], sg), S1, every=1.3)


# ---- the houses under her bridge ----------------------------------------------------------------------------------------------------
H2 = [(2.4, 12.6), (3.8, 13.4), (3.8, 21.8), (2.3, 24.1), (.01, 24.2)]
H3 = [(1.4, 12.8), (3.3, 13.8), (3.3, 20.6), (1.5, 22.6), (1.4, 23.8), (.01, 23.9)]


def upper_house(out):
    A = P('Deckhouse_Upper'); out.append(A); o = chamfer(H2, .3); A.prism(M(o), S1-.02, S2-.05, 'grey', top=False, bottom=False); d = [(2.6, 12.3), (4.0, 13.2), (4.0, 21.9), (2.4, 24.4), (.01, 24.5)]; deck_plate(A, M(d), S2, .11); W = Wall(A, chamfer(H2[:-1], .3), S1, S2-.1); W.door(W.z(16.0), W.z(20.4)); W.ladder(W.z(18.4)); W.put(W.z(14.5), S1+1.3, stow, 1.3, .8, w=1.4); W.fill(43, ('hose', 'pipes', 'jbox', 'stow'), .3, .9); W.ports(1.4, 1.3, .16); W.plates(1.6)
    B = P('Deckhouse_Third'); out.append(B); o = chamfer(H3, .25); B.prism(M(o), S2-.02, S3-.05, 'grey', top=False, bottom=False); W = Wall(B, chamfer(H3[:-1], .25), S2, S3-.1); W.door(W.z(15.4), W.z(19.8)); W.ladder(W.z(17.4)); W.fill(44, ('jbox', 'hose', 'stow', 'pipes'), .3, .9); W.ports(1.35, 1.3, .16); W.plates(1.6)
    for x in (-1.0, 0, 1.0): A.port(x, S1+1.4, 24.2, 'z+', .17); B.port(x, S2+1.35, 23.9, 'z+', .17) if x else None
    for sg in (1, -1):
        lines_on(A, side([(2.8, 12.5), (3.92, 13.3), (3.92, 20.0)], sg), S2, every=1.2); [knee(A, (sg*3.3, z), (sg*3.95, z), S2-.1, .5, .04, False) for z in ()]
        # the light guns' places either side of her bridge's foot
        o = side([(3.7, 20.1), (5.0, 20.3), (5.5, 21.3), (5.0, 22.7), (3.6, 23.2), (2.6, 23.2)], sg); deck_plate(A, side([(2.4, 20.1)], sg)+o if sg > 0 else side([(2.4, 20.1), (3.7, 20.1), (5.0, 20.3), (5.5, 21.3), (5.0, 22.7), (3.6, 23.2), (2.6, 23.2)], sg), 11.6, .1); screen(A, o, 11.5, 12.72, every=.8); oerlikon_seat(A, sg*4.05, 11.6, 21.5); [knee(A, (sg*3.6, z), (sg*5.0, z), 11.5, 1.5, .05, True) for z in (20.9, 22.1)]
        A.rungs(sg*3.8, S1+.3, 11.7, 20.2, 'x+' if sg > 0 else 'x-', .42, .33, .11) if 0 else None; mushroom(A, sg*3.4, S2, 14.4, .28, .7)
    # the one gun before her bridge, its platform out over No. 3's roof
    o = [(1.5, 23.8)]+[(1.45*math.sin(t), 25.7+1.45*math.cos(t)) for t in [lerp(pi/2, 0, i/7) for i in range(8)]]; o = [(1.5, 23.8), (1.45, 25.7)]+o[2:]; m = M(o); deck_plate(A, m, 11.72, .1); screen(A, o[1:]+[(-x, z) for x, z in reversed(o[1:-1])], 11.62, 12.8, every=.8); oerlikon_seat(A, 0, 11.72, 25.75); [knee(A, (sg*1.2, 24.2), (sg*1.1, 26.6), 11.62, 1.6, .06) for sg in (1, -1)]


# ---- her bridge: a wedge with its point forward ------------------------------------------------------------------------------------------
B4 = [(2.7, 13.4), (2.7, 17.6), (4.3, 19.9), (.85, 24.35), (.01, 24.5)]
D4 = [(3.0, 10.6), (5.05, 13.0), (5.05, 19.2), (4.75, 20.2), (1.1, 24.75), (.01, 24.85)]


def bridge(out):
    B = P('Bridge'); out.append(B); deck_plate(B, M(D4), S3, .13)
    for sg in (1, -1):
        screen(B, side([(1.2, 10.55)]+D4[:4], sg), S3-.13, S3+1.2, every=.9); [knee(B, (sg*x0, z), (sg*x1, z), S3-.13, d, .055, True) for x0, x1, z, d in ((2.6, 4.3, 12.9, 1.0), (3.3, 4.9, 15.0, 1.3), (3.3, 4.9, 17.2, 1.3), (3.3, 4.9, 19.2, 1.3), (2.2, 3.4, 21.6, 1.2))]; [B.rod((sg*3.5, S2+.05, 12.9), (sg*4.6, S3-.15, 12.7), .06, 6, 'grey')]
        signal12(B, sg*4.3, S3, 17.6, sg*pi/2, 1.25); lookout(B, sg*4.4, S3, 15.6, sg*pi/2); flagbag(B, sg*3.9, S3, 13.6, 1.5); pelorus(B, sg*4.3, S3, 18.9); B.locker(sg*3.1, S3, 16.4, 1.1, .85, .45, sg*pi/2, 'grey'); hosereel(B, sg*2.0, S3, 11.4, 0, .36, .55); B.rungs(sg*2.2, S2+.3, S3+1.2, 10.5, 'z-', .42, .33, .11) if 0 else None
        stair(B, (sg*3.3, S2, 12.5), (sg*2.6, S3, 11.2), .6) if 0 else None
    # its walls, the windows along both faces of the wedge under the open bridge's edge
    f = [(2.7, 17.6)]+chamfer([(2.7, 17.6), (4.3, 19.9), (.85, 24.35), (.01, 24.5)], .15)[1:]; o = [(2.7, 13.4)]+f; B.prism(M(o), S3-.02, S3+1.12, 'grey', top=False, bottom=False); w = [r for r in f if r[1] > 19.85]; full = w+[(-x, z) for x, z in reversed(w) if x > .02]; framed(B, Line(full), S3+1.14, .8, .68, mull=.1, visor=.2, wipe=2); B.prism([(x*.94, z-.12) for x, z in full], S3+.02, S3+.04, 'dark', bottom=False)
    B.wall(full, S3+1.95, S4-.1, .06); B.prism(M([(2.7, 13.4), (2.7, 17.6), (4.28, 19.88)]), S3+1.1, S4-.1, 'grey', bottom=False)
    W = Wall(B, [(2.7, 13.4), (2.7, 17.55)], S3, S4-.1); W.door(1.0, 3.2); W.put(2.1, S3+1.4, jboxes, 3, 9, w=.9); W.ports(1.45, 1.2); W.plates(1.5); [B.tube([(x, S3+1.12, z) for x, z in full], .03, 5, 'grey')]


D5 = [(2.85, 10.9), (2.85, 25.4), (2.6, 25.8), (.01, 25.85)]
Q5 = [(1.05, 12.6), (1.55, 13.4), (1.55, 18.6), (1.1, 19.3)]


def open_bridge(out):
    B = P('Open_Bridge'); out.append(B); deck_plate(B, M(D5), S4, .12); s = [(2.85, 13.0)]+D5[1:]; full = s+[(-x, z) for x, z in reversed(s) if x > .02]; screen(B, full, S4-.12, S4+1.25, every=.85, deflect=True)
    for sg in (1, -1):
        [knee(B, (sg*a, z), (sg*b, z), S4-.12, d, .05, True) for a, b, z, d in ((2.0, 2.8, 23.2, 1.0), (.9, 2.4, 24.4, 1.1))]; lines_on(B, side([(1.2, 10.95), (2.8, 10.95), (2.8, 12.9)], sg), S4, every=1.1); pillar(B, sg*2.6, S3, S4-.1, 11.2, .07)
        # the lookouts' boxes slung on her sides, two seats in each
        o = side([(2.8, 17.2), (4.4, 17.2), (4.4, 21.9), (2.8, 21.9)], sg); deck_plate(B, o, 15.35, .1); screen(B, side([(2.95, 17.2), (4.4, 17.2), (4.4, 21.9), (2.95, 21.9)], sg), 15.25, 16.55, every=.9); [lookout(B, sg*3.6, 15.35, z, sg*pi/2) for z in (18.3, 20.8)]; [knee(B, (sg*(4.0 if z > 19 else 2.8), z), (sg*4.3, z), 15.25, .8, .05, False) for z in (18.0, 21.2)]; B.rungs(sg*2.88, 15.5, S4+1.2, 19.5, 'x+' if sg > 0 else 'x-', .4, .3, .1)
        pelorus(B, sg*2.1, S4, 23.6); lookout(B, sg*2.2, S4, 22.2, sg*pi/2); voice(B, sg*.9, S4, 24.8); signal12(B, sg*2.2, S4, 14.6, sg*pi/2, 1.3); lookout(B, sg*2.2, S4, 16.6, sg*pi/2); B.locker(sg*2.35, S4, 18.6, 1.1, .8, .45, sg*pi/2, 'grey')
    B.box(1.0, 1.0, .5, 0, S4+.5, 24.4, .04, 'grey'); [B.box(.42, .4, .2, x, S4+.85, 24.1, .02, 'grey') for x in (-.32, .32)]
    # the house on it, the forward director before it, her main battery's on the tall drum behind
    o = chamfer(Q5, .25); B.prism(M(o), S4-.02, S5, 'grey', bottom=False); W = Wall(B, o, S4, S5-.02); W.door(W.z(14.4), W.z(17.6), h=1.5); W.ports(1.35, 1.2); W.fill(45, ('jbox', 'hose'), .25); W.plates(1.4); lines_on(B, side([(1.45, 15.9), (1.45, 18.6), (1.05, 19.2)], 1), S5, every=1.1); lines_on(B, side([(1.45, 15.9), (1.45, 18.6), (1.05, 19.2)], -1), S5, every=1.1)
    B.lathe([(1.15, 0), (1.15, .1), (.86, .3), (.8, 2.4), (.95, 2.6)], 0, S4, 20.6, 'y', 32, 'grey'); [(B.push(T(0, 0, 20.6) @ RY(a)), web(B, [(.8, S4+1.6), (1.35, S4+.05), (.8, S4+.05)], .05), B.pop()) for a in (.6, 2.0, -.6, -2.0, pi)]; us.mk28(B, 0, S4+2.75, 20.6)
    tube_house(B, 14.5, S4, 21.9, 1.36, rings=(17.4, 19.0, 20.6), door=pi, rungs=pi-.8, ports_=((pi/2, 19.6), (-pi/2, 19.6), (pi/2, 17.6), (-pi/2, 17.6))); us.mk34(B, 0, 21.9, 14.5)
    for sg in (1, -1): o = side([(1.3, 13.6), (2.2, 13.7), (2.2, 15.4), (1.3, 15.5)], sg); deck_plate(B, o, 19.0, .07, 'dark'); lines_on(B, side([(1.4, 13.7), (2.12, 13.78), (2.12, 15.33), (1.4, 15.42)], sg), 19.0, every=.9); knee(B, (sg*1.3, 14.5), (sg*2.1, 14.5), 18.92, .7, .05, False); lookout(B, sg*1.75, 19.0, 14.6, sg*pi/2)


# ---- her funnels -------------------------------------------------------------------------------------------------------------------------------
def funnels(out):
    for i, (z, y1, k) in enumerate(((5.7, 21.0, .16), (-7.3, 20.0, .14))):
        p = P(f'Funnel_{i+1}'); out.append(p); y0 = S1
        # the flare of its foot over the deck, the air intakes' boxes either side
        q = lambda k_, y, dz=0.0: [(x*k_, y, z+w*k_-dz) for x, w in oval(1.62, 2.3, 40, .25)]; p.loft([q(1.42, y0-.05), q(1.4, y0+.7), q(1.25, y0+1.1), q(1.08, y0+1.5, .1), q(1.0, y0+2.1, .2)], 'grey', caps=False); p.tube(q(1.41, y0+.7), .04, 5, 'grey', closed=True)
        with p.at(shear(k, y0)): round_funnel(p, z, 1.62, 2.3, y0+1.9, y1, .25, (.5, .75), .4, pipes_=((pi-.45, .12, 1.0), (pi, .16, 1.4), (pi+.5, .1, .8), (.3, .12, .9), (-.35, .09, 1.2)), ladder=None, whips=False, every=1.2)
        zc = lambda v: z-k*(v-y0)
        for sg in (1, -1):
            p.rungs(sg*1.64, y0+2.2, y1-.3, zc(15.5), 'x+' if sg > 0 else 'x-', .4, .34, .12); [p.rod((sg*1.55, 18.6, zc(18.6)+e), (sg*(4.2 if i else 5.4), S1+.05, z+e*3.2), .016, 4, 'rail') for e in (-.6, .6)]
            if i == 0: b = side([(1.5, 3.6), (3.4, 3.6), (3.4, 6.5), (1.5, 6.5)], sg); p.prism(b, S1-.02, 10.4, 'grey', bottom=False); p.tube([(x, 10.4, w) for x, w in b], .035, 5, 'grey', closed=True); p.push(T(sg*3.4, 9.5, 5.05) @ RY(sg*pi/2)); louvre(p, 2.3, 1.3, 8); p.pop(); mushroom(p, sg*2.6, 10.4, 4.4, .34, .7)
        if i == 0: p.box(.9, .06, .7, 0, 21.4, zc(21.4)+2.55, .015, 'grey'); p.lathe([(.08, 0), (.08, .5), (.15, .7), (.15, .78), (0, .78)], 0, 21.43, zc(21.4)+2.6, 'y', 14, 'brass')


# ---- the searchlights' tower between them ----------------------------------------------------------------------------------------------------------
def between(out):
    p = P('Searchlight_Tower'); out.append(p); z = -2.6; lattice(p, (3.0, 1.6), (2.5, 1.45), S1, 13.2, 3, .075, z); o = [(3.0, z-1.9), (3.0, z+1.9)]; deck_plate(p, M(o), 13.3, .09, 'dark'); lines_on(p, [(2.9, z-1.8), (2.9, z+1.8)], 13.3, every=1.2); lines_on(p, [(-2.9, z-1.8), (-2.9, z+1.8)], 13.3, every=1.2)
    q = [(1.9, z-1.15), (1.9, z+1.15)]; house(p, M(q), 13.3, 15.1, lip=.05); [(p.push(T(sg*1.9, 13.42, z) @ RY(sg*pi/2)), p.door(0, 0, 0, 'z+', .66, 1.5), p.port(-.75, 1.1, .004, 0, .14), p.port(.75, 1.1, .004, 0, .14), p.pop()) for sg in (1, -1)]
    p.rungs(-.9, S1+.2, 13.4, z+1.62, 'z+', .42, .33, .11); [(p.push(T(sg*3.12, 11.2, z) @ RY(sg*pi/2) @ RX(-.06)), hung_float(p, 1.5, 2.9), p.pop()) for sg in (1, -1)]
    for sg in (1, -1):
        for dz, v in ((1.35, 15.6), (-1.35, 16.5)):
            x, zl = sg*2.75, z+dz*1.12; ring = ring_of(x, zl, 1.2, n=26); p.prism(ring, v-.09, v, 'grey', top=False); p.prism(ring, v-.001, v+.001, 'deck', bottom=False); lines_on(p, [(a, b) for a, b in ring_of(x, zl, 1.14, n=16)]+[ring_of(x, zl, 1.14, n=16)[0]], v, h=.85, wires=2, every=1.0)
            [p.rod((sg*(1.9 if 0 else 1.8), 15.1 if e else 13.4, z+dz*.7), (x+sg*.2, v-.1, zl+e*.8), .06, 6, 'grey') for e in (-1, 1)]; p.tube([(x, 13.3, zl), (x, v-.05, zl)], .14, 12, 'grey'); LAMPS.append((x, v+.02, zl, sg))


# ---- her boats and her crane -------------------------------------------------------------------------------------------------------------------------
def boats(out):
    A = P('Boats'); out.append(A)
    for sg in (1, -1):
        v = MD(6.3, -12); chocks(A, sg*6.35, v, -12.0, 9.0, 2.6, 1.2, 0, .4); us.launch(A, sg*6.35, v+.4, -12.0, 9.6, 2.8, 1.4, 0, cover=sg < 0, cabin=False); SH.K.davit_boat(A, sg, L.f(-34.6), sg > 0, 7.4, .0)
        if sg > 0: chocks(A, sg*6.35, v+1.65, -12.2, 5.0, 1.6, .7, 0, .25) if 0 else None
    A.lathe([(.7, -1.5), (1.3, -.2), (1.3, 0)], 4.45, S1-.02, -7.6, 'y', 30, 'grey'); us.king_crane(A, 4.45, S1-.02, -7.6, 8.4, 11.6, pi-.12, D(31), .5)
    for sg in (1, -1): A.box(1.0, .8, 2.6, sg*8.0, MD(8, -16.8)+.4, -16.6, .04, 'grey') if 0 else None


# ---- her after houses -----------------------------------------------------------------------------------------------------------------------------------
HA = [(1.2, -38.6), (4.7, -32.4), (4.7, -5.9)]
HB = [(.75, -29.9), (2.4, -26.4), (2.4, -12.4)]


def after_house(out):
    A = P('Deckhouse_After'); out.append(A); o = chamfer(HA, .3); A.prism(M(o), lambda x, z: MD(x, z)-.06, S1-.05, 'grey', top=False, bottom=False)
    d = [(1.3, -39.0), (4.95, -32.6), (4.95, -28.4), (6.4, -28.1), (8.7, -26.6), (8.95, -25.0), (8.95, -18.4), (8.6, -16.8), (6.2, -15.9), (4.9, -15.7), (4.9, -5.6)]; deck_plate(A, M(d), S1, .12); W = Wall(A, o, 5.75, S1-.1); W.door(W.z(-35.4), W.z(-29.6), W.z(-21.6), W.z(-10.4)); W.ladder(W.z(-14.6)); W.put(W.z(-24.6), 7.0, louvre, 1.8, 1.0, 6, w=2.0); W.put(W.z(-17.6), 7.0, spares, 2.4, 3, .05, w=2.6); W.fill(46, ('jbox', 'hose', 'stow', 'pipes', 'buoy', 'duct'), .35, .9); W.ports(1.35, 1.8, .16); W.plates(1.9)
    for sg in (1, -1):
        for z in (-26.4, -24.2, -21.9, -19.6, -17.4): knee(A, (sg*4.7, z), (sg*8.6, z), S1-.12, 1.1, .06, True); pillar(A, sg*8.35, MD(8.3, z), S1-.1, z, .06)
        for x, z, _ in FV[2:]: A.lathe([(1.2, 0), (1.2, .02), (0, .02)], sg*x, S1, z, 'y', 32, 'grey')
        o_ = [(6.6, -28.0), (8.7, -26.5), (8.92, -25.0), (8.92, -18.4), (8.55, -16.85), (6.4, -16.0)]; screen(A, side(o_, sg), S1-.1, S1+1.05, every=.9); ready_box(A, sg*8.3, S1, -21.9, 1.5, .95, .55, sg*pi/2); [ready_box(A, sg*3.2, S1, z, 1.3, .9, .5, sg*pi/2) for z in (-17.4, -27.0)]
        stair(A, (sg*5.6, MD(5.6, -30.6), -30.8), (sg*5.6, S1, -28.3), .66); lines_on(A, side([(4.85, -15.6), (4.85, -9.6)], sg), S1, every=1.3); lines_on(A, side([(1.4, -38.8), (4.3, -33.6)], sg), S1, every=1.2)
        for x, z, r, h in ((4.2, -13.0, .36, .9), (3.8, -10.2, .3, .8), (1.0, -7.0, .01, .01)): mushroom(A, sg*x, S1, z, r, h) if r > .1 else None
    # her two quads side by side in one long tub across her after end
    x0 = 2.5; R = QR = 2.66; z = -32.0; t = [(x0+R*math.sin(a), z-R*math.cos(a)) for a in [lerp(.0, pi, i/18) for i in range(19)]]; full = t+[(-x, w) for x, w in reversed(t)]; deck_plate(A, full, 8.75, .3); f = [(x0+R*math.sin(a), z-R*math.cos(a)) for a in [lerp(.0, 2.55, i/15) for i in range(16)]]; screen(A, [(-x, w) for x, w in reversed(f)]+f, 8.45, 10.12, every=.95)
    for sg in (1, -1): seat4(A, sg*x0, 8.75, z); [knee(A, (sg*4.7, z+e), (sg*5.05, z+e), 8.45, .6, .05, False) for e in (-.8, .8)]; lockers_(A, sg*x0, 8.75, z, R, 6, *((.5, 2.3) if sg > 0 else (-2.3, -.5)))
    oerlikon_seat(A, 0, S1, -37.0); lines_on(A, [(-1.25, -38.9), (1.25, -38.9)], S1, every=1.2)
    # the house over it, her main battery's after control in its round front
    B = P('Deckhouse_After_Upper'); out.append(B); o = chamfer(HB, .25); B.prism(M(o), S1-.02, A2-.05, 'grey', top=False, bottom=False); W = Wall(B, o, S1, A2-.1); W.door(W.z(-15.6), W.z(-21.8), W.z(-26.0)); W.ladder(W.z(-24.0)); W.put(W.z(-18.6), S1+1.35, louvre, 1.8, 1.2, 7, w=2.0); W.fill(47, ('stow', 'hose', 'pipes', 'jbox'), .3, .9); W.ports(1.4, 1.4, .16); W.plates(1.6)


D2 = [(.95, -30.6), (3.5, -26.6), (3.5, -21.2), (2.7, -20.4), (2.7, -12.2)]


def after_control(out):
    C = P('After_Control'); out.append(C); deck_plate(C, M(D2), A2, .12); s = D2[:4]
    for sg in (1, -1):
        screen(C, side(s, sg), A2-.12, A2+1.15, every=.85); lines_on(C, side([(2.62, -20.3), (2.62, -12.3)], sg), A2, every=1.2); [knee(C, (sg*2.4, z), (sg*3.45, z), A2-.12, .9, .05, True) for z in (-26.0, -23.8, -21.8)]; signal12(C, sg*3.0, A2, -22.2, sg*pi/2, 1.25); lookout(C, sg*2.7, A2, -26.4, sg*2.0); pelorus(C, sg*2.8, A2, -24.4); lookout(C, sg*1.2, A2, -29.2, sg*2.8)
    q = [(1.6, -26.2), (2.05, -25.6), (2.05, -13.2)]; C.prism(M(q), A2-.02, A3-.05, 'grey', top=False, bottom=False); W = Wall(C, q, A2, A3-.1); W.door(W.z(-24.0), W.z(-17.0)); W.ladder(W.z(-20.4)); W.put(W.z(-14.8), A2+1.35, stow, 1.4, .8, w=1.5); W.fill(48, ('hose', 'jbox', 'pipes', 'stow'), .3, .9); W.ports(1.4, 1.4, .16); W.plates(1.6)
    o = [(1.7, -26.5), (2.35, -25.8), (2.9, -18.0), (2.9, -13.4), (1.6, -12.1)]; deck_plate(C, M(o), A3, .11); f = [(x*.98, z) for x, z in o]; [lines_on(C, side(f, sg), A3, every=1.2) for sg in (1, -1)]; [knee(C, (sg*2.05, z), (sg*2.8, z), A3-.11, .7, .05, False) for sg in (1, -1) for z in (-17.4, -14.6)]
    tube_house(C, -14.7, A3, 17.65, 1.36, rings=(14.9, 16.2), door=pi, rungs=.8, ports_=((pi/2, 15.6), (-pi/2, 15.6))); us.mk34(C, 0, 17.65, -14.7, -1)
    C.lathe([(1.15, 0), (1.15, .1), (.86, .3), (.8, .75), (.95, .9)], 0, A3, -23.4, 'y', 32, 'grey'); C.push(T(0, A3+1.05, -23.4) @ RY(pi)); us.mk28(C, 0, 0, 0); C.pop(); [lookout(C, sg*2.1, A3, z, sg*pi/2) for sg in (1, -1) for z in (-17.4, -19.6)]


# ---- her masts ------------------------------------------------------------------------------------------------------------------------------------------
ZF, YF, ZM, YM = 11.7, 33.0, -11.4, 32.0; K1, K2 = .085, .05


def masts(out):
    M_ = P('Foremast'); out.append(M_)
    with M_.at(shear(K1, S2)):
        pole_mast(M_, S1, ZF, YF, .33, .2); yard(M_, 28.6, ZF-.3, 5.6); yard_on(M_, 25.2, ZF-.3, 2.4, .06, (.4, .7)); crosstree(M_, YF, ZF, -1.5, 1.9, .95, 2.4)
        for v in (20.4, 23.4): M_.box(.5, .7, .4, 0, v, ZF-.5, .03, 'grey')
    zt = ZF-K1*(YF-S2); us.radar_sk(M_, 0, YF+.08, zt+.6, 4.5); pole_mast(M_, YF+.06, zt-1.0, 38.6, .12, .07, foot=False, rungs=None); radar_sg(M_, 0, 38.6, zt-1.0, 0); yard_on(M_, 36.8, zt-1.15, 1.5, .045, (.4, .7))
    # the flying walk from her open bridge past the mast to her fore funnel
    d = [(.7, 6.4), (.7, 11.0)]; deck_plate(M_, M(d), S4, .08); [(lines_on(M_, side(d, sg), S4, every=1.2), M_.tube([(sg*1.9, S4+.02, 11.4), (sg*.2, 27.0, ZF-K1*(27-S2))], .09, 9, 'grey')) for sg in (1, -1)]
    M_ = P('Mainmast'); out.append(M_)
    with M_.at(shear(K2, S1)): pole_mast(M_, S1, ZM, YM, .32, .18, rungs='z+'); yard(M_, 27.4, ZM-.3, 3.6); crosstree(M_, YM, ZM, -1.2, 1.2, .8, 2.0); M_.box(.5, .7, .4, 0, 22.6, ZM-.5, .03, 'grey')
    zz = lambda v: ZM-K2*(v-S1); [M_.tube([(q*2.2, A3+.02, -15.6), (q*.2, 20.2, zz(20.2))], .11, 9, 'grey') for q in (1, -1)]; zt = zz(YM); pole_mast(M_, YM+.06, zt, 36.4, .12, .07, foot=False, rungs=None); radar_sg(M_, 0, 36.4, zt, 0); yard_on(M_, 34.8, zt-.15, 1.4, .045, (.4, .7)); M_.rod((0, 23.4, zz(23.4)), (0, 26.2, zz(26)-4.2), .06, 7, 'grey')


# ---- her decks, her quarterdeck --------------------------------------------------------------------------------------------------------------------------------
def decks_(out):
    F = P('Gun_Tubs'); out.append(F)
    for sg in (1, -1):
        x, z, v, _ = QD[0]; quad_pit(F, sg*x, z, v, 2.66, (-pi/2, D(42)), n=9, knees=(.6, 1.2, 1.9, 2.5)); F.lathe([(1.7, 0), (1.7, v-6.8), (2.5, v-5.75)], sg*x, 5.7, z, 'y', 36, 'grey'); F.push(T(sg*x, MD(x, z)+.12, z) @ RY(sg*2.0)); F.door(0, 0, 1.69, 'z+', .66, 1.5); F.pop(); F.push(T(sg*x, 7.0, z) @ RY(sg*1.1)); F.push(T(0, 0, 1.7)); pipes(F, 1.5, 2); F.pop(); F.pop(); deck_plate(F, side([(3.4, z-.6), (4.2, z-.6), (4.2, z+.6), (3.4, z+.6)], sg), v+.004, .08)
    F = P('Quarterdeck'); out.append(F); SH.barbette(F, TT[3][0], TT[3][1], 2.75, 2.95); SH.barbette(F, TT[4][0], TT[4][1], 2.75)
    SH.screens(F, [(6.4, -7.2), (8.3, -7.2), (8.9, -6.4), (8.9, -2.2), (8.4, -1.6), (6.4, -1.6)], [(6.2, -43.6), (8.2, -43.7), (8.85, -42.9), (8.9, -41.4), (8.3, -40.7), (6.2, -40.7)], [(6.2, -49.4), (8.0, -49.5), (8.7, -48.8), (8.75, -47.2), (8.2, -46.5), (6.2, -46.5)], [(3.6, -87.0), (5.6, -87.0), (6.4, -86.2), (6.6, -84.6), (6.1, -83.8), (3.8, -83.8)])
    z0, z1, zr = -87.4, -75.6, -65.0; w = 2.56
    F.prism([(w, z0), (w, z1), (-w, z1), (-w, z0)], lambda x, z: MD(x, z)-.05, lambda x, z: MD(0, z)+.34, 'grey', bottom=False); F.tube([(x, MD(0, z)+.34, z) for x, z in ((w, z0), (w, z1), (-w, z1), (-w, z0))], .06, 6, 'grey', closed=True)
    for i in range(9): z = lerp(z0+.4, z1-.4, i/8); F.beam((-w+.1, MD(0, z)+.37, z), (w-.1, MD(0, z)+.37, z), .14, .06, 'grey')
    for x in (-w*.5, 0, w*.5): F.beam((x, MD(0, z0)+.36, z0+.15), (x, MD(0, z1)+.36, z1-.15), .1, .04, 'grey')
    for sg in (1, -1): F.beam((sg*(w+.16), MD(w, z0)+.1, z0), (sg*(w+.16), MD(w, zr)+.1, zr), .09, .2, 'grey'); [F.box(.3, .08, .24, sg*(w+.16), MD(w, z)+.04, z, .02, 'grey') for z in [lerp(z0+.3, zr-.3, i/14) for i in range(15)]]
    SH.turntable(F, 5.974, -72.66, 1.7)
    SH.put(F, guns=[OE[i][:2] for i in (2, 3, 5, 6, 7)], boxes=((6.9, -4.4, None), (6.6, -45.0, None), (4.4, -82.9, 0)), vents=((6.6, -38.0, .4, 1.0), (4.6, -37.6, .32, .9), (4.6, -40.4, .5, 1.15), (5.4, -50.6, .5, 1.15), (6.4, -61.6, .6, .95), (3.6, -66.4, .3, .85), (7.4, 7.0, .34, .9), (7.7, 5.9, .01, .01))[:-1],
           hatches=((2.4, -40.6, .9, 1.3), (6.2, -52.4, .95, 1.4), (3.7, -62.4, .95, 1.4), (7.5, 12.4, .9, 1.3)), mid=((-61.6, 1.0, 1.4),), hoses=((7.4, -30.0), (6.4, -55.4)), reels=((5.9, -65.0), (7.6, 14.6)), geese=((4.4, -58.6), (7.4, -58.0)), rafts=((7.1, -56.0, .05, 2),), lockers=((4.2, -49.4, 1.3), (4.6, -67.4, 1.2)))
    SH.rails(F, (19.4, -1.4)); SH.rails(F, (-7.4, -30.6), (-38.6, -65.0)); SH.gear(F, (-39.6, -51.6, -68.4, -82.4), (-37.0, -59.2, -80.0), nets=(-53.4, -63.4)); zz = [-88.8, -89.6, -90.4, -91.0]; o = [(ME(z)-.12, z) for z in zz]; lines_on(F, o+[(-x, z) for x, z in o[::-1]], lambda x, z: MD(x, z)-.01, every=1.7)
    [F.lathe([(.4, 0), (.4, .1), (.24, .2), (.24, .6), (.42, .7), (.42, .8), (0, .82)], sg*4.2, MD(4.2, -60.4), -60.4, 'y', 20, 'grey') for sg in (1, -1)]; us.lattice_crane(F, 0, MD(0, -89.0)+.02, -89.0); SH.staffs(F, None, -91.2, hs=5.0)


def rigging(out):
    w = P('Rigging'); out.append(w); zf = ZF-K1*(28.6-S2)-.3; zm = ZM-K2*(27.4-S1)-.3
    for q in (-1, 1):
        for x0, x1 in ((5.2, 3.3), (3.2, 2.1)): a, b = (q*x0, 28.6, zf), (q*x1, 27.4, zm); wire(w, egg(w, a, b, 2), egg(w, b, a, 2), .3, .012, 8, sec=4)
        wire(w, (q*.2, 32.4, ZF-1.8), (q*.4, 8.8, 88.0), 1.4, .012, 14); wire(w, (q*.2, 31.4, ZM-1.1), (q*.3, 7.2, -90.2), 1.4, .012, 14); stay(w, (q*2.6, S4+.05, 11.2), (q*.14, 30.4, ZF-1.6), .014)
        for t in (.45, .6, .75, .9): wire(w, (q*5.6*t, 28.5, zf), (q*(3.8+.6*(t-.6)), S3+1.0, 13.2), 0, .009)
