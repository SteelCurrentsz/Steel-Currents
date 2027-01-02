"""Steel Currents: Naval Battles. KMS Tirpitz's upperworks, traced off the owner's five pictures of her (2 Jan 2027): the lens and a camera for each were
solved together off her guns, masts and ends, and every place and height below was read through them, most in two or three pictures at once. Forward a
straight-sided block with a plain plated top; over it the slit wall, the low conning tower with its collar and director; the block and the oval tower, with a
room of windows all across it and a hooded rangefinder on either wing; tubs for her light flak, the foretop, and the tall house of her radars. Her funnel
is cut off in one straight slope and has a half shell hung on either side for a lamp. Bare plate, as the owner asked. What she shares with her
sister (her helpers, rails and sights, her decks' fittings) is bismarck_up.py's. Outlines run up her port side from aft to forward; metres; z from her middle."""
import bismarck_up as U
from bismarck_up import *
from bismarck_up import house38, house15
D1, DF, W2, PL, W3, BR, AB, AR, FT, FR_ = 8.85, 8.45, 13.75, 14.6, 16.25, 18.75, 21.46, 23.95, 28.05, 30.74
E1, E2, E3, GF, LS = 11.5, 14.1, 16.45, 18.36, 15.05            # her after house's decks and the top of the house under her after director, her funnel's gallery, the lamps' stage
MZ = -20.2
LAMPS = []
S10 = [(10.8, 17.8, 0), (15.6, -1.25, 0), (11.5, -16.8, pi), (9.9, -31.3, pi)]
S37 = [(4.9, 42.1, DF, .5), (2.3, 20.0, BR, .5), (6.85, -36.4, E1, 2.6), (7.0, -48.7, D1, 2.5)]
S2 = [(9.15, 45.5, None, .9), (6.1, 19.6, W3, pi/2), (4.5, -31.6, E2, pi/2), (6.0, -32.4, E1, 2.0), (6.6, -43.0, E1, 2.2)]
S4 = [(4.0, 18.2, 25.3, 1.0), (4.75, -3.0, GF, pi/2), (4.1, -41.6, E2, 2.4)]                                  # fourfold, a pair of each
S4C = (39.6, PL)                                                                                     # and one on the plate before her bridge
TUBES = (16.3, -15.9)
S15 = [(9.7, 28.3, 0), (14.2, 9.1, 0), (14.1, -24.7, pi)]; TT = U.TT
OV = lambda w, a, f, e=2.6, n=36: [(w*math.copysign(abs(math.cos(t))**(2/e), math.cos(t)), (a+f)/2+(f-a)/2*math.copysign(abs(math.sin(t))**(2/e), math.sin(t))) for t in [2*pi*k/n for k in range(n)]]
WA = arc(10.2, 29.5, 6.3, 212, 312)
WB = arc(14.1, 9.6, 5.1, 205, 335)
WC = arc(13.9, -24.7, 4.9, 208, 332)
BULGE = [(15.6+3.2*math.sin(t), -1.25-3.2*math.cos(t)) for t in [lerp(.4353, pi-.4353, k/16) for k in range(17)]]                  # the round of deck that stands out over her side under the second 10.5 cm
PA = [(0, -61.9), (3.6, -61.8), (4.6, -61.0), (7.8, -59.0), (9.7, -55.0), (11.0, -43.0), (11.7, -36.2), (11.9, -34.2), (13.2, -32.5), (13.0, -30.4)]+WC+[(13.3, -20.1), (13.3, -11.1), (13.3, -2.3), (16.6, -2.2), (16.95, -1.4), (16.95, 1.2), (16.3, 3.1), (14.8, 3.95), (13.3, 4.7)]+WB[1:-1]+[(12.5, 14.5), (13.2, 17.0), (13.2, 18.9), (12.6, 20.7), (11.4, 22.2), (9.6, 23.6)]+WA+[(6.9, 34.3), (7.35, 34.6), (7.3, 36.2), (7.2, 40.8), (5.95, 48.0), (5.15, 52.9), (0, 53.0)]


def leaf(p, pts, mat='grey', t=.03, order=None):
    "a flat plate given by its corners, both faces of it and its own thickness apart"
    u, v = Vector(pts[1])-Vector(pts[0]), Vector(pts[2])-Vector(pts[0]); n = u.cross(v).normalized()*(t/2); k = len(pts); p.add([tuple(Vector(q)+n) for q in pts]+[tuple(Vector(q)-n) for q in pts], [tuple(range(k)), tuple(range(k, 2*k))[::-1]]+[(i, k+i, k+(i+1) % k, (i+1) % k) for i in range(k)], mat)
def mesh_(p, a, b, t, y, w, h, sg=(1, -1)):
    "a great opening for her boiler rooms' air, netted over"
    x, z, W = wallspot(a, b, t)
    for q in sg:
        with p.at(T(q*x, y, z) @ RY(q*W)): p.cube(w, h, .03, 0, 0, .012, 'dark'); [p.cube(.1, h+.16, .14, e*(w/2+.03), 0, .03, 'grey') for e in (-1, 1)]; [p.cube(w+.1, .1, .14, 0, e*(h/2+.03), .03, 'grey') for e in (-1, 1)]; [p.cube(w, .03, .03, 0, lerp(-h/2, h/2, k/round(h/.24)), .05, 'grey') for k in range(1, round(h/.24))]; [p.cube(.03, h, .03, lerp(-w/2, w/2, k/round(w/.24)), 0, .05, 'grey') for k in range(1, round(w/.24))]
def motor_(p, x, y, z, L_, B_, H_, cabin=False):
    "one of her motor boats as the pictures have them: pale side, dark bottom, planked fore deck, brown house and well"
    n = len(p.F); launch_(p, x, y, z, L_, B_, H_, cabin=cabin, hoops=False); [p.mats.append(m) for m in ('wood', 'strip') if m not in p.mats]; ix = p.mats.index
    sw = {ix(u): ix('strip') for u in ('red', 'yellow', 'brass') if u in p.mats}; s, w = ix('strip'), ix('wood'); inv = p.stack[-1].inverted()
    for i in range(n, len(p.F)):
        m = sw.get(p.M[i], p.M[i])
        if m == s and len(p.F[i]) <= 4:
            c = [inv @ Vector(p.V[j]) for j in p.F[i]]; cz = sum(v.z for v in c)/len(c)-z; top = max(v.y for v in c)-y
            if cz > L_*(.07 if cabin else .135) and top < H_+.45: m = w
        p.M[i] = m
def gig_(p, x, y, z, L_, B_, H_, yaw=0):
    "a pulling boat: pale side, her rim and thwarts brown"
    n = len(p.F); white_(p, p.whaleboat, x, y, z, L_, B_, H_, yaw=yaw, cover=False); p.mats.append('strip') if 'strip' not in p.mats else None; w, s = p.mats.index('wood'), p.mats.index('strip'); p.M[n:] = [s if m == w else m for m in p.M[n:]]
def capstan(F, x, z, *a):
    "her cable holders, striped as the pictures have them: green and white to port, red and white to starboard"
    v = on(x, z); F.lathe([(1.05, 0), (1.05, .12), (.95, .2), (0, .2)], x, v, z, 'y', 32, 'white'); r = [(.88, .2), (.72, .6), (.68, 1.05), (.76, 1.35)]; n = 20
    for i in range(n): a0, a1 = 2*pi*i/n, 2*pi*(i+1)/n; F.add([(x+q*math.sin(a_), v+h, z+q*math.cos(a_)) for a_ in (a0, a1) for q, h in r], [(j, 4+j, 5+j, j+1) for j in range(3)], 'white' if i % 2 else ('green' if x > 0 else 'red'))
    F.lathe([(.76, 1.33), (.86, 1.38), (.86, 1.5), (.7, 1.6), (0, 1.64)], x, v, z, 'y', 32, 'white')
U.drum_ = capstan
def waist(out):
    F = P('Lifelines'); out.append(F); U.K_.lines(F, FR(54), FR(-58), 1.8)
    for sg in (1, -1):
        for z in (32.1, -34.0, -74.5): U.small_(F, sg*(ME(z)-.75), z)
        for z in (-3.0, 47.5): U.buoy_(F, sg*(ME(z)-.5), z)
        reel_(F, sg*16.5, on(16.5, 24), 24.0, sg*.12, .42, .9); reel_(F, sg*16.7, on(16.7, 18.8), 18.8, sg*.1, .42, .9); reel_(F, sg*6.5, on(6.5, 52.4), 52.4, sg*.5, .5, 1.0)
        F.lathe([(.28, 0), (.2, .1), (.1, .2), (.09, .9), (.3, .95), (.3, 1.15), (0, 1.25)], sg*9.4, on(9.4, 41.5), 41.5, 'y', 16, 'smooth')
def barbettes(out):
    A = P('Barbettes'); out.append(A)
    for i, (z, y1) in enumerate(TT):
        U.K_.barbette(A, FR(z), y1-.16, 5.02, 5.1); A.lathe([(5.45, on(5.1, z)-.3), (5.45, on(5.1, z)+.28), (5.2, on(5.1, z)+.4), (5.09, on(5.1, z)+.4)], 0, 0, z, 'y', 64, 'grey') if i in (0, 3) else None
    f, z = 6.0, TT[1][0]
    for sg in (1, -1):                                                                                   # the bent air trunk, a locker by it, the rungs abaft
        A.push(T(0, 0, z) @ RY(sg*1.75)); A.tube([(0, f, 5.45), (0, f+2.9, 5.45), (0, f+3.25, 5.3), (0, f+3.3, 5.0)], .24, 14, 'smooth'); A.pop(); A.box(1.1, 1.3, .9, sg*5.9, DF+.65, 50.2, .04, 'grey'); A.push(T(0, 0, z) @ RY(sg*1.12)); A.rungs(0, f+.4, y1-.5 if i == 1 else 10.2, 5.02, 'z+', .42, .33, .11); A.pop()


