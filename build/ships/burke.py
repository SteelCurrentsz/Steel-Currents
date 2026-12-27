"""Steel Currents: Naval Battles. USS Arleigh Burke (DDG-51), the first of her class: a wide flared hull with a raked bow; a steel house across the whole of her with the four flat eight-sided faces of her SPY-1 on its
slanted corners, her bridge on top of it; a raked plated tripod mast; two square funnels, each with its round uptakes standing out of it; one 5-inch gun, ninety launcher cells in two decks' worth of lids, two Phalanxes,
eight Harpoons between her after house and her after launcher, two Mk 38s, two Mk 32 triples, two inflatables to starboard, a low flight deck with no hangar.

How her levels and her houses lie is off detailed models of the ship cut level by level; what stands on them is off the Navy's photographs of her. Metres from the middle of her length (z), her centreline (x, port) and her waterline (y)."""
from usn_decks import *
from burke_lines import L, STATIONS, STERN, f_, ZB
from usn_late import *
from usn_modern import *
import usn_modern as um
from ticonderoga import spar

SH = Ship(L, f_, None); MD, ME, F_ = SH.MD, SH.ME, SH.F
D0, D1, D2, D3, D4, D5 = 6.35, 9.6, 12.05, 15.8, 19.1, 21.35                       # her upper deck; the first level's roof; the second's; her bridge deck; the bridge's roof; the house on it
AH, AP = 10.45, 11.25                                                              # her after house's roof; the step her after Phalanx stands on
XS = [2.75, 1.99, 1.22, .455, -.516, -1.281, -2.051, -2.811]; VF, VA = [37.294, 38.144, 39.264, 40.114], [-45.815, -44.954, -43.834, -42.974, -41.854, -41.014, -39.883, -39.033]; YF, YA = 7.5, 7.0
TT = [(46.43, 7.62, 0)]


KINDS = {k: um.KINDS[k] for k in ('mk45', 'mk38', 'tt3', 'cwp')}
SEATS = [('mk45', 'Turret_1', 0, TT[0][1], TT[0][0], 0), ('cwp', 'Phalanx_1', 0, D2+.05, 30.2, 0), ('cwp', 'Phalanx_2', 0, AP+.05, -29.8, pi)]+[('mk38', f'Mk38_{s}', sg*9.35, MD(9.35, -4.4)+.35, -4.4, sg*pi/2) for sg, s in ((1, 'P'), (-1, 'S'))]+[('tt3', f'Tubes_{s}', sg*8.3, MD(8.3, -44.6)+.12, -44.6, 0) for sg, s in ((1, 'P'), (-1, 'S'))]
SHEET = {'more': {'cwp': 'ciws: true'}, 'main': ['mk45'], 'sec': ['mk38'], 'names': ['A'], 'aa': [('cwp', 'Phalanx CIWS', 20, .02, 1800, 'ciws', (-.44, 1.4), ['Her two Phalanx Mk 15, one before her bridge and one on her after house.'])]}
FIT = dict(seed=51, dense=1.3, bridges=('Bridge', 'Pilothouse', 'Array_House'))
VIEWS = {'bow': ((56, 22, 122), (0, 7, 22), 32), 'quarter': ((-58, 24, -122), (0, 7, -22), 32), 'port': ((206, 14, 0), (0, 14, 0), 44), 'stbd': ((-206, 14, 0), (0, 14, 0), 44), 'top': ((0, 220, 0), (0, 0, .01), 42), 'under': ((34, -14, -100), (0, -3, -56), 34), 'dome': ((30, -8, 90), (0, -4, 58), 34),
         'bridge': ((26, 24, 54), (0, 14, 24), 40), 'bridgeaft': ((-28, 28, -12), (0, 16, 12), 44), 'fcsl': ((18, 18, 92), (0, 8, 62), 42), 'low': ((22, 10, 44), (3, 9, 28), 44), 'waist': ((30, 18, -14), (0, 10, 2), 48), 'waists': ((-34, 18, -34), (-2, 10, -10), 46), 'after': ((22, 20, -56), (0, 10, -28), 44), 'harp': ((13, 15, -46), (0, 8, -34), 46), 'flight': ((-20, 18, -88), (0, 5, -58), 46),
         'stern': ((20, 10, -98), (0, 3, -72), 38), 'mast': ((26, 38, 36), (0, 30, 14), 46), 'gun': ((9, 12, 55), (0, 9.4, 46), 44), 'gunb': ((-8, 12, 38), (0, 9.4, 46), 44), 'nav': ((14, 20.5, 40), (0, 17, 23), 42), 'mk38': ((15, 11, -9), (9, 7.6, -4), 40), 'tube': ((14, 11, -50), (8, 7.4, -44), 40), 'brk': ((3, 9.0, -60), (2, 5.6, -51), 40), 'boats': ((-20, 13, -16), (-7, 8, -20), 46), 'funnel': ((14, 27, -10), (0, 19, 4), 46)}
LAMPS = []


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=32, up=8, across=12); H.crease = 40; out.append(H); dk(top, lambda z: 'deck'); dk(low, lambda z: 'deck')
    underwater(out); sides(out); forecastle(out); launcher(out, 'Launcher_Forward', VF, YF, 36.55, 40.95); lower(out); arrays(out); bridge(out); pilothouse(out); fore_funnel(out); after_house(out); after_funnel(out); launcher(out, 'Launcher_After', VA, YA, -46.7, -38.15); waist(out); flight(out); mast(out); rigging(out)
    return out, stand(out, SEATS, KINDS, crease_by={'mk45': 32, 'cwp': 34, 'mk38': 34, 'tt3': 34})


def underwater(out):
    K = P('Sonar_Dome'); K.crease = 50; out.append(K); R = []
    for z, b, w in ((67.35, -7.6, .05), (67.1, -8.15, .55), (66.4, -8.75, .98), (65, -9.18, 1.36), (62.6, -9.4, 1.72), (60, -9.25, 1.84), (57.4, -8.85, 1.66), (54.8, -8.3, 1.24), (52.4, -7.68, .78), (50.4, -7.1, .4), (48.8, -6.6, .14)):
        t = lerp(-7.45, -5.4, min(1, max(0, (67.35-z)/3.4))**.6); c = (t+b)/2+.0; h = (t-b)/2; R.append([(w*math.cos(a), c+h*math.sin(a), z) for a in [2*pi*i/24 for i in range(24)]])
    K.loft(R, 'hull')
    K = P('Keel'); K.crease = 40; out.append(K); foot = table([(-26, -6.5), (-47.6, -6.5), (-49.8, -6.0), (-51.6, -4.4)]); w = table([(-26, .4), (-42, .42), (-51.6, .16)]); R = []
    for z in (-26, -30, -34, -38, -42, -45, -47.6, -49, -49.8, -50.8, -51.6): h0, h1 = foot(z), L.y(L.k(f_(z)))+.8; h1 = max(h1, h0+.1); hh = [lerp(h0, h1, t) for t in (0, .04, .3, .7, 1)]; q = [w(z)*.6]+[w(z)]*4; R.append([(a, h, z) for a, h in zip(q, hh)]+[(-a, h, z) for a, h in reversed(list(zip(q, hh)))])
    K.loft(R, 'hull')
    for sg in (1, -1):
        for (y0, a0, b0, t0), (y1, a1, b1, t1) in [((-6.16, -68.9, -71.6, .3), (-1.0, -68.25, -71.85, .56))]:                                        # two spade rudders, their stocks up into her
            n = 9; sec = lambda y, a, b, t: [(sg*4.0+t/2*math.sin(pi*u)**.7*(1-.35*u), y, lerp(a, b, u)) for u in [i/n for i in range(n+1)]]+[(sg*4.0-t/2*math.sin(pi*u)**.7*(1-.35*u), y, lerp(a, b, u)) for u in [i/n for i in range(n-1, 0, -1)]]; K.loft([sec(lerp(y0, y1, k/5), lerp(a0, a1, k/5), lerp(b0, b1, k/5), lerp(t0, t1, k/5)) for k in range(6)], 'hull'); K.lathe([(.34, -1.05), (.34, -.2)], sg*4.0, 0, -69.9, 'y', 18, 'hull')
        a, b = Vector((sg*4.7, -4.55, -36)), Vector((sg*3.46, -5.48, -66.1)); u = (b-a).normalized(); c = lambda z: a.lerp(b, (z-a.z)/(b.z-a.z)); K.tube([tuple(a), tuple(b)], .24, 16, 'hull'); K.tube([tuple(c(-36)+Vector((0, .5, 0))), tuple(c(-39)), tuple(c(-41.4)), tuple(c(-42.6))], .46, 18, 'hull')
        for z in (-64.2, -52.6):
            q = c(z); K.tube([tuple(q-u*1.0), tuple(q-u*.8), tuple(q+u*.8), tuple(q+u*1.0)], .42, 18, 'hull')
            for X in (2.2, 5.2): e = Vector((sg*X, 0, z+.2)); e.y = next((v for v in [q.y+.02*k for k in range(600)] if L.half(e.z, v) > X), q.y+2.5)+.25; foil(K, q, e, .9, .16)
    bilge_keel(K, L, -22, 26, y=lambda z: -5.0, d=.7)


