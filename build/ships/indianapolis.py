"""Steel Currents: Naval Battles. USS Indianapolis (CA-35) as she was in July 1945, when she carried the parts of the
atomic bomb to Tinian: nine 8-inch in three triples, eight single 5-inch/25s, six quadruple Bofors and nineteen twin
Oerlikons, her forecastle broken off abaft her bridge, a bare well for her aeroplanes, her hangar flush with her sides.

How her levels, her houses and her guns lie is off the Navy's photographs of her at Mare Island that July and a detailed
model of her looked at from every side. Metres from the middle of her length (z), her centreline (x, port) and her
waterline (y)."""
from usn_decks import *
from indianapolis_lines import L, STATIONS, STERN, f_, ZB
from usn_late import dish
from usn_cruiser import radar_sk

SH = Ship(L, f_, None); MD, ME, F_ = SH.MD, SH.ME, SH.F
S1, S2, S3 = 11.5, 14.55, 17.2                                                    # her superstructure deck; her flag bridge; her open navigating bridge
C1, C2 = 20.0, 23.1                                                               # the lookouts' stage on her tripod; the floor of her fore control
HR, AD, AT = 10.75, 7.65, 15.5                                                    # her hangar's roof; the deck her after five-inch stand on; the roof of the house her after funnel stands on
AB, AG = 10.35, 11.0                                                              # the roof of her after house; the walk round her after control tower
TT = [(54.03, 9.1), (38.49, S1+.5), (-65.13, 5.95)]
FIVE = [(6.975, -15.0, HR, 0), (7.853, -22.06, HR, 0), (7.811, -32.48, AD, pi), (6.868, -39.41, AD, pi)]
QUAD = [(6.6, 23.2, 11.62), (7.3, -28.1, HR+.12)]; QA = (3.15, -81.0)
OP = [(2.55, 70.9, None, .3), (4.0, 64.5, None, .6), (6.25, 42.4, None, 1.5), (4.95, 28.3, S1, 1.5), (6.3, 17.3, S1, 1.6), (2.95, -49.7, AB, 1.6), (1.9, -55.6, AB, 2.6), (7.0, -56.4, None, 1.6), (4.6, -75.2, None, 2.1)]; OA = -87.4
at = lambda x, z, v: MD(x, z) if v is None else v
KINDS = {**{k: us.KINDS[k] for k in ('t203p3', 's25')}, **{k: uf.KINDS[k] for k in ('bof4', 'oer2')}}
SEATS = [('t203p3', f'Turret_{i+1}', 0, v, z, 0 if i < 2 else pi) for i, (z, v) in enumerate(TT)]+[('oer2', 'Oerlikon_A', 0, MD(0, OA)+.03, OA, pi)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z, v, a) in enumerate(FIVE): SEATS.append(('s25', f'Five_{s}{i+1}', sg*x, v+.04, z, sg*(.5 if a == 0 else 2.6)))
    for i, (x, z, v) in enumerate(QUAD): SEATS.append(('bof4', f'Bofors_{s}{i+1}', sg*x, v+PED+.05, z, sg*pi/2))
    SEATS.append(('bof4', f'Bofors_{s}3', sg*QA[0], MD(*QA)+.06+PED+.05, QA[1], sg*2.7))
    for i, (x, z, v, a) in enumerate(OP): SEATS.append(('oer2', f'Oerlikon_{s}{i+1}', sg*x, at(x, z, v)+.04, z, sg*a))
SHEET = {'main': ['t203p3'], 'sec': ['s25'], 'aa': [
    ('bof4', '40mm Bofors', 40, .26, 3400, 'quad', (-.26, 1.57), ['Six quads: a pair beside her bridge, a pair over her after five-inch, a', 'pair on her fantail.']),
    ('oer2', '20mm Oerlikon', 20, .12, 1800, 'oer2', None, ['Nineteen twins, from her forecastle round her bridge, on her after house', 'and down her quarterdeck to her stern.'])]}
FIT = dict(seed=35, dense=1.3, bridges=('Bridge', 'Navigating_Bridge', 'Fore_Control', 'After_Control'))
VIEWS = {'bow': ((66, 26, 140), (0, 7, 22), 32), 'quarter': ((-70, 28, -142), (0, 7, -22), 32), 'port': ((250, 16, 0), (0, 11, 0), 44), 'stbd': ((-250, 16, 0), (0, 11, 0), 44), 'top': ((0, 260, 0), (0, 0, .01), 43), 'under': ((36, -14, -122), (0, -3, -70), 34),
         'bridge': ((32, 28, 66), (0, 15, 24), 38), 'bridgeaft': ((-32, 30, -10), (0, 14, 18), 40), 'fcsl': ((20, 20, 106), (0, 8, 72), 40), 'waist': ((34, 24, -16), (0, 9, 2), 46), 'waist2': ((-36, 26, 24), (0, 9, 0), 46),
         'after': ((34, 28, -56), (0, 11, -28), 40), 'after2': ((-32, 26, 2), (0, 12, -22), 42), 'quarterdeck': ((-28, 26, -96), (0, 7, -58), 42), 'stern': ((22, 17, -114), (0, 6, -84), 38), 'mast': ((36, 44, 56), (0, 30, 18), 40), 'nav': ((16, 23, 50), (0, 18, 27), 38), 'house': ((34, 14, 30), (6, 10, 18), 42), 'bows': ((40, 10, 118), (0, 5, 84), 26), 'mast2': ((30, 40, -46), (0, 24, -18), 40)}
LAMPS = []


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=32, up=8, across=12); H.crease = 40; out.append(H); dk(top, lambda z: 'deck' if z > 68 else 'wood'); dk(low, lambda z: 'wood')
    underwater(out); sides(out); forecastle(out); fore_house(out); bridge(out); nav_bridge(out); fore_control(out); fore_funnel(out); waist(out); hangar(out); after_house(out); after_control(out); fantail(out); rigging(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t203p3': 30})


def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); foot = table([(-46, -5.75), (-65.5, -5.75), (-67.4, -5.5), (-68.6, -4.7), (-70.0, -3.5)]); w = table([(-46, .6), (-58, .55), (-65, .42), (-70, .16)]); R = []
    for z in (-46, -50, -54, -57, -60, -63, -65.5, -67.4, -68.6, -70.0):
        h0, h1 = foot(z), L.y(L.k(f_(z)))+1.1; hh = [lerp(h0, h1, t) for t in (0, .03, .2, .5, .8, 1)]; q = [w(z)*.7]+[w(z)]*5; R.append([(a, h, z) for a, h in zip(q, hh)]+[(-a, h, z) for a, h in reversed(list(zip(q, hh)))])
    K.loft(R, 'hull'); rudder(K, [(-6.4, -81.4), (-4, -81.2), (-1.6, -81.05)], [(-6.4, -88.4), (-3.4, -88.42), (-.75, -88.3)], .75); K.lathe([(.42, -2.0), (.42, -.4)], 0, 0, -84.2, 'y', 20, 'hull')
    for sg in (1, -1):
        for x0, y0, z0, x1, y1, z1, arms in ((7.3, -3.2, -46, 7.56, -3.64, -62.9, (-61.6,)), (3.5, -3.4, -57, 3.82, -3.61, -77.6, (-76.2,))):
            a, b = Vector((sg*x0, y0, z0)), Vector((sg*x1, y1, z1)); u = (b-a).normalized(); c = lambda z: a.lerp(b, (z-a.z)/(b.z-a.z)); K.tube([tuple(a), tuple(b)], .19, 16, 'hull'); K.tube([tuple(c(z0)+Vector((0, .5, 0))), tuple(c(z0-2.0)), tuple(c(z0-3.8)), tuple(c(z0-4.6))], .36, 18, 'hull')
            for z in arms:
                q = c(z); K.tube([tuple(q-u*.8), tuple(q-u*.6), tuple(q+u*.6), tuple(q+u*.8)], .35, 18, 'hull')
                for X in ((x1-1.5, x1-.05) if x1 > 5 else (x1-1.5, x1+.7)):
                    e = Vector((sg*X, 0, z+.2)); e.y = next((v for v in [q.y+.02*k for k in range(500)] if L.half(e.z, v) > X), q.y+2.5)+.25; foil(K, q, e, .8, .13)
    bilge_keel(K, L, -28, 32, y=lambda z: -4.9, d=.8)


