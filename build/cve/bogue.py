"""Steel Currents: Naval Battles. USS Bogue (CVE-9) as she was in 1943-44.

Heights are over her deep waterline (7.9 m of draught). Fore-and-aft places are off
the broadside photograph of her of October 1942 (10.49 pixels a metre); see README.md
for what is measured and what is worked out."""
from parts import *
from guns import KINDS

FD, MAIN, W = 14.4, 6.3, 12.2
AFT, FWD = -71.5, 63.5                    # her flight deck's ends
LIFTS = [(30.0, 5.2, 6.4), (-31.0, 5.2, 6.4)]
HANG = (-59.0, 41.0)                      # her hangar's end bulkheads
CAT = FD-2.0                              # her galleries


def top(z):
    """Her plating's top: main deck, the sweep up to her forecastle, and its sheer."""
    if z < 49: return MAIN
    if z < 58.6: t = (z-49)/9.6; return MAIN+4.95*(t*t*(1.9-.9*t))
    return 11.25+.5*((z-58.6)/17)**1.4


L = Lines([
    (-7.9, -60.5, 66.0, [(-60.5, .14), (-52, .3), (-44, 1.6), (-34, 4.6), (-24, 7.6), (-12, 9.1), (10, 9.1), (24, 7.8), (38, 4.6), (52, 1.5), (62, .3), (66, .12)]),
    (-6.9, -60.5, 68.6, [(-60.5, .16), (-52, .8), (-44, 3.0), (-34, 6.4), (-24, 9.2), (-12, 10.4), (12, 10.4), (26, 9.1), (40, 5.9), (54, 2.3), (64, .5), (68.6, .12)]),
    (-4.2, -60.5, 70.2, [(-60.5, .2), (-54, 1.4), (-45, 4.8), (-35, 8.3), (-24, 10.2), (-12, 10.6), (14, 10.6), (28, 9.9), (43, 6.9), (56, 3.0), (66, .7), (70.2, .13)]),
    (-2.35, -60.5, 70.5, [(-60.5, .3), (-55, 2.6), (-46, 6.6), (-35, 9.6), (-24, 10.5), (-14, 10.6), (15, 10.6), (30, 9.9), (45, 7.0), (58, 3.0), (67, .75), (70.5, .13)]),
    (-2.2, -66.6, 70.5, [(-66.6, .16), (-61, .9), (-55, 2.85), (-46, 6.7), (-35, 9.62), (-24, 10.5), (-14, 10.6), (15, 10.6), (30, 9.95), (45, 7.0), (58, 3.0), (67, .75), (70.5, .13)]),
    (0, -70.6, 70.9, [(-70.6, .5), (-69, 2.3), (-65, 4.5), (-58, 6.9), (-48, 9.0), (-36, 10.3), (-24, 10.6), (16, 10.6), (32, 10.0), (47, 7.3), (60, 3.4), (68, .95), (70.9, .14)]),
    (3.1, -73.9, 72.2, [(-73.9, .9), (-72.6, 3.1), (-69, 5.4), (-62, 7.7), (-52, 9.4), (-40, 10.4), (-28, 10.6), (18, 10.6), (34, 10.1), (49, 7.9), (62, 4.3), (69.5, 1.4), (72.2, .15)]),
    (6.3, -75.5, 73.5, [(-75.5, 1.1), (-74.3, 3.6), (-71, 6.2), (-64, 8.4), (-54, 9.8), (-42, 10.5), (-30, 10.6), (20, 10.6), (36, 10.25), (50, 8.7), (62, 5.6), (70, 2.3), (73.5, .17)]),
], MAIN, (11.75, 75.55, [(30, 10.6), (44, 10.3), (54, 9.3), (63, 7.1), (70, 4.4), (74, 1.9), (75.55, .3)]), top)

fcy = lambda z: top(z)-1.0 if z > 58.6 else 10.25
ISL = (-16.5, -12.55, 18.8, 29.8)          # x0, x1, z0, z1 of her island's tower

# ---- her guns: kind, x (port +), z, and the bearing they are stowed on
SEATS = []
T40 = [(1, 53.0), (1, 45.0), (-1, 53.0), (-1, 45.0), (1, -43.5), (-1, -43.5), (1, -51.5), (-1, -51.5)]
T20 = {1: [36.5, 31.5, 20.5, 15.5, 4.0, -1.0, -12.5, -17.5, -29.5, -34.5], -1: [37.6, 11.5, 6.5, -4.5, -9.5, -20.5, -25.5, -34.8]}