def sides(out):
    F = P('Hull_Fittings'); out.append(F); SH.side(F, ZB+.2, 76.2, ports=(), steps=(52, -34), guard=(), stem=(-5.4, -4, -2, 0, 2, 4, 6, 8, 9.8), strakes=((2.6, -48, 50),)); SH.side(F, -76.0, ZB-3.8, scuppers=8); SH.numbers(out, '51', (62.6, 4.6, 2.9), (-71.6, 2.6, 1.0))
    for sg in (1, -1):
        q = [(ZB, D0+.02), (ZB-.5, 5.75), (ZB-1.2, 5.05), (ZB-2.2, 4.45), (ZB-3.5, 3.95), (ZB, 3.72)]; F.add([(sg*(L.half(z, y)-o), y, z) for o in (0, .09) for z, y in q], [(0, 1, 2, 3, 4, 5) if sg > 0 else (5, 4, 3, 2, 1, 0), (11, 10, 9, 8, 7, 6) if sg > 0 else (6, 7, 8, 9, 10, 11)]+[(i, i+6, (i+1) % 6+6, (i+1) % 6) for i in range(6)], 'grey'); F.tube([(sg*L.half(z, y), y, z) for z, y in q[:5]], .05, 5, 'grey')
        for z in (30.0, 12.0, -12.0): SH.on_side(F, sg, z, 4.0, lambda: (F.beam((0, -1.7, .05), (0, 1.7, .05), .12, .1, 'grey'), F.cube(.3, .2, .16, 0, 1.75, .06, 'grey')))       # her fender strips
        F.tube([(sg*(ME(z)-.02), MD(ME(z), z)+.34, z) for z in [lerp(ZB+.2, 2.6, i/30) for i in range(31)]], .001, 3, 'grey') if 0 else None
    B = P('Break_Bulkhead'); out.append(B); w = ME(ZB+.1)-.05; nb = 16; B.prism([(lerp(w, -w, i/nb), ZB+.02) for i in range(nb+1)]+[(lerp(-w, w, i/nb), ZB+.14) for i in range(nb+1)], 3.5, lambda x, z: MD(x, z)+.01, 'grey'); W = Wall(B, [(.02, ZB+.02), (w, ZB+.02)], MD(4, ZB-1), D0); W.took += [(6.6, 1.3)]; W.door(2.4, 5.0); W.fill(5, ('stow', 'hose', 'jbox', 'lamp', 'buoy'), .3, .9); W.plates(1.9)
    for sg in (1, -1): B.stairs((sg*6.6, MD(6.6, -53)+.02, ZB-2.4), (sg*6.6, MD(6.6, ZB+.2), ZB+.0), .72); lines_on(B, [(sg*7.1, ZB+.2), (sg*(w-.1), ZB+.2)], MD, every=1.2); lines_on(B, [(sg*6.1, ZB+.2), (sg*.1, ZB+.2)], MD, every=1.5)


def anchor_(F, m):
    """A stockless anchor hove up flat in its hawse, at +z."""
    with F.at(m): F.lathe([(.62, -.03), (.62, .06), (.44, .12), (.36, .1), (.36, -.03)], 0, .55, 0, 'z', 24, 'grey'); F.beam((0, .7, .16), (0, -1.0, .2), .24, .2, 'dark'); F.beam((-.66, -1.02, .22), (.66, -1.02, .22), .34, .3, 'dark'); [F.loft([[(q*.52-.17, -1.0, .1), (q*.52+.17, -1.0, .1), (q*.52+.17, -1.0, .34), (q*.52-.17, -1.0, .34)], [(q*.66-.05, .28, .12), (q*.66+.05, .28, .12), (q*.66+.05, .28, .18), (q*.66-.05, .28, .18)]], 'dark') for q in (-1, 1)]


def forecastle(out):
    F = P('Forecastle'); out.append(F); z0, z1 = 41.4, 76.86; n = 40; zz = [lerp(z0, z1, i/n) for i in range(n+1)]; o = [(ME(z)-.05, z) for z in zz]; q = o+[(-x, z) for x, z in reversed(o)]; h = lambda z: lerp(.12, 1.12, min(1, max(0, (z-z0)/5.5))); F.wall(q, lambda a, b: MD(a, b)-.05, lambda a, b: MD(a, b)+h(b), .05); F.tube([(a, MD(a, b)+h(b), b) for a, b in q], .055, 6, 'grey')
    for z in [44+1.5*i for i in range(20)]:                                                                              # its stays
        x = ME(z)-.09
        for sg in (1, -1):
            with F.at(T(sg*x, MD(x, z), z) @ RY(sg*pi/2)): web(F, [(0, 0), (-.42, .02), (-.06, h(z)-.08), (0, h(z)-.03)], .04)
    # a windlass each for the anchor in her stem and the one on her starboard bow, chains, stoppers
    for x0, x1, zh, zw in ((0, .75, 74.6, 63.6), (-2.5, -1.5, 70.2, 62.2)):
        m = 16; pt_ = [(lerp(x0, x1, i/m), MD(lerp(x0, x1, i/m), lerp(zh, zw+.9, i/m))+.1, lerp(zh, zw+.9, i/m)) for i in range(m+1)]; F.cable(pt_, .058); F.lathe([(.5, 0), (.5, .14), (.34, .24), (.22, .24), (.22, .02), (0, .02)], x0, MD(x0, zh), zh, 'y', 22, 'grey')
        F.lathe([(.8, -.03), (.8, .06), (.62, .12), (.46, .2), (.34, .32), (.31, .6), (.36, .8), (.52, .9), (.52, 1.0), (.4, 1.08), (0, 1.1)], x1, MD(x1, zw), zw, 'y', 32, 'grey'); [F.beam((x1+.33*math.cos(a), MD(x1, zw)+.28, zw+.33*math.sin(a)), (x1+.38*math.cos(a), MD(x1, zw)+.8, zw+.38*math.sin(a)), .06, .06, 'grey') for a in [pi/4*k for k in range(8)]]
        for t in (.35, .6): x, y, z = pt_[int(t*m)]; F.box(.4, .28, .8, x, y+.02, z, .04, 'grey'); F.handwheel(.15, x+.3, y+.16, z, ax='x', mat='dark', knob=False)
        F.lathe([(.12, 0), (.09, .72), (0, .74)], x1+.9, MD(x1, zw-1.4), zw-1.4, 'y', 12, 'grey'); F.handwheel(.24, x1+.9, MD(x1, zw-1.4)+.82, zw-1.4, ax='y', mat='dark', knob=False)
    z = 73.2; y = 7.35; anchor_(F, T(0, 7.0, L.z(L.stem((7.0-L.base)/FT))+.05) @ RX(.72)); SH.on_side(F, -1, 68.6, 6.9, lambda: anchor_(F, T(0, 0, 0)))
    SH.staffs(F, 75.7, None, 5.0); SH.put(F, vents=((3.2, 57.4, .34, .8), (5.4, 50.4, .34, .8), (4.6, 53.2, .3, .75)), hatches=((3.6, 54.6, .9, 1.2), (5.6, 44.0, .9, 1.2)), mid=((67.2, .8, 1.0), (58.6, .9, 1.2)), hoses=((5.6, 48.2),), reels=((2.6, 65.4), (4.4, 58.8)), geese=((5.0, 46.0),), lockers=((6.6, 42.6, 1.2),)); SH.gear(F, (71.4, 60.4, 47.0), (68.6, 56.6, 43.0)); SH.barbette(F, TT[0][0], TT[0][1]-.12, 1.94)
    lines_on(F, [(sg_*0+x, z) for sg_, x, z in ()], MD) if 0 else None
    for sg in (1, -1): [F.tube(bend([(sg*x, MD(x, z), z), (sg*x, MD(x, z)+1.7, z), (sg*(x+.7), MD(x, z)+1.9, z)], .3, 4), .09, 9, 'grey') for x, z in ((8.7, 37.6),)]; [F.tube([(sg*x, MD(x, z)+.02, z) for x, z in ((2.6, 48.8), (2.6, 41.4))], .05, 4, 'dark')]