# ---- her sides, the walls of her hangar in one with them ------------------------------------------------------------------------------------------------
Z0, Z1, Z2 = -9.9, -23.5, -43.2
edge_ = lambda z, y: L.half(z, min(y, 7.9))


def plated(F, z0, z1, y1, sg, inner=None, step=1.7):
    """Her side carried up over her main deck from z0 aft to z1, up to y1."""
    n = max(2, int(abs(z1-z0)/step)); zz = [lerp(z0, z1, i/n) for i in range(n+1)]; y0 = lambda z: L.sheer(z)-.02; rows = [[(sg*(L.half(z, min(lerp(y0(z), y1, t), 7.9))+.0), lerp(y0(z), y1, t), z) for z in zz] for t in (0, .33, .66, 1)]; sheet(F, rows, 'grey', sg < 0); sheet(F, [[(x-sg*.08, y, z) for x, y, z in r] for r in rows], 'grey', sg > 0); F.tube([(x-sg*.04, y, z) for x, y, z in rows[-1]], .05, 5, 'grey')
    for z in zz[1:-1]: F.tube([(sg*(L.half(z, min(h, 7.9))+.006), h, z) for h in (y0(z), (y0(z)+y1)/2, y1-.05)], .018, 4, 'grey')


def sides(out):
    F = P('Hull_Fittings'); out.append(F); SH.side(F, -91.4, 92.3, ports=((44, 84, 3.4, 1.9), (10, 42, 4.2, 2.1), (-80, -46, 3.8, 1.6), (48, 76, 5.8, 4.4)), steps=(72, 30, -50, -80), guard=((22, 10), (-64, -72)), stem=(-5, -3.5, -1.5, 0, 1.5, 3, 4.6, 6.2, 7.8), cable=(4.3, -84, 82), strakes=((2.2, -50, 46),))
    SH.numbers(out, '35', (80.6, 5.2, 1.25), (-84.6, 3.5, .9))
    for sg in (1, -1):                                                              # her armour belt stands proud of her side amidships; her side sweeps down at the break
        n = 40; zz = [lerp(-46, 44, i/n) for i in range(n+1)]; rows = [[(sg*(L.half(z, v)+o), v, z) for z in zz] for v, o in ((2.15, -.05), (2.1, .09), (.4, .1), (-1.35, .09), (-1.4, -.05))]; sheet(F, rows, 'grey' if 0 else 'grey', sg > 0) if 0 else None
        q = [(ZB, MD(9.2, ZB+.1)), (ZB-.25, 7.2), (ZB-.8, 6.4), (ZB-1.7, 5.85), (ZB-3.4, 5.46), (ZB, 5.44)]; F.add([(sg*(L.half(z, y)-o), y, z) for o in (0, .09) for z, y in q], [(0, 1, 2, 3, 4, 5) if sg > 0 else (5, 4, 3, 2, 1, 0), (11, 10, 9, 8, 7, 6) if sg > 0 else (6, 7, 8, 9, 10, 11)]+[(i, i+6, (i+1) % 6+6, (i+1) % 6) for i in range(6)], 'grey')
    # the bulkhead across her at the break, its doors, the ladders up it
    B = P('Break_Bulkhead'); out.append(B); w = ME(ZB+.1)-.05; B.prism([(w, ZB+.02), (-w, ZB+.02), (-w, ZB+.14), (w, ZB+.14)], 5.4, lambda x, z: MD(x, z)+.01, 'grey')
    B.push(T(0, 0, ZB+.02) @ RY(pi))
    for x in (-6.4, -2.6, 1.0, 5.2): B.push(T(x, 5.65, 0)); B.door(0, 0, 0, 'z+', .75, 1.6); B.pop()
    for x, fn in ((-7.9, spares), (-4.5, stow), (3.1, hoserack), (7.0, louvre_)): B.push(T(x, 6.7, 0)); fn(B); B.pop()
    [B.port(x, 7.4, 0, 'z+', .15) for x in (-6.4, 5.2, -.8)]; B.pop()
    for sg in (1, -1): B.stairs((sg*4.1, 5.6, 5.2), (sg*4.1, MD(4.1, ZB+.2), ZB+.0), .7)


def louvre_(p): louvre(p, 1.4, 1.0, 6)


def forecastle(out):
    F = P('Forecastle'); out.append(F); anchor(F, L, 85.6, 7.4, .95); SH.tackle(F, 83.6, 74.4, (80.8, 77.4), (2.2, 72.6), 1.0, 1.15, .066, .88); SH.staffs(F, 92.0, None, 5.8); SH.breakwater(F, 66.9, 4.9, 2.4)
    SH.put(F, vents=((2.2, 69.6, .4, .95), (4.2, 61.0, .42, 1.0), (5.2, 57.0, .36, .95), (5.8, 47.4, .42, 1.05), (6.7, 44.6, .36, .95), (8.1, 27.4, .34, .9), (8.3, 13.0, .36, .95)), hatches=((3.4, 62.6, 1.0, 1.4), (6.0, 50.2, .95, 1.3), (8.0, 19.2, .8, 1.2)), mid=((87.6, .7, .9), (79.0, .85, 1.1), (71.2, .95, 1.2), (65.0, 1.0, 1.4)),
           hoses=((4.4, 66.0), (6.4, 46.0), (7.7, 32.6)), reels=((3.0, 74.6), (5.0, 59.2), (7.0, 41.0)), geese=((2.4, 86.4), (4.6, 63.4), (6.6, 48.9)), rafts=((5.6, 53.4, -.08, 2), (6.1, 44.7 if 0 else 51.9, -.08, 1) if 0 else (5.0, 55.4 if 0 else 60.0, -.1, 1) if 0 else (6.2, 45.0 if 0 else 48.0, -.08, 1)), boxes=((3.3, 68.6, None), (3.0, 65.6 if 0 else 66.8, None), (5.0, 40.6 if 0 else 43.9, None)), vanes=((5.1, 57.9 if 0 else 51.2, ),) if 0 else ((7.55, 37.4),), lockers=((3.9, 58.6 if 0 else 71.6, 1.2) if 0 else (5.2, 45.4, 1.2),), guns=[OP[i][:2] for i in (0, 1, 2)])
    SH.screens(F, [(2.6, 68.9), (3.4, 69.4), (3.9, 70.8), (3.5, 72.2), (2.5, 72.9), (1.2, 72.7)], [(3.8, 62.6), (4.7, 63.0), (5.2, 64.3), (4.9, 65.5), (4.0, 66.3), (2.6, 66.2)], [(6.0, 40.5), (6.9, 40.7), (7.5, 41.6), (7.35, 43.3), (6.6, 44.1), (5.0, 44.0)])
    [pit(F, sg*1.55, MD(1.5, 75.9 if 0 else 68.0)+1.0, 68.0, sg*.4, .9, 1.05, 1.0) for sg in (1, -1)]
    SH.rails(F, (91.2, ZB+.3)); SH.gear(F, (84.0, 72.6, 58.4, 46.6, 33.0, 14.0), (78.4, 64.4, 50.4, 28.4, 10.4), nets=(55.6, 36.0)); SH.barbette(F, TT[0][0], TT[0][1], 3.12, 3.3); SH.barbette(F, TT[1][0], TT[1][1], 3.12, 3.3)
    lines_on(F, [(-ME(z)+.2 if q < 0 else ME(z)-.2, z) for q, z in ((-1, ZB+.2), (1, ZB+.2))], lambda x, z: MD(x, z), every=1.5)


# ---- the long house her second turret and her bridge stand on --------------------------------------------------------------------------------------------------
H1 = [(5.1, 8.1), (5.1, 10.2), (7.25, 10.3), (6.95, 30.0), (6.75, 36.6), (4.3, 41.4), (3.6, 41.9), (.01, 42.2)]