def build():
    out = []
    H = P('Hull'); rows = hull(H, L, 49, (58.6, fcy)); out.append(H)
    half = lambda z: L.half(z, MAIN)
    bilge_keel(H, L, -26, 27, lambda z: -6.85)
    # her stern frame: the sternpost's boss round her one shaft, the shoe under her screw, her rudder on it
    H.lathe([(.30, -62.15), (.42, -61.9), (.52, -61.2), (.6, -59.6), (.4, -56.5), (0, -56.5)], 0, -5.05, 0, 'z', 20, 'hull')
    H.side([(-67.1, -7.86), (-59.8, -7.9), (-59.8, -7.35), (-62, -7.52), (-67.0, -7.56)], .42, 0, mat='hull')
    H.lathe([(.34, -2.6), (.34, -1.8), (0, -1.8)], 0, 0, -65.35, 'y', 16, 'hull')
    Q = P('Rudder'); out.append(Q)
    rudder(Q, [(-7.5, -64.45), (-6.5, -64.4), (-2.62, -64.7)], [(-7.5, -67.3), (-6.6, -68.0), (-4.4, -68.2), (-2.62, -67.7)], .52)
    # her sheerstrake and the rubbing strake at her main deck, the degaussing cable in its conduit
    F = P('Hull_Fittings'); out.append(F)
    zs = [z for x, y, z in rows if -73 < z < 57]
    for sg in (1, -1):
        F.tube([(sg*(half(z)+.02), MAIN-.12, z) for z in zs[::3]], .09, 5, 'grey')
        F.tube([(sg*(L.half(z, MAIN-1.15)+.05), MAIN-1.15, z) for z in zs[::3]], .07, 4, 'grey')
        for z in range(-66, 56, 6):
            F.slab(sg*(half(z)-.02), sg*(half(z)+.1), MAIN-1.3, MAIN-.1, z, z+.1, 'grey')
        # overboard discharges and the ends of her drains
        for z, y in ((-33, 1.5), (-14, 1.2), (-9.5, 1.7), (2, 1.2), (12, 1.6), (39, 2.2), (-46, 2.1)):
            x, a, b = onside(L, z, y); F.lathe([(.24, -.1), (.24, .07), (.16, .07), (.15, -.05), (0, -.05)], sg*x, y, z, 'x' if sg > 0 else '-x', 10, 'dark')
        for z in (-24, 24):
            for y in [1.0+.42*i for i in range(9)]:
                F.beam((sg*(L.half(z, y)+.03), y, z-.22), (sg*(L.half(z, y)+.03), y, z+.22), .1, .04, 'grey')
    scuttles(F, L, [60, 62.6, 65.2, 44, 46.6, 49.2], 4.7); scuttles(F, L, [-61, -64, -67], 4.4)
    scuttles(F, L, [61.5, 64, 66.5], 8.6)
    anchor(F, L, 71.1, 8.3)
    for sg in (1, -1):         # the bow's closed chocks through her bulwark, and the stem's bull ring
        for z in (64, 69.5):
            x, a, b = onside(L, z, 11.0)
            with F.at(T(sg*(x-.02), 11.0, z) @ RY(sg*(pi/2-a))): F.tube([(.42*math.cos(t)*(1.0), .22*math.sin(t), .02) for t in [2*pi*i/12 for i in range(12)]], .07, 5, 'grey', closed=True); F.add([(.4*math.cos(2*pi*i/12), .2*math.sin(2*pi*i/12), .03) for i in range(12)], [tuple(range(12))], 'black')
    F.ring(.3, .09, 0, 12.1, 75.2, 'z', 14, 6, 'grey'); F.lathe([(.05, 0), (.03, 3.2), (0, 3.2)], 0, 12.3, 74.9, 'y', 6, 'grey')
    # ---- her hangar, standing on her main deck to the underside of her flight deck
    B = P('Hangar'); out.append(B)
    z0, z1 = HANG; wz = [z0]+[z for z in range(-56, 41, 4)]+[z1]
    side = lambda z: min(half(z)-.04, 10.5)
    poly = [(side(z), z) for z in wz]+[(-side(z), z) for z in reversed(wz)]
    B.prism(poly, MAIN-.05, FD-.52, 'grey', bottom=False, top=False)
    for sg in (1, -1):         # its frames, showing between the galleries and the openings
        for z in range(-56, 40, 4): B.slab(sg*(side(z)-.02), sg*(side(z)+.07), MAIN+.1, FD-2.2, z-.05, z+.05, 'grey')
        B.tube([(sg*(side(z)+.06), MAIN+3.0, z) for z in wz[::3]+[z1]], .05, 4, 'grey')
        B.tube([(sg*(side(z)+.06), CAT-.75, z) for z in wz[::3]+[z1]], .06, 4, 'grey')
        S = 'x+' if sg > 0 else 'x-'
        # shuttered openings and scuttles, as the photograph has them
        for z in ((-45.7, -43.4, -35.7, 3.0, 8.0, 34.5) if sg > 0 else (-45.5, -35.7, 1.5, 6.0, 15.5, 27.0)):
            B.window(sg*(side(z)+.03), MAIN+2.3, z, S, 1.25, 1.15)
            for k in range(4): B.slab(sg*(side(z)+.03), sg*(side(z)+.09), MAIN+1.85+.26*k, MAIN+1.91+.26*k, z-.6, z+.6, 'grey')
        for z in (-46.8, -44.6, -19.5, -17.9, -16.3, -14.7, -8.0, 36.2, 38.0): B.window(sg*(side(z)+.03), MAIN+4.45, z, S, .7, .7)
        for z in (-31, -28.6, -26.2, -23.8, -21.4, 20.5, 23, 33, 36.4, 39): B.port(sg*(side(z)+.02), MAIN+2.35, z, S, .15)
        # doors and the big cargo ports onto her sponsons behind their roller doors
        for z, y in ((-44.4, 4.3), (-27.2, 4.3), (-23.6, 4.3), (-2.4, 5.0), (12.0, 5.0), (25.4, 5.0), (30.0, 5.0)):
            B.door(sg*(L.half(z, y+1.2)+.02), y+.12, z, S)
        for a, b, y in ((-38.6, -34.4, 4.3), (16.6, 21.0, 5.0)):
            x = max(half(a), half(b))
            B.slab(sg*(x-.3), sg*(x+.04), y+.05, y+2.6, a, b, 'dark'); [B.slab(sg*(x+.03), sg*(x+.08), y+.12+.31*k, y+.3+.31*k, a+.1, b-.1, 'grey') for k in range(8)]
            B.slab(sg*(x-.05), sg*(x+.34), y+2.56, y+2.95, a-.15, b+.15, 'grey')
            for q in (a-.15, b): B.slab(sg*(x-.2), sg*(x+.14), y+.0, y+2.66, q, q+.15, 'grey')
        for z, y in ((-31.6, 4.3), (32.0, 5.0)): B.rungs(sg*(side(z)+.1), y+.2, CAT-.1, z, S)
    # its ends: rolling doors onto her fantail and forecastle, ladders, lockers
    for z, S, q in ((z0, 'z-', -1), (z1, 'z+', 1)):
        for x in (-4.4, 4.4):
            B.slab(x-2.4, x+2.4, MAIN+.05, MAIN+4.3, *sorted((z-q*.02, z+q*.04)), 'dark')
            for k in range(12): B.slab(x-2.3, x+2.3, MAIN+.12+.345*k, MAIN+.38+.345*k, *sorted((z+q*.02, z+q*.1)), 'grey')
            B.slab(x-2.65, x+2.65, MAIN+4.25, MAIN+4.75, *sorted((z, z+q*.35)), 'grey'); [B.slab(x+e, x+e+.16, MAIN+.03, MAIN+4.4, *sorted((z, z+q*.2)), 'grey') for e in (-2.56, 2.4)]
        for x in (-8.0, 0, 8.0): B.door(x, MAIN+.12, z+q*.02, S)
        for x in (-6.9, 7.0): B.port(x, MAIN+5.6, z, S, .16)
        B.stairs((8.3*q, MAIN, z+q*4.6), (8.3*q, CAT, z+q*1.0), .7)
    # ---- the open spaces under her overhangs: pillars, and what stands there
    U = P('Under_Deck'); out.append(U)
    for z in (46.5, 53.5): [pillar(U, x, z, MAIN, FD-.84, .22) for x in (-7.6, -3.0, 3.0, 7.6)]
    for z in (-62.5, -68.6): [pillar(U, x, z, MAIN, FD-.84, .2) for x in ((-6.2, -3.0, 3.0, 6.2) if z > -66 else (-3.0, 3.0))]
    for q in (-1, 1):
        brace(U, q*7.6, 46.5, q*7.6, 53.5, MAIN+.3, FD-1.1); pillar(U, q*3.0, 61.3, 10.25, FD-.84, .2)
        U.wall([(q*3.4, 57.2), (q*3.4, 55.4), (q*4.8, 55.4)], MAIN, MAIN+2.1, .05, 'grey')
    # forecastle: windlass, cables, bitts, breakwater, hatch, reels, vents
    y = fcy(66)
    U.box(4.4, .35, 1.6, 0, y+.18, 66.3, .03, 'grey'); U.cyl(.3, 5.4, 0, y+.95, 66.3, 'x', 14, .02, 'grey')
    for q in (-1, 1):
        U.box(.5, 1.0, 1.1, q*.5, y+.75, 66.3, .04, 'grey'); U.lathe([(.42, -.28), (.62, -.2), (.48, 0), (.62, .2), (.42, .28)], q*1.45, y+.95, 66.3, 'x', 14, 'dark'); U.box(.3, .95, .9, q*2.1, y+.7, 66.3, .03, 'grey')
        U.lathe([(.36, -.4), (.22, -.12), (.22, .12), (.36, .4)], q*2.75, y+.95, 66.3, 'x', 12, 'grey')
        U.cable([(q*1.45, y+1.42, 66.4), (q*1.45, y+.5, 68.4), (q*1.7, y+.22, 70.6)], .07); U.lathe([(.55, 0), (.55, .22), (.4, .28), (.32, .1), (0, .1)], q*1.75, fcy(70.8), 70.9, 'y', 14, 'grey')
        U.bitts(q*3.9, y-.02, 64.3, 0); U.bitts(q*2.2, fcy(72)+.0, 72.0, q*-.2, .13, .5); U.vent(q*4.6, y-.03, 61.8, .28, 1.0)
        U.reel(q*5.4, 10.25, 60.0, 1.1, .34, pi/2); U.locker(q*2.0, 10.25, 59.4, 1.3, .8, .7)
        for z in (45, 51): U.bitts(q*(half(z)-1.0), MAIN, z)
        for z in (-64.5, -71.0): U.bitts(q*(half(z)-1.0), MAIN, z, q*-.25)
        U.chock(q*(half(-67)-.25), MAIN, -67, q*-.2); U.reel(q*2.4, MAIN, -61.4, 1.2, .4); U.locker(q*5.0, MAIN, -60.2, 1.4, .95, .7)
        U.vent(q*5.6, MAIN, 43.4, .34, 1.5); U.reel(q*5.3, MAIN, 49.5, 1.2, .38, pi/2); U.locker(q*2.2, MAIN, 42.2, 1.6, 1.0, .8)
        U.rail([(q*(half(z)-.08), MAIN, z) for z in (41.3, 44, 47, 49.6)], 1.05, 3, 1.6)
    U.box(3.0, .5, 2.4, 0, 10.5, 60.9, .04, 'grey'); U.box(2.6, .55, 2.2, 0, MAIN+.28, 50.6, .04, 'grey'); U.stairs((1.6, MAIN, 55.0), (1.6, 10.25, 57.9), .8)
    for q in (-1, 1): U.stairs((q*6.2, MAIN, 54.0), (q*6.2, 10.2, 57.6), .7)
    # ---- the fantail's rail, its two tubs aft and the shields of her 5-inch
    e = [(x, y_, z) for x, y_, z in rows if z < -69.4]
    ring = [(x-.08, MAIN, z+.06) for x, _, z in reversed(e)]+[(-x+.08, MAIN, z+.06) for x, _, z in e]
    U.rail(ring, 1.05, 3, 1.7)
    for q in (-1, 1):
        U.tub(q*2.75, MAIN+.95, -72.0, 1.42, 1.0, n=14, ribs=7); U.lathe([(1.0, MAIN), (1.0, MAIN+.9)], q*2.75, 0, -72.0, 'y', 14, 'grey'); U.rungs(q*2.75, MAIN, MAIN+1.9, -70.5, 'z+')
        SEATS.append(('aa1', f'Oerlikon_Stern_{"P" if q > 0 else "S"}', q*2.75, MAIN+.95, -72.0, pi))
        # the 5-inch: a round sponson built out from her quarter, on its raking cone
        x0, zz, r = 9.35, -63.4, 3.25
        n = 26; a0, a1 = D(-108), D(112); arcp = [(q*(x0+r*math.cos(lerp(a0, a1, i/n))), zz+r*math.sin(lerp(a0, a1, i/n))) for i in range(n+1)]
        back = [(q*5.2, zz+3.0), (q*5.2, zz-3.1)]
        U.prism(arcp+back, MAIN-.12, MAIN+.03, 'deck')
        U.wall(arcp, MAIN-.1, MAIN+1.05, .06, 'grey'); U.tube([(a, MAIN+1.05, b) for a, b in arcp], .05, 4, 'grey')
        for i in range(1, n, 3): a, b = arcp[i]; U.beam((a+q*.03*math.cos(lerp(a0, a1, i/n)), MAIN-.1, b), (a, MAIN+1.05, b), .06, .1, 'grey')
        V = [(a, MAIN-.1, b) for a, b in arcp]; k = len(V)
        for i, (a, b) in enumerate(arcp):
            c = zz+(b-zz)*.62; yy = 2.9; V.append((q*(L.half(c, yy)-.12), yy, c))
        U.add(V, [((i, i+1, k+i+1, k+i) if q < 0 else (i, k+i, k+i+1, i+1)) for i in range(k-1)], 'grey')
        SEATS.append(('sg51', f'Gun_5in_{"P" if q > 0 else "S"}', q*9.75, MAIN+.03, zz, q*D(150)))
        for i in range(5): a = D(20+17*i); U.lathe([(.075, 0), (.075, .55), (.055, .68), (0, .84)], q*(x0+2.85*math.cos(a)), MAIN+.03, zz+2.85*math.sin(a), 'y', 8, 'brass')
        U.locker(q*6.0, MAIN+.0, zz+1.6, 1.5, 1.1, .8, pi/2)
    # ---- flight deck, galleries and tubs
    K = P('Flight_Deck'); out.append(K)
    flight_deck(K, FD, AFT, FWD, W, LIFTS, (10.45, *HANG), lip=.42, aft=.35)
    G = P('Galleries'); out.append(G)
    x0, w = W+.1, 1.25; fl = CAT
    for sg in (1, -1):
        tubs = [z for s_, z in T40 if s_ == sg]; ol = T20[sg]
        gaps = [(z-1.75, z+1.75) for z in tubs]+[(z-1.1, z+1.1) for z in ol]
        if sg < 0: gaps.append((ISL[2]-3.2, ISL[3]+3.2))
        catwalk(G, sg, AFT+.6, 58.5, x0, w, fl, gaps)
        for z in tubs:
            gun_tub(G, sg, z, 14.65, FD-.75, 2.05, 10.5, FD, 2.3)
            G.stairs((sg*13.0, fl, z-4.4 if z > 0 else z+4.4), (sg*13.0, FD-.75, z-2.0 if z > 0 else z+2.0), .6)
            SEATS.append(('aa2', f'Bofors_{"P" if sg > 0 else "S"}{z:+.0f}', sg*14.65, FD-.75, z, sg*pi/2))
        for z in ol:
            gun_tub(G, sg, z, 14.15, FD-1.05, 1.18, 10.5, FD, 1.7)
            SEATS.append(('aa1', f'Oerlikon_{"P" if sg > 0 else "S"}{z:+.0f}', sg*14.15, FD-1.05, z, sg*pi/2))
        for z in range(-66, 58, 12):
            if not any(a-.6 < z < b+.6 for a, b in gaps): step_up(G, sg, z, W+.14, fl, FD)
        free = [z for z in [-66.5+3.1*i for i in range(41)] if not any(a-1.55 < z < b+1.55 for a, b in gaps) and not (sg > 0 and 9 < z < 13.5)]
        raft_row(G, sg, x0+w, fl+.15, free)
        for z in free[1::3]: G.locker(sg*(x0+.25), fl, z+1.55, .4, .7, .8)
        for z in free[::5]: G.reel(sg*(x0+.35), fl, z-1.4, .5, .26, 0)
        whip(G, sg*(x0+w+.12), fl, -9.0+sg*2, 9.5); whip(G, sg*(x0+w+.12), fl, 41.5, 8.5)
        # her smoke pipes, hardly over her deck edge: her uptakes come out of her side under the gallery
        for z in ((8.6, 12.4) if sg > 0 else (-14.6, )): uptake(G, sg, 13.0, FD-4.2, z, FD-.35, 1.0, 1.7)
    # the round of her after end: a walk under the ramp with nets, landing signal officer's platform to port
    G.slab(-W+.2, W-.2, fl-.05, fl, AFT-1.55, AFT-.35, 'dark'); G.rail([(W+.9, fl, AFT+.8), (W+.2, fl, AFT-1.5), (-W-.2, fl, AFT-1.5), (-W-.9, fl, AFT+.8)], 1.05, 3, 1.9)
    for x in [-10.5+3*i for i in range(8)]: G.side([(AFT+.3, fl-.05), (AFT-1.55, fl-.05), (AFT-1.5, fl-.16), (AFT+.3, fl-.9)], .06, x, mat='grey')
    G.slab(W+1.4, W+3.4, FD-.95, FD-.88, -63.8, -61.4, 'grey'); G.rail([(W+3.35, FD-.88, -63.8), (W+3.35, FD-.88, -61.4)], 1, 2, 1); G.beam((W+1.2, FD-2.2, -62.6), (W+3.2, FD-.95, -62.6), .1, .12, 'grey')
    G.plate([(-1.1, 0), (1.1, 0), (1.1, 1.9), (-1.1, 1.9)], .04, m=T(W+2.4, FD-.88, -61.35), c=0, mat='canvas')
    # aircraft crane and derricks aft to starboard, as she had them
    crane(G, -(x0+w+.45), fl+.1, -56.8, D(-28), 9.5, 4.4, .72); crane(G, -(x0+w+.45), fl+.1, -39.0, D(205), 7.5, 3.6, .8)
    for z in (-56.8, -39.0): G.slab(-(x0+w-.1), -(x0+w+1.3), fl-.05, fl+.1, z-1.7, z+1.7, 'grey'); G.front([(-(x0+w+1.3), fl-.05), (-10.4, fl-.05), (-10.4, fl-2.4)], .1, z-1.2, mat='grey'); G.front([(-(x0+w+1.3), fl-.05), (-10.4, fl-.05), (-10.4, fl-2.4)], .1, z+1.2, mat='grey')
    # ---- the sponsons along her side
    S = P('Sponsons'); out.append(S); sd = lambda z: L.half(z, 4.4)
    for sg in (1, -1):
        X = sponson(S, sg, sd, 2.35, 4.3, -49.6, -21.4, 2.2, 3.2, gaps=[(-40.5, -32.5)]); X2 = sponson(S, sg, sd, 2.35, 5.0, -9.0, 33.4, 2.1, 3.4, gaps=[(-6.0, 3.6), (14.5, 22)])
        # boats on their chocks under davits, floats, reels, vents
        S.whaleboat(sg*(X2-1.25), 5.5, -1.2, yaw=0, cover=(sg < 0))
        for z in (-4.3, 1.9): S.davit(sg*(X2-2.1), 5.0, z, sg, 5.0, 1.7); S.side([(z-.12, 5.0), (z+.12, 5.0), (z+.12, 5.6), (z-.12, 5.6)], 1.5, sg*(X2-1.25), mat='wood')
        S.whaleboat(sg*(X-1.25), 4.8, -36.5, yaw=0, cover=True)
        for z in (-39.6, -33.4): S.davit(sg*(X-2.1), 4.3, z, sg, 5.0, 1.7); S.side([(z-.12, 4.3), (z+.12, 4.3), (z+.12, 4.9), (z-.12, 4.9)], 1.5, sg*(X-1.25), mat='wood')
        for z, yy, XX in ((-46.5, 4.3, X), (-28.5, 4.3, X), (-25.0, 4.3, X), (9.0, 5.0, X2), (12.5, 5.0, X2), (24.5, 5.0, X2)): S.raft(sg*(XX-1.05), yy+.35, z, 1.5, 2.7); S.raft(sg*(XX-1.05), yy+.8, z, 1.5, 2.7)
        for z, yy, XX in ((-43.0, 4.3, X), (-31.0, 4.3, X), (6.0, 5.0, X2), (28.0, 5.0, X2)): S.basket(sg*(XX-.9), yy+.1, z)
        for z, yy, XX in ((-23.0, 4.3, X), (30.6, 5.0, X2), (-7.3, 5.0, X2)): S.reel(sg*(XX-1.0), yy, z, 1.0, .34, pi/2)
        for z in (12, 26): S.vent(sg*(sd(z)+.5), 5.0, z, .24, 1.5)
        # her accommodation ladder, hove up along her side, and a boat boom
        S.beam((sg*(X2+.12), 5.15, 5.4), (sg*(X2+.12), 5.15, 13.2), .7, .12, 'wood'); S.rail([(sg*(X2+.45), 5.2, 5.4), (sg*(X2+.45), 5.2, 13.2)], .7, 1, 1.3)
        S.tube([(sg*(side(42)+.14), MAIN+.55, 28.4), (sg*(side(30)+.14), MAIN+.55, 39.6)], .11, 7, 'wood')
    out += island()
    trunnions = guns_at(out, KINDS, SEATS)
    return out, trunnions