def deck_one(out):
    A = P('Deck_One'); out.append(A); A.crease = 28; o = full(PA)
    A.prism(o, lambda x, z: on(x, z)-.05, lambda x, z: (DF if z > 33 else D1)-.04, 'grey', bottom=False, top=False); footband(A, o, on, .16)
    def cut(z):
        for (a, b), (c, d) in zip(PA, PA[1:]):
            if min(b, d) <= z <= max(b, d) and abs(b-d) > 1e-6: return lerp(a, c, (z-b)/(d-b))
        return 5
    def cap(a, b, mat):
        q = [p_ for p_ in PA if a-1e-6 <= p_[1] <= b+1e-6]
        if a > -60: q = [(0, a), (cut(a), a)]+q
        if b < 48: q += [(cut(b), b), (0, b)]
        deck_plate(A, full(q), D1, .07, mat)
    cap(-62, -11.3, 'wood'); cap(-11.3, 33.0, 'deck'); deck_plate(A, full([(0, 33.0), (6.6, 33.5)]+[p_ for p_ in PA if p_[1] > 34.2]), DF, .07, 'wood'); A.prism(full([(6.5, 32.9), (6.5, 33.1)]), DF, D1, 'grey', bottom=False)
    wall = table([(b, a) for a, b in ((8.1, -58.4), (9.7, -55.0), (11.0, -43.0), (11.7, -36.2))])
    for sg in (1, -1):
        A.tube([(sg*x, D1-.02, z) for x, z in PA if z < 33.5], .05, 6, 'grey'); A.tube([(sg*x, DF-.02, z) for x, z in PA if z > 33.9], .06, 6, 'grey')
        # the shelf that carries her waist deck out from the second 10.5 cm to her catapult, on posts; the wood shelf over her tubes, and the grating beside the catapult
        s = [(13.2, -10.9), (16.9, -10.9), (16.95, -2.2), (13.2, -2.2)]; deck_plate(A, side(s, sg), D1, .12, 'deck'); [A.rod((sg*16.6, on(16.6, z), z), (sg*16.6, D1-.1, z), .07, 7, 'grey') for z in (-10.6, -7.8, -5.0)]; [bracket(A, (sg*13.3, z), (sg*16.6, z), D1-.12, .6) for z in (-9.0, -6.2, -3.6)]
        for z, w in ((-4.6, 3.4), (-9.0, 2.6)): A.cube(.04, 1.5, w, sg*13.33, 7.5, z, 'black')
        s = [(13.2, -20.1), (13.9, -20.1), (14.0, -19.0), (14.5, -17.9), (14.6, -16.7), (14.5, -15.7), (14.0, -14.6), (13.95, -11.3), (13.2, -11.3)]; deck_plate(A, side(s, sg), D1, .12, 'wood'); deck_plate(A, side([(13.9, -12.6), (17.6, -12.6), (17.6, -11.15), (13.9, -11.15)], sg), D1+.02, .1, 'deck'); [A.rod((sg*17.3, on(17, z), z+.5), (sg*16.0, D1-.08, z), .07, 7, 'grey') for z in (-12.3, -11.5)]
        # the two low trunks that stand before the first 10.5 cm, one a step for the stairs
        A.box(1.9, 2.7, 1.7, sg*8.95, 9.75, 24.1, .03, 'grey'); A.add([(sg*x, y, z) for x, y, z in ((9.6, D1, 24.0), (11.5, D1, 23.3), (12.3, D1, 22.3), (10.6, D1, 21.6), (9.6, 10.35, 24.0), (11.5, 10.35, 23.3), (12.3, 10.0, 22.3), (10.6, 10.0, 21.6))], [(0, 1, 5, 4)[::sg], (1, 2, 6, 5)[::sg], (2, 3, 7, 6)[::sg], (3, 0, 4, 7)[::sg], (4, 5, 6, 7)[::sg]], 'grey')
        deck_plate(A, side([(7.9, 25.0), (9.9, 25.0), (9.9, 26.9), (7.9, 26.9)], sg), 13.1, .08, 'deck'); rail_(A, side([(9.5, 25.05), (9.85, 25.05), (9.85, 26.85), (8.0, 26.85)], sg), 13.1, every=.9); A.stairs((sg*9.0, 11.1, 23.6), (sg*9.0, 13.1, 25.0), .6); lines_on(A, side([(9.8, 23.4), (9.8, 24.9)], sg), 11.1, h=1.0, every=.9); bracket(A, (sg*7.9, 26.0), (sg*9.8, 26.0), 13.0, 1.0)
        rail_(A, side([(12.2, 21.6), (13.0, 19.6), (13.1, 17.0), (12.4, 14.6)]+WB[::-1][1:-1]+[(13.3, 4.9), (14.8, 4.1), (16.2, 3.2), (16.85, 1.75)]+[(x-.1, z) for x, z in BULGE[::-1]]+[(16.85, -4.2), (16.85, -8.2)], sg), D1); deck_plate(A, side(BULGE, sg), D1, .12, 'deck'); [bracket(A, (sg*16.95, z), (sg*18.5, z), D1-.1, 1.0, .05) for z in (-2.6, .1)]
        rail_(A, side([(13.9, -12.7), (13.95, -14.6), (14.5, -16.0), (14.5, -17.7), (13.9, -19.2), (13.9, -20.0)]+WC[::-1]+[(12.9, -30.4), (13.1, -32.5), (11.8, -34.2), (11.6, -36.2)], sg), D1); rail_(A, side([(11.5, -38.0), (10.9, -43.0), (9.6, -55.0), (7.7, -58.9), (5.4, -60.5)], sg), D1)
        rail_(A, side([(7.2, 34.7), (7.15, 36.2), (7.1, 39.4)], sg), DF); rail_(A, side([(5.35, 51.2), (5.05, 52.7), (1.5, 52.85)], sg), DF)
        # the screen round her forward 3.7 cm, open boxes and all
        b = [(2.9, 44.6), (6.35, 44.9), (6.95, 41.0)]; screen(A, side(b, sg), DF, 9.4); leaf(A, [(sg*x, y, z) for x, y, z in ((6.95, DF, 41.0), (6.95, 9.4, 41.0), (6.95, 10.1, 40.3), (6.95, 10.1, 39.0), (6.95, DF, 39.0))]); A.box(1.5, 1.6, 1.1, sg*6.1, DF+.8, 39.5, .03, 'grey'); [A.box(1.2, .75, .6, sg*x, DF+.4, z, .02, 'grey') for x, z in ((4.1, 41.0), (5.0, 40.0))]
        A.box(1.2, .8, .9, sg*1.1, DF+.4, 43.4, .03, 'grey')
        for x in (2.2, 3.5): A.tube([(sg*x, DF+.35, 49.8), (sg*x, DF+.35, 44.6+.3*x)], .33, 16, 'smooth'); [A.cube(.5, .3, .25, sg*x, DF+.13, z, 'grey') for z in (48.6, 46.6)]
        # scuttles, doors, lockers and reels along her side
        q = [(11.7, -36.2), (11.0, -43.0), (9.7, -55.0), (7.8, -59.0)]; v = on(11, -40)+1.9
        ports_(A, q[0], q[1], (.1, .26, .62, .8), v, (sg,)); ports_(A, q[1], q[2], (.02, .1, .2, .34, .43, .52, .6, .8, .88), v, (sg,)); ports_(A, q[2], q[3], (.3, .55), v, (sg,)); door_(A, q[1], q[2], .26, on(11, -46), (sg,)); ports_(A, (13.0, -30.4), (13.3, -20.1), (.05,), v, (sg,))
        for z in (-43.3, -47.4, -51.3, -54.0): x = wall(z)+.85; chest(A, sg*x, on(x, z), z, 1.2, .8, .9, sg*(pi/2-.1), 'grey')
        for z in (-44.9, -49.4): x = wall(z)+1.0; reel_(A, sg*x, on(x, z), z, sg*pi/2, .5, .95)
        for z in (-48.4, -55.0): x = wall(z); A.push(T(sg*(x+.04), 0, 0)); buoy(A, 0, 7.8, z, sg*(pi/2-.1)); A.pop()
        A.tube([(sg*(wall(-55.2)+.7), on(10, -55.5)+.55, -55.3), (sg*9.4, on(9, -60)+.5, -60.5)], .24, 14, 'smooth'); [A.cube(.5, .5, .2, sg*lerp(wall(-55.2)+.7, 9.4, t), on(9, -58)+.25, lerp(-55.3, -60.5, t), 'grey') for t in (.12, .88)]
        A.stairs((sg*13.0, on(13, -38), -40.0), (sg*11.5, D1, -37.6), .7); A.stairs((sg*7.0, on(6, -62), -62.4), (sg*5.2, D1, -60.5), .7)
        ports_(A, (13.3, -11.1), (13.3, -2.3), (.95,), v, (sg,)); ports_(A, (16.95, -1.4), (16.95, 1.2), (.35, .75), v, (sg,)); ports_(A, (13.2, 17.0), (13.2, 18.9), (.1, .8), v, (sg,)); ports_(A, (12.5, 14.5), (13.2, 17.0), (.6,), v, (sg,)); A.push(T(sg*13.25, 0, 0)); buoy(A, 0, 7.7, 18.3, sg*pi/2); A.pop()
        ports_(A, (7.2, 40.8), (5.95, 48.0), (.03, .22, .33, .52, .63, .84, .97), 7.5, (sg,)); ports_(A, (7.3, 36.2), (7.2, 40.8), (.18, .4), 7.5, (sg,)); door_(A, (5.95, 48.0), (5.15, 52.9), .3, on(5.5, 49.5), (sg,))
        # the second breakwater
        for q_ in ([(7.3, 50.3), (8.95, 48.95), (12.6, 45.85), (14.6, 43.7)],):
            hh = lambda a, b: on(a, b)+max(.1, .8*min(1, (14.9-a)/5)); screen(A, side(q_, sg), lambda a, b: on(a, b)-.05, hh)
        for x, z, _ in S10: A.lathe([(1.62, -.02), (1.62, .28), (1.5, .36), (1.5, .45), (0, .45)], sg*x, D1, z, 'y', 40, 'grey')
        for x, z, v_, _ in S37: A.lathe([(.95, -.02), (.95, .06), (0, .06)], sg*x, v_, z, 'y', 32, 'grey')
        # the screen round her after 3.7 cm, and the spare barrel laid along it
        screen(A, side(ease([(8.0, -45.3), (9.3, -46.4), (9.4, -48.8), (7.7, -50.3), (4.0, -50.0)], .5), sg), D1, 9.9); A.tube([(sg*2.6, D1+.5, -50.6), (sg*7.9, D1+.5, -51.7)], .3, 16, 'smooth'); [A.cube(.25, .5, .5, sg*x, D1+.2, z, 'grey') for x, z in ((3.6, -50.8), (6.9, -51.5))]
        lid_ = lambda x, z, w, l: (A.box(w, .1, l, sg*x, D1+.05, z, .03, 'dark'), A.box(w-.3, .06, l-.3, sg*x, D1+.1, z, .02, 'grey')); lid_(7.6, -6.3, 1.0, 1.5); lid_(3.2, -49.0, 1.0, 1.4)


# ---- the block before her bridge -----------------------------------------------------------------------------------------------------------------------
NF = [(7.35, 36.1), (2.95, 42.6)]
def lino_(A, h, y, z0):
    "the brown deck of her open bridge, laid in squares"
    deck_plate(A, full(h), y, .05, 'lino'); w = table(sorted({z: x for x, z in h}.items())); u = table(sorted({x: z for x, z in h if z > 33.3}.items())); z1 = max(z for _, z in h)
    for k in range(1, 9):
        if z0+1.1*k < z1-.1: a = w(z0+1.1*k); A.cube(2*a-.1, .012, .035, 0, y+.006, z0+1.1*k, 'strip')
    for k in range(-5, 6): a = min(z1, u(abs(1.1*k)))-.06; A.cube(.035, .012, a-z0, 1.1*k, y+.006, (a+z0)/2, 'strip')