def fore_house(out):
    A = P('Deckhouse_Main'); out.append(A); o = chamfer(H1, .3); A.prism(M(o), lambda x, z: MD(x, max(z, ZB+.01))-.06, S1-.05, 'grey', top=False, bottom=False); d = [(5.25, 8.0), (7.4, 8.05), (7.38, 10.3), (7.1, 30.0), (6.9, 36.7), (4.4, 41.55), (3.7, 42.05), (.01, 42.35)]; deck_plate(A, M(d), S1, .12)
    W = Wall(A, o[:-2], 8.12, S1-.1); W.took += [(W.z(23.2), 3.6)]; W.door(W.z(9.0), W.z(13.4), W.z(28.6), W.z(39.4)); W.ladder(W.z(35.4)); W.put(W.z(17.0), 9.7, spares, 3.4, 5, .05, w=3.6); W.put(W.z(32.4), 9.4, louvre, 1.3, 1.1, 6, w=1.5); W.fill(70, ('jbox', 'hose', 'stow', 'pipes', 'buoy', 'lamp', 'duct'), .4, .9); W.ports(1.55, 1.7); W.plates(1.9)
    for sg in (1, -1):
        A.rod((sg*7.3, 8.05, 8.1), (sg*7.3, S1-.1, 8.1), .08, 8, 'grey'); knee(A, (sg*6.3, 10.2), (sg*6.3, 8.2), S1-.12, .8, .05, False); A.stairs((sg*6.2, MD(6.2, 8.3), 8.5), (sg*6.2, S1, 11.4), .66) if 0 else None
        floats_flat(A, sg*7.55, 10.3, 33.0, sg); floats_flat(A, sg*7.6, 10.3, 14.6, sg)                                              # net floats slung along its eaves
        mushroom(A, sg*5.6, S1, 33.4, .38, .95); mushroom(A, sg*4.6, S1, 12.2, .4, 1.0); mushroom(A, sg*3.4, S1, 9.4, .34, .9); hosereel(A, sg*6.2, S1, 31.6, sg*pi/2, .4, .6); ready_box(A, sg*6.6, S1, 12.6, 1.4, .9, .5, sg*pi/2); ready_box(A, sg*6.5, S1, 35.0, 1.1, .85, .5, sg*pi/2); vent_goose(A, sg*3.9, S1, 14.8, 1.0, .13, 0); wire_reel(A, sg*5.4, S1, 36.6, sg*.4)
        # the tubs of her two fore quads and the lighter guns' before them, in one screen
        x, z, v = QUAD[0]; quad_pit(A, sg*x, z, v, 2.85, (-pi/2, D(66)), n=6, base=None, knees=(pi/2, pi/2-.55, pi/2+.55)); A.lathe([(2.0, -3.4), (2.05, -.9), (2.8, -.1)], sg*x, v, z, 'y', 40, 'grey')
        w = [(5.9, 25.95), (6.2, 27.0), (6.2, 29.2), (5.7, 29.95), (3.9, 30.1)]; screen(A, side(w, sg), S1-.05, S1+1.2, every=.85); oerlikon_seat(A, sg*OP[3][0], S1, OP[3][1]); [ready_box(A, sg*4.2, S1, zz, .95, .85, .45, 0) for zz in (26.7,)]
        oerlikon_seat(A, sg*OP[4][0], S1, OP[4][1]); screen(A, side([(5.2, 15.7), (6.6, 15.75), (7.28, 16.6), (7.28, 18.2), (6.9, 19.0)], sg), S1-.05, S1+1.15, every=.85)
    d2 = [(x*.985, z) for x, z in d]; h = [(7.3, 10.9, 3.4)]+[(sg*QUAD[0][0], QUAD[0][1], 3.0) for sg in (1, -1)]+[(sg*6.3, 17.3, 1.9) for sg in (1, -1)]+[(sg*5.4, 28.2, 2.2) for sg in (1, -1)]; rails(A, M(d2[1:]), S1, holes=h+[(0, 42.2, 3.4)], every=1.7)
    lines_on(A, [(-5.1, 8.1), (5.1, 8.1)], S1, every=1.5)
    # the splinter guards the ladder comes up through before B
    [A.stairs((sg*2.6, MD(2.6, 45.4), 45.2), (sg*2.6, S1, 42.4), .66) for sg in (1, -1)]


def floats_flat(p, x, y, z, sg):
    """Net floats in a long shallow basket along a wall."""
    p.box(.62, .34, 2.9, x, y, z, .03, 'grey'); [p.cube(.03, .36, .06, x+sg*.32, y, z+e, 'grey') for e in (-1.3, -.65, 0, .65, 1.3)]; p.box(.54, .14, 2.8, x, y+.21, z, .05, 'canvas'); [p.beam((x-sg*.3, y-.5, z+e), (x+sg*.2, y-.16, z+e), .06, .06, 'grey') for e in (-1.1, 1.1)]


# ---- her bridge: the flag deck and the tower through it -------------------------------------------------------------------------------------------------------------
TW = [(3.6, 21.3), (3.6, 27.2), (1.0, 30.0), (.01, 30.15)]
D2 = [(2.4, 16.9), (4.55, 16.9), (4.55, 20.0), (4.0, 20.6), (3.95, 22.6), (4.5, 23.3), (4.5, 24.6), (4.0, 25.4), (4.2, 25.9), (5.1, 26.3), (5.25, 27.4), (4.6, 28.3), (3.4, 28.5), (2.35, 28.55)]


def bridge(out):
    B = P('Bridge'); out.append(B); o = chamfer(TW, .35); B.prism(M(o), S1-.06, S3-.05, 'grey', top=False, bottom=False); W = Wall(B, o[:-1], S1, S2-.15); W.door(W.z(22.4), W.z(26.4)); W.put(W.z(24.3), 12.7, stow, 1.4, .9, w=1.6); W.fill(71, ('jbox', 'hose', 'pipes', 'stow'), .3, .9); W.ports(1.6, 1.4); W.plates(1.6)
    W = Wall(B, o[:-1], S2, S3-.1); W.door(W.z(23.9)); W.fill(72, ('jbox', 'hose', 'pipes', 'lamp'), .3, .8); W.ports(1.5, 1.2); W.plates(1.6); fr = [(-1.0, 30.0), (1.0, 30.0)]
    for x in (-.55, .55): [B.port(x, h, 30.1, 'z+', .17) for h in (13.1, 15.9)]
    # the house abaft it, her signalmen's cabins either side
    h = [(2.4, 17.4), (2.4, 21.4)]; B.prism(M(h), S1-.06, S3-.05, 'grey', top=False, bottom=False); W = Wall(B, h, S1, S2-.12); W.door(W.z(20.4)); W.fill(73, ('jbox', 'hose', 'stow'), .25, .9); W.plates(1.5); W = Wall(B, h, S2, S3-.12); W.door(W.z(18.6)); W.fill(74, ('jbox', 'hose', 'pipes'), .25, .9); W.plates(1.5); B.push(T(0, 0, 17.4) @ RY(pi)); [(B.push(T(0, y, 0)), B.door(0, .14, 0, 'z+', .7, 1.6), B.pop()) for y in (S1, S2)]; [B.port(x, 16.2, 0, 'z+', .16) for x in (-1.5, 1.5)]; B.pop()
    c = [(3.7, 17.5), (6.35, 17.5), (6.35, 20.25), (3.7, 20.25)]
    deck_plate(B, M(D2), S2, .13); s = D2[1:]
    for sg in (1, -1):
        screen(B, side(s, sg), S2-.13, S2+1.3, every=.85, deflect=False); [knee(B, (sg*3.6, z), (sg*(x-.1), z), S2-.13, 1.2, .06, True) for x, z in ((3.95, 22.2), (4.5, 24.0), (5.1, 26.8))]; knee(B, (sg*2.9, 27.9), (sg*4.2, 28.2), S2-.13, .9, .05, False); [knee(B, (sg*2.4, z), (sg*4.45, z), S2-.13, 1.4, .06, True) for z in (17.6, 19.6)]
        signal12(B, sg*4.45, S2, 27.2, sg*1.1, 1.5); flagbag(B, sg*3.7, S2, 18.4, 1.5); lookout(B, sg*4.1, S2, 24.0, sg*pi/2); pelorus(B, sg*4.0, S2, 26.4); hosereel(B, sg*2.9, S2, 20.4, 0, .36, .55); B.stairs((sg*3.2, S1, 13.9 if 0 else 14.3), (sg*3.2, S2, 16.95), .66)
        LAMPS.append((sg*3.45, S2+.02, 17.75 if 0 else 19.6, sg)) if 0 else None
    lines_on(B, [(-4.5, 16.95), (-3.6, 16.95)], S2, every=.8); lines_on(B, [(3.6, 16.95), (4.5, 16.95)], S2, every=.8); lines_on(B, [(-2.8, 16.95), (2.8, 16.95)], S2, every=1.2)