def island():
    I = P('Island'); X0, X1, Z0, Z1 = ISL; T1 = FD+6.6
    # the tower: slab sided, from under the gallery up to her signal bridge
    I.prism([(X1, Z0), (X1, Z1-1.0), (X1-.9, Z1), (X0, Z1), (X0, Z0)], CAT-.6, T1, 'grey')
    q = [(X0+.05, CAT-.6), (X1+.4, CAT-.6), (-10.4, CAT-1.6), (-10.4, CAT-3.2)]
    I.loft([[(x, y, z) for x, y in q] for z in (Z0-1.6, Z1+1.6)], 'grey')
    for z in range(int(Z0), int(Z1)+1, 3): I.front([(X0+.1, CAT-.65), (-10.4, CAT-3.3), (-10.4, CAT-3.9), (X0+.1, CAT-.95)], .09, z, mat='grey')
    I.slab(X0-1.0, X0+.02, CAT-.1, CAT, Z0-3.0, Z1+3.0, 'dark'); I.slab(X0, -12.3, CAT-.1, CAT, Z0-3.0, Z0, 'dark'); I.slab(X0, -12.3, CAT-.1, CAT, Z1, Z1+3.0, 'dark')
    I.rail([(-13.6, CAT, Z0-3), (X0-.95, CAT, Z0-3), (X0-.95, CAT, Z1+3), (-13.6, CAT, Z1+3)], 1.05, 3, 1.8)
    for z in range(int(Z0)-2, int(Z1)+4, 3): I.front([(X0-1.0, CAT-.08), (X0+.1, CAT-.08), (X0+.1, CAT-.65)], .06, z, mat='grey')
    # decks' edges round it, doors, scuttles, ladders, pipes
    for y in (FD+2.35, FD+4.55): band(I, [(X1, Z0), (X1, Z1-1.0), (X1-.9, Z1), (X0, Z1), (X0, Z0)], y)
    I.door(X1, FD+.12, 22.0, 'x+'); I.door(X1, FD+.12, 27.2, 'x+'); I.door(-14.5, FD+.12, Z0, 'z-'); I.door(-14.4, CAT+.05, Z1, 'z+'); I.door(-14.5, CAT+.05, Z0, 'z-'); I.door(-14.4, FD+2.5, Z1, 'z+')
    for y in (FD+1.4, FD+3.6):
        for z in (20.4, 24.6, 28.2): I.port(X0, y, z, 'x-'); I.port(X1, y+.1, z+.4, 'x+') if y > FD+2 else None
        for x in (-13.6, -15.6): I.port(x, y+.2, Z1, 'z+')
    for z in (19.3, 19.7, 20.0): I.tube([(X1+.09, FD+.1, z), (X1+.09, T1-.3, z)], .045, 5, 'grey')
    I.rungs(X0, CAT, T1, 21.6, 'x-'); I.tube([(X0-.09, CAT+.2, 26.4), (X0-.09, FD+3, 26.4), (X0-.09, FD+3, 28.8)], .06, 5, 'grey')
    for z in (23.0, 26.2):         # louvres of her radio room's and plot's fans
        for sx, S in ((X0, -1), (X1, 1)):
            I.slab(sx, sx+S*.07, FD+5.15 if S > 0 else FD+2.8, FD+6.0 if S > 0 else FD+3.35, z, z+.9, 'grey') if z < 24 or S < 0 else None
    for z, y in ((20.2, FD+3.0), (24.2, FD+1.2)): I.box(.3, .55, .45, X1+.12, y, z, .02, 'grey')
    I.lathe([(.05, 0), (.05, .5), (.16, .9), (0, .85)], X1+.35, FD+5.6, 24.2, 'x', 10, 'grey'); I.beam((X1, FD+5.6, 24.2), (X1+.5, FD+5.6, 24.2), .07, .07, 'grey')
    for z in (20.9, 25.6): I.ring(.34, .07, X1+.09, FD+1.45, z, 'x', 14, 6, 'canvas')
    # the navigating bridge: windows round its fore end, wings aft and to both sides at FD+4.6
    y = FD+4.62
    for x in (-13.9, -14.7, -15.5): I.window(x, y+1.15, Z1+.01, 'z+', .6, .7)
    for z in (28.0, 27.1, 26.2): I.window(X1+.01, y+1.15, z, 'x+', .6, .7); I.window(X0-.01, y+1.15, z+.9, 'x-', .6, .7)
    with I.at(T(X1-.45, y+1.15, Z1-.5) @ RY(D(42))): I.window(0, 0, .01, 'z+', .75, .7)
    I.slab(X0-1.35, X1+.02, y-.1, y, 16.0, Z0, 'deck'); I.slab(X0-1.35, X0, y-.1, y, Z0, 26.8, 'deck')
    I.wall([(X1+.0, Z0-.1), (X1+.0, 16.0), (X0-.8, 16.0), (X0-1.35, 16.6), (X0-1.35, 26.2), (X0-.8, 26.8), (X0, 26.8)][::-1], y-.1, y+1.1, .05, 'grey')
    I.tube([(X1+.02, y+1.1, Z0-.1), (X1+.02, y+1.1, 16.0), (X0-.8, y+1.1, 16.0), (X0-1.35, y+1.1, 16.6), (X0-1.35, y+1.1, 26.2), (X0-.8, y+1.1, 26.8), (X0, y+1.1, 26.8)], .045, 4, 'grey')
    for z in (17.2, 19.4, 21.6, 23.8, 26.0): I.front([(X0-1.3, y-.1), (X0+.05, y-.1), (X0+.05, y-1.3)], .06, z, mat='grey') if z > Z0 else None
    for x in (X0+.4, -14.4, X1-.5): I.side([(16.1, y-.1), (Z0+.05, y-.1), (Z0+.05, y-1.7)], .07, x, mat='grey')
    I.door(-14.9, y+.02, Z0, 'z-')
    for z in (23.4, 25.4): I.searchlight(X0-.75, y, z, -pi/2, .1, .16)
    # flag bags and lockers on the wing abaft it
    for x in (-13.4, -15.4): I.locker(x, y, 16.5, 1.3, 1.0, .55, 0, 'canvas')
    # the platform on her fore side with its 24-inch searchlight
    I.slab(-16.0, -13.3, FD+2.3, FD+2.38, Z1, Z1+1.9, 'grey'); I.rail([(-16.0, FD+2.38, Z1), (-16.0, FD+2.38, Z1+1.85), (-13.3, FD+2.38, Z1+1.85), (-13.3, FD+2.38, Z1)], 1.0, 2, 1.0)
    for x in (-15.8, -13.5): I.side([(Z1-.05, FD+2.3), (Z1+1.8, FD+2.3), (Z1-.05, FD+1.0)], .06, x, mat='grey')
    I.searchlight(-14.65, FD+2.38, Z1+1.05, 0, .12, .36)
    # her signal bridge on the tower's top
    y = T1; ring = [(X1+.05, Z0+.05), (X1+.05, Z1-1.0), (X1-.85, Z1+.05), (X0-.05, Z1+.05), (X0-.05, Z0+.05)]
    I.prism(ring, y-.02, y+.06, 'deck'); I.wall(ring, y, y+1.2, .05, 'grey', closed=True); I.tube([(a, y+1.2, b) for a, b in ring], .045, 4, 'grey', closed=True)
    I.loft([[(a, y+1.2, b), (a+u*.32, y+1.52, b+v*.32), (a+u*.32, y+1.56, b+v*.32), (a, y+1.26, b)] for a, b, u, v in ((X1+.05, Z1-3, 1, 0), (X1+.05, Z1-1.0, 1, .4), (X1-.85, Z1+.05, .4, 1), (X0-.05, Z1+.05, -.7, .9), (X0-.05, Z1-3, -1, 0))], 'grey'); I.tub(-14.4, y+.65, 26.1, 1.05, .95, n=14, ribs=6); I.lathe([(.7, 0), (.7, .6)], -14.4, y, 26.1, 'y', 12, 'grey')
    director(I, -14.4, y+.65, 26.1, -pi/2); director(I, -13.3, y+.05, 23.0, pi/2)
    I.lathe([(.16, 0), (.13, .9), (.2, 1.0), (.2, 1.12), (0, 1.2)], -14.3, y+.05, 28.6, 'y', 10, 'grey'); I.locker(-15.8, y+.05, 28.3, .8, 1.0, .5)
    for x in (-13.1, -15.9): I.searchlight(x, y+.05, 24.4 if x < -14 else 28.6, pi/2 if x > -14 else -pi/2, .1, .15)
    I.vent(-15.8, y+.05, 22.6, .22, .9)
    M_ = P('Mast'); x, z = -14.5, 20.3
    lattice(M_, x, z, T1, T1+7.4, 2.0, 1.3, 2.4, 1.6, 6, .075)
    M_.slab(x-1.5, x+1.5, T1+4.2, T1+4.26, z-1.7, z+1.7, 'grey'); M_.rail([(x-1.45, T1+4.26, z-1.65), (x+1.45, T1+4.26, z-1.65), (x+1.45, T1+4.26, z+1.65), (x-1.45, T1+4.26, z+1.65)], .95, 2, 1.2, closed=True)
    Y = T1+7.4
    M_.slab(x-1.6, x+1.6, Y, Y+.08, z-1.9, z+4.6, 'grey'); M_.rail([(x-1.55, Y+.08, z+4.5), (x-1.55, Y+.08, z-1.85), (x+1.55, Y+.08, z-1.85), (x+1.55, Y+.08, z+4.5)], .95, 2, 1.4)
    for q in (-1, 1): M_.rod((x+q*.6, Y-2.3, z+.75), (x+q*1.3, Y, z+4.3), .06, 5, 'grey')
    yard(M_, x, Y-.25, z-1.3, 4.6)
    radar_sg(M_, x, Y+.08, z+3.6)
    # the topmast, the air search set on its own post, and the homing beacon
    M_.tube([(x, Y, z-.6), (x, Y+6.6, z-.6)], .12, 8, 'grey')
    M_.lathe([(.5, 0), (.5, .08), (0, .08)], x, Y+2.7, z-.6, 'y', 12, 'grey'); radar_sc(M_, x, Y+2.75, z-.6, D(20))
    M_.lathe([(.12, 0), (.9, .3), (.9, .38), (0, .38)], x, Y+5.9, z-.6, 'y', 12, 'grey'); radar_ye(M_, x, Y+6.25, z-.6)
    M_.tube([(x+.35, Y+6.25, z-.6), (x+.35, Y+8.6, z-.6)], .03, 4, 'grey')
    M_.tube([(x-1.4, Y, z-1.6), (x-1.4, Y+4.4, z-1.6)], .045, 5, 'grey'); M_.lathe([(.25, 0), (.25, .05), (0, .05)], x-1.4, Y+3.6, z-1.6, 'y', 8, 'grey')
    M_.tube([(x, T1+4.5, z-1.4), (x, T1+7.2, z-4.2)], .05, 5, 'wood')          # gaff
    M_.rungs(x, T1, Y, z-1.15, 'z-', .36)
    for q in (-1, 1):
        for k in (.6, .8): M_.rod((x+q*4.6*k, Y-.3, z-1.3), (x+q*1.4, T1-1.0 if q < 0 else T1+1.1, 17.0), .012, 3, 'rail')
    return [I, M_]