def launcher(out, name, zs, y, z0, z1):
    """A Mk 41: the raised plate her cells open through, its coaming, the lids, the crane's three cells left plain, lines round it."""
    A = P(name); out.append(A); w = 3.82; o = [(w, z0), (w, z1)]; A.prism(M(o), lambda x, z: MD(x, z)-.05, y-.2, 'grey', top=False, bottom=False); deck_plate(A, M([(w+.05, z0-.05), (w+.05, z1+.05)]), y-.1, .12); zm = min(zs); mk41(A, zs, y, XS, lambda x, z: z == zm and x < -1)
    zs = sorted(zs); [A.box(2*w-.3, .04, .1, 0, y-.09, (a+b)/2, .01, 'grey') for a, b in zip(zs[1::2], zs[2::2])]; A.box(.12, .05, z1-z0-.4, -.03, y-.085, (z0+z1)/2, .01, 'grey')
    W = Wall(A, [(w, z0+.02), (w, z1-.02)], MD(w, (z0+z1)/2), y-.2); W.plates(1.1, rivet=.3); [A.stairs((sg*(w+.75), MD(w+.7, (z0+z1)/2)+.02, (z0+z1)/2), (sg*w, y-.1, (z0+z1)/2), .6) for sg in ()]
    for sg in (1, -1):
        A.lathe([(.09, 0), (.09, .06), (.05, .1), (.05, .55), (.13, .6), (.13, .7), (0, .74)], sg*(w-.22), y-.1, z0+.3, 'y', 12, 'grey'); A.lathe([(.09, 0), (.09, .06), (.05, .1), (.05, .55), (.13, .6), (.13, .7), (0, .74)], sg*(w-.22), y-.1, z1-.3, 'y', 12, 'grey')


# ---- her great house ------------------------------------------------------------------------------------------------------------------------------------------------------------------------
H1a, H1b = [(3.55, -4.3), (10.3, 2.8), (10.44, 27.7), (5.3, 32.95)], [(3.2, -3.8), (9.85, 3.4), (9.95, 27.1), (4.85, 32.3)]
H2a, H2b = [(9.8, 5.3), (9.9, 22.9), (5.25, 27.6)], [(9.45, 5.3), (9.5, 22.45), (4.95, 27.0)]


def lower(out):
    A = P('Deckhouse_Main'); out.append(A); lo = lambda x, z: min(MD(x, z), D0+.35)-.08; fs = lean(A, H1a, H1b, lo, D1-.1, 3); deck_plate(A, M(H1b), D1, .12)
    for i, (q, dr, seed) in enumerate(zip(fs, ((), (.05, .33, .62, .92), (.5,)), (3, 4, 5))):
        W = Face(A, *q)
        if i == 0: W.door(W.L.L*.35, W.L.L*.68); W.ladder(W.L.L*.84)
        else: W.door(*dr)
        if i == 1:
            for z in (8.6, 14.8, 21.0): W.put(W.z(z), 1.9, louvre, 1.7, 1.1, 8, w=2.0)
            W.fill(seed, ('hose', 'jbox', 'lamp', 'buoy', 'pipes'), 1.0, .55)
        else: W.fill(seed, ('stow', 'hose', 'jbox', 'duct', 'lamp', 'buoy', 'pipes'), .3, .9)
        W.plates(2.5, laps=(1.55,))
    front = Face(A, (.03, lo(0, 32.95), 32.95), (.03, lo(0, 32.95), 32.95), (.03, D1, 32.3), (.03, D1, 32.3)) if 0 else None; f = Face(A, (5.3, lo(5.3, 32.95), 32.95), (.02, lo(0, 32.95), 32.95), (4.85, D1-.1, 32.3), (.02, D1-.1, 32.3)); f.door(1.3, sides=(1,)); f.put(1.3, 1.1, stow_, w=1.3, sides=(-1,)); f.put(2.9, 1.9, louvre, .9, .8, 6, w=1.1); f.fill(9, ('stow', 'hose', 'pipes', 'jbox', 'spares', 'buoy', 'duct'), .15, 1); f.plates(1.7, laps=(1.55,))
    Face(A, (-3.5, D0-.1, -4.3), (3.55, D0-.1, -4.3), (-3.2, D1-.1, -3.8), (3.2, D1-.1, -3.8), sides=(1,)).plates(1.8, laps=(1.55,)); put(A, T(1.6, D0+.18, -4.34) @ RY(pi) @ RX(-.15), P.door, 0, 0, 0, 'z+', .7, 1.6); put(A, T(-1.2, D0+1.7, -4.16) @ RY(pi) @ RX(-.15), louvre, 1.6, 1.2, 8)
    # the screen of the walk before her second level, and round the open deck abaft it
    screen(A, M([(4.99, 32.18), (9.9, 27.2)][::-1] if 0 else [(9.9, 26.9), (4.82, 32.2)]), D1-.1, D1+1.1, every=1.0); aft = [(3.15, -3.72), (9.78, 3.42), (9.78, 5.3)]; screen(A, [(-x, z) for x, z in reversed(aft)]+aft, D1-.1, D1+1.1, every=1.0)
    # the second level
    B = P('Deckhouse_Second'); out.append(B); fs = lean(B, H2a, H2b, D1-.05, D2-.1, 2); deck_plate(B, M(H2b), D2, .12)
    for i, q in enumerate(fs): W = Face(B, *q); W.door(*((.2, .55) if i == 0 else (.7,))); W.fill(12+i, ('hose', 'jbox', 'lamp', 'stow', 'buoy', 'pipes'), .6, .7); W.plates(2.5, laps=(1.3,))
    V = Wall(B, [(3.5, 5.3), (9.4, 5.3)], D1, D2-.1); V.door(1.0, 4.6); V.fill(17, ('stow', 'hose', 'jbox', 'duct', 'lamp'), .3, .9); V.plates(1.9)
    a2 = [(9.4, 5.36), (9.4, 14.2)]; screen(B, M(a2[::-1])[::-1] if 0 else [(-9.4, 14.2), (-9.4, 5.36), (9.4, 5.36), (9.4, 14.2)], D2-.1, D2+1.1, every=1.0)
    # the block her fore Phalanx stands on, its cheeks
    C = P('Phalanx_Block'); out.append(C); q0, q1 = [(3.45, 27.0), (3.45, 32.45)], [(3.2, 26.6), (3.2, 31.8)]; f0, = lean(C, q0, q1, D1-.05, D2-.1); W = Face(C, *f0); W.door(.35); W.fill(21, ('hose', 'jbox', 'stow'), .3, .9); W.plates(1.5); f = Face(C, (3.45, D1, 32.45), (.02, D1, 32.45), (3.2, D2-.1, 31.8), (.02, D2-.1, 31.8)); f.put(2.2, 1.2, stow_, w=1.3); f.put(.9, .15, P.door, 0, 0, 0, 'z+', .7, 1.55, w=1, sides=(-1,)); f.plates(1.2)
    p_ = [(3.2, 26.7), (4.15, 27.2), (4.15, 32.5), (3.5, 32.95)]; deck_plate(C, M(p_), D2-.005, .13); screen(C, M([(4.08, 27.3), (4.08, 32.45), (3.46, 32.88)]), D2-.12, D2+.72, every=.95); [knee(C, (sg*3.25, z), (sg*4.05, z), D2-.13, .85, .06, True) for sg in (1, -1) for z in (28.4, 30.0, 31.4)]; [knee(C, (x, 31.75), (x, 32.85), D2-.13, .9, .06, True) for x in (-2.6, -1.0, 1.0, 2.6)]
    for sg in (1, -1): C.box(1.5, 1.5, 4.2, sg*2.25, D2+.75, 29.9, .06, 'grey') if 0 else C.side([(27.4, D2), (31.7, D2), (31.4, D2+1.25), (27.4, D2+1.45)], .9, sg*2.5, mat='grey', c=.03); put(C, T(sg*2.96, D2+.62, 29.4) @ RY(sg*pi/2), louvre, 1.6, .7, 6); lines_on(C, [(sg*2.5, 27.6), (sg*2.5, 31.2)], D2+1.4, h=.0, every=9) if 0 else None
    C.lathe([(1.5, -.02), (1.5, .04), (1.42, .05), (0, .05)], 0, D2, 30.2, 'y', 36, 'grey')
    # what stands about these decks
    G = P('House_Gear'); out.append(G)
    for sg in (1, -1):
        srboc(G, sg*7.6, D1, 1.2, sg*pi/2); srboc(G, sg*7.6, D1, 3.0, sg*pi/2); srboc_locker(G, sg*5.0, D1, .3, sg*.8); lifeboat_rack(G, sg, 9.75, D1+.35, 15.6) if 0 else None; ready_box(G, sg*6.6, D1, 28.4, 1.2, .8, .5, sg*.8); hosereel(G, sg*4.6, D1, 30.2, sg*pi/2, .36, .5); mushroom(G, sg*8.4, D1, 25.4, .3, .75); G.stairs((sg*8.4, D1, 5.0-2.1+.1), (sg*8.4, D2, 5.3), .66) if 0 else None
        mushroom(G, sg*8.6, D2, 7.6, .34, .8); mushroom(G, sg*7.4, D2, 6.6, .3, .7); wsc3(G, sg*7.5, D2, 9.6, sg*2.4, .85); G.locker(sg*8.6, D2, 12.0, 1.3, .9, .55, sg*pi/2, 'grey'); whip(G, sg*8.9, D2, 14.6-.4, 9.8, (sg*2.0, -.6)); G.rungs(sg*6.2, D1+.2, D2+.9, 5.3, 'z-', .42, .33, .11)
        for z in (24.6, 8.2): raftpair(G, sg, z)