D3 = [(2.45, 19.7), (4.0, 19.8), (4.2, 22.6), (4.2, 23.6), (4.8, 24.2), (4.8, 25.9), (4.2, 26.3), (2.45, 31.9), (2.1, 32.3), (.01, 32.35)]


def nav_bridge(out):
    N = P('Navigating_Bridge'); out.append(N); deck_plate(N, M(D3), S3, .14); s = D3[1:-1]; full = s+[(-x, z) for x, z in reversed(s)]; screen(N, full, S3-.14, S3+1.4, every=.85, deflect=True)
    for sg in (1, -1):
        [N.rod((sg*a, S1+3.6, b), (sg*c, S3-.16, d), .07, 7, 'grey') for a, b, c, d in ((1.0, 29.9, 1.7, 32.0), (2.2, 28.9, 3.0, 29.8))]; knee(N, (sg*1.9, 29.0), (sg*2.4, 31.4), S3-.14, 1.6, .07, True); [knee(N, (sg*3.55, z), (sg*(x-.1), z), S3-.14, .7, .05, True) for x, z in ((4.0, 21.0), (4.8, 25.0), (4.0, 27.0))]
        pelorus(N, sg*2.0, S3, 31.4); lookout(N, sg*4.2, S3, 25.2, sg*pi/2); lookout(N, sg*3.1, S3, 28.6, sg*1.2); signal12(N, sg*3.5, S3, 21.0, sg*pi/2, 1.5); voice(N, sg*.7, S3, 31.7); pit(N, sg*4.55, S3+.6, 20.5, sg*pi/2, 1.0, 1.05, 2.6)
    # the pilot house, its windows across her under the open bridge's deck; the glass screen over the front of it
    q = [(2.7, 20.0), (2.7, 26.2)]; N.prism(M(q), S3-.02, 19.75, 'grey', bottom=False); W = Wall(N, q, S3, 19.7); W.door(W.z(21.4), W.z(24.8)); W.ladder(W.z(23.0)); W.fill(75, ('jbox', 'hose', 'pipes', 'stow'), .3, .9); W.ports(1.5, 1.3); W.plates(1.6); N.push(T(0, 0, 20.0) @ RY(pi)); N.push(T(0, S3, 0)); N.door(0, .14, 0, 'z+', .7, 1.6); N.pop(); N.pop(); framed(N, Line([(2.66, 26.22), (-2.66, 26.22)]), S3+1.15, .85, .6, mull=.1, visor=.18, wipe=2)
    f = [(3.4, 28.9), (2.42, 31.95), (2.05, 32.28)]; f = f+[(-x, z) for x, z in reversed(f)]; framed(N, Line(f), S3+1.42, .62, .75, mull=.06, visor=.02, wipe=0); N.box(1.4, 1.1, .6, 0, S3+.55, 31.4, .05, 'grey')
    tube_house(N, 29.4, S3, 19.45, 1.12, door=pi, rungs=pi-.9, ports_=((pi/2, 18.5),)); us.mk28(N, 0, 19.8, 29.4)


# ---- her fore control on its tripod --------------------------------------------------------------------------------------------------------------------------------------
D4 = [(1.9, 20.9), (3.7, 21.0), (4.0, 22.0), (3.8, 23.4), (1.2, 25.8), (.01, 26.0)]
D5 = [(2.1, 19.5), (2.85, 19.7), (2.9, 22.6), (1.9, 25.2), (.9, 26.2), (.01, 26.3)]


def fore_control(out):
    C = P('Fore_Control'); out.append(C)
    for a, b, r in (((0, S3, 25.2), (0, C2-.1, 24.8), .36), ((2.4, S3+2.5, 22.2), (1.5, C2-.1, 22.0), .32), ((-2.4, S3+2.5, 22.2), (-1.5, C2-.1, 22.0), .32)): C.tube([a, b], r, 20, 'grey'); C.lathe([(r+.2, 0), (r+.2, .08), (r+.04, .3)], a[0], 19.76 if a[0] else S3, a[2], 'y', 20, 'grey')
    deck_plate(C, M(D4), C1, .1); s = D4[1:-1]; full = s+[(-x, z) for x, z in reversed(s)]; screen(C, full, C1-.1, C1+1.05, every=.85); lines_on(C, [(3.6, 21.0), (-3.6, 21.0)], C1, every=1.3); [C.rod((sg*2.6, 19.7, 23.6), (sg*3.4, C1-.1, 23.3), .05, 6, 'grey') for sg in (1, -1)]; [(lookout(C, sg*3.2, C1, 22.6, sg*pi/2), lookout(C, sg*1.5, C1, 25.0, sg*.5)) for sg in (1, -1)]
    deck_plate(C, M(D5), C2, .14); s = D5[:-1]; full = s+[(-x, z) for x, z in reversed(s)]; screen(C, full, C2-.14, C2+1.15, every=.8, deflect=False); screen(C, [(-2.1, 19.5), (2.1, 19.5)], C2-.14, C2+1.15, every=.8); [C.rod((sg*1.55, C2-2.4, 22.0), (sg*2.6, C2-.16, 20.4), .08, 7, 'grey') for sg in (1, -1)]; [C.rod((sg*1.5, C2-2.0, 22.0), (sg*2.6, C2-.16, 23.2), .07, 7, 'grey') for sg in (1, -1)]
    h = chamfer([(1.95, 20.9), (1.95, 24.4), (.8, 25.6), (.01, 25.65)], .3); C.prism(M(h), C2-.02, 25.75, 'grey', bottom=False); W = Wall(C, h[:-1], C2, 25.7); W.door(W.z(21.8)); W.fill(76, ('jbox', 'hose', 'pipes'), .25, .8); W.ports(1.7, 1.0); W.plates(1.4)
    tube_house(C, 24.3, 25.75, 28.35, 1.34, rings=(27.0,), rungs=pi, ports_=((pi/2, 27.2), (-pi/2, 27.2), (0, 27.2))); C.lathe([(1.36, 28.1), (1.62, 28.3), (1.62, 28.42), (0, 28.42)], 0, 0, 24.3, 'y', 40, 'grey'); lines_on(C, ring_of(0, 24.3, 1.6, .3, 2*pi-.3, 24), 28.42, h=.8, every=.9) if 0 else None; us.mk34(C, 0, 28.42, 24.3, 1); dish(C, 0, 30.6 if 0 else 31.1, 24.4, .8); C.lathe([(.22, 0), (.22, .08), (.1, .15), (.1, .9), (0, .95)], 0, 30.2, 24.2, 'y', 12, 'grey')
    for sg in (1, -1): C.lathe([(.36, 0), (.42, .1), (.42, .8), (.3, 1.0), (0, 1.05)], sg*.0, 25.9, 26.7, 'y', 18, 'grey') if sg > 0 else None; lookout(C, sg*2.35, C2, 22.0, sg*pi/2); whip9(C, sg*2.7, C2+1.1, 19.9, 6.2)
    # her topmast abaft it, its stage, her air search set
    Q = P('Foremast'); out.append(Q); z = 19.1; pole_mast(Q, 19.75 if 0 else S3+2.55, z+1.1 if 0 else z, 32.2, .3, .2, foot=False, rungs='z-'); Q.box(1.0, .24, 1.0, 0, C2-.25, z+.2, .04, 'grey'); Q.tube([(0, S3-.1, z), (0, S3+2.6, z)], .3, 16, 'grey')
    crosstree(Q, 32.2, z, -2.6, 3.0, 1.15, 3.2); yard(Q, 26.2, z-.45, 5.6); yard_on(Q, 30.2, z-.3, 2.4, .06, (.4, .7)); radar_sk(Q, 0, 32.34, z+1.9, 3.1); pole_mast(Q, 32.26, z-1.5, 39.6, .15, .08, foot=False, rungs='z-'); yard_on(Q, 38.0, z-1.68, 1.7, .045, (.4, .7)); radar_sg(Q, 0, 39.6, z-1.5, 0)


