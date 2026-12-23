"""Steel Currents: Naval Battles. USS Casablanca (CVE-55) as she was in 1944-45.

Heights are over her deep waterline (6.5 m of draught). Her sizes are the Navy's
published ones; her arrangement is off photographs of her and her sisters; see
README.md for what is measured and what is worked out."""
from parts import *
from guns import KINDS

FD, MAIN, W = 12.9, 5.4, 12.2
AFT, FWD = -71.0, 74.5
LIFTS = [(31.0, 5.2, 6.4), (-30.0, 5.2, 6.4)]
HANG = (-57.0, 45.0)
CAT = FD-1.9
FC = 9.3                                  # her forecastle deck


def top(z):
    """Her plating's top: main deck, stepped up to her forecastle at 40 m, and its sheer to a high stem."""
    if z < 43: return MAIN
    if z < 47.5: return MAIN+(FC-MAIN)*(z-43)/4.5
    return FC+(1.25*((z-62)/16)**1.6 if z > 62 else 0)


L = Lines([
    (-6.5, -55.0, 71.5, [(-55, .5), (-46, 2.2), (-34, 5.4), (-22, 7.7), (-10, 8.6), (14, 8.6), (28, 7.2), (42, 4.3), (55, 1.7), (66, .35), (71.5, .12)]),
    (-5.5, -58.5, 73.9, [(-58.5, .35), (-50, 2.6), (-38, 6.4), (-25, 9.0), (-12, 9.85), (16, 9.85), (30, 8.7), (44, 5.6), (57, 2.5), (68, .6), (73.9, .12)]),
    (-3.6, -63.6, 75.4, [(-63.6, .3), (-56, 3.0), (-44, 7.0), (-31, 9.3), (-18, 9.95), (18, 9.95), (33, 9.2), (47, 6.4), (60, 3.0), (70, .85), (75.4, .13)]),
    (-1.6, -69.4, 75.9, [(-69.4, .5), (-64, 3.4), (-55, 6.5), (-43, 8.9), (-30, 9.85), (-18, 9.95), (19, 9.95), (35, 9.3), (49, 6.7), (62, 3.3), (71, 1.0), (75.9, .14)]),
    (0, -73.0, 76.2, [(-73, .9), (-71, 3.2), (-66, 5.6), (-57, 7.9), (-46, 9.4), (-33, 9.95), (20, 9.95), (36, 9.4), (50, 7.0), (63, 3.7), (71.5, 1.15), (76.2, .15)]),
    (2.8, -76.2, 76.9, [(-76.2, 1.2), (-74.8, 3.9), (-70, 6.5), (-60, 8.6), (-48, 9.7), (-35, 9.95), (22, 9.95), (38, 9.6), (52, 7.8), (65, 4.6), (72.8, 1.7), (76.9, .17)]),
    (5.4, -78.05, 77.4, [(-78.05, 1.5), (-76.6, 4.6), (-72, 7.2), (-63, 9.0), (-51, 9.85), (-38, 9.95), (24, 9.95), (40, 9.75), (54, 8.5), (66, 5.8), (73.4, 2.6), (77.4, .2)]),
], MAIN, (10.65, 78.05, [(30, 9.95), (44, 9.95), (56, 9.5), (66, 7.7), (73, 4.7), (76.6, 2.2), (78.05, .5)]), top)

fcy = lambda z: FC-.02 if z < 62 else top(z)-.05
def L_under(x, z):
    """Her bottom's height over a point."""
    y = -6.5
    while y < 0 and L.half(z, y) < x: y += .05
    return y


ISL = (-16.35, -12.5, 25.5, 36.5)
SEATS = []
T40 = [(1, 67.5), (1, 60.5), (-1, 67.5), (-1, 60.5), (1, -52.0), (-1, -52.0), (1, -61.5), (-1, -61.5)]
T20 = {1: [52.5, 46.5, 40.5, 34.5, 18.5, 12.5, 0.5, -5.5, -27.0, -33.0], -1: [52.5, 46.5, 41.6, 18.0, 12.0, 0.5, -5.5, -27.0, -33.0, -39.0]}