def stow_(p): THINGS['stow'][0](p, 1.1, .8)


def raftpair(p, sg, z, y=None, x=None):
    """Two rafts in their canisters, one over the other on a bracket hung outboard of her house."""
    x = x or 9.95; y = y or 10.55; p.beam((sg*(x-.5), y-.62, z-.45), (sg*(x+.62), y-.62, z-.45), .08, .1, 'grey'); p.beam((sg*(x-.5), y-.62, z+.45), (sg*(x+.62), y-.62, z+.45), .08, .1, 'grey'); [p.rod((sg*(x-.45), y-1.3, z+e), (sg*(x+.55), y-.66, z+e), .035, 6, 'grey') for e in (-.45, .45)]
    for k in (0, 1):
        with p.at(T(sg*(x+.28), y-.22+.72*k, z)): p.lathe([(0, -.74), (.22, -.74), (.3, -.68), (.33, -.58), (.33, -.03), (.35, -.02), (.35, .02), (.33, .03), (.33, .58), (.3, .68), (.22, .74), (0, .74)], seg=20, mat='grey'); [p.ring(.336, .014, 0, 0, zz, 'z', 20, 4, 'dark') for zz in (-.36, .36)]
    [p.beam((sg*(x-.1), y-.6, z+e), (sg*(x-.1), y+.9, z+e), .06, .06, 'grey') for e in (-.45, .45)]


# ---- the house with her radar's four faces -----------------------------------------------------------------------------------------------------------------------------------------------------
H3a, H3b = [(4.85, 10.85), (9.42, 15.4), (9.42, 22.4), (4.95, 26.95)], [(3.75, 11.35), (8.62, 16.2), (8.62, 21.5), (4.3, 26.1)]


def arrays(out):
    A = P('Array_House'); out.append(A); q = lean(A, H3a, H3b, D2-.05, D3-.12, 4)
    for i, c in enumerate(q):
        W = Face(A, *c)
        if i in (0, 2): W.put(W.L.L*.5, 1.92, spy, w=4.5); W.plates(1.45, laps=(.12,), foot=False)
        else: W.door(.12); W.took += [(W.L.L*.55, 4.6)]; W.fill(31, ('hose', 'jbox', 'pipes'), .3, .9); W.plates(1.8, laps=(1.85,))
    f = Face(A, (4.95, D2, 26.95), (.02, D2, 26.95), (4.3, D3-.12, 26.1), (.02, D3-.12, 26.1)); f.put(3.9, 2.6, louvre, 1.1, .9, 6, w=1.2); f.put(1.1, .12, P.door, 0, 0, 0, 'z+', .7, 1.6, w=1.0, sides=(-1,)); f.fill(33, ('hose', 'jbox', 'pipes', 'lamp', 'stow'), .2, .95); f.plates(1.6, laps=(1.85,))
    g = Face(A, (.02, D2, 10.85), (4.85, D2, 10.85), (.02, D3-.12, 11.35), (3.75, D3-.12, 11.35)); g.door(3.9); g.ladder(2.9); g.put(1.4, 2.2, louvre, 1.6, 1.4, 9, w=1.8); g.fill(35, ('hose', 'jbox'), .2, .9); g.plates(1.6, laps=(1.85,))
    # a stage out over her side to port and to starboard, the SLQ-32 on it
    for sg in (1, -1):
        o = [(9.3, 15.6), (10.2, 15.6), (11.55, 16.9), (11.55, 20.2), (10.2, 21.5), (9.3, 21.5)]; deck_plate(A, side(o, sg), D2+.0, .14); screen(A, side([(9.5, 15.66), (10.17, 15.66), (11.48, 16.94), (11.48, 20.16), (10.17, 21.44), (9.5, 21.44)], sg), D2-.12, D2+1.12, every=.9); [knee(A, (sg*9.55, z), (sg*11.4, z), D2-.14, 1.5, .07, True) for z in (17.0, 18.5, 20.0)]
        A.box(1.3, 1.0, 1.9, sg*10.35, D2+.5, 17.9, .05, 'grey'); slq32(A, sg*10.45, D2+.95, 17.9, sg*pi/2); A.box(.5, .7, .8, sg*9.8, D2+.36, 20.6, .03, 'grey')


# ---- her bridge -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
B0 = [(3.95, 11.15), (10.15, 17.35), (10.15, 20.35), (4.3, 26.35)]; PH = [(1.75, 14.5), (5.15, 17.9), (5.15, 24.75), (3.9, 26.0)]


def bridge(out):
    B = P('Bridge'); out.append(B); deck_plate(B, M(B0), D3, .14); o = [(x*.985, 19+(z-19)*.985) for x, z in B0]; full = o+[(-x, z) for x, z in reversed(o)]
    screen(B, side([(5.3, 24.95)][:0]+[o[0], o[1], o[2], (4.85, 25.5)], 1), D3-.12, D3+1.18, every=1.0); screen(B, side([o[0], o[1], o[2], (4.85, 25.5)], -1), D3-.12, D3+1.18, every=1.0); screen(B, [(-o[0][0], o[0][1]), o[0]], D3-.12, D3+1.18, every=1.0)
    for sg in (1, -1):
        [knee(B, (sg*x0, z0), (sg*x1, z1), D3-.14, 1.0, .06, True) for x0, z0, x1, z1 in ((8.66, 17.6, 9.55, 17.65), (8.66, 19.2, 10.05, 19.25), (8.66, 20.8, 9.65, 20.75))]
        pelorus(B, sg*9.0, D3, 19.3); big_glasses(B, sg*8.2, D3, 20.9, sg*1.0); lookout(B, sg*8.4, D3, 17.8, sg*2.0); signal12(B, sg*6.6, D3, 23.2, sg*.7, 1.2); LAMPS.append((sg*7.5, D3, 17.0, sg)); B.box(.4, 1.0, .5, sg*5.7, D3+.5, 21.2, .03, 'grey'); flagbag(B, sg*5.6, D3, 14.9, 1.1); B.locker(sg*4.6, D3, 13.6, 1.1, .9, .5, sg*.8, 'grey')
        with B.at(T(sg*9.98, D3-.62, 19.25) @ RY(sg*pi/2)): B.box(.5, .4, .3, 0, 0, -.1, .03, 'grey'); B.lathe([(.12, 0), (.14, .1), (0, .12)], 0, 0, .06, 'z', 14, 'glass')