def bridge_low(out):
    A = P('Bridge_House'); out.append(A); A.crease = 24
    low = [(4.2, 10.9), (7.9, 11.5), (7.9, 24.3)]+[(x, z) for x, z in WA if x < 7.6]+[(7.35, 34.4), (7.35, 36.1), (2.95, 42.6)]; lo = full(low); A.prism(lo, DF-.02, 11.1, 'grey', bottom=False, top=False); footband(A, lo, D1, .16)
    up = [(4.2, 10.9), (7.9, 11.5), (7.9, 33.7), (7.35, 36.1), (2.95, 42.6)]; u = full(up); A.prism(u, 11.1, W2-.04, 'grey', bottom=True, top=False); A.tube([(x*1.002, 11.12, z) for x, z in u], .04, 5, 'grey', closed=True); deck_plate(A, full(up[:-1]+[(0, 37.0)]), W2, .07, 'deck')
    # the plate before the walk, a step higher: bare, sharp-edged, a fourfold 2 cm in a round tub on it
    f = full([(7.35, 36.1), (2.95, 42.6)]); inner = [(-4.4, 36.1), (-2.2, 36.35), (0, 36.45), (2.2, 36.35), (4.4, 36.1)]; pl = f[:2]+f[2:]; pl = [(7.35, 36.1), (2.95, 42.6), (-2.95, 42.6), (-7.35, 36.1)]+inner; A.prism(pl, W2-.06, PL, 'grey', bottom=False); A.tube(lay(pl, PL), .04, 6, 'grey', closed=True)
    z, y = S4C; A.lathe([(2.12, 0), (2.12, .95), (2.07, .98), (2.02, .95), (2.02, .04), (0, .04)], 0, y, z, 'y', 56, 'grey')
    lino_(A, [(5.5, 33.3), (7.2, 33.7), (7.2, 35.95), (4.4, 36.0), (2.2, 36.25), (0, 36.35)], W2+.04, 33.3)
    for sg in (1, -1):
        b = side([(7.95, 31.4), (7.95, 33.8), (7.4, 36.1)], sg); screen(A, b, W2-.02, 14.95); rail_(A, side([(7.85, 31.2), (7.85, 25.6)], sg), W2, every=1.4); rail_(A, side([(7.85, 23.2), (7.85, 18.4)], sg), W2); rail_(A, side([(7.85, 14.6), (7.85, 11.6), (5.0, 11.1)], sg), W2)
        rail_(A, side([(5.4, 38.9), (2.9, 42.5), (.0, 42.5)], sg), PL, h=1.0); [A.box(.95, .45, .4, sg*x, PL+.22, zz, .02, 'grey', RY(sg*a)) for x, zz, a in ((.7, 42.1, 0), (1.9, 42.1, 0), (4.4, 38.3, .98), (3.8, 39.3, .98))]
        # a hooded lookout's box either side, glass round its top
        x, zz = sg*5.35, 35.5; A.box(1.15, 1.2, 1.1, x, W2+.6, zz, .03, 'grey'); A.box(1.0, .4, .95, x, W2+1.38, zz, .01, 'glass'); [A.cube(.08, .42, .08, x+e*.52, W2+1.38, zz+g*.5, 'grey') for e in (-1, 1) for g in (-1, 1)]; A.box(1.3, .1, 1.25, x, W2+1.64, zz, .03, 'grey')
        # the gangway that swings out over her 15 cm: a railed plank on a truss, its lifebuoy
        g = [(8.0, 34.2), (13.7, 34.5), (13.7, 35.4), (8.0, 35.1)]; deck_plate(A, side(g, sg), W2, .08, 'deck'); rail_(A, side([(13.65, 34.55), (8.1, 34.25)], sg), W2); rail_(A, side([(13.65, 35.35), (8.1, 35.05)], sg), W2); A.push(T(sg*12.3, 0, 35.42)); buoy(A, 0, W2+.55, 0, 0); A.pop()
        for zz in (34.35, 35.2): A.tube([(sg*13.6, W2-.1, zz+.1), (sg*8.9, 12.5, zz), (sg*8.0, 12.9, zz)], .05, 6, 'grey'); [A.rod((sg*x, W2-.1, zz), (sg*lerp(8.9, 13.6, t), lerp(12.5, W2-.1, t), zz), .03, 5, 'grey') for x, t in ((9.6, .0), (10.4, .25), (11.6, .25), (12.2, .55))]
        A.box(.6, .1, .14, sg*13.4, W2-.02, 34.95, .01, 'strip')
        ports_(A, NF[0], NF[1], (.3, .68), 12.9, (sg,)); ports_(A, NF[0], NF[1], (.2, .43, .55), 9.95, (sg,)); door_(A, NF[0], NF[1], .12, DF, (sg,)); ports_(A, (7.9, 33.7), (7.35, 36.1), (.5,), 12.6, (sg,)); ports_(A, (7.9, 24.3), (7.9, 33.7), (.1, .45, .8), 12.8, (sg,)); ports_(A, (7.35, 34.4), (7.35, 36.1), (.2, .6), 9.8, (sg,))
        x, zz, W = wallspot(NF[0], NF[1], .02); x, zz, W = wallspot(NF[0], NF[1], .16); A.push(T(sg*x, 0, zz) @ RY(sg*W)); A.rungs(0, DF+.3, PL-.2, .02, 'z+', .5, .36, .12); A.pop()
        for v in (11.9, 13.2): A.tube([(sg*(a+.015), v, b_) for a, b_ in ((7.9, 31.5), (7.9, 33.7), (7.35, 36.1), (2.95, 42.62), (0, 42.62))], .03, 5, 'grey')
        [mesh_(A, (7.9, a), (7.9, a+2.4), .5, y, 2.25, h, (sg,)) for a, y, h in ((18.6, 12.3, 2.0), (21.1, 12.3, 2.0), (18.6, 10.05, 2.0))]; door_(A, (7.9, 11.5), (7.9, 17.9), .6, D1, (sg,)); A.push(T(sg*7.92, 0, 17.6) @ RY(sg*pi/2)); A.rungs(0, D1+.3, W2, 0, 'z+', .45, .36, .12); A.pop()
    # the slit wall: her bridge deck's front, bulging a little, five slits across it
    B = [(3.6, 10.45), (5.5, 10.6), (5.7, 13.2), (7.2, 18.2), (7.35, 19.8), (6.85, 22.7), (5.95, 27.0), (5.75, 31.9), (5.6, 33.6), (3.2, 34.75), (1.7, 35.1), (0, 35.18)]; b = full(B); A.prism(b, W2-.02, W3-.04, 'grey', bottom=False, top=False); footband(A, b, W2, .14); deck_plate(A, outset(b, .04, True), W3, .08, 'wood'); lino_(A, [(5.9, 27.05), (5.7, 31.9), (5.53, 33.52), (3.2, 34.66), (1.7, 35.0), (0, 35.08)], W3+.04, 27.05)
    for sg in (1, -1):
        s = side([(5.95, 27.0), (5.75, 31.9), (5.6, 33.6), (3.2, 34.75), (1.7, 35.1), (0, 35.18)], sg); screen(A, s, W3-.03, 17.62); A.tube(lay(outset(s, .03*sg), 17.63), .04, 6, 'strip'); leaf(A, [(sg*a, y, z) for a, y, z in ((5.95, W3, 27.0), (4.2, W3, 27.3), (4.2, 17.55, 27.3), (5.95, 17.6, 27.0))])
        rail_(A, side([(3.7, 10.55), (5.45, 10.7), (5.65, 13.2), (6.2, 15.0)], sg), W3); rail_(A, side([(7.3, 19.7), (6.8, 22.7), (5.95, 26.8)], sg), W3)
        for i, ts in ((8, (.5,)), (9, (.5,))):
            for t in ts: x, z_, W = wallspot(B[i], B[i+1], t); A.push(T(sg*x, 15.5, z_) @ RY(sg*W)); A.cube(.8, .36, .05, 0, 0, .0, 'grey'); A.cube(.66, .22, .03, 0, 0, .025, 'black'); A.pop()
        A.push(T(sg*5.68, 15.55, 33.0) @ RY(sg*1.45)); A.box(1.15, .32, .1, 0, 0, .05, .02, 'strip'); A.box(1.25, .07, .4, 0, -.28, .15, .02, 'smooth'); A.pop()
        ports_(A, (5.95, 27.0), (5.75, 31.9), (.08, .55), 15.2, (sg,)); ports_(A, (6.85, 22.7), (5.95, 27.0), (.35, .75), 15.2, (sg,)); door_(A, (5.95, 27.0), (5.75, 31.9), .8, W2, (sg,)); door_(A, (7.35, 19.8), (6.85, 22.7), .5, W2, (sg,))
        for x, z_, a in ((4.6, 33.4, .5), (2.9, 34.2, .3), (1.2, 34.5, .1), (5.2, 31.6, 1.1), (5.3, 29.3, 1.3)): sight(A, sg*x, W3+.1, z_, sg*a)
        A.box(1.3, 1.3, .9, sg*4.6, W3+.65, 22.75, .03, 'grey'); A.box(.9, 1.7, .9, sg*4.85, W3+.85, 21.2, .03, 'grey'); A.box(1.6, .08, 1.1, sg*3.2, W3+.05, 24.1, .02, 'dark'); A.box(1.3, .07, .8, sg*3.2, W3+.1, 24.1, .02, 'grey')
        A.lathe([(.3, 0), (.2, .1), (.13, .2), (.11, 1.0), (.2, 1.05), (.2, 1.35), (0, 1.4)], sg*6.9, W3, 21.2, 'y', 16, 'smooth')
    A.cube(.66, .22, .03, 0, 15.5, 35.2, 'black'); A.cube(.8, .36, .05, 0, 15.5, 35.18, 'grey')


def cabin(out, name, z, y0, y1, y2, fd=1, half=3.7, ring=1.33, rw=4.3, dy=0.0):
    """One of her directors: a flat-sided house on a drum, its after corners turned off, a broad closed mattress of her radar stood before it, a short arm out of a
    collar on either side with the eye in a box at its end, the hoop of its guard round that."""
    B = P(name); out.append(B); B.crease = 30
    with B.at(T(0, 0, z) @ RY(0 if fd > 0 else pi)):
        B.lathe([(ring, y0-.04), (ring, y1+.02)], ax='y', seg=44, mat='smooth'); o = mirror(ease([(.95, -2.05), (1.68, -1.25), (1.72, 1.35), (1.25, 2.1)], .18)); g = lambda k, d=0: [(x*k, zz*k) for x, zz in o]
        B.loft([lay(o, y1), lay(o, y2-.12), lay(g(.94), y2)], 'smooth', caps=False); cap_(B, lay(o, y1), 'smooth', False); cap_(B, lay(g(.94), y2)); v = lerp(y1, y2, .55)
        for q in (-1, 1):
            B.cyl(.46, .16, q*1.78, v, .1, 'x', 28, .03, 'smooth'); B.cyl(.21, half-2.3, q*(1.7+half-.6)/2, v, .1, 'x', 18, .01, 'smooth'); B.box(.62, .42, .46, q*(half-.3), v, .12, .05, 'smooth'); B.cyl(.14, .05, q*(half-.3), v, .37, 'z', 16, 0, 'glass')
            B.tube([(q*(half-.85), v+.36, .2), (q*(half+.16), v+.36, .2), (q*(half+.16), v-.36, .2), (q*(half-.85), v-.36, .2)], .022, 5, 'rail')
            for k in range(4): B.cube(.06, .05, .42, q*1.73, y1+.3+k*.32, -.75, 'grey')
        radar_(B, 0, lerp(y1, y2, .5)+dy, 2.9, rw, 1.95); [B.beam((q*.95, lerp(y1, y2, .5)+e, 2.0), (q*.95, lerp(y1, y2, .5)+e, 2.75), .08, .1, 'grey') for q in (-1, 1) for e in (-.55, .6)]; B.lathe([(.14, 0), (.14, .18), (0, .2)], .5, y2, .6, 'y', 12, 'grey')
    return B


def radar_(B, x, y, z, w, h, d=.22):
    "a mattress: a shallow closed box, the fine lattice of its dipoles standing on its face"
    B.box(w, h, d, x, y, z, .02, 'grey'); n, m = round(w/.33), round(h/.33)
    for i in range(1, n): B.cube(.022, h-.1, .03, x+lerp(-w/2, w/2, i/n), y, z+d/2+.01, 'grey')
    for i in range(1, m): B.cube(w-.1, .022, .03, x, y+lerp(-h/2, h/2, i/m), z+d/2+.014, 'grey')
    for i in range(1, 6): B.beam((x+lerp(-w/2, w/2, i/6), y-h/2+.05, z-d/2-.03), (x+lerp(-w/2, w/2, i/6), y+h/2-.05, z-d/2-.03), .05, .06, 'grey')


CT = [(1.95, 24.6), (2.9, 26.2), (3.35, 28.2), (3.38, 30.0), (2.95, 31.6), (1.95, 32.85), (.95, 33.4), (0, 33.52)]
def conning_tower(out):
    A = P('Conning_Tower'); out.append(A); A.crease = 30; o = full([CT[0]]+smooth_(CT, 3)[1:-1]+[CT[-1]]); k = [(x*.965, 29+(z-29)*.965) for x, z in o]
    A.loft([lay(o, W3-.05), lay(o, 18.34), lay([(x*.99, 29+(z-29)*.99) for x, z in o], 18.44), lay(k, 18.5)], 'smooth', caps=False); cap_(A, lay(k, 18.5)); footband(A, o, W3, .12)
    c0 = [(1.95, 25.6), (3.05, 27.0), (3.2, 28.0), (2.6, 29.9), (1.6, 31.2), (.7, 31.8), (0, 31.9)]; c1 = [(1.95, 25.1), (2.9, 26.5), (2.85, 27.6), (2.05, 29.2), (1.2, 30.1), (.5, 30.55), (0, 30.62)]
    f = lambda c: full([c[0]]+smooth_(c, 3)[1:-1]+[c[-1]]); A.loft([lay(f(c0), 18.46), lay(f(c0), 18.58), lay(f(c1), 19.1), lay([(x*.98, 27.5+(z-27.5)*.98) for x, z in f(c1)], 19.16)], 'smooth', caps=False); cap_(A, lay([(x*.98, 27.5+(z-27.5)*.98) for x, z in f(c1)], 19.16))
    t = full([(2.0, 23.7), (2.3, 24.6), (2.55, 26.0)]); A.prism(t, W3, 19.14, 'grey', bottom=False); footband(A, t, W3, .12)                    # the trunk abaft it
    for a, b, w in ((2, 3, .5), (3, 4, .5), (4, 5, .5), (5, 6, .5)):
        x, z, q = wallspot(CT[a], CT[b], w)
        for sg in (1, -1): A.push(T(sg*x, 18.1, z) @ RY(sg*q)); A.cube(.62, .2, .05, 0, 0, .0, 'grey'); A.cube(.5, .1, .03, 0, 0, .022, 'black'); A.pop()
    for sg in (1, -1):
        for x, z, v in ((2.6, 31.0, 18.48), (1.5, 32.5, 18.48), (2.95, 29.0, 18.48), (1.5, 29.2, 19.14), (1.9, 26.6, 19.14)): A.box(.3, .22, .32, sg*x, v+.11, z, .03, 'grey'); A.cyl(.08, .04, sg*x, v+.14, z+.17, 'z', 12, 0, 'dark')
        door_(A, CT[1], CT[2], .6, W3, (sg,)); A.push(T(sg*2.5, 0, 25.5) @ RY(sg*pi/2)); A.rungs(0, W3+.3, 19.1, .1, 'z+', .42, .33, .12); A.pop()
        A.box(.07, 1.0, 1.85, sg*2.9, 19.2, 23.4, .02, 'grey', RY(-sg*.35)); A.box(.95, .07, 1.85, sg*2.5, 19.68, 23.4, .02, 'grey', RY(-sg*.35)); A.rod((sg*2.2, 18.8, 24.0), (sg*2.7, 18.9, 23.9), .05, 6, 'grey')             # the hood that hangs out either side behind it
    A.box(1.5, .16, .12, .2, 19.42, 29.4, .03, 'grey'); [A.cube(.1, .3, .12, .2+e*.65, 19.28, 29.4, 'grey') for e in (-1, 1)]
    cabin(out, 'Director_Forward', 25.85, 19.1, 19.92, 21.75, dy=.12)