def fore_funnel(out):
    p = P('Fore_Funnel'); out.append(p)
    with p.at(shear(.06, S1)):
        round_funnel(p, 13.2, 1.62, 2.75, S1, 21.6, .25, (.5, 1.2), .55, pipes_=((pi-.4, .15, 1.4), (pi, .11, .8), (pi+.4, .15, 1.4)), ladder='z-', whips=False); [strap_(p, 13.2, h) for h in (13.4, 19.4)]
        for sg in (1, -1): steam(p, [(sg*.45, 13.0, 16.1), (sg*.45, 21.2, 16.1), (sg*.45, 22.0, 16.2)], .09, .3, 1.4, sec=9); p.push(T(sg*1.75, 0, 11.3) @ RY(sg*(pi/2+.55))); [(p.push(T(0, 13.5, .1)), hung_float(p, 1.5, 2.6), p.pop())]; p.pop()
    p.lathe([(2.0, 0), (1.9, .25), (1.7, .45)], 0, S1, 13.2, 'y', 8, 'grey') if 0 else None
    o = [(x*1.18, 13.2+w*1.12) for x, w in oval(1.62, 2.75, 40, .25)]; p.prism(o[::-1] if 0 else o, S1-.01, S1+.32, 'grey', bottom=False)
    lq = M([(1.15, 16.3), (1.15, 17.4)]); deck_plate(p, lq, 20.3, .07, 'dark'); lines_on(p, [(1.1, 16.35), (1.1, 17.35), (-1.1, 17.35), (-1.1, 16.35)], 20.3, h=.9, every=1.0); [knee(p, (sg*.8, 15.6), (sg*.95, 17.3), 20.22, 1.2, .05) for sg in (1, -1)]; [p.lathe([(.1, 0), (.1, .5), (.2, .75), (.2, .85), (0, .85)], sg*.6, 20.32, 16.9, 'y', 14, 'brass') for sg in (1, -1)]


def strap_(p, z, h): p.tube([(x*1.012, h, z+w*1.012) for x, w in oval(1.62, 2.75, 44, .25)], .04, 5, 'grey', closed=True)


# ---- her well deck: the catapult's tower to port, its fellow's place to starboard --------------------------------------------------------------------------------------------------
def waist(out):
    F = P('Well_Deck'); out.append(F); x, z = 7.7, 3.14; v = MD(7.6, z)-.05
    F.lathe([(1.95, 0), (1.95, .12), (1.72, .3), (1.72, 5.0), (1.9, 5.25), (1.9, 5.36), (0, 5.36)], x, v, z, 'y', 48, 'grey'); [F.tube([(x+1.73*math.sin(a), v+h, z+1.73*math.cos(a)) for a in [2*pi*k/40 for k in range(40)]], .022, 4, 'grey', closed=True) for h in (1.7, 3.3)]; F.bolts(30, 1.8, x, v+5.3, z, r=.03); F.push(T(x, 0, z) @ RY(pi+.4)); F.rungs(0, v+.4, v+5.6, 1.72, 'z+', .42, .33, .11); F.pop(); F.push(T(x, v+.12, z) @ RY(-pi/2)); F.door(0, 0, 1.72, 'z+', .7, 1.6); F.pop()
    for k in range(8):
        with F.at(T(x, 0, z) @ RY(2*pi*k/8)): web(F, [(2.4, v), (1.7, v), (1.7, v+1.0)], .05)
    # to starboard: the foot of the catapult they landed that summer, floats and gear stowed about it
    x = -7.6; v = MD(7.6, z)-.04; F.lathe([(1.95, 0), (1.95, .12), (1.72, .2), (1.72, .5), (0, .5)], x, v, z, 'y', 44, 'grey'); F.bolts(30, 1.83, x, v+.12, z, r=.03); o = [(x+a*.8, z+b*.8) for a, b in oval(.75, 1.05, 30, .2)]; F.prism(o, v+.45, v+3.4, 'grey', bottom=False); F.tube([(a, v+3.4, b) for a, b in o], .05, 5, 'grey', closed=True); mushroom(F, x, v+3.4, z, .42, .9); F.push(T(x-.62, v+2.0, z) @ RY(-pi/2)); hung_float(F, 1.4, 2.5); F.pop()
    [floats(F, sg*5.4, MD(5.4, -5.4), -5.4, 0, 2) for sg in (1, -1)]; launch(F, 3.55, MD(3.5, -1.6)+.42, -1.6, 9.4, 2.7, 1.45, 0, True); chocks(F, 3.55, MD(3.5, -1.6), -1.6, 9.4, 2.7, 1.45, 0, .42); open_boat(F, -3.6, MD(3.6, -1.2)+.42, -1.2, 7.9, 2.3, 1.0, 0, cover=False); chocks(F, -3.6, MD(3.6, -1.2), -1.2, 7.9, 2.3, 1.0, 0, .42)
    hatch(F, 0, MD(0, 4.6), 4.6, 1.8, 1.6); hatch(F, 0, MD(0, -4.0), -4.0, 1.6, 2.0)
    for sg in (1, -1): mushroom(F, sg*1.6, MD(1.6, 6.5), 6.5, .36, .95); hosereel(F, sg*8.6, MD(8.6, -7.6), -7.6, sg*pi/2, .4, .6); vent_goose(F, sg*8.7, MD(8.7, -2.8), -2.8, 1.0, .13, 0)
    # the aeroplane rails let into her deck out of the hangar's mouth
    for sg in (1, -1): F.beam((sg*1.1, MD(1.1, -9.6)+.04, -9.6), (sg*1.1, MD(1.1, 1.6)+.04, 1.6), .14, .08, 'grey')
    SH.rails(F, (3.6, -9.6)); SH.gear(F, (.6,), (-5.0,))