def build():
    out = []
    H = P('Hull'); rows = hull(H, L, 43, (47.5, fcy)); out.append(H)
    half = lambda z: L.half(z, MAIN)
    bilge_keel(H, L, -27, 27, -5.45)
    # her shafts: bossings out of her run, the lines aft of them, and an A-bracket before each screw
    for q in (-1, 1):
        H.lathe([(0, -44.0), (.34, -45.5), (.42, -48.5), (.36, -51.0), (.25, -51.3), (0, -51.3)], q*3.3, -4.35, 0, 'z', 16, 'hull')
        H.tube([(q*3.3, -4.35, -50.5), (q*3.3, -4.35, -61.35)], .19, 12, 'hull')
        H.lathe([(.2, -61.45), (.34, -61.3), (.4, -60.8), (.4, -60.0), (.3, -59.7), (0, -59.7)], q*3.3, -4.35, 0, 'z', 16, 'hull')
        H.beam((q*3.3, -4.35, -60.4), (q*1.2, L_under(1.2, -60.4)+.25, -60.4), .11, .62, 'hull'); H.beam((q*3.3, -4.35, -60.4), (q*4.7, L_under(4.7, -60.4)+.25, -60.4), .11, .62, 'hull')
    H.side([(-63.0, -3.55), (-66.4, -2.55), (-67.8, -2.35), (-67.8, -1.6), (-62.6, -2.6)], .5, 0, mat='hull')     # the horn her rudder hangs from
    H.lathe([(.3, -3.1), (.3, -2.0), (0, -2.0)], 0, 0, -66.3, 'y', 16, 'hull')
    Q = P('Rudder'); out.append(Q)
    rudder(Q, [(-6.3, -65.3), (-5.0, -65.1), (-3.12, -65.3)], [(-6.3, -68.0), (-5.4, -68.6), (-3.8, -68.8), (-3.12, -68.4)], .5)
    F = P('Hull_Fittings'); out.append(F); zs = [z for x, y, z in rows if -75 < z < 70]
    for sg in (1, -1):
        F.tube([(sg*(half(z)+.02), MAIN-.12, z) for z in zs[::3]], .09, 5, 'grey')
        F.tube([(sg*(L.half(z, MAIN-1.0)+.05), MAIN-1.0, z) for z in zs[::3]], .07, 4, 'grey')
        for z in range(-72, 70, 6): F.slab(sg*(L.half(z, MAIN-.6)-.05), sg*(half(z)+.1), MAIN-1.12, MAIN-.1, z, z+.1, 'grey')
        for z, y in ((-37, 1.4), (-15, 1.2), (-11, 1.7), (4, 1.2), (11, 1.6), (40, 2.0), (-50, 2.0)):
            F.lathe([(.24, -.1), (.24, .07), (.16, .07), (.15, -.05), (0, -.05)], sg*L.half(z, y), y, z, 'x' if sg > 0 else '-x', 10, 'dark')
        for z in (-26, 22):
            for y in [.9+.42*i for i in range(9)]: F.beam((sg*(L.half(z, y)+.03), y, z-.22), (sg*(L.half(z, y)+.03), y, z+.22), .1, .04, 'grey')
        # draught of her sheer strake's doubler along her forecastle
        F.tube([(sg*(L.half(z, 7.4)+.01), 7.4, z) for z in range(50, 73, 2)], .05, 4, 'grey')
        # the long oval port through her bow plating to each side of her stem, and the round fairlead in it
        for z, y, a, b in ((71.6, 9.05, .95, .24), (65.5, 8.55, .55, .22)):
            x, t, u = onside(L, z, y)
            with F.at(T(sg*(x+.01), y, z) @ RY(sg*(pi/2-t)) @ RX(u*1.0)):
                q = [(math.copysign(max(0, a-b), c)+b*c, b*s_, .02) for c, s_ in [(math.cos(2*pi*i/16+.01), math.sin(2*pi*i/16+.01)) for i in range(16)]]
                F.tube(q, .06, 5, 'grey', closed=True); F.add([(i*.96, j*.94, .015) for i, j, _ in q], [tuple(range(16))], 'black')
    scuttles(F, L, [50, 52.6, 55.2, 57.8, 60.4, 63], 6.7); scuttles(F, L, [-60, -63, -66, -69], 3.6); scuttles(F, L, [44, 46.6, 49.2, 51.8], 3.9)
    anchor(F, L, 73.4, 6.7, 1.1)
    F.ring(.42, .12, 0, 10.15, 78.15, 'z', 18, 8, 'grey'); F.lathe([(.4, 0), (0, .01)], 0, 10.15, 78.1, 'z', 14, 'black'); F.lathe([(.05, 0), (.03, 3.0), (0, 3.0)], 0, 10.7, 77.6, 'y', 6, 'grey')
    # ---- her hangar: set in a little from her side, a knuckle of plating sloping up to it
    B = P('Hangar'); out.append(B); z0, z1 = HANG; wz = [z0]+list(range(-54, 45, 4))+[z1]
    side = lambda z: min(half(z)-.55, 9.3)
    B.prism([(side(z), z) for z in wz]+[(-side(z), z) for z in reversed(wz)], MAIN-.05, FD-.52, 'grey', bottom=False, top=False)
    B.prism([(side(z)-.02, z) for z in (z1-.02, 47.55)]+[(-side(z)+.02, z) for z in (47.55, z1-.02)], MAIN, FC-.03, 'grey', bottom=False)
    for sg in (1, -1):
        S = 'x+' if sg > 0 else 'x-'
        a = [(sg*(half(z)-.02), MAIN-.02, z) for z in wz]; b = [(sg*(side(z)-.02), MAIN+.95, z) for z in wz]; n = len(wz)
        B.add(a+b, [((i, n+i, n+i+1, i+1) if sg < 0 else (i, i+1, n+i+1, n+i)) for i in range(n-1)], 'grey')
        B.add([a[0], b[0], (sg*(side(z0)-.02), MAIN, z0)], [(0, 1, 2) if sg > 0 else (2, 1, 0)], 'grey')
        for z in range(-54, 44, 4): B.slab(sg*(side(z)-.02), sg*(side(z)+.07), MAIN+.9, CAT-.2, z-.05, z+.05, 'grey')
        B.tube([(sg*(side(z)+.06), MAIN+3.0, z) for z in wz[::3]+[z1]], .05, 4, 'grey'); B.tube([(sg*(side(z)+.06), CAT-.55, z) for z in wz[::3]+[z1]], .06, 4, 'grey')
        for z in ((-47, -41.5, -20.5, 4.6, 10.4) if sg > 0 else (-47, -38, -21, 6.0, 15)):
            B.window(sg*(side(z)+.03), MAIN+2.9, z, S, 1.2, 1.0)
            for k in range(4): B.slab(sg*(side(z)+.03), sg*(side(z)+.09), MAIN+2.5+.23*k, MAIN+2.56+.23*k, z-.58, z+.58, 'grey')
        for z in (-50.4, -34.5, -12.6, 13.6, 21.6, 38.2, 41.4): B.window(sg*(side(z)+.03), MAIN+4.5, z, S, .7, .65)
        for z in (-52.2, -44.2, -31, -28.4, -8, -5.4, 14.4, 17, 37, 39.6): B.port(sg*(side(z)+.02), MAIN+2.6, z, S, .15)
        for z in (-24.4, -10.6, 25.0, 33.0): B.door(sg*(half(z)-.02), MAIN+.1, z, S, h=1.7)
        for a_, b_ in ((-17.6, -13.8), (27.2, 31.4)):
            x = half(a_)-.5
            B.slab(sg*(x-.4), sg*(x+.5), MAIN+.03, MAIN+2.6, a_, b_, 'dark'); [B.slab(sg*(x+.48), sg*(x+.54), MAIN+.1+.31*k, MAIN+.28+.31*k, a_+.08, b_-.08, 'grey') for k in range(8)]; B.slab(sg*(x-.2), sg*(x+.56), MAIN+2.58, MAIN+2.72, a_-.2, b_+.2, 'grey')
            for q in (a_-.12, b_+.02): B.slab(sg*(x-.2), sg*(x+.56), MAIN, MAIN+2.6, q, q+.1, 'grey')
        for z in (-22.6, 23.4): B.rungs(sg*(side(z)+.05), MAIN+.4, CAT-.1, z, S)
    for z, S, q, y in ((z0, 'z-', -1, MAIN), (47.6, 'z+', 1, FC)):
        zz = z if q < 0 else z1
        for x in (-4.2, 4.2) if q < 0 else ():
            B.slab(x-2.3, x+2.3, y+.05, y+4.2, zz-.04, zz+.02, 'dark'); [B.slab(x-2.2, x+2.2, y+.12+.345*k, y+.38+.345*k, zz-.1, zz-.02, 'grey') for k in range(12)]; [B.slab(x+e, x+e+.16, y+.03, y+4.3, zz-.2, zz, 'grey') for e in (-2.46, 2.3)]; B.slab(x-2.55, x+2.55, y+4.15, y+4.6, zz-.35, zz, 'grey')
        for x in (-7.4, 0, 7.4): B.door(x, y+.1, zz+q*.02, S, h=1.7)
        for x in (-6.2, -1.4, 1.4, 6.2): B.port(x, y+(5.3 if q < 0 else 1.4), zz, S, .15)
    B.stairs((8.2, MAIN, z0-4.4), (8.2, CAT, z0-1.0), .7); B.stairs((-8.2, MAIN, z0-4.4), (-8.2, CAT, z0-1.0), .7)
    # ---- under her overhangs
    U = P('Under_Deck'); out.append(U)
    for z in (52.0, 59.5, 66.0): [pillar(U, x, z, fcy(z), FD-.84, .2) for x in ((-7.2, -3.0, 3.0, 7.2) if z < 60 else (-4.6, 4.6) if z > 62 else (-6.4, -3.0, 3.0, 6.4))]
    for z in (-60.6, -66.8): [pillar(U, x, z, MAIN, FD-.84, .2) for x in ((-6.6, -3.0, 3.0, 6.6) if z > -66 else (-5.4, 5.4))]
    for q in (-1, 1): brace(U, q*7.2, 52.0, q*6.6, 59.5, FC+.1, FD-1.0, .06)
    y = fcy(68); w0 = 68.6
    U.box(3.8, .35, 1.5, 0, y+.18, w0, .03, 'grey'); U.cyl(.28, 4.6, 0, y+.9, w0, 'x', 14, .02, 'grey')
    for q in (-1, 1):
        U.box(.5, .95, 1.0, q*.5, y+.7, w0, .04, 'grey'); U.lathe([(.4, -.26), (.58, -.18), (.45, 0), (.58, .18), (.4, .26)], q*1.3, y+.9, w0, 'x', 14, 'dark'); U.lathe([(.33, -.36), (.2, -.1), (.2, .1), (.33, .36)], q*2.35, y+.9, w0, 'x', 12, 'grey')
        U.cable([(q*1.3, y+1.34, w0+.1), (q*1.3, y+.5, w0+1.7), (q*1.5, fcy(72.2)+.18, 72.2)], .07); U.lathe([(.5, 0), (.5, .2), (.38, .26), (.3, .1), (0, .1)], q*1.5, fcy(72.5), 72.5, 'y', 14, 'grey')
        U.bitts(q*4.6, FC-.02, 63.6); U.bitts(q*1.55, fcy(75), 75.0, 0, .13, .5); U.chock(q*(L.half(70, 9.7)-.35), fcy(70), 70.0, q*-.45); U.vent(q*5.6, FC-.02, 60.8, .3, 1.1)
        U.reel(q*6.2, FC-.02, 56.6, 1.1, .36, pi/2); U.locker(q*2.4, FC-.02, 49.0, 1.5, .95, .8); U.locker(q*5.4, FC-.02, 48.6, 1.1, 1.2, .7); U.bitts(q*8.2, FC-.02, 52.4)
        U.bitts(q*(half(-68)-1.0), MAIN, -68, q*-.25); U.bitts(q*(half(-60)-.95), MAIN, -60.6, q*-.08); U.chock(q*(half(-65)-.3), MAIN, -65, q*-.15); U.reel(q*2.2, MAIN, -59.2, 1.2, .4); U.locker(q*5.6, MAIN, -58.2, 1.5, 1.0, .7); U.vent(q*6.4, MAIN, -63.4, .3, 1.2)
        U.rail([(q*(L.half(z, top(z))-.1), top(z)-.02, z) for z in (47.6, 51, 54, 57, 60, 63, 66, 68.6)], 1.0, 3, 1.7); U.rail([(q*(L.half(z, top(z))-.12), top(z)-.02, z) for z in (71.2, 73.4, 75.4, 77.0)], 1.0, 3, 1.4)
    U.box(2.6, .55, 2.2, 0, FC+.26, 56.0, .04, 'grey'); U.wall([(-3.4, 66.6), (0, 67.2), (3.4, 66.6)], fcy(66.6), fcy(66.6)+.75, .05, 'grey')
    # her fantail: rail, depth of the 5-inch's tub on her centreline
    e = [(x, y_, z) for x, y_, z in rows if z < -58.5]
    U.rail([(x-.1, MAIN, z+.07) for x, _, z in reversed(e)][::2]+[(-x+.1, MAIN, z+.07) for x, _, z in e][::2], 1.05, 3, 1.7)
    U.tub(0, MAIN+.62, -73.0, 3.15, 1.0, n=28, ribs=16); U.lathe([(2.5, MAIN), (2.5, MAIN+.6)], 0, 0, -73.0, 'y', 24, 'grey')
    U.slab(-.5, .5, MAIN, MAIN+.32, -69.9, -69.3, 'grey')
    SEATS.append(('dp', 'Gun_5in', 0, MAIN+.62, -73.0, pi))
    for i in range(16):
        a = D(14+(152)*i/15); U.lathe([(.075, 0), (.075, .55), (.055, .68), (0, .84)], 2.88*math.cos(a), MAIN+.62, -73.0+2.88*math.sin(a), 'y', 8, 'brass')
    for q in (-1, 1): U.locker(q*4.9, MAIN, -69.6, 1.3, 1.1, .8, q*.3)
    # ---- flight deck, galleries, tubs
    K = P('Flight_Deck'); out.append(K); flight_deck(K, FD, AFT, FWD, W, LIFTS, (9.25, *HANG), lip=.55, aft=.35)
    # the deep girders her forward overhang hangs from, and the great brackets at its corners
    for x in (-9.6, 9.6): K.side([(47.6, FD-.5), (FWD-.6, FD-.5), (FWD-3.0, FD-1.35), (47.6, FD-1.9)], .1, x, mat='grey')
    K.slab(-9.6, 9.6, FD-1.75, FD-.5, 70.9, 71.0, 'grey')
    # her catapult's track, set in her deck to port forward: its girder shows under the overhang
    K.slab(3.6, 5.2, FD-1.35, FD-.5, 47.6, FWD-1.2, 'grey')
    G = P('Galleries'); out.append(G); x0, w, fl = W+.1, 1.2, CAT
    for sg in (1, -1):
        tubs = [z for s_, z in T40 if s_ == sg]; ol = T20[sg]; gaps = [(z-1.75, z+1.75) for z in tubs]+[(z-1.1, z+1.1) for z in ol]
        if sg < 0: gaps.append((ISL[2]-3.4, ISL[3]+3.4))
        ups = [(7.4, 4.6), (-18.6, -21.4)] if sg > 0 else [(8.0, 5.2), (-15.6, -18.4)]
        catwalk(G, sg, AFT+.6, 71.2, x0, w, fl, gaps)
        for z in tubs:
            gun_tub(G, sg, z, 14.6, FD-.75, 2.05, 9.3 if z < 45 else 11.2, FD, 2.4 if z < 45 else 1.5)
            G.stairs((sg*12.95, fl, z-4.2), (sg*12.95, FD-.75, z-2.0), .6)
            SEATS.append(('aa2', f'Bofors_{"P" if sg > 0 else "S"}{z:+.0f}', sg*14.6, FD-.75, z, sg*pi/2))
        for z in ol:
            gun_tub(G, sg, z, 14.1, FD-1.05, 1.18, 9.3 if z < 45 else 11.2, FD, 1.8 if z < 45 else 1.0)
            SEATS.append(('aa1', f'Oerlikon_{"P" if sg > 0 else "S"}{z:+.0f}', sg*14.1, FD-1.05, z, sg*pi/2))
        for z in range(-66, 70, 12):
            if not any(a-.6 < z < b+.6 for a, b in gaps): step_up(G, sg, z, W+.14, fl, FD)
        for a, b in ups:
            for z in (a, b): uptake(G, sg, 12.95, FD-4.4, z, FD-.4, .95, 1.5)
        smoke = [(min(q)-1.2, max(q)+1.2) for q in ups]
        free = [z for z in [-68.4+3.1*i for i in range(46)] if not any(a-1.55 < z < b+1.55 for a, b in gaps+smoke)]
        raft_row(G, sg, x0+w, fl+.15, free)
        for z in free[1::3]: G.locker(sg*(x0+.25), fl, z+1.55, .4, .7, .8)
        for z in free[::5]: G.reel(sg*(x0+.35), fl, z-1.4, .5, .26, 0)
        whip(G, sg*(x0+w+.12), fl, -9.5-sg*2, 9.0); whip(G, sg*(x0+w+.12), fl, 56.4, 7.5)
    G.slab(-W+.2, W-.2, fl-.05, fl, AFT-1.4, AFT-.35, 'dark'); G.rail([(W+.9, fl, AFT+.8), (W+.2, fl, AFT-1.35), (-W-.2, fl, AFT-1.35), (-W-.9, fl, AFT+.8)], 1.05, 3, 1.9)
    for x in [-10.5+3*i for i in range(8)]: G.side([(AFT+.3, fl-.05), (AFT-1.4, fl-.05), (AFT-1.35, fl-.16), (AFT+.3, fl-.9)], .06, x, mat='grey')
    G.slab(W+1.35, W+3.3, FD-.95, FD-.88, -68.2, -65.8, 'grey'); G.rail([(W+3.25, FD-.88, -68.2), (W+3.25, FD-.88, -65.8)], 1, 2, 1); G.beam((W+1.1, FD-2.1, -67), (W+3.1, FD-.95, -67), .1, .12, 'grey')
    G.plate([(-1.1, 0), (1.1, 0), (1.1, 1.9), (-1.1, 1.9)], .04, m=T(W+2.3, FD-.88, -65.75), c=0, mat='canvas')
    zc = -45.0; crane(G, -(x0+w+.5), fl+.1, zc, D(195), 8.5, 4.0, .78)
    G.slab(-(x0+w-.1), -(x0+w+1.3), fl-.05, fl+.1, zc-1.7, zc+1.7, 'grey')
    for q in (-1.2, 1.2): G.front([(-(x0+w+1.3), fl-.05), (-9.25, fl-.05), (-9.25, fl-2.5)], .1, zc+q, mat='grey')
    # ---- the sponsons along her side at her hangar deck
    S = P('Sponsons'); out.append(S); sd = lambda z: L.half(z, MAIN-.3); y = MAIN
    for sg in (1, -1):
        X = sponson(S, sg, sd, 2.9, y, 21.4, 40.0, 3.0, 4.6, gaps=[(27.4, 31.2), (32.4, 39.4)]); sponson(S, sg, sd, 2.4, y, -4.5, 6.5, 2.2, 3.0); sponson(S, sg, sd, 2.4, y, -27.5, -9.0, 2.2, 3.0, gaps=[(-17.4, -14.0)])
        S.whaleboat(sg*(X-1.3), y+.5, 35.9, cover=(sg < 0))
        for z in (32.8, 39.0): S.davit(sg*(X-2.2), y, z, sg, 5.0, 1.75)
        for z in (33.6, 38.2): S.side([(z-.12, y), (z+.12, y), (z+.12, y+.6), (z-.12, y+.6)], 1.5, sg*(X-1.3), mat='wood')
        for z, X_ in ((25.6, 12.4), (2.6, 11.9), (-1.0, 11.9), (-11.6, 11.9), (-20.6, 11.9), (-24.2, 11.9)):
            for k in (0, 1): S.raft(sg*(X_-.55), y+.35+.45*k, z, 1.5, 2.7)
        for z, X_ in ((22.9, 12.4), (4.9, 11.9), (-26.2, 11.9)): S.basket(sg*(X_-.4), y+.1, z, 1.9)
        for z in (-3.3, -18.6): S.reel(sg*11.3, y, z, 1.0, .34, pi/2)
        S.beam((sg*12.6, y+.2, 6.9), (sg*12.6, y+.2, 14.4), .7, .12, 'wood'); S.rail([(sg*12.92, y+.26, 6.9), (sg*12.92, y+.26, 14.4)], .7, 1, 1.3)
        for z in (7.4, 10.6, 13.8): S.front([(sg*13.0, y+.14), (sg*9.8, y+.14), (sg*9.9, y-1.0)], .07, z, mat='grey')
        S.tube([(sg*(half(-46)+.16), MAIN+.55, -53.0), (sg*(half(-36)+.16), MAIN+.55, -40.5)], .11, 7, 'wood')
    out += island()
    return out, guns_at(out, KINDS, SEATS)