# ---- the block under her tower, and the tower -------------------------------------------------------------------------------------------------------------
BK = [(3.6, 11.3), (3.6, 16.6), (4.1, 17.9), (4.15, 22.05), (1.35, 22.3), (0, 22.3)]
FL = [(0, 9.6), (3.35, 9.7), (4.1, 10.3), (4.2, 13.8), (6.0, 13.9), (6.6, 14.4), (6.7, 15.1), (6.5, 16.1), (5.6, 17.1), (3.3, 19.25), (1.6, 19.75), (0, 19.9)]                    # the floor of her admiral's bridge with its wings
RM = [(3.35, 14.0), (3.35, 19.3), (1.65, 19.9), (0, 20.1)]                                                         # the room on it
def bridge_tower(out):
    A = P('Bridge_Tower'); out.append(A); A.crease = 30; b = full(BK); A.prism(b, W3, BR, 'grey', bottom=False, top=False); deck_plate(A, b, BR, .05, 'deck', edge=False); footband(A, b, W3, .14)
    for sg in (1, -1):
        screen(A, side(BK[2:], sg), BR-.05, 19.82); s = [(3.3, 10.5), (3.3, 15.9), (2.2, 16.6)]; A.prism(side([(1.6, 11.28), (3.5, 11.28), (3.5, 16.3), (1.6, 16.3)], sg), W3, AB-.02, 'grey', bottom=False, top=False)                 # the flat shaft up her after side
        ports_(A, BK[2], BK[3], (.25, .72), 17.7, (sg,)); door_(A, BK[3], BK[4], .75, W3, (sg,)); port_(A, sg*3.52, 17.9, 13.6, sg*pi/2, .15); port_(A, sg*3.52, 20.6, 14.9, sg*pi/2, .15); A.box(1.0, 1.35, .6, sg*3.1, BR+.7, 18.6, .03, 'grey'); A.box(.9, .9, .6, sg*.6, BR+.45, 21.7, .03, 'grey')
        A.rod((sg*3.55, BR, 19.3), (sg*3.05, AB-.1, 18.4), .1, 8, 'grey'); A.tube([(sg*2.6, W3, 11.2), (sg*2.6, AB-.1, 11.2)], .12, 9, 'grey'); A.prism(side(rrect(2.5, 13.6, 4.5, 14.6, .45, 5), sg), 20.55, 20.62, 'deck')
    o = OV(2.95, 11.7, 18.05); A.prism(o, BR-.02, AB, 'grey', bottom=False, top=False); [port_(A, sg*2.3, 20.3, 16.9, sg*.75, .15) for sg in (1, -1)]
    # the room: solid plate below, seven windows across its face and one in either cheek, a flat roof over them
    f = full(FL); deck_plate(A, f, AB, .1, 'deck'); A.tube(lay(f, AB-.06), .05, 6, 'grey', closed=True); w = full(RM); A.prism(w, AB, 22.72, 'grey', bottom=False, top=False); A.prism(w, 23.62, AR, 'grey', bottom=False, top=False); deck_plate(A, outset(w, .12, True), AR, .08, 'grey')
    def panes(a, b_, n, ww, sg=(1, -1), e=None):
        L_ = math.dist(a, b_); g = (L_-n*ww)/(n+1)
        for q in sg:
            for i in range(n+1): x, z, W = wallspot(a, b_, (g/2+i*(ww+g))/L_); A.push(T(q*x, 23.17, z) @ RY(q*W)); A.cube(g, .92, .06, 0, 0, -.03, 'grey'); A.pop()
            for i in range(n): x, z, W = wallspot(a, b_, (g+ww/2+i*(ww+g))/L_); A.push(T(q*x, 23.17, z) @ RY(q*W)); A.cube(ww, .9, .02, 0, 0, -.05, 'glass'); A.pop()
    panes(RM[0], RM[1], 2, .62); panes(RM[1], RM[2], 2, .6); panes(RM[2], RM[3], 2, .55)
    for sg in (1, -1):
        A.prism(side([(2.0, 13.96), (3.35, 13.96), (3.35, 14.04), (2.0, 14.04)], sg), AB, AR, 'grey', bottom=False)
        # the wings: a railed stage aft of the drum, the bulwark round her after gallery with a gap for the ladder
        x0, z0 = 5.25, 15.45; A.lathe([(1.5, AB-.08), (1.5, 22.78), (1.66, 22.84), (1.66, 22.92), (0, 22.92)], sg*x0, 0, z0, 'y', 48, 'grey')
        R = []
        for zz, k in ((-1.36, .0), (-1.34, 1), (1.34, 1), (1.36, 0)): R.append([(sg*(x0+1.42*math.cos(t)*(k or .97)), 22.92+max(0, math.sin(t))**.8*1.22*(k or .97), z0+zz) for t in [pi*i/20 for i in range(21)]])
        A.loft(R[1:3][::sg], 'smooth'); [A.tube(r, .03, 5, 'grey') for r in R[1:3]]; A.tube([(sg*(x0+1.44*math.cos(t)), 22.92+max(0, math.sin(t))**.8*1.24, z0+.75) for t in [pi*i/20 for i in range(21)]], .025, 5, 'grey')
        for e in (-1, 1): A.cyl(.19, .75, sg*(x0+.5), 23.5, z0+e*1.6, 'z', 16, .03, 'smooth'); A.cyl(.26, .3, sg*(x0+.5), 23.5, z0+e*1.95, 'z', 16, .04, 'grey')
        rail_(A, side([(4.0, 17.4), (5.6, 17.15), (6.4, 16.3)], sg), AB); rail_(A, side([(3.35, 19.2), (5.0, 17.75)], sg), AB)
        screen(A, side([(5.3, 13.85), (4.25, 13.8), (4.15, 10.9)], sg), AB-.02, 22.68); screen(A, side([(3.6, 9.85), (3.3, 9.72), (.8, 9.62)], sg), AB-.02, 22.9); door_(A, (3.35, 14.0), (3.35, 19.3), .14, AB, (sg,)); A.lathe([(.05, 0), (.05, .6), (.16, .65), (.16, .95), (0, 1.0)], sg*3.2, 22.9, 9.6, 'y', 12, 'grey')
        ports_(A, (2.6, 11.0), (2.45, 15.0), (.3, .62), 22.9, (sg,)); A.rod((sg*4.5, AR, 18.0), (sg*4.5, 25.2, 18.0), .13, 9, 'grey')
        # and the thin guard of slats that runs round under the lamp, over the windows
        A.tube(side([(3.2, 18.6), (2.9, 19.6), (1.6, 20.5), (0, 20.9)], sg) and [(sg*x, 24.35, z) for x, z in ((3.2, 18.6), (2.9, 19.6), (1.6, 20.5), (0, 20.9))], .035, 5, 'grey'); [A.rod((sg*x, AR, z*.985), (sg*x, 24.9, z), .025, 5, 'grey') for x, z in ((3.1, 18.9), (2.4, 20.0), (1.2, 20.6), (.3, 20.8))]
    A.box(2.6, .1, .55, .9, 24.35, 20.9, .02, 'deck', RZ(-.02))
    A.prism(full([(2.6, 10.45), (2.6, 11.95)]), AB, AR, 'grey', bottom=False); deck_plate(A, full([(.62, 7.0), (.62, 9.7)]), 21.66, .16, 'grey'); bracket(A, (0, 9.6), (0, 7.3), 21.5, .9)
    # the tower over it
    s = OV(2.6, 11.5, 17.95); A.prism(s, AB, FT-.08, 'grey', bottom=False, top=False); [port_(A, sg*2.58, 27.1, z, sg*pi/2, .15) for sg in (1, -1) for z in (13.2, 15.6)]; [port_(A, sg*2.58, 23.4, z, sg*pi/2, .15) for sg in (1, -1) for z in (12.6,)]; [A.tube(lay([(x*1.003, 14.7+(z-14.7)*1.003) for x, z in s], v), .018, 4, 'grey', closed=True) for v in (24.1, 26.6)]
    # a tub on either side for a fourfold 2 cm, joined round before the tower by the fins that run down from it
    for sg in (1, -1):
        t = [(2.3, 15.9), (4.0, 15.75), (5.2, 16.3), (5.95, 17.2), (6.15, 18.2), (5.85, 19.25), (5.0, 20.1), (3.9, 20.5), (2.1, 20.5)]; q = [t[0]]+smooth_(t, 2)[1:-1]+[t[-1]]; pl = side(q+[(1.9, 18.0)], sg); deck_plate(A, pl, 25.28, .09, 'deck'); screen(A, side(q, sg), 25.22, 26.48); door_(A, (2.58, 14.0), (2.5, 16.4), .3, 25.3, (sg,))
        leaf(A, [(sg*a, y, z) for a, y, z in ((2.1, 25.24, 20.5), (2.1, 26.46, 20.5), (1.1, 27.04, 18.4), (1.1, 25.24, 18.4))]); leaf(A, [(sg*a, y, z) for a, y, z in ((2.1, 26.46, 20.5), (2.0, 27.04, 17.6), (1.1, 27.04, 18.4))]); A.rod((sg*4.6, AR, 18.9), (sg*4.6, 25.2, 18.9), .17, 10, 'grey')
    # the lamp's stage before it
    c = [(1.75*math.sin(t), 20.3+1.75*math.cos(t)) for t in [lerp(-pi*.72, pi*.72, i/24) for i in range(25)]]+[(1.0, 17.7), (-1.0, 17.7)]; deck_plate(A, c, 24.95, .12, 'deck'); A.lathe([(1.5, 24.62), (1.66, 24.85)], 0, 0, 20.3, 'y', 32, 'grey'); A.lathe([(.8, 0), (.8, .1), (.5, .2), (.45, .5), (0, .5)], 0, 24.95, 20.6, 'y', 28, 'grey'); LAMPS.append((0, 24.97, 20.6, 0))
    Y = P('Tower_Yards'); out.append(Y); Y.crease = 30
    for sg in (1, -1): arm(Y, (sg*5.1, 25.35, 19.7), (sg*8.4, 25.0, 20.35), 1.05, 3)
    Y.tube([(-.35, 29.0, 19.6), (-.9, 29.1, 22.2)], .05, 7, 'grey'); Y.tube([(0, 25.1, 21.9), (-1.3, 25.0, 23.6)], .05, 7, 'grey'); Y.tube([(-.9, 29.1, 22.2), (-1.3, 25.0, 23.6)], .02, 4, 'rail')