# ---- her hangar, in one with her sides; the gun decks on it -------------------------------------------------------------------------------------------------------------------------------
def hangar(out):
    A = P('Hangar'); out.append(A)
    for sg in (1, -1): plated(A, Z0, Z1, HR, sg); plated(A, Z1, Z2, AD, sg)
    n = 8; e = [(ME(z)-.02, z) for z in [lerp(Z0, Z1, i/n) for i in range(n+1)]]; r = e[::-1]; deck_plate(A, M(r), HR, .1); e2 = [(ME(z)-.02, z) for z in [lerp(Z1, Z2, i/12) for i in range(13)]]; deck_plate(A, M(e2[::-1]), AD, .1, 'wood' if 0 else 'grey')
    # its fore wall: the roller doors' frames, the two doors half up, the men's doors, what hangs there
    w = ME(Z0)-.06; A.prism([(w, Z0-.02), (w, Z0-.14), (-w, Z0-.14), (-w, Z0-.02)][::-1], 5.36, HR-.05, 'grey')
    for x in (-4.75, 0, 4.75): A.beam((x, 5.6, Z0+.05), (x, HR-.2, Z0+.05), .3, .26, 'grey')
    for c in (-2.38, 2.38):
        A.box(4.3, 3.9, .05, c, 7.5, Z0+.0, .01, 'dark'); [A.box(4.3, .26, .07, c, 5.75+.3*k, Z0+.03, .02, 'grey') for k in range(15)]; A.beam((c-2.25, 10.25, Z0+.12), (c+2.25, 10.25, Z0+.12), .4, .34, 'grey')
    A.push(T(0, 0, Z0-.02))
    for x in (-6.0, 6.0, 8.5, -8.5): A.push(T(x, 5.6, 0)); A.door(0, 0, 0, 'z+', .72, 1.6); A.pop()
    for x, y, fn in ((-7.3, 7.0, hoserack), (7.3, 7.0, hoserack), (-7.3, 9.1, hung_float), (7.3, 9.1, hung_float)): A.push(T(x, y, .03)); fn(A); A.pop()
    A.pop(); [A.rungs(sg*5.3, 5.8, HR+1.0, Z0, 'z+', .42, .33, .11) for sg in (1, -1)]
    # the wall at the hangar's after end, and the two houses that carry her after quads
    w = ME(Z1)-.06; A.prism([(w, Z1+.12), (w, Z1), (-w, Z1), (-w, Z1+.12)][::-1] if 0 else [(w, Z1), (w, Z1+.12), (-w, Z1+.12), (-w, Z1)], AD-.05, HR-.05, 'grey'); A.push(T(0, AD, Z1) @ RY(pi)); [(A.push(T(x, .14, 0)), A.door(0, 0, 0, 'z+', .72, 1.6), A.pop()) for x in (-8.3, -3.0, 3.0, 8.3)]; [(A.push(T(x, 1.2, 0)), fn(A), A.pop()) for x, fn in ((-6.2, stow), (6.2, stow), (-4.6, hoserack), (4.6, hoserack))]; A.pop()
    for sg in (1, -1):
        x, z, v = QUAD[1]; o = side(chamfer([(6.0, -29.5), (8.6, -29.5), (8.6, -26.8), (6.0, -26.8)], .3), sg); A.prism(o, AD-.05, v-.05, 'grey', top=False, bottom=False); A.lathe([(1.5, -1.0), (2.78, -.1)], sg*x, v, z, 'y', 40, 'grey'); quad_pit(A, sg*x, z, v, 2.85, (-pi/2+.75, D(48)), n=8, knees=(pi/2, .7, 2.4)); A.push(T(sg*7.3, AD, -29.5) @ RY(pi)); A.door(0, .14, 0, 'z+', .72, 1.6); A.pop()
        # the parapets: round her fore pair of five-inch, and round her after pair, which stand out over her side
        for (gx, gz), out_, (za, zb) in (((7.853, -22.06), 1.55, (-24.9, -18.6)),):
            q = [(ME(z)-.05+max(0, .75*math.cos((z-gz)/3.2*pi/2)) if abs(z-gz) < 3.2 else ME(z)-.05, z) for z in [lerp(-9.95, -25.2, i/30) for i in range(31)]]; q = [p_ for p_ in q if p_[1] > -25.1]; screen(A, side(q[::-1], sg), HR-.1, HR+1.22, every=1.0); b = [p_ for p_ in q if abs(p_[1]-gz) < 3.2]; o_ = b+[(ME(z)-.3, z) for _, z in reversed(b)]; deck_plate(A, side(o_[::-1], sg), HR-.002, .12); sheet(A, [[(sg*x_, HR-.1, z_) for x_, z_ in b], [(sg*(ME(z_)-.02), HR-1.5, z_) for x_, z_ in b]], 'grey', sg > 0)
        q = []
        for i in range(41):
            z = lerp(-29.9, -43.0, i/40); w_ = max([0]+[1.35*math.cos((z-g)/s_*pi/2) for g, s_ in ((-32.6, 2.9), (-39.6, 2.6)) if abs(z-g) < s_]); q.append((ME(z)-.05+w_*(1 if z > -36 else .5), z))
        screen(A, side((q+[(6.3, -43.05)])[::-1], sg), AD-.1, AD+1.22, every=1.0)
        for g, s_ in ((-32.6, 2.9), (-39.6, 2.6)): b = [p_ for p_ in q if abs(p_[1]-g) < s_]; deck_plate(A, side((b+[(ME(z)-.3, z) for _, z in reversed(b)])[::-1], sg), AD-.002, .12); sheet(A, [[(sg*x_, AD-.1, z_) for x_, z_ in b], [(sg*(ME(z_)-.0), AD-1.9, lerp(z_, g, .25)) for x_, z_ in b]], 'grey', sg > 0)
        screen(A, side([(5.7, -36.1), (ME(-36.1)-.1, -36.1)], sg), AD-.02, AD+1.22, every=.9)
        for x, z, v, a in FIVE: A.lathe([(1.35, -.02), (1.35, .04), (0, .04)], sg*x, v, z, 'y', 40, 'grey'); lockers_(A, sg*x, v, z, 2.9, 5, (1.9 if v == HR else 1.2), (4.2 if v == HR else 3.6)) if 0 else [ready_box(A, sg*(x-2.4), v, z+e, 1.1, .9, .5, sg*pi/2) for e in (-.8, .6)]
        SH_ = [(5.2, -10.6), (5.0, -12.4)]; [ready_box(A, sg*5.6, HR, zz, 1.3, .9, .55, sg*pi/2) for zz in (-18.6, -11.4)]; mushroom(A, sg*4.9, HR, -10.9, .4, 1.0); mushroom(A, sg*5.0, HR, -25.0 if 0 else -20.4, .36, .9); [A.box(1.5, 1.6, 2.4, sg*3.4, AD+.8, zz, .05, 'grey') for zz in ()]; mushroom(A, sg*8.0, AD, -25.4, .55, 1.2)
        A.locker(sg*4.0, AD, -31.4, 1.4, .95, .6, 0, 'grey'); A.locker(sg*3.1, AD, -37.6, 2.4, 1.0, .7, sg*pi/2, 'grey'); hosereel(A, sg*3.2, AD, -34.0, sg*pi/2, .4, .6); A.stairs((sg*4.9, AD, -26.2 if 0 else -26.6), (sg*4.9, HR, -23.6), .66)
    lines_on(A, [(x, Z1+.06) for x in (-4.4, 4.4)], HR, every=1.4); lines_on(A, [(ME(Z0)-.2, Z0-.1), (-ME(Z0)+.2, Z0-.1)], HR, every=1.5)
    # her crane at the fore edge of the roof, its boom lying forward along her starboard side
    king_crane(A, 0, HR, -12.5, H=10.6, L=13.6, yaw=pi+.0 if 0 else -.42, elev=D(7), foot=2.2)
    # abaft the quarter doors: her side steps down again to her main deck
    w = ME(Z2)-.06; A.prism([(w, Z2), (w, Z2+.12), (-w, Z2+.12), (-w, Z2)], 5.4, AD-.04, 'grey'); A.push(T(0, 5.5, Z2) @ RY(pi)); [(A.push(T(x, .16, 0)), A.door(0, 0, 0, 'z+', .72, 1.6), A.pop()) for x in (-8.0, -5.0, 5.0, 8.0)]; [(A.push(T(x, 1.1, 0)), hoserack(A), A.pop()) for x in (-6.5, 6.5)]; A.pop()


# ---- the house her after funnel and her mainmast stand on ---------------------------------------------------------------------------------------------------------------------------------------
H4 = [(.75, -27.2), (3.0, -23.6), (3.0, -18.7), (3.75, -18.5), (3.75, -14.6), (3.1, -13.7), (.01, -13.65)]