def island():
    I = P('Island'); X0, X1, Z0, Z1 = ISL; T1 = FD+4.9
    foot = [(X1, Z0), (X1, Z1-1.3), (X1-1.2, Z1), (X0+1.0, Z1), (X0, Z1-1.1), (X0, Z0)]
    I.prism(foot, CAT-.6, T1, 'grey')
    q = [(X0+.05, CAT-.6), (X1+.4, CAT-.6), (-9.2, CAT-1.7), (-9.2, CAT-3.6)]
    I.loft([[(x, y, z) for x, y in q] for z in (Z0-1.6, Z1+1.4)], 'grey')
    for z in range(int(Z0), int(Z1)+2, 3): I.front([(X0+.1, CAT-.65), (-9.2, CAT-3.7), (-9.2, CAT-4.3), (X0+.1, CAT-.95)], .09, z, mat='grey')
    I.slab(X0-1.0, X0+.02, CAT-.1, CAT, Z0-3.2, Z1+3.2, 'dark'); I.slab(X0, -12.3, CAT-.1, CAT, Z0-3.2, Z0, 'dark'); I.slab(X0, -12.3, CAT-.1, CAT, Z1-1.2, Z1+3.2, 'dark')
    I.rail([(-13.5, CAT, Z0-3.2), (X0-.95, CAT, Z0-3.2), (X0-.95, CAT, Z1+3.2), (-13.5, CAT, Z1+3.2)], 1.05, 3, 1.8)
    for z in range(int(Z0)-2, int(Z1)+4, 3): I.front([(X0-1.0, CAT-.08), (X0+.1, CAT-.08), (X0+.1, CAT-.65)], .06, z, mat='grey')
    y = FD+2.45                                 # the pilot house deck, its walk out over the flight deck's edge and round abaft
    band(I, foot, y)
    walk = [(X1, Z0-3.0), (X1, Z1-1.3), (X1-1.2, Z1+1.0), (X0+.6, Z1+1.0), (X0-1.05, Z1-1.0), (X0-1.05, Z0-3.0)]
    I.prism(walk, y-.1, y, 'deck')
    I.wall(walk[2:]+[walk[0], (X1, Z0-.05)], y-.1, y+1.1, .05, 'grey'); I.tube([(a, y+1.1, b) for a, b in walk[2:]+[walk[0], (X1, Z0-.05)]], .045, 4, 'grey')
    for z in (Z0+.5, Z0+3, Z0+5.5, Z0+8): I.front([(X0-1.0, y-.1), (X0+.05, y-.1), (X0+.05, y-1.1)], .06, z, mat='grey')
    for x in (X0+.4, -14.4, X1-.4): I.side([(Z0-2.9, y-.1), (Z0+.05, y-.1), (Z0+.05, y-1.7)], .07, x, mat='grey')
    for x, z in ((X0+1.05, Z1+.95), (X1-1.25, Z1+.95)): I.beam((x, y-.1, z-.1), (x, y-1.1, Z1-.1), .08, .08, 'grey')
    # windows of the pilot house, doors, scuttles, pipes
    for x in (-14.05, -14.85): I.window(x+.05, y+1.4, Z1, 'z+', .62, .7)
    for z in (34.4, 33.5, 32.6): I.window(X1, y+1.4, z, 'x+', .62, .7); I.window(X0, y+1.4, z, 'x-', .62, .7)
    for x, z, a in ((X1-.6, Z1-.65, D(43)), (X0+.5, Z1-.55, -D(42))): I.window(x, y+1.4, z, a, .8, .7)
    I.door(X1, FD+.12, 28.0, 'x+'); I.door(X1, FD+.12, 33.0, 'x+'); I.door(-14.4, FD+.12, Z0, 'z-'); I.door(-14.4, CAT+.05, Z0, 'z-'); I.door(-14.6, CAT+.05, Z1, 'z+'); I.door(X0, y+.05, 29.0, 'x-'); I.door(-14.4, y+.05, Z0, 'z-')
    for z in (27.0, 30.4, 33.4): I.port(X0, FD+1.45, z, 'x-')
    for z in (30.4, 35.0-.4): I.port(X1, FD+1.55, z, 'x+')
    I.port(X1, y+1.5, 27.0, 'x+'); I.port(X1, y+1.5, 29.4, 'x+')
    for z in (26.0, 26.3, 26.6): I.tube([(X1+.09, FD+.1, z), (X1+.09, T1-.3, z)], .045, 5, 'grey')
    for z, yy in ((31.6, FD+1.2), (29.6, FD+1.0)): I.box(.3, .55, .45, X1+.12, yy, z, .02, 'grey')
    for z in (29.0, 34.6): I.ring(.34, .07, X1+.09, FD+1.05, z, 'x', 14, 6, 'canvas')
    I.slab(X1, X1+.07, y+.9, y+1.8, 30.6, 31.6, 'grey'); I.rungs(X0, CAT, T1, 26.6, 'x-')
    I.lathe([(.05, 0), (.05, .5), (.16, .9), (0, .85)], X1+.3, y+2.0, 28.2, 'x', 10, 'grey')
    I.searchlight(-15.9, y, Z0-1.9, -pi/2-.4, .1, .32); I.searchlight(-13.3, y, Z0-1.9, pi/2+.4, .1, .32)
    for x in (-14.6,): I.locker(x, y, Z0-2.4, 1.3, 1.0, .55, 0, 'canvas')
    # the open bridge on its roof: bulwark, screen, conning gear, directors
    y = T1; ring = [(X1+.35, Z0+.0), (X1+.35, Z1-1.2), (X1-1.1, Z1+.35), (X0+.95, Z1+.35), (X0-.35, Z1-1.0), (X0-.35, Z0)]
    I.prism(ring, y-.1, y+.03, 'deck'); I.wall(ring, y-.1, y+1.2, .05, 'grey', closed=True); I.tube([(a, y+1.2, b) for a, b in ring], .045, 4, 'grey', closed=True)
    r = ring[1:5]
    I.loft([[(a, y+1.2, b), (a+u*.32, y+1.52, b+v*.32), (a+u*.32, y+1.56, b+v*.32), (a, y+1.26, b)] for (a, b), (u, v) in zip([(X1+.35, Z1-3.2)]+r+[(X0-.35, Z1-3.2)], [(1, 0), (.95, .4), (.4, .95), (-.4, .95), (-.95, .4), (-1, 0)])], 'grey')
    I.lathe([(.16, 0), (.13, .9), (.2, 1.0), (.2, 1.12), (0, 1.2)], -14.4, y+.03, 35.4, 'y', 10, 'grey'); I.locker(-15.6, y+.03, 34.6, .8, 1.0, .5, pi/2); I.box(1.4, 1.0, .7, -14.4, y+.53, 33.2, .03, 'grey'); I.slab(-15.2, -13.6, y+1.03, y+1.09, 32.8, 33.6, 'wood')
    for x in (-13.0, -15.8): I.lathe([(.12, 0), (.1, 1.0), (.17, 1.05), (.17, 1.15), (0, 1.2)], x, y+.03, 35.0 if x > -14 else 33.0, 'y', 8, 'grey')
    director(I, -15.5, y+.03, 30.4, -pi/2); director(I, -13.0, y+.03, 30.4, pi/2)
    for x, a in ((-12.75, pi/2), (-16.1, -pi/2)): I.searchlight(x, y+.03, 28.4, a, .1, .15)
    I.vent(-15.7, y+.03, 26.4, .22, .9)
    # the lattice mast, its radar platforms, yard and tall topmast
    M_ = P('Mast'); x, z = -14.4, 27.3; Y = T1+7.0
    lattice(M_, x, z, T1, Y, 1.9, 1.5, 2.2, 1.8, 6, .075)
    M_.slab(x-1.3, x+1.3, T1+3.4, T1+3.46, z-.2, z+3.2, 'grey'); M_.rail([(x-1.25, T1+3.46, z+.9), (x-1.25, T1+3.46, z+3.15), (x+1.25, T1+3.46, z+3.15), (x+1.25, T1+3.46, z+.9)], .95, 2, 1.1)
    for q in (-1, 1): M_.rod((x+q*.8, T1+1.7, z+1.0), (x+q*1.1, T1+3.4, z+3.0), .055, 5, 'grey')
    radar_sg(M_, x, T1+3.46, z+2.3)
    M_.slab(x-1.7, x+1.7, Y, Y+.08, z-2.4, z+1.9, 'grey'); M_.rail([(x-1.65, Y+.08, z-2.35), (x+1.65, Y+.08, z-2.35), (x+1.65, Y+.08, z+1.85), (x-1.65, Y+.08, z+1.85)], .95, 2, 1.4, closed=True)
    yard(M_, x, Y-1.3, z+1.0, 4.8)
    M_.lathe([(.4, 0), (.4, .8), (0, .8)], x, Y+.08, z-1.2, 'y', 12, 'grey'); radar_sc(M_, x, Y+.85, z-1.2, D(-25))
    M_.tube([(x, Y, z+.9), (x, Y+9.4, z+.9)], .11, 8, 'grey'); yard(M_, x, Y+7.6, z+.9, 1.5, .045)
    M_.lathe([(.12, 0), (.8, .25), (.8, .33), (0, .33)], x, Y+4.2, z+.9, 'y', 12, 'grey')
    with M_.at(T(0, 0, 0)): radar_ye(M_, x, Y+9.35, z+.9)
    M_.tube([(x, T1+5.0, z-1.0), (x, T1+7.4, z-3.7)], .05, 5, 'wood'); M_.rungs(x, T1, Y, z-1.1, 'z-', .36)
    for q in (-1, 1):
        for k in (.55, .75): M_.rod((x+q*4.8*k, Y-1.35, z+1.0), (x+q*1.7, FD+3.6, Z0-2.6), .012, 3, 'rail')
        M_.rod((x, Y+7.4, z+.9), (x+q*1.6, Y+.1, z-2.2), .012, 3, 'rail')
    return [I, M_]