def foretop(out):
    A = P('Foretop'); out.append(A); A.crease = 30; o = [(0, 9.1), (4.1, 9.15), (4.5, 10.0), (4.95, 11.5), (4.92, 14.6), (4.5, 15.5), (3.8, 16.65), (2.9, 17.95), (1.75, 19.3), (.8, 19.78), (0, 19.86)]; f = full(o); deck_plate(A, f, FT, .09, 'wood'); k = outset(f, -.02, True); A.prism(k, 27.93, FT-.05, 'grey')
    for sg in (1, -1):
        screen(A, side(o[3:], sg), 27.95, 29.46); screen(A, side([(4.5, 10.0), (4.95, 11.5)], sg), 27.95, 29.46) if sg < 0 else screen(A, side([(4.68, 10.6), (4.95, 11.5)], sg), 27.95, 29.46); screen(A, side(o[:3], sg), 27.95, 29.5); A.tube(lay(outset(side(o[3:], sg), .02*sg), 29.47), .045, 6, 'strip')
        [A.box(.55, .3, .75, sg*x, 29.1, z, .04, 'grey') or A.cyl(.1, .5, sg*(x+.1), 29.15, z-.55, 'z', 12, .01, 'grey') or A.rod((sg*x, FT, z), (sg*x, 29.0, z), .07, 7, 'grey') for x, z in ((4.1, 13.9), (4.2, 11.2), (3.0, 9.7))]
        [sight(A, sg*x, FT, z, sg*a) for x, z, a in ((1.6, 18.7, .4), (.7, 19.2, .1), (2.6, 17.6, .7))]; A.prism(side([(.5, 9.9), (2.3, 9.9), (2.3, 11.85), (.5, 11.85)], sg), FT, 30.25, 'grey', bottom=False)
    d = [(0, 11.72), (2.1, 11.75), (2.62, 12.5), (2.55, 15.4), (1.9, 17.0), (1.0, 18.1), (0, 18.32)]; s = full([d[0]]+smooth_(d, 3)[1:-1]+[d[-1]]); A.prism(s, FT, FR_-.05, 'smooth', bottom=False, top=False); deck_plate(A, outset(s, .04, True), FR_, .08, 'grey')
    for sg in (1, -1): door_(A, d[3], d[4], .1, FT, (sg,)); [A.box(.3, .28, .34, sg*x, FR_+.14, z, .03, 'grey') for x, z in ((1.0, 17.1), (1.8, 12.6))]
    # the house of her radars: two cabins one on the other over a drum, a mattress stood before either, the glazed round house on top
    B = P('Director_Foretop'); out.append(B); B.crease = 30; z = 14.05; B.lathe([(1.5, FR_-.04), (1.5, 31.48)], 0, 0, z, 'y', 44, 'smooth'); [B.cube(.5, .6, .4, q*1.1, 31.1, z-1.1, 'grey') for q in (-1, 1)]; B.cyl(.11, .75, -.5, 31.1, 16.2, 'y', 12, .01, 'grey')
    lo = mirror(ease([(1.3, 12.35), (1.36, 13.3), (1.36, 15.2), (1.05, 15.95)], .12)); hi = mirror(ease([(1.05, 12.85), (1.32, 13.1), (1.32, 15.15), (1.0, 15.75)], .12)); B.prism(lo, 31.45, 33.42, 'smooth'); B.prism(hi, 33.4, 35.26, 'smooth'); B.tube(lay(hi, 35.25), .025, 4, 'grey', closed=True); B.tube(lay(lo, 33.42), .025, 4, 'grey', closed=True)
    for y in (32.5, 34.62): radar_(B, 0, y, 16.8, 4.0, 2.0); [B.beam((q*.9, y+e, 15.6), (q*.9, y+e, 16.7), .07, .09, 'grey') for q in (-1, 1) for e in (-.6, .6)]
    for q in (-1, 1):
        B.box(.8, 1.2, 1.45, q*1.62, 32.4, 14.0, .1, 'smooth'); B.cyl(.2, 2.6, q*3.2, 32.45, 14.2, 'x', 18, .01, 'smooth'); B.cyl(.14, 3.2, q*3.4, 32.45, 14.2, 'x', 14, .01, 'smooth'); B.box(.75, .46, .5, q*4.85, 32.45, 14.25, .06, 'smooth'); B.cyl(.16, .05, q*4.85, 32.45, 14.52, 'z', 16, 0, 'glass')
        B.tube([(q*2.4, 32.95, 14.3), (q*5.35, 32.95, 14.3), (q*5.35, 31.95, 14.3), (q*2.4, 31.95, 14.3)], .025, 5, 'rail'); [B.rod((q*x, 32.0 if e else 32.95, 14.3), (q*x, 31.95, 14.3) if e else (q*x, 31.95, 14.3), .02, 4, 'rail') for x in (3.2, 4.1) for e in (0,)]
        for k in range(5): B.cube(.06, .05, .42, q*1.34, 33.7+k*.3, 15.0, 'grey')
    B.lathe([(.7, 35.2), (.68, 36.2), (.71, 36.22), (.71, 36.28)], 0, 0, 13.95, 'y', 36, 'smooth'); B.lathe([(.64, 36.25), (.64, 36.76)], 0, 0, 13.95, 'y', 36, 'glass'); [B.cube(.06, .55, .06, .67*math.sin(t), 36.5, 13.95+.67*math.cos(t), 'smooth', RY(t)) for t in [2*pi*i/16 for i in range(16)]]; B.lathe([(.7, 36.74), (.73, 36.78), (.66, 36.9), (.4, 37.02), (0, 37.08)], 0, 0, 13.95, 'y', 36, 'smooth')
    B.lathe([(.08, 0), (.08, .75), (.12, .78), (.12, .92), (0, .95)], .05, 35.25, 15.15, 'y', 12, 'grey')


def foremast(out):
    N = P('Foremast'); out.append(N); N.crease = 30; z = 7.95; pole(N, (0, 21.6, z), (0, 39.2, z+.05), table([(21, .27), (30, .24), (39.2, .15)]), 20); N.tube([(0, 39.1, z+.05), (0, 41.12, z+.1)], .045, 6, 'grey'); N.lathe([(.5, 0), (.5, .1), (.35, .2), (0, .2)], 0, 21.66, z, 'y', 24, 'grey')
    N.tube([(.0, 22.0, z-.5), (.0, 38.0, z-.34)], .03, 5, 'grey'); [N.rungs(0, a, a+2, z-.3, 'z-', .4, .33, .14) for a in range(22, 38, 2)]
    yd(N, 34.75, z, 7.35, 1.2, 5); yd(N, 37.47, z, 3.15, 1.12, 3); N.beam((-1.0, 39.5, z+.05), (1.0, 39.5, z+.05), .05, .05, 'grey'); N.beam((0, 28.0, 9.2), (0, 28.0, z), .14, .2, 'grey')
    for q in (-1, 1): N.rod((q*7.3, 34.75, z), (q*.1, 38.9, z), .018, 4, 'rail'); N.rod((q*3.1, 37.47, z), (q*.05, 39.9, z), .014, 4, 'rail')


# ---- her funnel ---------------------------------------------------------------------------------------------------------------------------------------------
FW, FA, FF = 3.3, -6.4, 4.1
def funnel(out):
    A = P('Funnel'); out.append(A); A.crease = 28; fo = U.fo; R = lambda v, w=FW, a=FA, f=FF, e=3.25: lay(fo(w, a, f, e=e), v)
    A.loft([R(D1-.05, FW+.12, FA-.15, 4.6), R(17.7, FW+.06, FA-.08, 4.5), R(20.9, FW, FA, 4.3), R(22.45)], 'grey', caps=False)
    # the uptakes swept up to it from forward
    S = [(D1, 12.0, 4.4), (12.4, 11.6, 4.2), (14.6, 9.6, 3.9), (15.27, 7.9, 3.6), (16.45, 5.6, 3.2), (17.7, 4.55, 2.5), (19.0, 4.2, 1.6)]; A.loft([[(w*math.cos(t), v, lerp(-1.5, zf, max(0, math.sin(t))**.55)) for t in [pi*k/28 for k in range(29)]]+[(-w, v, -1.6), (w, v, -1.6)] for v, zf, w in S], 'grey', caps=False)
    # her top: a narrow shoulder, a neck, a thin shelf with a fringe of pipes on it, and the plain oval cut off in one slope
    A.loft([R(22.43), R(22.52, FW+.1, FA-.1, FF+.1), R(22.66, FW+.1, FA-.1, FF+.1), R(22.8, FW-.1, FA+.12, FF-.1), R(23.3, FW-.1, FA+.12, FF-.1), R(23.38, FW+.3, FA-.25, FF+.25), R(23.46, FW+.3, FA-.25, FF+.25), R(23.62, FW-.15, FA+.3, FF-.3)], 'smooth', caps=False)
    rise = lambda z: 26.6-(3.72-z)*.2385; m = fo(FW-.18, FA+.45, 3.75, e=3.1); top = [(x, rise(z), z) for x, z in m]; A.loft([lay(m, 23.55), top], 'deck', caps=False); A.tube(top, .055, 7, 'dark', closed=True); A.tube([(x*1.005, 24.9, z) for x, z in m if z > .2], .03, 5, 'grey')
    inn = [[(x*.965, y-.01, -1.1+(z+1.1)*.97) for x, y, z in top], [(x*.94, 23.6, -1.1+(z+1.1)*.95) for x, y, z in top]]; A.loft(inn, 'black', caps=False); cap_(A, inn[1], 'black')
    for z in (2.0, .0, -2.0, -4.0): w = 2.85 if abs(z+1.1) < 3.4 else 2.3; A.beam((-w, rise(z)-.3, z), (w, rise(z)-.3, z), .07, .28, 'dark')
    A.beam((0, rise(3.4)-.3, 3.4), (0, rise(-5.6)-.3, -5.6), .05, .1, 'dark'); A.tube([(x*1.07, 23.75, -1.1+(z+1.1)*1.06) for x, z in m], .03, 5, 'grey', closed=True)
    sh = fo(FW+.02, FA+.14, FF-.18, e=3.1)
    for i, (x, z) in enumerate(sh): x1, z1 = sh[(i+1) % len(sh)]; L_ = math.dist((x, z), (x1, z1)); n = max(1, round(L_/.42)); [A.lathe([(.055, -.02), (.055, .42), (0, .44)], lerp(x, x1, k/n), 23.5, lerp(z, z1, k/n), 'y', 8, 'dark') for k in range(n) if z < 2.9]
    for v in (13.9, 16.0, 19.9, 21.3): A.tube(R(v, FW+(.1 if v < 18 else .03), FA-(.12 if v < 18 else .03), 4.52 if v < 18 else 4.3), .02, 5, 'grey', closed=True)
    # her gallery aft, a great lamp at each corner, a fourfold 2 cm on either side
    G = [(0, -7.1), (2.3, -7.1), (2.6, -8.2), (4.0, -8.65), (5.3, -8.45), (5.9, -7.6), (6.1, -5.8), (6.5, -3.4), (6.65, -1.0), (3.2, -.9)]; o = full(G); deck_plate(A, o, GF, .1, 'deck'); A.tube(lay(o, GF-.07), .05, 6, 'grey', closed=True)
    for sg in (1, -1):
        rail_(A, side([(2.35, -7.2), (2.65, -8.15), (4.0, -8.55), (5.25, -8.35), (5.8, -7.55), (6.0, -5.8), (6.4, -3.4), (6.55, -1.05)], sg), GF); LAMPS.append((sg*3.75, GF+.02, -7.0, sg)); A.lathe([(.8, 0), (.8, .1), (.5, .2), (.45, .55), (0, .55)], sg*3.75, GF, -7.0, 'y', 28, 'grey'); A.box(.95, 1.35, .6, sg*5.6, GF+.68, -1.35, .03, 'grey')
        for z in (-1.8, -4.0, -6.0): bracket(A, (sg*FW, z), (sg*5.9, z), GF-.1, 1.5, .05)
        bracket(A, (sg*2.6, FA+.1), (sg*3.2, -8.3), GF-.1, 1.4, .05)
        # the lamp's tub: a half shell of bent plate hung on her funnel's side, open above
        zc, r, yr, X = 1.5, 1.9, 19.1, FW
        K, N_ = [], []; n = 10
        for i in range(n+1):
            e = pi/2*i/n
            for L_, d in ((K, 0), (N_, .06)): L_.append([(sg*(X-.1+(r+.7-d)*math.cos(e)**.9*math.sin(t) if 0 < t < pi else X-.1), yr-(3.05-d)*math.sin(e), zc+(r-d)*math.cos(e)**.9*math.cos(t)) for t in [pi*k/28 for k in range(29)]])
        sheet_(A, K[::sg], 'smooth'); sheet_(A, N_[::-sg], 'smooth'); A.tube(K[0], .055, 6, 'grey'); [A.tube([(a+sg*.006, b, c) for a, b, c in q], .02, 5, 'grey') for q in K[1:-3]]
        fl = [(a, yr-.18, c) for a, b, c in N_[0]]; cap_(A, fl if sg > 0 else fl[::-1], 'deck'); A.lathe([(.7, 0), (.7, .1), (.45, .2), (.42, .5), (0, .5)], sg*(FW+1.1), yr-.17, zc, 'y', 26, 'grey'); LAMPS.append((sg*(FW+1.1), yr-.15, zc, sg))
        # the slatted mouth on the slope of her uptakes, the pipes and ladders up her side
        V = [(-2.34, 13.5), (-1.15, 13.5), (-.6, 11.85), (-2.34, 11.85)]; x = sg*(FW+.16); plate_(A, [(x, y, z) for z, y in V], 'black'); A.tube([(x, y, z) for z, y in V], .05, 6, 'grey', closed=True); [A.beam((sg*(FW+.19), y, -2.34), (sg*(FW+.19), y, lerp(-.6, -1.15, (y-11.85)/1.65)), .1, .06, 'grey') for y in [lerp(11.85, 13.5, k/9) for k in range(1, 9)]]
        A.rungs(sg*(FW+.08), 9.3, 18.2, 3.0, 'x+' if sg > 0 else 'x-', .42, .35, .13); A.rungs(sg*(FW+.02), GF+.2, 22.3, -2.2, 'x+' if sg > 0 else 'x-', .42, .35, .13); [A.tube([(sg*(FW-.35-.25*k), D1, FA+.35-.12*k), (sg*(FW-.35-.25*k), 22.3, FA+.45-.12*k)], .06, 6, 'grey') for k in range(4)]; A.box(1.5, .1, 1.0, sg*2.6, 15.6, FA-.35, .02, 'grey')
    A.box(2.6, 1.9, 1.0, 0, 9.8, FA-.6, .03, 'grey'); [A.box(2.9, .09, 1.25, 0, 10.1+.28*k, FA-.68, .02, 'grey') for k in range(3)]
    # the little mid house between her tower and the uptakes: railed roof, the row of bent vents along either side
    H = P('Waist_House'); out.append(H); H.crease = 28; h = full([(2.9, 6.0), (2.9, 10.44)]); H.prism(h, 13.0, 18.0, 'grey', bottom=False, top=False); deck_plate(H, h, 18.03, .07, 'deck'); H.prism(full([(2.9, 10.4), (2.9, 11.5)]), W3-.3, 16.67, 'grey')
    for sg in (1, -1):
        rail_(H, side([(.7, 6.08), (2.82, 6.08), (2.82, 10.36), (.7, 10.36)], sg), 18.03); H.tube([(sg*2.2, 18.0, 6.6), (sg*2.2, 18.95, 6.6), (sg*2.2, 19.1, 6.75), (sg*2.2, 19.1, 7.0)], .13, 10, 'grey')
        for k in range(6): z = 10.1-.78*k; H.lathe([(.13, 0), (.13, .95), (0, .95)], sg*3.12, 14.9, z, 'y', 12, 'smooth'); H.lathe([(.16, 0), (.17, .12), (.1, .24), (0, .27)], sg*3.12, 16.0, z, 'y', 12, 'grey')
        q = [(3.3, -.6), (6.85, -.6), (7.6, 1.0), (7.9, 4.0), (7.9, 11.5), (3.3, 11.5)]; H.prism(side(q, sg), D1-.02, 12.1, 'grey', bottom=False, top=False); q2 = [(3.3, -.3), (6.2, -.3), (6.7, 1.2), (6.9, 4.0), (6.9, 11.5), (3.3, 11.5)]; H.loft([[(sg*x, 12.1, z) for x, z in (q if sg > 0 else q[::-1])], [(sg*x, 13.35, z) for x, z in (q2 if sg > 0 else q2[::-1])]], 'deck'); footband(H, side(q, sg), D1, .14)
        door_(H, q[1], q[2], .5, D1, (sg,)); port_(H, sg*7.93, 11.0, 9.2, sg*pi/2); [H.box(1.2, .09, 1.7, sg*8.2, 10.5+.22*k, 1.9, .02, 'smooth') for k in range(5)]; H.push(T(sg*7.92, 0, 7.4) @ RY(sg*pi/2)); H.rungs(0, D1+.3, 12.0, 0, 'z+', .42, .35, .12); H.pop()
    # the walk from her tower over it to her funnel
    deck_plate(H, full([(.55, 10.3), (.55, 11.7)]), 18.46, .06, 'deck'); deck_plate(H, full([(.55, 4.1), (.55, 6.0)]), 18.46, .06, 'deck'); [rail_(H, side([(.5, a), (.5, b)], sg), 18.46, every=.8) for sg in (1, -1) for a, b in ((10.3, 11.7), (4.2, 6.0))]