def pilothouse(out):
    B = P('Pilothouse'); out.append(B); y0, sill, h = D3-.02, D3+1.3, .9; hb = [(x, z) for x, z in PH]; B.prism(M(hb), y0, sill, 'grey', top=False, bottom=False); B.prism(M(hb), sill+h, D4-.1, 'grey', top=False, bottom=False); fr = [(5.15, 20.4)]+PH[2:]; run = fr+[(-x, z) for x, z in reversed(fr)]; framed(B, Line(run), sill, h, .82, mull=.1, visor=.24, wipe=2)
    for s in (1, -1): B.wall(side([PH[0], PH[1], (5.15, 20.4)], s), sill-.02, sill+h+.02, .05)
    B.wall([(PH[0][0], PH[0][1]+.02), (-PH[0][0], PH[0][1]+.02)], sill-.02, sill+h+.02, .05); B.prism(M([(x*.95, 14.8+(z-14.5)*.96) for x, z in PH]), y0+.03, y0+.05, 'dark', bottom=False); r_ = [(1.95, 14.3), (5.4, 17.75), (5.4, 24.9), (4.05, 26.3)]; deck_plate(B, M(r_), D4, .14); B.tube([(x, D4+.03, z) for x, z in M(r_)], .05, 5, 'grey', closed=True)
    W = Wall(B, [PH[1], (5.15, 24.7)], D3, D4-.1); W.door(W.z(20.0)); W.fill(41, ('jbox', 'hose', 'lamp', 'pipes'), .3, .5) if 0 else None; W.took += [(W.z(22.6), 5)]; W.plates(1.6, foot=True); V = Wall(B, PH[:2], D3, D4-.1); V.door(1.0); V.fill(42, ('stow', 'jbox', 'hose', 'pipes'), .25, .9); V.plates(1.6); put(B, T(0, D3+.12, 14.48) @ RY(pi), P.door, 0, 0, 0, 'z+', .7, 1.6)
    f = Wall(B, [(5.15, 24.75), (3.9, 26.0), (.02, 26.0)], D3, sill-.04); f.plates(1.3, rivet=.4); f.fill(43, ('jbox',), .8, .5) if 0 else None
    for sg in (1, -1): put(B, T(sg*2.2, sill-.36, 26.0), lambda p: (p.box(.5, .24, .16, 0, 0, .08, .02, 'grey'),)); lines_on(B, side([(x*.97, 20+(z-20)*.985) for x, z in r_], sg), D4, every=1.4)
    lines_on(B, [(3.9, 26.18), (-3.9, 26.18)], D4, every=1.3)
    # the roof: a narrow plated house, her fore light on it, domes about it
    u0, u1 = [(1.85, 15.4), (1.85, 24.6), (1.3, 25.5)], [(1.6, 15.8), (1.6, 24.0), (1.1, 24.8)]; fs = lean(B, u0, u1, D4-.02, D5-.1, 2); deck_plate(B, M(u1), D5, .11)
    for i, q in enumerate(fs[:1]): W = Face(B, *q); W.door(.3); W.ladder(W.z(19.2)); W.fill(44, ('stow', 'hose', 'jbox', 'pipes'), .3, .9); W.plates(1.6, laps=(1.2,))
    f = Face(B, (1.3, D4, 25.5), (.02, D4, 25.5), (1.1, D5-.1, 24.8), (.02, D5-.1, 24.8)); f.put(.7, 1.0, louvre, .8, .8, 6, w=1); f.plates(.9)
    lines_on(B, [(1.52, 18.2), (1.52, 23.9), (1.02, 24.6), (-1.02, 24.6), (-1.52, 23.9), (-1.52, 18.2)], D5, every=1.2); B.lathe([(.8, 0), (.8, .5), (.95, .6), (.95, .7), (0, .7)], 0, D5, 21.4, 'y', 30, 'grey'); spg62(B, 0, D5+.7, 21.4, 0)
    for sg in (1, -1):
        dome(B, sg*4.05, D4, 23.6, 1.02, .5); dome(B, sg*4.0, D4, 18.9, .74, .7)
        if sg < 0: dome(B, sg*3.6, D4, 21.3, .72, .45)
        else: B.box(1.2, .9, 1.0, sg*3.7, D4+.45, 21.2, .05, 'grey'); whip9(B, sg*4.4, D4, 20.4, 4.4)
        mushroom(B, sg*2.7, D4, 16.6, .3, .8); B.box(.5, .8, .5, sg*2.6, D4+.4, 24.8, .03, 'grey')


# ---- her funnels --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def uptake(p, x, y0, y1, z, r):
    """A round uptake: its drum in three lapped bands, each a little wider, and the rolled collar at its head."""
    h = y1-y0; q = [(r*.93, 0)]
    for k in range(4): a, b = h*(.1+.2*k), h*(.3+.2*k); q += [(r*.93, a), (r*(.97), a+.02), (r*.97, b-.02), (r*.93, b)]
    q += [(r*.93, h-.34), (r*1.05, h-.3), (r*1.05, h), (r*.9, h), (r*.9, h-1.2)]; p.lathe(q, x, y0, z, 'y', 34, 'grey'); p.lathe([(r*.9, 0), (0, 0)], x, y1-1.0, z, 'y', 34, 'black'); [p.beam((x-r*.88*math.cos(a), y1-.16, z-r*.88*math.sin(a)), (x+r*.88*math.cos(a), y1-.16, z+r*.88*math.sin(a)), .05, .12, 'dark') for a in (0, pi/2)]; p.bolts(20, r*1.0, x, y1, z, r=.018)


def casing4(p, lo, hi, y0, y1, seed, floor=1.1, doors=(), louvres=()):
    """A square funnel's casing: two long leaning sides and two ends, open at its head round the uptakes, its rim, the floor inside."""
    f, = lean(p, lo, hi, y0, y1, 4); (a0, b0, a1, b1) = f; X = lambda q: (-q[0], q[1], q[2]); p.add([a0, X(a0), X(a1), a1], [(0, 1, 2, 3), (3, 2, 1, 0)], 'grey') if 0 else None
    q = [(x*.93, z) for x, z in hi]; q[0] = (q[0][0], hi[0][1]+.12); q[1] = (q[1][0], hi[1][1]-.12); m = M(hi); mi = M(q); n = len(m); p.add([(x, y1, z) for x, z in m]+[(x, y1, z) for x, z in mi]+[(x, y1-floor, z) for x, z in mi], [(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)]+[(n+i, n+(i+1) % n, 2*n+(i+1) % n, 2*n+i) for i in range(n)], 'grey'); p.add([(x, y1-floor, z) for x, z in mi], [tuple(range(n))], 'dark'); p.tube([(x, y1, z) for x, z in m], .05, 6, 'grey', closed=True)
    W = Face(p, *f)
    for t, h, w, g in louvres: W.put(W.L.L*t, h, louvre, w, g, int(g/.15), w=w+.3)
    if doors: W.door(*doors)
    W.fill(seed, ('hose', 'jbox', 'lamp', 'buoy', 'pipes'), 1.2, .6); W.plates(1.9, laps=[k for k in (2.2, 4.4, 6.6) if k < W.H-.3])
    for (c0, c1), s in (((a0, a1), 1), ((b0, b1), -1)):
        E = Face(p, (0, c0[1], c0[2]), c0, (0, c1[1], c1[2]), c1) if s > 0 else Face(p, b0, (0, b0[1], b0[2]), b1, (0, b1[1], b1[2])); E.plates(1.5, laps=[k for k in (2.2, 4.4, 6.6) if k < E.H-.3])
    return W