def after_house(out):
    B = P('Deckhouse_After'); out.append(B); o = chamfer(H4, .25); B.prism(M(o), lambda x, z: HR-.06 if z > Z1 else AD-.06, AT-.05, 'grey', top=False, bottom=False); d = [(.85, -27.5), (3.2, -24.2), (3.6, -23.4), (3.6, -18.9), (3.9, -18.6), (3.9, -14.4), (3.2, -13.5), (.01, -13.45)]; deck_plate(B, M(d), AT, .12); W = Wall(B, o[1:-1], HR, AT-.1); W.door(W.z(-22.4), W.z(-17.0), W.z(-14.2)); W.ladder(W.z(-19.6)); W.put(W.z(-21.0), 13.4, louvre, 1.9, 1.5, 9, w=2.0); W.put(W.z(-16.0), 13.7, louvre, 1.5, 1.2, 7, w=1.6); W.fill(77, ('jbox', 'hose', 'pipes', 'stow', 'spares'), .3, .92); W.ports(1.5, 1.5); W.plates(1.7, laps=(13.0,))
    W = Wall(B, [o[0], (1.9, -25.4), (2.9, -23.8)], AD, HR); W.fill(78, ('jbox', 'hose', 'stow'), .3, .9); W.plates(1.4); s = [(x*.985, z) for x, z in d[:-1]]; full = s+[(-x, z) for x, z in reversed(s)]; screen(B, [(x, z) for x, z in d[1:4]], AT-.12, AT+1.1, every=.85); screen(B, [(-x, z) for x, z in reversed(d[1:4])], AT-.12, AT+1.1, every=.85); lines_on(B, [(3.15, -24.2), (.85, -27.4), (-.85, -27.4), (-3.15, -24.2)], AT, every=1.2)
    for sg in (1, -1):
        lines_on(B, [(sg*3.55, -18.9), (sg*3.82, -18.6), (sg*3.82, -14.4), (sg*3.15, -13.55)], AT, every=1.2); B.lathe([(.95, 0), (.95, .1), (.6, .2), (.6, .8), (1.1, .95), (1.1, 1.05), (0, 1.05)], sg*3.05, AT, -15.35, 'y', 26, 'grey'); LAMPS.append((sg*3.05, AT+1.06, -15.35, sg)); [pit(B, sg*2.65, AT+.35, z, sg*pi/2, .84, 1.05, 0, .35) for z in (-20.75, -22.75)]; mushroom(B, sg*1.2, AT, -25.2, .34, .85); [knee(B, (sg*3.0, z), (sg*3.5, z), AT-.12, .7, .05, False) for z in (-23.0, -21.0, -19.4)]
        # the trunk of her uptake's cooling down the house's side, and the walk to her after tower
        B.beam((sg*.45, AG, -26.4), (sg*.45, AG, -33.6), .06, .14, 'grey')
    deck_plate(B, [(.6, -33.8), (.6, -26.0), (-.6, -26.0), (-.6, -33.8)], AG+.08, .05, 'dark'); [lines_on(B, [(q*.56, -33.7), (q*.56, -27.6)], AG+.08, every=1.4) for q in (1, -1)]
    p = P('After_Funnel'); out.append(p)
    with p.at(shear(.08, AT)):
        round_funnel(p, -18.0, 1.6, 2.6, AT, 20.5, .25, (.5, 1.2), .5, pipes_=((pi-.45, .14, 1.0), (pi+.45, .14, 1.0)), ladder=None, whips=False); [steam(p, [(x, AT, -21.4+e), (x, 21.2, -21.4+e), (x, 22.0, -21.6+e)], .2, .4, 1.8, sec=12) for x, e in ((-.5, 0), (0, -.3), (.55, 0))]
    mainmast(out)


def mainmast(out):
    Q = P('Mainmast'); out.append(Q); T_ = Vector((0, 30.4, -16.3)); F0, S0, P0 = Vector((0, AT, -14.0)), Vector((3.2, AT, -18.4 if 0 else -18.1)), Vector((-3.2, AT, -18.1)); legs = [(F0, T_+Vector((0, 0, .55)), .24), (S0, T_+Vector((.35, 0, -.35)), .2), (P0, T_+Vector((-.35, 0, -.35)), .2)]
    for a, b, r in legs: Q.tube([tuple(a), tuple(b)], r, 16, 'grey'); Q.lathe([(r+.22, 0), (r+.22, .06), (r+.05, .2)], a.x, AT, a.z, 'y', 18, 'grey')
    c = lambda i, t: legs[i][0].lerp(legs[i][1], t); LV = (.42, .56, .7, .84)
    for k, t in enumerate(LV):
        for i in range(3):
            j = (i+1) % 3; Q.rod(tuple(c(i, t)), tuple(c(j, t)), .06, 7, 'grey')
            if k+1 < len(LV): Q.rod(tuple(c(i, t)), tuple(c(j, LV[k+1])), .045, 6, 'grey'); Q.rod(tuple(c(j, t)), tuple(c(i, LV[k+1])), .045, 6, 'grey')
    a, b = legs[0][:2]; n = 40
    for i in range(3, n): g = a.lerp(b, i/n); Q.tube([(-.2, g.y, g.z+.2), (-.2, g.y, g.z+.33), (.2, g.y, g.z+.33), (.2, g.y, g.z+.2)], .014, 4, 'rail')
    crosstree(Q, 30.45, -16.3, -2.4, 3.8, 1.1, 2.8); yard(Q, 26.6, -14.3, 3.6); radar_sp(Q, -18.0); pole_mast(Q, 30.5, -13.6, 37.4, .14, .08, foot=False, rungs='z-'); radar_sg(Q, 0, 37.4, -13.6, pi); yard_on(Q, 36.0, -13.76, 1.6, .045, (.4, .7)); Q.lathe([(.5, 0), (.5, .05), (0, .05)], 0, 35.4, -13.6, 'y', 18, 'grey')


def radar_sp(p, z):
    """Her height finder: a round mesh dish on its drum and yoke."""
    p.lathe([(.5, 0), (.5, .1), (.34, .2), (.34, .9), (.42, 1.0), (0, 1.0)], 0, 30.52, z, 'y', 22, 'grey'); [p.beam((q*.4, 31.4, z), (q*.4, 32.5, z), .1, .16, 'grey') for q in (1, -1)]; dish(p, 0, 32.5, z+.1, 1.25)


# ---- her after control tower, the house abaft it, her boats ------------------------------------------------------------------------------------------------------------------------------------------------
H6 = [(3.1, -57.2), (3.1, -45.0), (2.0, -43.3)]
D6 = [(.8, -33.4), (3.4, -34.0), (3.95, -35.0), (3.4, -36.6), (1.7, -38.0), (.01, -38.2)]