# ---- her boats and cranes ------------------------------------------------------------------------------------------------------------------------------------------
def boats(out):
    B = P('Boats'); out.append(B); B.crease = 30
    for sg in (1, -1):
        # a cabin launch on a slatted stand over the second 15 cm, two pairs of pulling boats one in another beside her funnel
        B.push(T(sg*11.8, 9.95, 9.1) @ RY(sg*-.17)); motor_(B, 0, 0, 0, 10.6, 2.9, 1.7, cabin=True); B.pop()
        for z in (6.2, 9.4, 12.6): B.beam((sg*9.5, 9.75, z), (sg*13.2, 9.75, z), .16, .18, 'grey'); [B.rod((sg*x, D1, z), (sg*x, 9.7, z), .09, 7, 'grey') for x in (9.7, 11.0 if z > 12 or z < 7 else 10.0)]; B.box(.3, .4, .3, sg*(11.8-.17*(z-9.1)), 9.95, z, .03, 'grey')
        [B.beam((sg*x, 9.68, 5.6), (sg*x, 9.68, 13.4), .12, .14, 'grey') for x in (9.6, 13.1)]
        if sg < 0: motor_(B, -7.0, 13.72, 6.6, 10.0, 2.6, 1.5, cabin=True); motor_(B, -4.5, 13.95, 5.6, 7.3, 2.1, 1.2, cabin=True)                       # two launches to starboard, pulling boats to port
        for x, y, z, l, w in ((7.25, 13.72, 6.6, 10.4, 2.5), (7.2, 14.45, 7.05, 7.1, 1.95), (5.0, 13.95, 6.0, 9.6, 2.3), (4.75, 14.75, 7.0, 7.0, 1.8)) if sg > 0 else (): gig_(B, sg*x, y, z, l, w, 1.25 if l > 8 else 1.05)
        for z in (3.6, 9.4): B.box(4.4, .25, .28, sg*6.0, 13.62, z, .03, 'grey'); [B.box(.3, 1.4, .3, sg*x, 13.0, z, .03, 'grey') for x in (4.6, 7.3)]
        # the pulling boat on her planking before the second 15 cm, and two of her big motor boats in a stair on either side of her mainmast
        gig_(B, sg*14.5, on(14, 20)+.2, 21.0, 7.2, 2.1, 1.1, yaw=sg*-.22); [B.box(1.6, .2, .25, sg*(14.5-.22*(z-21.0)), on(14, z)+.1, z, .03, 'grey') for z in (19.0, 23.0)]
        for x, y, z in ((6.95, 13.72, -20.8), (2.15, 14.42, -19.1)): motor_(B, sg*x, y, z, 12.2, 2.95, 1.7)
        for z in (-17.9, -21.3, -24.4): B.beam((sg*.5, 14.1, z), (sg*3.6, 14.1, z), .2, .24, 'grey'); B.beam((sg*5.4, 13.62, z), (sg*8.3, 13.62, z), .18, .22, 'grey'); [B.rod((sg*x, 13.0, z), (sg*x, 14.1, z), .1, 8, 'grey') for x in (.7, 3.3)]; B.rod((sg*6.1, 11.8, z), (sg*8.0, 13.55, z), .07, 6, 'grey')


def cranes(out):
    """Her cranes as the pictures have them: a low bed, a bent frame stood up aft of it with the lines' drum at its head, the jib of two box girders housed forward along
    the dome of her flak director. The frame is kept a little lower and closer than it is drawn there, for the catapult's car to pass."""
    for sg, s in ((1, 'P'), (-1, 'S')):
        A = P(f'Crane_{s}'); out.append(A); A.crease = 30; foot, tip = Vector((sg*11.5, 10.55, -.5)), Vector((sg*9.17, 16.55, 21.2)); d = tip-foot; yaw = math.atan2(d.x, d.z)
        with A.at(T(sg*11.5, D1, -1.5) @ RY(yaw)):
            A.lathe([(1.35, 0), (1.35, .14), (1.2, .2), (1.2, .4), (0, .4)], ax='y', seg=40, mat='grey')
            for q in (-1, 1):
                A.add([(q*a, y, z) for a in (.95, 1.07) for y, z in ((.35, 1.5), (.35, -1.3), (1.1, -1.45), (1.9, -.9), (2.0, 1.25))], [(0, 1, 2, 3, 4)[::-q], (5, 6, 7, 8, 9)[::q]]+[(i, (i+1) % 5, 5+(i+1) % 5, 5+i)[::-q] for i in range(5)], 'smooth')
                B_ = [(q*lerp(1.0, .62, t), lerp(1.75, 4.35, t)+.25*math.sin(pi*t), lerp(1.0, -1.55, t)-.25*math.sin(pi*t)) for t in [i/9 for i in range(10)]]; A.tube(B_, 1, mat='smooth', sq=(.14, .26)); A.tube([(q*.98, 1.7, -1.1), (q*.66, 4.25, -1.6)], .05, 6, 'grey')
            A.beam((-.85, 3.0, -.1), (.85, 3.0, -.1), .14, .2, 'smooth'); A.cyl(.27, 1.6, 0, 4.4, -1.6, 'x', 24, .05, 'smooth'); [A.cyl(.3, .07, e, 4.4, -1.6, 'x', 22, .01, 'grey') for e in (-.72, .72)]; A.cyl(.5, 1.5, 0, .95, -.1, 'x', 24, .03, 'dark'); A.box(1.5, .5, .9, 0, .65, -1.9, .05, 'grey')
        u = Vector((d.z, 0, -d.x)).normalized(); m = d.cross(u).normalized(); at = lambda t, e: foot+d*t+u*e*lerp(.95, .28, t)
        for q in (-1, 1):
            R = []
            for t, h in ((0, .28), (.06, .55), (.5, .75), (.92, .45), (1, .32)): c = at(t, q); R.append([tuple(c+u*a+m*b) for a, b in ((-.13, -h/2), (.13, -h/2), (.13, h/2), (-.13, h/2))])
            A.loft(R, 'smooth')
        for t in (.16, .36, .56, .74): A.beam(tuple(at(t, -1)), tuple(at(t, 1)), .22, .32, 'smooth')
        p0, p1 = at(.78, 0)+m*.2, at(.97, 0)+m*.16; A.add([tuple(p0+u*a*.45+m*b) for a in (-1, 1) for b in (0, .05)]+[tuple(p1+u*a*.3+m*b) for a in (-1, 1) for b in (0, .05)], [(1, 3, 7, 5), (0, 4, 6, 2)], 'smooth')
        with A.at(T(*tip) @ RY(yaw)): A.cyl(.3, 1.1, 0, .05, .1, 'x', 24, .03, 'smooth'); [A.ring(.44, .05, e, .05, .1, 'x', 24, 6, 'white') for e in (-.55, .55)]; [A.beam((e, .05+.4*math.cos(t), .1+.4*math.sin(t)), (e, .05-.4*math.cos(t), .1-.4*math.sin(t)), .05, .06, 'white') for e in (-.55, .55) for t in (0, pi/3, 2*pi/3)]; A.rod((0, -.25, .1), (0, -.75, .1), .04, 6, 'grey'); A.lathe([(.1, .3), (.33, .0), (.33, -.3), (.12, -.55), (.1, -.95), (0, -.95)], 0, -1.0, .1, 'y', 18, 'smooth')
        h = Vector((sg*11.5, D1, -1.5)); rt = lambda e: h+u*e+Vector((0, 4.7, 0))-d.normalized()*1.6; [A.rod(tuple(rt(e)), tuple(tip+u*e*.6+Vector((0, .3, 0))), .016, 4, 'rail') for e in (-.55, -.3, .3, .55)]