def fore_funnel(out):
    A = P('Funnel_Forward'); out.append(A); y1 = 19.3; lo, hi = [(2.75, -2.75), (3.45, 9.75)], [(2.3, -.1), (2.62, 7.35)]; W = casing4(A, lo, hi, D1-.02, y1, 51, 1.1, (.2,), ((.55, 2.0, 2.2, 1.4), (.78, 2.0, 2.2, 1.4), (.5, 5.6, 1.6, 1.2)))
    [uptake(A, x, y1-1.1, y1+t, z, r) for x, z, r, t in ((0, 5.45, 1.32, 1.75), (0, 1.35, 1.28, 1.75), (1.35, 3.35, .62, 1.6), (-1.35, 3.4, .42, 1.3))]
    for sg in (1, -1):                                                                                      # the boxes at its forward corners, and the two raked whips abaft it
        A.box(1.15, 1.3, 1.6, sg*1.95, 19.2, 8.3, .05, 'grey'); knee(A, (sg*1.9, 7.6), (sg*1.9, 9.0), 18.55, .9, .06); put(A, T(sg*2.54, 19.2, 8.3) @ RY(sg*pi/2), louvre, 1.1, .8, 6)
        steam(A, [(sg*2.0, D1+.3, 10.0), (sg*1.9, 18.0, 8.0)], .1, .3, 1.8, sec=8) if 0 else None
    A.box(3.2, 1.0, 1.5, 0, 17.6, -1.45, .05, 'grey'); [knee(A, (x, -.7), (x, -2.1), 17.1, 1.0, .06) for x in (-1.1, 1.1)]; [A.rod((x, 18.1, -1.7), (x, 26.4, -4.2), .035, 6, 'rail') for x in (-1.05, 1.05)]; [A.lathe([(.12, 0), (.14, .08), (.1, .3), (.05, .36), (0, .4)], x, 18.1, -1.7, 'y', 12, 'grey') for x in (-1.05, 1.05)]
    A.rungs(0, D1+.4, 16.8, -2.72, 'z-', .42, .33, .13) if 0 else None


HA = [(8.35, -31.85), (8.35, -13.5), (5.45, -11.0), (5.45, -8.35)]; HS = [(5.2, -31.85), (5.2, -8.35)]


def after_house(out):
    """Her after house, wider to port than to starboard, where her boats lie; the overhung walk round its after end; the step her after Phalanx is on."""
    A = P('After_House'); out.append(A); lo = D0-.06; k = lambda o, s=1.0: [(x-.42, max(-31.4, min(-8.7, z)) if z in (-31.85, -8.35) else z) for x, z in o]; p0, p1 = HA, k(HA); s0, s1 = HS, k(HS); r = lambda o, q: o+[(-x, z) for x, z in reversed(q)]; A.loft([[(lerp(a[0], b[0], t), lerp(lo, AH-.1, t), lerp(a[1], b[1], t)) for a, b in zip(r(p0, s0), r(p1, s1))] for t in (0, .5, 1)], 'grey', caps=False); deck_plate(A, r([(x+.03, z) for x, z in p1], [(x+.03, z) for x, z in s1]), AH, .12)
    c = lambda a, b, i: ((a[i][0], lo, a[i][1]), (a[i+1][0], lo, a[i+1][1]), (b[i][0], AH-.1, b[i][1]), (b[i+1][0], AH-.1, b[i+1][1]))
    W = Face(A, *c(p0, p1, 0), sides=(1,)); W.door(W.z(-28.6), W.z(-19.2)); [W.put(W.z(z), 2.0, louvre, 2.2, 1.6, 10, w=2.5) for z in (-25.6, -22.4)]; W.ladder(W.z(-16.2)); W.fill(61, ('hose', 'jbox', 'pipes', 'stow', 'duct', 'lamp', 'buoy'), .4, .85); W.plates(2.2, laps=(2.0,)); [Face(A, *c(p0, p1, i), sides=(1,)).plates(1.6, laps=(2.0,)) for i in (1, 2)]; V = Face(A, *c(p0, p1, 1), sides=(1,)); V.door(1.9)
    S = Face(A, *c(s0, s1, 0), sides=(-1,)); S.door(S.z(-29.8), S.z(-20.0), S.z(-10.4)); [S.put(S.z(z), 2.4, louvre, 1.8, 1.2, 8, w=2.1) for z in (-26.4, -14.6)]; S.ladder(S.z(-22.2)); S.fill(62, ('hose', 'jbox', 'pipes', 'lamp', 'buoy'), .5, .8); S.plates(2.2, laps=(2.0,))
    e = Face(A, (-5.2, lo, -31.85), (8.35, lo, -31.85), (-4.78, AH-.1, -31.4), (7.93, AH-.1, -31.4), sides=(1,)); e.door(3.0, 9.6); e.put(6.3, 1.7, stow_, w=1.3); e.fill(63, ('hose', 'jbox', 'pipes', 'buoy'), .2, .95); e.plates(1.8, laps=(2.0,)); f = Face(A, (5.45, lo, -8.35), (-5.2, lo, -8.35), (5.03, AH-.1, -8.7), (-4.78, AH-.1, -8.7), sides=(1,)); f.door(2.2, 8.4); f.put(5.3, 2.2, louvre, 2.6, 1.6, 10, w=2.9); f.fill(64, ('hose', 'jbox', 'pipes'), .2, .9); f.plates(1.8, laps=(2.0,))
    q = [(7.9, -31.3), (7.9, -33.1), (-4.75, -33.1), (-4.75, -31.3)]; deck_plate(A, q[::-1], AH+.004, .13); o = [(7.82, -24.0), (7.82, -33.0), (-4.68, -33.0), (-4.68, -24.0)]; screen(A, o[::-1], AH-.12, AH+1.08, every=1.0); [knee(A, (x, -31.45), (x, -33.0), AH-.13, 1.2, .06, True) for x in (-4.3, -2.2, .4, 3.0, 5.4, 7.5)]
    lines_on(A, [(7.8, -23.9), (7.8, -13.6), (5.0, -11.1), (5.0, -8.8), (-4.65, -8.8), (-4.65, -23.9)], AH, every=1.5); C = P('After_Phalanx_Step'); out.append(C); g0, = lean(C, [(3.0, -31.9), (3.0, -26.0)], [(2.85, -31.7), (2.85, -26.0)], AH-.05, AP-.09); deck_plate(C, M([(2.9, -31.75), (2.9, -25.9)]), AP, .1); C.lathe([(1.5, -.02), (1.5, .04), (1.42, .05), (0, .05)], 0, AP, -29.8, 'y', 36, 'grey')
    for sg in (1, -1): C.side([(-31.6, AP), (-26.2, AP), (-26.2, AP+1.35), (-31.3, AP+1.1)], .7, sg*2.5, mat='grey', c=.03); put(C, T(sg*2.86, AP+.55, -28.6) @ RY(sg*pi/2), louvre, 1.8, .6, 5)
    [mushroom(A, x, AH, z, .32, .8) for x, z in ((6.6, -15.6), (6.8, -26.4), (-4.1, -13.0), (4.3, -9.9))]; [ready_box(A, x, AH, z, 1.2, .85, .5, a) for x, z, a in ((6.9, -18.6, pi/2), (6.9, -20.2, pi/2), (-4.0, -28.6, -pi/2))]; lifeboat(A, 6.0, AH, -30.2, pi/2, 2); hosereel(A, 5.6, AH, -24.0, pi/2, .36, .5); dome(A, 6.2, AH, -22.4, .72, .5)