def after_control(out):
    C = P('After_Control'); out.append(C); tube_house(C, -36.0, AD, 16.9, 1.35, rings=(9.6, 13.2, 15.0), rungs=0.0, door=.9, ports_=((pi/2, 14.2), (-pi/2, 14.2))); C.lathe([(1.36, 16.6), (1.66, 16.8), (1.66, 16.95), (0, 16.95)], 0, 0, -36.0, 'y', 40, 'grey'); C.push(T(0, 16.95, -36.0) @ RY(pi)); us.mk34(C, 0, 0, 0, 1); dish(C, 0, 2.7, .1, .8); C.lathe([(.22, 0), (.22, .08), (.1, .15), (.1, .9), (0, .95)], 0, 1.8, -.1, 'y', 12, 'grey'); C.pop()
    o = M([(x, z) for x, z in reversed(D6)] if 0 else D6[::-1]); deck_plate(C, o, AG, .12); s = D6; full = [(x, z) for x, z in s[:-1]]; [screen(C, side(full[::-1], sg), AG-.12, AG+1.15, every=.8) for sg in (1, -1)]; screen(C, [(-1.7, -38.0), (1.7, -38.0)], AG-.12, AG+1.15, every=.8)
    for sg in (1, -1): [C.rod((sg*1.1, 8.2 if 0 else 8.9, -36.0), (sg*3.0, AG-.14, z), .07, 7, 'grey') for z in (-34.6, -36.2)]; pit(C, sg*3.0, AG+.3, -35.0, sg*pi/2, .82, 1.05, 0, .3); C.box(1.1, 1.3, 1.6, sg*1.75, 12.2 if 0 else AG+.65, -36.3, .05, 'grey')
    A = P('Deckhouse_Quarter'); out.append(A); q = [(1.55, -43.6), (1.55, -39.4), (1.0, -38.7)]; A.prism(M(q), AD-.06, AB-.05, 'grey', bottom=False); W = Wall(A, q, AD, AB-.1); W.door(W.z(-40.4)); W.fill(79, ('jbox', 'hose', 'stow', 'pipes'), .3, .9); W.ports(1.5, 1.4); W.plates(1.5)
    o = chamfer(H6, .3); A.prism(M(o), lambda x, z: MD(x, z)-.06, AB-.05, 'grey', top=False, bottom=False); W = Wall(A, o, 5.6, AB-.1); W.door(W.z(-55.6), W.z(-50.6), W.z(-45.6)); W.ladder(W.z(-56.6)); W.put(W.z(-53.2), 8.2, louvre, 1.4, 1.1, 6, w=1.6); W.put(W.z(-48.2), 8.6, spares, 3.2, 6, .06, w=3.4); W.fill(80, ('jbox', 'hose', 'stow', 'pipes', 'buoy', 'loop'), .35, .92); W.ports(1.5, 1.6); W.ports(3.6, 2.6) if 0 else None; W.plates(1.8, laps=(8.0,)); A.push(T(0, 5.65, -57.2) @ RY(pi)); [(A.push(T(x, .1, 0)), A.door(0, 0, 0, 'z+', .72, 1.6), A.pop()) for x in (-1.6, 1.6)]; [A.port(x, 2.7 if 0 else 3.0, 0, 'z+', .16) for x in (-2.2, 0, 2.2)]; A.pop()
    d = [(1.7, -57.9), (3.2, -56.8), (4.3, -53.0), (4.3, -48.4), (3.3, -47.2), (3.25, -44.8), (2.1, -43.2)]; deck_plate(A, M(d), AB, .12); s = d[:5]; [screen(A, side(s, sg), AB-.12, AB+1.15, every=.85) for sg in (1, -1)]; screen(A, [(-1.7, -57.9), (1.7, -57.9)], AB-.12, AB+1.15, every=.85); [lines_on(A, [(sg*3.2, -47.0), (sg*3.2, -44.9)], AB, every=1.1) for sg in (1, -1)]
    for sg in (1, -1):
        oerlikon_seat(A, sg*OP[5][0], AB, OP[5][1]); oerlikon_seat(A, sg*OP[6][0], AB, OP[6][1]); [knee(A, (sg*3.1, z), (sg*4.2, z), AB-.12, 1.0, .06, True) for z in (-49.0, -50.8, -52.6)]; ready_box(A, sg*3.6, AB, -52.0, 1.0, .85, .5, sg*pi/2); mushroom(A, sg*1.5, AB, -46.0, .36, .9); [floats(A, sg*2.2, AB, z, 0, 1) for z in (-45.6,)] if 0 else None; floats_flat(A, sg*3.45, AB-.55, -55.2, sg)
        # her whaleboats at their davits abreast it
        x, z = 6.85, -48.3; v = MD(x, z); chocks(A, sg*x, v, z, 6.4, 2.0, .9, 0, .5); open_boat(A, sg*x, v+.5, z, 7.9, 2.2, .95, 0, cover=sg < 0, inside=sg > 0); [davit(A, sg, sg*(ME(zz)-.55), MD(8, zz), zz, .9, 3.1) for zz in (-44.9, -51.7)]
    tube_house(A, -51.6, AB, 12.9, .85, rungs=pi, ports_=()); A.push(T(0, 13.2, -51.6) @ RY(pi)); us.mk28(A, 0, 0, 0); A.pop(); A.box(1.6, .9, 2.4, 0, AB+.45, -46.6, .06, 'grey'); hatch(A, 0, AB, -44.6, .9, 1.1)


# ---- her quarterdeck ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def fantail(out):
    F = P('Quarterdeck'); out.append(F); SH.barbette(F, TT[2][0], TT[2][1], 3.12, 3.3)
    for sg in (1, -1): SH.hung_quad(F, sg, *QA, r=2.75, gap=(-pi/2+.4, D(50)), n=8, deep=2.4); F.lathe([(.7, 0), (.7, .1), (.5, .2), (.45, 1.5), (.95, 1.9)], sg*1.25, MD(1.2, -76.9), -76.9, 'y', 24, 'grey'); pit(F, sg*1.25, MD(1.2, -76.9)+1.95, -76.9, sg*2.6, .95, 1.05)
    oerlikon_seat(F, 0, MD(0, OA), OA); low_screen(F, [(-1.6, OA+1.2), (-1.9, OA), (-1.4, OA-1.3), (0, OA-1.75), (1.4, OA-1.3), (1.9, OA), (1.6, OA+1.2)], MD)
    SH.screens(F, [(5.2, -58.0), (7.2, -58.1), (8.1, -57.4), (8.2, -55.5), (7.4, -54.6), (6.0, -54.5)], [(3.3, -76.7), (4.8, -76.8), (5.8, -76.0), (6.0, -74.6), (5.4, -73.7), (4.2, -73.6)])
    SH.put(F, vents=((4.6, -59.6, .42, 1.05), (5.8, -61.0, .36, .95), (4.7, -70.4, .42, 1.0), (5.2, -72.2 if 0 else -71.8, .34, .9), (2.3, -84.8, .36, .9)), hatches=((3.0, -72.4, 1.0, 1.4), (5.7, -67.8 if 0 else -68.6, .95, 1.3)), mid=((-59.4, 1.0, 1.3), (-73.6, 1.1, 1.5), (-84.4, .9, 1.2)), hoses=((5.4, -62.6), (4.2, -70.0) if 0 else (3.6, -69.8)), reels=((6.6, -52.9 if 0 else -61.4), (3.4, -86.4)), geese=((7.0, -62.8), (5.0, -78.4) if 0 else (2.6, -78.2)), rafts=((6.7, -65.2, .05, 2), (6.2, -53.0, .04, 1) if 0 else (6.4, -69.9 if 0 else -66.9, .05, 1) if 0 else (5.9, -70.0 if 0 else -70.2, .1, 1) if 0 else (6.9, -59.8 if 0 else -63.8 if 0 else -59.9, .05, 1)), boxes=((4.4, -58.6, None), (3.0, -75.6, None)), lockers=((1.6, -71.0, 1.2), (3.1, -88.6 if 0 else -87.6, 1.0)), guns=[OP[i][:2] for i in (7, 8)])
    SH.rails(F, (Z2-.4, -77.6), (-84.4, -90.4)); SH.gear(F, (-54.0, -66.4, -78.0 if 0 else -73.0, -86.0), (-60.6, -71.4, -88.6), nets=(-67.8,)); SH.staffs(F, None, -91.4, hs=5.2); o = [(ME(z)-.12, z) for z in (-90.4, -91.2, -91.9, -92.4)]; lines_on(F, o+[(-x, z) for x, z in o[::-1]], lambda x, z: MD(x, z)-.01, every=1.5)
    for sg in (1, -1): F.tube([(sg*(ME(z)+.12), 5.35, z) for z in [lerp(-64.8, -72.6, i/6) for i in range(7)]], .1, 8, 'wood')


def rigging(out):
    w = P('Rigging'); out.append(w); zf, zm = 18.65, -14.3
    for q in (-1, 1):
        a, b = (q*4.6, 26.2, zf), (q*3.0, 26.6, zm); wire(w, egg(w, a, b, 2), egg(w, b, a, 2), .6, .012, 9, sec=4)
        wire(w, (q*.2, 32.0, 20.6), (q*.35, 10.2, 89.4), 1.5, .012, 14); wire(w, (q*.2, 30.2, -18.2), (q*.3, 6.8, -89.4), 1.3, .012, 14); stay(w, (q*2.6, S3+2.6, 20.2), (q*.16, 31.0, 19.0), .014)
        for t in (.45, .6, .75, .9): wire(w, (q*5.6*t, 26.1, zf), (q*(3.7+.7*(t-.6)), S2+1.25, 17.9), 0, .009)