# ---- her hangar, her after houses -----------------------------------------------------------------------------------------------------------------------------------
O1 = [(0, -47.7), (1.5, -47.7), (4.1, -47.5), (7.9, -44.1), (8.3, -38.9), (8.05, -34.7), (6.05, -30.9), (6.05, -25.3)]
O2 = [(0, -42.9), (2.4, -42.8), (4.5, -41.2), (4.95, -38.5), (4.85, -28.2)]
O3 = [(0, -40.95), (1.2, -40.9), (2.25, -39.2), (2.4, -36.8), (1.75, -35.2), (0, -34.95)]
def after_house(out):
    A = P('After_House'); out.append(A); A.crease = 26
    # the hangar: a broad low house, its front a little bowed, its roof sloped down to either wall
    fz = lambda x: -16.25-.95*(x/6.2)**2; X = [6.2, 5.55, 4.9, 3.3, 1.65, 0]; Y = {6.2: 12.0, 5.55: 12.72}; xs = X+[-x for x in X[:-1][::-1]]; ht = lambda x: Y.get(abs(x), 13.42)
    A.loft([[(x, ht(x), fz(x)) for x in xs], [(x, ht(x), -25.4) for x in xs]], 'grey', caps=False); rows = [[(x, D1-.02, fz(x)) for x in xs], [(x, ht(x), fz(x)) for x in xs]]; sheet_(A, rows, 'grey'); A.tube([(x, ht(x), fz(x)+.01) for x in xs], .04, 6, 'grey'); A.add([(x, v, -25.4) for x in xs for v in (D1, ht(x))], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(len(xs)-1)], 'grey')
    for i in range(5): x = lerp(-5.9, -3.2, i/4); A.rod((x, D1+.1, fz(x)+.05), (x, 12.9 if x > -5 else 12.3, fz(x)+.05), .035, 5, 'grey')
    for k in range(6): v = D1+.5+.65*k; A.tube([(x, v, fz(x)+.05) for x in (-5.9, -4.5, -3.2)], .03, 5, 'grey')
    for sg in (1, -1):
        w = sg*6.2; A.add([(w, v, z) for v, z in ((D1-.02, -17.2), (12.0, -17.2), (12.0, -25.4), (D1-.02, -25.4))], [(0, 1, 2, 3)[::sg]], 'grey'); A.tube([(w, 12.0, -17.2), (w, 12.0, -25.4)], .035, 6, 'grey'); [A.tube([(sg*6.2, 12.03, z), (sg*5.55, 12.75, z), (sg*4.9, 13.45, z)], .035, 5, 'grey') for z in (-19.4, -22.4)]; A.push(T(sg*6.22, 0, -20.4) @ RY(sg*pi/2)); [A.cyl(.03, .05, e, D1+.4+.4*k, 0, 'z', 6, 0, 'grey') for k in range(1, 8) for e in (-.2, .2)]; A.pop()
        A.cube(.04, .6, 4.4, sg*6.21, 11.5, -23.1, 'dark'); grille_(A, (6.2, -25.3), (6.2, -17.2), .13, 10.35, 1.7, 1.8, 9, (sg,)); A.box(.9, 1.3, 1.5, sg*6.75, D1+.65, -22.75, .03, 'grey')
        # the horn of a great vent before it, three rafts in a pile
        prof = [(0, -.75), (0, .75)]; C = [[(sg*a, y, -18.35+q) for q in (-.72, .72)] for a, y in ((6.2, D1), (6.95, D1), (7.0, 10.7), (7.25, 11.35), (7.6, 11.9), (7.35, 12.15), (6.9, 11.95), (6.45, 11.4), (6.2, 10.7))]; A.add([p_ for r in C for p_ in r], [(2*i, 2*i+1, 2*i+3, 2*i+2)[::sg] for i in range(len(C)-1)]+[tuple(2*i for i in range(len(C)))[::sg], tuple(2*i+1 for i in range(len(C)))[::-sg]], 'grey'); A.box(.06, .5, 1.25, sg*7.49, 12.0, -18.35, .01, 'dark', RZ(-sg*.9))
        for k in range(3): A.tube([(sg*(7.7+x), D1+.38+.55*k, -20.95+z) for x, z in rrect(-.72, -1.0, .72, 1.0, .45, 5)], .25, 12, 'canvas' if k < 0 else 'smooth', closed=True)
        A.tube([(sg*(7.7+x), D1+1.78, -20.95+z) for x, z in rrect(-.4, -.7, .4, .7, .2, 3)], .04, 6, 'yellow', closed=True)
    # the lower after house, its deck, the screens round her 3.7 cm on it
    o = full(O1); A.prism(o, D1-.02, E1-.04, 'grey', bottom=False, top=False); deck_plate(A, outset(o, .05, True), E1, .07, 'wood'); footband(A, o, D1, .14)
    for sg in (1, -1):
        rail_(A, side([(0, -47.6), (1.5, -47.6), (4.0, -47.4), (7.8, -44.0), (8.15, -40.2)], sg), E1); rail_(A, side([(7.3, -33.4), (6.0, -30.9), (6.0, -25.5)], sg), E1); b = [(6.9, -33.6), (8.3, -34.5), (8.65, -36.6), (8.5, -38.9), (7.0, -39.9)]; screen(A, side(b, sg), E1-.5, 12.45); deck_plate(A, side(b, sg), E1+.02, .5, 'wood')
        ports_(A, O1[3], O1[4], (.1, .24, .38), 10.3, (sg,)); ports_(A, O1[4], O1[5], (.35,), 10.3, (sg,)); door_(A, O1[5], O1[6], .5, D1, (sg,)); door_(A, O1[6], O1[7], .35, D1, (sg,)); A.push(T(sg*8.25, 0, 0)); buoy(A, 0, 10.2, -36.9, sg*pi/2); A.pop(); grille_(A, O1[2], O1[3], .45, 10.1, 3.4, 1.9, 9, (sg,)); A.stairs((sg*8.9, D1, -45.9), (sg*7.3, E1, -44.9), .65); chest(A, sg*8.9, D1, -43.6, 1.1, .7, .8, sg*pi/2, 'grey')
        reel_(A, sg*3.9, E1, -45.9, .4, .5, .95); reel_(A, sg*2.5, E1, -46.6, .15, .5, .95); [A.tube([(sg*(4.4+x), E1+.3+.5*k, -44.4+z) for x, z in rrect(-.95, -.55, .95, .55, .35, 5)], .23, 12, 'smooth', closed=True) for k in range(3)]; [A.box(.9, .75, .7, sg*x, E1+.38, z, .03, 'grey') for x, z in ((5.6, -40.6), (5.5, -42.2))]
        # the upper house: its wood deck bayed out aft for a fourfold 2 cm
        ports_(A, O2[3], O2[4], (.12, .34, .8), 13.0, (sg,)); ports_(A, O2[2], O2[3], (.5,), 13.0, (sg,)); grille_(A, O2[3], O2[4], .6, 12.9, 1.3, 1.6, 8, (sg,)); door_(A, O2[3], O2[4], .45, E1, (sg,)); rail_(A, side([(5.3, -39.4), (6.6, -40.2), (6.9, -41.7), (5.8, -43.2), (3.5, -43.7), (1.2, -43.6)], sg), E2); rail_(A, side([(4.85, -33.0), (4.85, -28.9)], sg), E2); A.stairs((sg*5.6, E1, -27.4), (sg*5.0, E2, -29.2), .6)
        # the bowed bulwark forward of the director's house, tiled inside it, and the slatted shelter behind
        b = ease([(1.6, -32.3), (4.3, -32.7), (5.3, -34.0), (5.35, -35.8), (4.6, -37.3)], .6); screen(A, side(b, sg), E2-.6, 14.95); deck_plate(A, side(b+[(1.6, -37.3)], sg), E2+.03, .5, 'lino'); A.box(1.5, .95, 2.15, sg*4.3, E2+.48, -38.5, .03, 'grey'); A.cube(1.52, .6, 1.95, sg*4.32, E2+.45, -38.5, 'dark'); sight(A, sg*4.2, E2+.05, -34.9, sg*1.3); sight(A, sg*2.9, E2+.05, -33.4, sg*.3); [A.box(.6, .6, .5, sg*3.9, E2+.3, z, .03, 'grey') for z in (-31.0, -30.2)]
    q = full(O2); A.prism(q, E1-.02, E2-.04, 'grey', bottom=False, top=False); footband(A, q, E1, .12); d2 = full([(0, -43.75), (3.5, -43.85), (5.9, -43.35), (7.0, -41.8), (6.7, -40.1), (5.3, -39.2), (5.0, -28.2)]); deck_plate(A, d2, E2, .08, 'wood')
    B = P('After_Director_House'); out.append(B); B.crease = 30; h = full([O3[0]]+smooth_(O3, 3)[1:-1]+[O3[-1]]); g = [(x*.965, -37.9+(z+37.9)*.975) for x, z in h]; B.loft([lay(h, E2-.02), lay(h, E3-.1), lay(g, E3)], 'smooth', caps=False); cap_(B, lay(g, E3)); footband(B, h, E2, .12); [door_(B, O3[2], O3[3], .5, E2, (sg,)) for sg in (1, -1)]; [B.box(.3, .25, .3, x, E3+.12, -40.1, .03, 'grey') for x in (-.9, .9)]; [B.box(.7, 1.1, .6, sg*1.9, E2+.55, -41.4, .03, 'grey') for sg in (1, -1)]
    cabin(out, 'Director_Aft', -36.6, E3-.02, 17.12, 19.05, fd=-1, half=4.7, dy=.1); M_ = P('After_Pole'); out.append(M_); z = -36.6; M_.lathe([(.24, 0), (.22, 1.2), (.16, 1.25), (0, 1.25)], 0, 19.0, z, 'y', 18, 'grey'); pole(M_, (0, 20.2, z), (0, 27.36, z-.05), table([(20, .15), (27, .08)]), 12); yd(M_, 25.7, z, 2.0, 1.1, 3); M_.tube([(.0, 19.6, z+.34), (.0, 25.6, z+.24)], .025, 5, 'grey'); M_.rungs(0, 20.4, 25.5, z+.17, 'z+', .3, .33, .12)


def mainmast(out):
    N = P('Mainmast'); out.append(N); N.crease = 30; z = MZ; pole(N, (0, 13.4, z), (0, 39.4, z), table([(13, .34), (30, .28), (39.4, .17)]), 26); N.tube([(0, 39.2, z), (0, 43.28, z+.15)], .05, 6, 'grey'); N.lathe([(.7, 0), (.7, .1), (.5, .2), (0, .2)], 0, 13.42, z, 'y', 30, 'grey'); N.tube([(0, 14, z-.5), (0, 36.0, z-.42)], .03, 5, 'grey'); [N.rungs(0, a, a+2, z-.3, 'z-', .4, .33, .14) for a in range(14, 34, 2)]
    # the crosstrees, and the great yard carried out abaft them on two arms under her gaff
    N.beam((-2.1, 35.5, z), (2.1, 35.5, z), .14, .2, 'grey'); [N.rod((q*2.0, 35.45, z), (q*.15, 34.9, z), .07, 6, 'grey') for q in (-1, 1)]; yd(N, 36.3, z, 2.1, .7, 2); zy = -24.5; yd(N, 39.45, zy, 6.2, 1.35, 7); N.beam((-4.4, 39.1, -22.2), (2.9, 39.1, -22.2), .08, .1, 'grey')
    for q in (-1, 1): N.tube([(q*2.05, 35.5, z), (q*2.4, 39.4, zy)], .075, 7, 'grey'); N.tube([(q*.1, 36.9, z), (q*2.0, 38.9, zy+.1)], .045, 6, 'grey')
    taper(N, [(0, 35.5, z-.1), (0, 41.81, -27.7)], [.09, .05]); N.rod((0, 39.6, z), (0, 39.5, zy), .03, 5, 'grey')
    # the wireless trunks abaft its foot: a tall one, and a stage of lower ones round it on posts
    N.prism(full([(.85, -22.15), (.85, -20.75)]), 15.9, 20.14, 'grey'); N.cube(1.55, .03, 1.25, 0, 20.15, -21.45, 'dark'); N.tube(lay(full([(.86, -22.16), (.86, -20.74)]), 18.5), .03, 5, 'strip', closed=True); deck_plate(N, full([(3.25, -24.85), (3.25, -21.7), (1.5, -20.75)]), 16.85, .1, 'deck')
    for sg in (1, -1): screen(N, side([(1.3, -24.85), (3.25, -24.85), (3.25, -21.7), (1.5, -20.75)], sg), 16.78, 18.1); N.prism(side([(.9, -24.4), (1.9, -24.4), (1.9, -22.9), (.9, -22.9)], sg), 16.9, 18.48, 'grey', bottom=False); [N.rod((sg*x, 13.4, zz), (sg*x, 16.8, zz), .1, 8, 'grey') for x, zz in ((3.1, -24.7), (3.1, -21.8))]; leaf(N, [(sg*a, 16.95, b) for a, b in ((3.3, -21.6), (3.9, -21.2), (3.9, -20.5), (2.9, -20.9))], 'smooth'); N.rod((sg*.5, 13.4, -19.6), (sg*.5, 19.3, -19.7), .16, 10, 'grey') if sg > 0 else None


def lamps_aft(out):
    "the broad oval house abreast her mainmast: a great lamp at either end of it, the tall column of her middle flak director through it"
    B = P('Lamp_House'); out.append(B); B.crease = 30; c = [(0, -28.95), (2.6, -28.95), (4.6, -28.5), (5.5, -27.4), (5.4, -26.1), (4.5, -25.3), (2.6, -25.1), (0, -25.1)]; o = full([c[0]]+smooth_(c, 3)[1:-1]+[c[-1]]); w = [(x*.94, -27+(z+27)*.9) for x, z in o]; B.prism(w, D1, LS-.3, 'grey', bottom=False, top=False); B.loft([lay(w, LS-.55), lay(o, LS-.1)], 'grey', caps=False); deck_plate(B, o, LS, .1, 'deck'); footband(B, w, E1, .14)
    for sg in (1, -1): rail_(B, side([(1.9, -28.85), (2.6, -28.85), (4.5, -28.4), (5.4, -27.3), (5.3, -26.2), (4.4, -25.4), (2.8, -25.2)], sg), LS, every=1.1); LAMPS.append((sg*4.15, LS+.02, -26.9, sg)); B.lathe([(.8, 0), (.8, .1), (.5, .2), (.45, .55), (0, .55)], sg*4.15, LS, -26.9, 'y', 28, 'grey'); port_(B, sg*5.1, 14.1, -27.1, sg*pi/2, .15); chest(B, sg*6.6, E1, -27.6, 1.9, .5, .7, sg*pi/2, 'grey')
    B.lathe([(1.36, LS), (1.22, 15.6), (1.22, 18.1), (1.4, 18.35)], 0, 0, -26.8, 'y', 48, 'smooth')