def after_funnel(out):
    A = P('Funnel_After'); out.append(A); y1 = 18.9; lo, hi = [(2.6, -26.0), (3.5, -8.75)], [(2.2, -22.0), (2.6, -10.15)]; y0 = AH-.03; lo[0] = (2.55, -22.9); casing4(A, lo, hi, y0, y1, 71, 1.0, (.12, .6), ((.36, 2.2, 2.4, 1.5), (.8, 2.2, 2.4, 1.5), (.5, 5.4, 1.8, 1.2)))
    [uptake(A, x, y1-1.0, y1+t, z, r) for x, z, r, t in ((0, -12.35, 1.34, 1.9), (0, -16.2, 1.34, 1.9), (-1.42, -14.3, .55, 1.8), (1.4, -14.3, .4, 1.5))]
    deck_plate(A, M([(2.17, -21.95), (2.3, -18.4)]), y1-.35, .1); spg62(A, 0, y1-.35, -20.2, pi)
    # the lower step abaft it, her third light
    B = P('After_Step'); out.append(B); y2 = 15.4; f, = lean(B, [(2.45, -26.4), (2.56, -22.7)], [(2.1, -25.6), (2.24, -22.0)], y0, y2-.1, 3); deck_plate(B, M([(2.14, -25.65), (2.26, -22.2)]), y2, .11); a0, b0, a1, b1 = f; W = Face(B, *f); W.door(.5); W.fill(75, ('hose', 'jbox'), .2, .9); W.plates(1.6, laps=(2.2, 4.0)); E = Face(B, (-a0[0], a0[1], a0[2]), a0, (-a1[0], a1[1], a1[2]), a1, sides=(1,)); E.ladder(1.2); E.put(3.1, 2.2, louvre, 1.4, 1.2, 8, w=1.6); E.plates(1.5, laps=(2.2, 4.0)); screen(B, [(-2.08, -22.4), (-2.08, -25.58), (2.08, -25.58), (2.08, -22.4)], y2-.1, y2+1.0, every=.9); spg62(B, 0, y2, -24.1, pi)
    [LAMPS.append((sg*1.55, y2 if 0 else y1-.35, -21.4, sg)) for sg in (1, -1)]
    A.box(3.4, 1.1, 1.2, 0, 17.9, -9.4, .05, 'grey'); [A.rod((x, 18.4, -9.3), (x, 28.0, -8.5), .035, 6, 'rail') for x in (-1.1, 1.1)]; [A.lathe([(.12, 0), (.14, .08), (.1, .3), (.05, .36), (0, .4)], x, 18.4, -9.3, 'y', 12, 'grey') for x in (-1.1, 1.1)]; [knee(A, (x, -10.0), (x, -8.9), 17.35, .9, .06) for x in (-1.2, 1.2)]


# ---- her waist, her boats, her Harpoons -----------------------------------------------------------------------------------------------------------------------------------------------------------------------
MOUTHS = []


def waist(out):
    G = P('Waist_Gear'); out.append(G); SH.rails(G, (2.3, ZB+.3)); SH.gear(G, (-8.0, -34.4, -48.4), (-1.4, -11.4, -36.6, -49.4))
    for sg in (1, -1):
        G.lathe([(.95, MD(9, -4.4)-.05), (.95, D0+.32), (.88, D0+.38), (0, D0+.38)], sg*9.35, 0, -4.4, 'y', 32, 'grey'); G.lathe([(1.1, -.05), (1.1, .1), (.95, .13), (0, .13)], sg*8.3, MD(8.3, -44.6), -44.6, 'y', 34, 'grey'); ready_box(G, sg*8.0, MD(8, -1.6), -1.8, 1.1, .8, .5, sg*pi/2); [lifeboat(G, sg*8.6, MD(8.6, z), z, 0, 1) for z in (-35.6, -38.4)]; G.locker(sg*6.4, MD(6.4, -47.6), -47.8, 1.6, .9, .6, 0, 'grey'); mushroom(G, sg*5.6, MD(5.6, -48.9), -48.9, .34, .85); hosereel(G, sg*5.2, MD(5, -36.9), -36.9, sg*pi/2, .4, .6)
        # the replenishment post: two plated legs leaning together, their head beam, a stay aft
        a, b, h = (sg*4.4, D0, -5.3), (sg*4.4, D0, -7.9), Vector((sg*3.5, 12.6, -6.6)); [G.beam(q, tuple(h+Vector((0, 0, e))), .3, .26, 'grey') for q, e in ((a, .22), (b, -.22))]; G.box(.5, .44, .9, *h, .05, 'grey'); G.beam((sg*4.02, 9.2, -5.86), (sg*4.02, 9.2, -7.34), .16, .16, 'grey'); block(G, sg*3.85, 12.2, -6.6); [G.cube(.6, .06, .6, q[0], D0+.1, q[2], 'grey') for q in (a, b)]
    G.beam((-3.5, 12.6, -6.6), (3.5, 12.6, -6.6), .24, .24, 'grey'); hatch(G, 0, MD(0, -6.2), -6.2, 1.2, 1.4); [mushroom(G, x, MD(x, -5.6), -5.6, .3, .8) for x in (-2.3, 2.3)]
    B = P('Boats'); out.append(B); x = -7.75
    for z, w in ((-14.0, 0), (-24.8, pi)): rhib(B, x, MD(x, z), z, w, 6.9, 2.5)
    y = MD(x, -19.4); B.lathe([(.8, -.03), (.8, .08), (.62, .16), (.56, 1.5), (.7, 1.6), (.7, 1.8), (0, 1.8)], x, y, -19.4, 'y', 30, 'grey'); B.box(1.2, 1.5, 1.5, x, y+2.55, -19.4, .07, 'grey'); B.beam((x, y+3.0, -19.0), (x, y+5.6, -14.2), .42, .5, 'grey'); B.beam((x, y+3.6, -19.0), (x, y+5.4, -15.2), .12, .16, 'grey'); block(B, x, y+5.3, -14.2, .2); B.rod((x, y+5.2, -14.2), (x, y+2.4, -14.1), .02, 5, 'rail'); B.tube([(x+.3, y+2.6, -18.5), (x+.3, y+4.2, -16.6)], .1, 8, 'grey'); B.box(.6, .8, .7, x+.75, y+2.4, -19.9, .03, 'grey'); B.lathe([(.3, -.5), (.34, -.46), (.34, -.4), (.2, -.36), (.2, .36), (.34, .4), (.34, .46), (.3, .5)], x, y+3.1, -20.3, 'x', 18, 'grey')
    # the Harpoons: four to port, four to starboard, their frames side by side
    A = P('Harpoons'); out.append(A)
    for x, z, w in ((-1.0, -36.15, pi/2), (1.0, -34.55, -pi/2)): deck_plate(A, [(x-2.6, z-.72), (x+2.6, z-.72), (x+2.6, z+.72), (x-2.6, z+.72)][::-1], MD(0, z)+.06, .08); MOUTHS.extend(harpoon(A, x, MD(0, z)+.06, z, w, .62, 2, .66, 4.6, 1.75))
    E = P('Service_Life_Rail'); out.append(E) if 0 else None