def ball(out, name, x, z, yc, r, a, foot=None):
    "a flak director in its ball: the sphere cut flat below over a turned lip, a slit either side with the eye of the rangefinder standing out of it"
    B = P(name); out.append(B); B.crease = 30
    with B.at(T(x, yc, z) @ RY(a)):
        B.lathe([(r*.72, -r*.6), (r*.87, -r*.52)]+[(r*math.cos(t), r*.98*math.sin(t)) for t in [lerp(-.5, pi/2, i/22) for i in range(22)]]+[(0, r*.98)], ax='y', seg=56, mat='smooth'); B.ring(r*.89, .03, 0, -r*.47, 0, 'y', 48, 5, 'grey'); B.lathe([(0, -r*.6), (r*.72, -r*.6)], ax='y', seg=40, mat='smooth')
        for q in (-1, 1):
            y, k = r*.45, r*.893; n = 8; S = [[(q*(math.sqrt(max(.01, r*r*.97-(y+h*(1-abs(e)**1.5))**2-(e*.95)**2))+d), y+h*(1-abs(e)**1.5), e*.95) for e in [lerp(-1, 1, i/n) for i in range(n+1)]] for h, d in ((.26, .012), (-.05, .012))]; sheet_(B, S[::q], 'dark'); [B.tube(s_, .025, 5, 'grey') for s_ in S]
            B.cyl(.19, .75, q*(k+.12), y+.08, 0, 'x', 20, .03, 'smooth'); B.cyl(.14, .03, q*(k+.5), y+.08, 0, 'x', 16, 0, 'glass')
        B.lathe([(.16, 0), (.16, .22), (.08, .26), (.08, .42), (0, .44)], 0, r*.95, -.35, 'y', 14, 'grey')
    return B


def domes(out):
    for sg, s in ((1, 'P'), (-1, 'S')):
        B = ball(out, f'HA_Director_{s}', sg*7.0, 15.98, 17.72, 1.86, sg*.35); B.lathe([(1.36, D1), (1.36, 16.0), (1.5, 16.5), (1.62, 16.75)], sg*7.0, 0, 15.98, 'y', 48, 'smooth')
        B.push(T(sg*7.0, 0, 15.98)); rail_(B, [(1.95*math.sin(t), 1.95*math.cos(t)) for t in [lerp(.35, 2.6, i/8) if sg > 0 else -lerp(.35, 2.6, i/8) for i in range(9)]], W3, every=.9); deck_plate(B, [(2.0*math.sin(t), 2.0*math.cos(t)) for t in [2*pi*i/20 for i in range(20)]], W3+.03, .1, 'deck'); B.pop()
    ball(out, 'HA_Director_M', 0, -26.8, 19.0, 1.88, .25); B = ball(out, 'HA_Director_A', 0, -46.1, 14.0, 1.84, .2); B.lathe([(1.35, E1), (1.35, 12.7), (1.5, 13.0)], 0, 0, -46.1, 'y', 48, 'smooth')


def rigging(out):
    w = P('Rigging'); out.append(w); z = MZ; zy = -24.5; fz = 7.95
    for q in (-1, 1):
        span(w, (q*7.2, 34.75, fz), (q*6.1, 39.45, zy), .7); span(w, (q*4.6, 34.75, fz), (q*3.8, 39.45, zy), .7); span(w, (q*3.0, 37.47, fz), (q*2.6, 39.45, zy), .7); w.rod((q*.25, 35.0, z), (q*3.0, rise_(-4.5), -4.5), .018, 4, 'rail'); w.rod((q*.25, 34.9, z), (q*3.9, GF+1.0, -8.2), .018, 4, 'rail'); w.rod((q*.25, 34.9, z), (q*4.6, E2+1, -30.0), .016, 4, 'rail'); w.rod((q*6.1, 39.4, zy), (q*1.95, 25.7, -36.6), .012, 4, 'rail')
        for t in (.3, .45, .6, .8): w.rod((q*6.2*t, 38.1, zy), (q*(1.2+2*t), 18.2, -23.4), .01, 3, 'rail')
        for t in (.35, .6, .9): w.rod((q*7.2*t, 33.6, fz), (q*(1.2+2.6*t), 22.8, 9.9), .01, 3, 'rail')
        w.rod((q*7.3, 33.6, fz), (q*4.9, 29.5, 10.9), .02, 4, 'rail'); w.rod((q*7.3, 34.7, fz), (q*8.3, 25.05, 20.3), .016, 4, 'rail'); w.rod((q*8.35, 25.0, 20.35), (q*5.0, 32.0, 14.3), .016, 4, 'rail'); w.rod((q*8.3, 23.95, 20.3), (q*7.9, W2+1, 29.0), .012, 4, 'rail')
    span(w, (0, 41.7, -27.6), (0, 27.2, -36.6), .4)
def rise_(z): return 26.6-(3.72-z)*.2385


# ---- her 38 cm turrets ----------------------------------------------------------------------------------------------------------------------------------------------
def repaint(ps, **k):
    for p in ps:
        for u, v in k.items():
            if u in p.mats: p.mats.append(v) if v not in p.mats else None; i, j = p.mats.index(u), p.mats.index(v); p.M[:] = [j if m == i else m for m in p.M]
def house38t(rf=True, tub=False):
    "her sister's turret with her own paint on it: dark slopes either side of its roof, dark guns, white canvas; on the second a round tub for a fourfold 2 cm"
    base = pale(house38(rf)); S = U.H38
    def made(b, g):
        t = base(b, g); repaint((b, g), canvas='white'); [b.mats.append('gun') if 'gun' not in b.mats else None]; d = b.mats.index('gun'); ok = [b.mats.index(m) for m in ('grey', 'smooth') if m in b.mats]
        for i, f in enumerate(b.F):                                                       # the broad plates of her slopes, and the ends of her rangefinder let into them
            if b.M[i] not in ok or len(f) > 6: continue
            v = [Vector(b.V[j]) for j in f]; c = sum(v, Vector())/len(v); ar = sum(((v[k]-v[0]).cross(v[k+1]-v[0]) for k in range(1, len(v)-1)), Vector()); n = ar.normalized() if ar.length else ar
            if ar.length > 1.2 and 1.9 < c.y < 3.6 and abs(c.x) > 2.9 and -7.6 < c.z < 5.6 and abs(n.y) < .93 and abs(n.x) > .25: b.M[i] = d
        g.mats.append('gun') if 'gun' not in g.mats else None; k = g.mats.index('gun'); wh = g.mats.index('white'); g.M[:] = [k if m != wh and min(g.V[i][2] for i in f) > 4.5 else m for m, f in zip(g.M, g.F)]
        if tub:
            y, z = 3.5, -1.5; b.lathe([(2.35, -.1), (2.35, .95), (2.3, .98), (2.25, .95), (2.25, .1)], 0, y, z, 'y', 52, 'grey'); b.lathe([(2.26, .1), (0, .1)], 0, y, z, 'y', 52, 'wood'); [b.cube(.05, 1.0, .08, 2.37*math.sin(t_), y+.42, z+2.37*math.cos(t_), 'grey', RY(t_)) for t_ in [2*pi*i/10 for i in range(10)]]
            for q in (-1, 1): b.box(1.0, .5, .5, q*3.0, 3.72, .6, .03, 'grey')
        return t
    return made
H15T = [(2.62, .1, 2.0, 1.95, .0), (2.5, .1, 2.05, 2.0, .12), (.35, .2, 2.45, 2.74, .45), (-1.4, .3, 2.5, 2.8, .45), (-3.35, .52, 1.95, 2.55, .35), (-4.05, .62, .95, 2.36, .22)]       # z, its foot, half its breadth, its roof, how round its shoulder
def house15t(rf=False):
    """Her 15 cm twin as her pictures have it: a flat upright face, a broad smooth body rounded over at the shoulder, its roof climbing to a knee and falling away aft,
    its foot rising aft over a drum; each gun in a white bag laced to a square port and up over the edge of the roof. rf: the middle one's rangefinder."""
    def made(b, g):
        ty, tz, L_ = 1.35, 1.2, 6.5; R = []; top = lambda z: table(sorted((s[0], s[3]) for s in H15T))(z)
        for z, yb, w, yr, r in H15T:
            r_ = max(r, .02); o = [(w*.985, yb), (w, yb+.25)]+[(w-r_+r_*math.cos(t), yr-r_*.82+r_*.82*math.sin(t)) for t in [pi/2*i/6 for i in range(7)]]; R.append([(x, y, z) for x, y in o]+[(-x, y, z) for x, y in o[::-1]])
        b.loft(R, 'grey'); b.lathe([(2.2, -.12), (2.2, .6), (0, .6)], ax='y', seg=14, mat='grey'); b.lathe([(0, -.12), (2.45, -.12), (2.45, -.04), (2.2, .0)], ax='y', seg=14, mat='dark')
        for q in (1, -1):
            x = q*.84; b.tube([(q*2.0, .12, 2.62), (q*1.98, 1.93, 2.62), (0, 1.95, 2.62)], .03, 5, 'grey')
            with b.at(T(q*1.66, 1.5, 2.63)): b.box(.36, .24, .05, 0, 0, 0, .05, 'dark'); b.box(.22, .1, .03, 0, 0, .025, .02, 'black')
            W = .46; sheet_(b, [[(x+e*W, y, z) for e in (1, -1)] for y, z in ((.72, 2.645), (1.97, 2.645), (2.03, 2.52), (2.33, 1.62))], 'white'); [b.tube([(x+e*W, y, z) for y, z in ((.72, 2.65), (1.97, 2.65), (2.04, 2.52), (2.34, 1.62))], .035, 6, 'white') for e in (1, -1)]; b.tube([(x-W, 2.35, 1.62), (x+W, 2.35, 1.62)], .035, 6, 'white')
            B_ = []
            for z, w, h0, h1, sq in ((2.6, .44, .56, .66, .0), (2.85, .42, .52, .62, .15), (3.25, .36, .42, .46, .5), (3.7, .27, .28, .28, .85), (3.95, .22, .22, .22, 1)):
                r_ = []
                for i in range(20): a = 2*pi*i/20; c, s = math.cos(a), math.sin(a); k = 1/max(abs(c), abs(s)); k = lerp(min(k, 1.3), 1, sq); r_.append((x+w*c*k, ty+(h1 if s > 0 else h0)*s*k, z))
                B_.append(r_)
            g.loft(B_, 'white'); g.lathe([(0, .2), (.22, .2), (.22, 1.3), (0, 1.3)], x, ty, tz, 'z', 20, 'smooth'); barrel(g, x, ty, tz, [(.2, 1.2), (.2, 3.1), (.17, 3.15), (.155, 4.4), (.135, 5.6), (.13, 6.1)], .0746, L_, 24)
        if rf:
            zc = -.9
            for q in (1, -1):
                R = [[(q*x, y, zc+z) for z, y in rrect(-e1, h0, e0, h1, r, 6)] for x, e0, e1, h0, h1, r in ((1.9, .8, .95, 1.25, 2.45, .2), (3.0, .8, .95, 1.25, 2.45, .2), (3.25, .72, .85, 1.32, 2.38, .25), (3.34, .5, .6, 1.55, 2.15, .25))]
                b.loft(R if q > 0 else [r[::-1] for r in R], 'grey'); b.box(.55, .6, .04, q*2.85, 1.85, zc+.81, .05, 'dark')
        b.box(.62, .5, .62, .6, top(-1.9)+.1, -1.9, .1, 'grey'); b.lathe([(.25, .2), (.25, .85), (0, .87)], .6, top(-1.9)+.1, -1.9, 'y', 18, 'dark'); b.push(T(0, .6, -4.0) @ RY(pi)); b.door(0, 0, 0, 'z+', .6, 1.4); b.pop()
        return ty, tz
    return made