def flight(out):
    """Her flight deck: its nets on their frames, laid out flat on both sides and over her stern, the circle, the lines and the guide's marks; bitts, reels and her ensign staff below."""
    F = P('Flight_Deck_Fittings'); out.append(F); helo_marks(F, 0, MD, -63.0, 4.9, .18); v = lambda x, z: MD(x, z)+.014
    def strip(a, b, w=.16):
        n = max(1, round(math.dist(a, b)/1.2)); d = Vector((b[0]-a[0], b[1]-a[1])).normalized()*w/2; c = [(lerp(a[0], b[0], i/n), lerp(a[1], b[1], i/n)) for i in range(n+1)]; F.add([(x+s*d.y, v(x+s*d.y, z-s*d.x), z-s*d.x) for x, z in c for s in (1, -1)], [(2*i, 2*i+2, 2*i+3, 2*i+1) for i in range(n)], 'white')
    strip((0, -75.4), (0, -68.0)); strip((0, -58.0), (0, -53.4)); [strip((s*5.0, -63), (s*7.1, -63)) for s in (1, -1)]; [strip((s*6.4, -54.2), (s*5.5, -75.2)) for s in (1, -1)]; strip((-6.2, -54.2), (6.2, -54.2)); strip((-1.4, -63), (1.4, -63)); strip((0, -61.6), (0, -64.4))
    def net(a, b, up=.06):
        """One frame of the net between two places on her edge, laid out over the side a little below her deck."""
        A_, B_ = Vector(a), Vector(b); d = (B_-A_).normalized(); n = Vector((d.z, 0, -d.x)); n = n if n.dot(Vector((A_.x, 0, A_.z+63))) > 0 else -n; o = n*1.15+Vector((0, up, 0)); q = [A_+d*.05, B_-d*.05]; q = q+[q[1]+o, q[0]+o]; F.tube([tuple(c) for c in q], .03, 5, 'grey', closed=True); m = max(2, round((B_-A_).length/.36))
        for i in range(1, m): t = i/m; F.rod(tuple(q[0].lerp(q[1], t)), tuple(q[3].lerp(q[2], t)), .009, 3, 'rail')
        for t in (.25, .5, .75): F.rod(tuple(q[0].lerp(q[3], t)), tuple(q[1].lerp(q[2], t)), .009, 3, 'rail')
        F.beam(tuple(q[0]), tuple(q[0]+n*.5+Vector((0, -.34, 0))), .05, .06, 'grey') if 0 else None
    for sg in (1, -1):
        zz = [-55.0-1.72*i for i in range(13)]; [net((sg*(ME(a)+.03), MD(ME(a), a)-.04, a), (sg*(ME(b)+.03), MD(ME(b), b)-.04, b)) for a, b in zip(zz, zz[1:])]; xx = [.9+1.25*i for i in range(5)]; [net((sg*a, MD(a, -76.4)-.04, -76.84), (sg*b, MD(b, -76.4)-.04, -76.84)) for a, b in zip(xx, xx[1:])]
    SH.gear(F, (-75.6,), ()); [mushroom(F, s*7.3, MD(7.3, -54.6), -54.6, .24, .55) for s in (1, -1)]; [F.lathe([(.09, .0), (.09, .05), (0, .07)], x, MD(x, z), z, 'y', 10, 'dark') for z in (-57, -60, -66, -69, -72) for x in (-3.2, -1.6, 1.6, 3.2)]; SH.staffs(F, None, -76.3, 5.4, 4.6, 1.0)


# ---- her mast ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def mast(out):
    A = P('Mast'); out.append(A); Zm = lambda y: 17.0-(y-19.1)*.228; spar(A, (0, D4-.1, Zm(D4)), (0, 39.4, Zm(39.4)), 1.06, .44); [spar(A, (s*3.35, D3-.05, 12.95), (s*.45, 32.6, Zm(32.6)-.35), .56, .32) for s in (1, -1)]
    for y in (21.6, 25.2, 28.8): t = (y-D3)/(32.6-D3); x, z = lerp(3.35, .45, t), lerp(12.95, Zm(32.6)-.35, t); A.rod((-x, y, z), (x, y, z), .1, 8, 'grey'); [A.rod((s*x, y, z), (0, y+.5, Zm(y+.5)-.8), .08, 8, 'grey') for s in (1, -1)]
    def stage(y, o, legs=(), box=()):
        z = Zm(y); q = [(x, z+e) for x, e in o]; deck_plate(A, M(q), y, .1, 'dark'); lines_on(A, [(x*.97, z+(b-z)*.97) for x, b in M(q)]+[(q[0][0]*.97, z+(q[0][1]-z)*.97)], y, h=.95, every=1.1); [knee(A, (0, z+(.9 if e > 0 else -.9)), (0, z+e*.92), y-.1, 1.4, .07, True) for e in legs]; [A.box(w, h, l, s*x, y+h/2, z+e, .04, 'grey') for x, e, w, h, l in box for s in (1, -1)]
    stage(25.6, [(1.0, -1.0), (1.8, .2), (1.8, 2.6), (.9, 3.6)], (3.6,), ((1.3, 2.2, .5, .8, .7),)); sps67(A, 0, 25.6, Zm(25.6)+2.5, .3, 2.7); stage(30.4, [(1.1, -1.8), (2.0, -.8), (2.0, 1.2), (1.0, 2.2)], (2.2, -1.8), ((1.5, .2, .6, .9, .8),)); stage(34.9, [(.9, -1.5), (1.5, -.7), (1.5, 1.0), (.8, 1.9)], (1.9,), ((1.1, .8, .4, .7, .5),)); A.lathe([(.3, 0), (.3, .5), (.42, .56), (.42, .64), (0, .64)], 0, 34.9, Zm(34.9)+1.2, 'y', 18, 'grey'); A.box(1.9, .24, .3, 0, 35.66, Zm(34.9)+1.2, .05, 'grey', RY(.5))
    for y, w, r in ((27.9, 4.4, .1), (32.4, 6.1, .12), (36.9, 3.9, .09)):
        z = Zm(y)+(.7 if y < 36 else .5); [A.beam((0, y, z), (s*w, y+.12, z-.5), r*1.7, r*2.2, 'grey') for s in (1, -1)]; [A.rod((s*w*.6, y, z-.3), (0, y-1.7, Zm(y-1.7)+.6), .055, 6, 'grey') for s in (1, -1)]
        for s in (1, -1):
            for k in (.4, .62, .82, .98): xx, zz = s*w*k, z-.5*k; A.lathe([(.045, -.5 if k == .62 else -.1), (.045, .4), (.1, .46), (.1, .9), (.05, .96), (0, 1.0)], xx, y+.1*k, zz, 'y', 10, 'grey' if k != .82 else 'dark')
            A.rod((s*w*.98, y+.1, z-.5), (s*w*.98, y+2.4, z-.6), .022, 5, 'rail')
    for s in (1, -1): A.box(.7, .9, .8, s*1.25, 23.4, Zm(23.4)+.2, .05, 'grey'); A.beam((s*.5, 23.0, Zm(23.4)+.2), (s*1.3, 23.0, Zm(23.4)+.2), .14, .3, 'grey'); A.lathe([(.32, 0), (.32, .5), (.24, .66), (0, .72)], s*2.6, 30.4, Zm(30.4)+.2, 'y', 18, 'grey') if 0 else None
    y = 39.4; z = Zm(y); A.lathe([(.5, -.1), (.62, 0), (.62, .1), (.3, .16), (.3, .9), (.72, 1.0), (.72, 1.12), (.6, 1.16), (.6, 1.95), (.5, 2.1), (0, 2.14)], 0, y, z, 'y', 28, 'grey'); A.rod((0, y+2.1, z), (0, y+4.6, z-.2), .05, 6, 'grey'); [A.rod((-.9, y+.5, z+e), (.9, y+.5, z+e), .04, 6, 'grey') for e in (0,)]; [A.lathe([(.05, 0), (.05, .3), (.09, .34), (.09, .7), (0, .74)], s*.85, y+.5, z, 'y', 10, 'grey') for s in (1, -1)]; A.lathe([(.1, 0), (.14, .1), (.14, .3), (0, .36)], 0, y+4.5, z-.2, 'y', 12, 'glass')
    n = 64; off = lambda y: lerp(1.06, .44, (y-19)/20.4)*1.25+.12; [A.rod((-.21, y, Zm(y)-off(y)), (.21, y, Zm(y)-off(y)), .015, 4, 'rail') for y in [lerp(22, 38.8, i/n) for i in range(n+1)]]; [A.rod((s*.21, 22, Zm(22)-off(22)), (s*.21, 38.8, Zm(38.8)-off(38.8)), .02, 4, 'rail') for s in (1, -1)]
    for s in (1, -1): A.tube([(s*.62, 20.0, Zm(20)+.4), (s*.46, 29.0, Zm(29)+.35), (s*.36, 34.6, Zm(34.6)+.3)], .05, 6, 'dark')


def rigging(out):
    w = P('Rigging'); out.append(w)
    for s in (1, -1): [wire(w, (s*6.1*k, 32.3, 14.2), (s*(5.0+.5*k), D3+.95, 14.6+.5*k), .1) for k in (.5, .7, .9)]; wire(w, (s*3.6, 36.8, 13.0), (s*1.6, 18.6, -9.6), .7); wire(w, (s*3.0, 36.8, 13.1), (s*1.2, 9.6, 72.0), .9) if 0 else None
