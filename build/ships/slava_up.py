"""Steel Currents: Naval Battles. What stands on the Slava's decks, traced off the owner's three pictures of her (1 Jan 2027); every place below was read through the
cameras solved for them. Flat clean plate in the pictures' own steps, and nothing hung on it that they do not show. Outlines run from aft up her port side. Metres."""
import nakhimov_up as nu
from nakhimov_up import loft, block, slab, bulwark, both, on, win, dr, drum_, grille, bitts, oct, whip, S2, lattice
from conde_up import *
from slava_lines import L, TOP, EDGE, MN, QD, ZA0, ZA1

LAMPS = []
def solid(p, V, G, mat):
    "a closed lump of plate, each face of it turned to look away from the middle"
    c = sum((Vector(v) for v in V), Vector())/len(V)
    for g in G: a = [Vector(V[i]) for i in g]; n = (a[1]-a[0]).cross(a[2]-a[1]); m = sum(a, Vector())/len(a); p.add([tuple(v) for v in (a if n.dot(m-c) > 0 else a[::-1])], [tuple(range(len(a)))], mat)
BOX = [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
ME = L.edge; MD = lambda x, z: L.deck(x, z)
FH, RD, BR = 12.2, 14.5, 19.5                                                            # the roofs of the fore house, of the house behind it, of her bridge
TUBES = [(x, 11.85, z) for z in (53.3, 41.8, 30.35, 18.85) for x in (8.6, 6.13)]; TILT = math.radians(16.2)          # the Vulcans' mouths and how they stand
DRUMS = [(2.95, z) for z in (-35.4, -38.95, -42.9, -46.85)]; PLATE = 6.88
CREAM = 'canvas'


def sid(s, q): return [(s*x, z) for x, z in (q if s > 0 else q[::-1])]
def hose(p, x, y, z, side): p.ring(.38, .075, x, y, z, side, 24, 8, 'red')
def dome(p, x, y, z, r, h, neck=.35, mat=CREAM):
    "a tall round-headed radome on a short neck"
    p.lathe([(r*.5, -neck), (r*.5, 0), (r*.96, 0), (r, .06), (r, .2), (r*.97, .22), (r*.97, h-r*.9)]+[(r*.97*math.cos(a), h-r*.9+r*.9*math.sin(a)) for a in [pi/2*i/10 for i in range(1, 10)]]+[(0, h)], x, y, z, 'y', 40, mat)
def ballx(p, x, y, z, s, r=.95, neck=.9):
    "a jammer's ball at the end of its arm, looking out to the side"
    p.lathe([(.26, -neck), (.26, 0), (r*.5, .02), (r*.86, .12), (r, .42), (r, .95), (r*.88, 1.25), (r*.55, 1.5), (0, 1.6)], s*(x-.7), y, z, 'x' if s > 0 else '-x', 30, CREAM); p.lathe([(.3, -neck), (.3, -.02), (.5, .0), (.5, .1), (0, .1)], s*(x-.72), y, z, 'x' if s > 0 else '-x', 20, 'grey')
def dishr(p, x, y, z, yaw, r=.95, up=.35):
    "a small cream dish on a stand"
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(.3, 0), (.3, .1), (.2, .16), (.2, .75), (.3, .8), (0, .82)], ax='y', seg=18, mat='grey')
        with p.at(T(0, 1.15, .1) @ RX(-up)): p.lathe([(0, 0), (r*.5, .07), (r*.85, .2), (r, .32), (r, .36), (r*.85, .25), (r*.5, .12), (0, .05)], ax='z', seg=28, mat=CREAM); p.rod((0, 0, .05), (0, 0, .75), .03, 6, 'grey'); p.box(.3, .3, .35, 0, 0, -.15, .05, 'grey')
def rafts(p, x, y, z, ax='z'):
    "a raft in its canister on two feet"
    p.lathe([(0, -.72), (.2, -.72), (.3, -.62), (.31, -.05), (.33, -.05), (.33, .05), (.31, .05), (.3, .62), (.2, .72), (0, .72)], x, y+.55, z, ax, 18, CREAM)
    for e in (-.4, .4): a, b = ((x, z+e) if ax == 'z' else (x+e, z)); p.cube(.3 if ax == 'z' else .06, .3, .06 if ax == 'z' else .3, a, y+.13, b, 'grey')


# ---- her foredeck ------------------------------------------------------------------------------------------------------------------------------------------------------
def foredeck(out):
    F = P('Forecastle'); F.crease = 32; out.append(F)
    q = [(6.15, 66.3), (4.55, 68.9), (1.9, 71.7), (-1.9, 71.7), (-4.55, 68.9), (-6.15, 66.3)]; h = [.05, .95, 1.1, 1.1, .95, .05]                             # the breakwater, its plates leaning forward
    V = []; [V.extend([(x, MN(z)-.05, z), (x*1.02, MN(z)+k, z+.35*k)]) for (x, z), k in zip(q, h)]; G = [(2*i, 2*i+2, 2*i+3, 2*i+1) for i in range(5)]
    F.add(V, G, 'grey'); F.add([(x, y, z-.06) for x, y, z in V], [g[::-1] for g in G], 'grey'); F.tube([V[2*i+1] for i in range(6)], .05, 7, 'grey')
    for (a, b, t) in [(i, i+1, t) for i in range(5) for t in (.2, .5, .8)]:
        x, z, k = lerp(q[a][0], q[b][0], t), lerp(q[a][1], q[b][1], t), lerp(h[a], h[b], t); v = MN(z); F.beam((x*.9, v, z-.55*k-.1), (x*1.01, v+k*.9, z+.28*k), .05, .09, 'grey')
    z0 = 62.5; v = MN(z0); F.lathe([(3.05, v-.1), (3.05, v+.3), (2.5, v+.34), (2.5, v+.38), (0, v+.38)], 0, 0, z0, 'y', 56, 'grey')                                 # the turret's foot, and the low ring about it
    F.lathe([(4.2, v-.25), (4.2, v+.62), (4.13, v+.62), (4.13, v-.25)], 0, 0, z0, 'y', 72, 'grey'); F.ring(4.165, .045, 0, v+.63, z0, 'y', 72, 6, 'grey'); [F.ring(4.16, .018, 0, v+.62+e, z0, 'y', 72, 4, 'rail') for e in (.28, .52)]
    for i in range(20): a = 2*pi*i/20; F.rod((4.16*math.sin(a), v+.6, z0+4.16*math.cos(a)), (4.16*math.sin(a), v+1.14, z0+4.16*math.cos(a)), .02, 5, 'rail')
    for s in S2:
        for z in (85.2, 78.3, 72.6, 56.4): x = s*(ME(z)-.62); F.push(T(x, MN(z), z) @ RY(s*math.atan2(ME(z-1)-ME(z+1), -2)+(pi if 0 else 0))); F.box(.7, .08, 1.9, 0, .04, 0, .02, 'grey'); [F.lathe([(.27, .06), (.27, .62), (.33, .66), (.33, .76), (0, .78)], 0, 0, e, 'y', 22, 'grey') for e in (-.55, .55)]; F.pop()
        for z in (87.9, 81.0, 68.9, 53.9+4.0): chock(F, s, z, MN(z))
        v = MN(75.0); x = 1.95; F.lathe([(.8, 0), (.8, .1), (.55, .18), (.46, .5), (.66, .64), (.66, .78), (.36, .9), (0, .92)], s*x, v, 73.6, 'y', 30, 'grey'); F.cable([(s*x, v+.17, 74.3), (s*1.9, MN(77)+.12, 77.0), (s*2.15, MN(81)+.12, 81.0), (s*2.35, MN(86)+.1, 85.7)], .085)
        F.box(.55, .42, 1.3, s*1.9, MN(76.4)+.24, 76.4, .14, 'grey'); F.box(1.1, .3, .4, s*1.92, MN(77.6)+.16, 77.9, .05, 'grey'); F.loft([[(s*2.35+a, MN(z)+b, z) for a, b in ((-.26*w, -.02), (.26*w, -.02), (.2*w, .14), (-.2*w, .14))] for z, w in ((84.9, .7), (85.4, 1), (87.0, 1), (87.6, .55))], 'grey', caps=True)
        F.cowl(s*4.2, MN(72.6), 72.7, 0) if hasattr(F, 'cowl') else F.box(.6, .7, .55, s*3.9, MN(72.3)+.34, 72.3, .16, 'grey')
        for x, z in ((4.6, 57.3), (5.3, 58.9), (6.9, 58.1), (6.2, 56.0)): F.box(.62, .07, .62, s*x, MN(z)+.03, z, .02, 'white')
        stanchions(F, [(s*(ME(z)-.12), MN(z), z) for z in [lerp(54.6, 91.2, i/21) for i in range(22)]], h=1.0, wires=2, every=1.9)
    F.tube([(0, MN(92), 91.9), (0, MN(92)+4.0, 92.5)], .05, 7, 'grey'); [F.rod((s*1.5, MN(88.4), 88.6), (0, MN(92)+1.9, 92.2), .035, 6, 'grey') for s in S2]; F.box(.3, .2, .2, 0, MN(92)+4.0, 92.5, .04, 'dark'); F.box(.6, .8, .7, 0, MN(91.6)+.35, 91.9, .2, 'grey')
def chock(F, s, z, v, w=1.5):
    x = s*(ME(z)-.1); a = s*math.atan2(ME(z-1)-ME(z+1), 2)*-1
    with F.at(T(x, v, z) @ RY(-a if 0 else a)): F.tube([(0, .02, -w/2), (0, .3, -w/2+.16), (0, .42, -w/2+.4), (0, .42, w/2-.4), (0, .3, w/2-.16), (0, .02, w/2)], .1, 9, 'white'); [F.lathe([(.09, .02), (.07, .2), (.09, .36)], 0, 0, e, 'y', 12, 'grey') for e in (-.24, .24)]; F.box(.3, .06, w, 0, .03, 0, .02, 'grey')


# ---- the house before her bridge ------------------------------------------------------------------------------------------------------------------------------------------
def fore(out):
    H = P('Fore_House'); H.crease = 30; out.append(H)
    A_ = [(3.35, 33.5), (3.4, 54.0), (3.25, 55.6), (1.1, 57.5)]; loft(H, [(x+(.1 if z > 50 else 0), z+(.2 if z > 56 else 0)) for x, z in A_], lambda x, z: MN(z)-.1, A_, FH, 'grey', 'deck')
    H.tube([(x*1.0, FH+.02, z) for x, z in mirror(A_)[:-1]], .07, 6, 'white')
    for s in S2:
        q = [(s*x, z) for x, z in A_]; on(H, q[2], q[3], .55, 10.0, drum_(.24), .05); on(H, q[2], q[3], .12, 10.0, drum_(.24), .05); H.door(s*3.45, MN(54)+.05, 54.3, 'x+' if s > 0 else 'x-', .9, 1.75); hose(H, s*1.9, 9.7, 57.15, 'z')
        for z, v in ((46.9, 11.4), (37.2, 11.25)): H.window(s*3.39, v, z, 'x+' if s > 0 else 'x-', .42, .6)
        for k in range(3): H.push(T(s*3.38, 11.3, 42.9-.75*k) @ RY(s*pi/2)); drum_(.17)(H); H.pop()
        H.tube([(s*3.3, FH+.5, z) for z in (34.6, 54.0)], .016, 4, 'rail'); [H.rod((s*3.3, FH, z), (s*3.3, FH+.5, z), .018, 5, 'rail') for z in [34.6+1.62*i for i in range(13)]]
        # the sloped shelves over the inner launchers
        for z0, z1 in ((52.9, 41.2), (41.0, 29.6)):
            V = [(s*3.2, 12.35 if z0 > 45 else 12.1, z0), (s*4.9, 12.35 if z0 > 45 else 12.1, z0-.9), (s*4.9, 9.05, z1), (s*3.2, 9.05, z1)]; W = [(x, y-.14, z) for x, y, z in V]; f = [(0, 1, 2, 3)]; r = [(3, 2, 1, 0)]; H.add(V, r if s > 0 else f, 'deck'); H.add(W, f if s > 0 else r, 'grey'); H.tube(V[:3], .05, 6, 'grey')
            solid(H, V+W, [(0, 1, 5, 4), (1, 2, 6, 5)], 'grey')
    # the long casing on its roof that carries the two close-in guns, one higher than the other
    R = [[(x, FH-.05, z) for x in (-w, w)]+[(x, y, z) for x in (w*.97, -w*.97)] for z, w, y in ((45.2, 1.75, 13.75), (49.2, 1.75, 13.75), (50.6, 1.75, 13.1), (54.3, 1.75, 12.95), (55.0, 1.1, 12.92))]; H.loft(R, 'grey', caps=True); H.tube([(1.7, FH+.05, 45.2), (1.75, FH+.05, 54.3), (1.1, FH+.05, 55.0), (-1.1, FH+.05, 55.0), (-1.75, FH+.05, 54.3), (-1.7, FH+.05, 45.2)], .05, 6, 'grey')
    for z, y in ((53.2, 12.95), (47.5, 13.75)): H.lathe([(1.12, y-.25), (1.12, y-.02), (1.0, y), (0, y)], 0, 0, z, 'y', 40, 'grey')
    H.box(.5, .7, .16, 1.78, 13.0, 46.2, .03, 'grey'); H.loft([[(x, FH-.03, z), (x, 13.9, z-.1), (x, 13.9, z-.22), (x, FH-.03, z-.35)] for x, z in ((1.25, 44.3), (2.35, 44.0))], 'grey', caps=True); H.loft([[(x, FH-.03, z), (x, 13.9, z-.1), (x, 13.9, z-.22), (x, FH-.03, z-.35)] for x, z in ((-2.35, 44.0), (-1.25, 44.3))], 'grey', caps=True)
    # the tall box between the rocket launchers, a screen each side of it
    block(H, [(.95, 39.6), (.95, 41.5)], FH-.02, 14.55, 'grey'); H.box(.5, .6, .06, .4, 13.4, 41.54, .02, 'dark'); [H.cube(.07, 2.2, 1.3, s*1.02, 13.9, 39.9, 'grey') for s in S2]; [H.cube(.9, 1.1, .07, s*.55, 14.9, 39.5, 'grey') for s in S2]
    # the gunnery radar on its pedestal before the bridge
    loft(H, [(1.25, 34.6), (1.25, 37.2)], FH-.02, [(1.05, 34.9), (1.05, 37.0)], 14.15, 'grey', None); loft(H, [(1.05, 34.9), (1.05, 37.0)], 14.15, [(1.55, 34.4), (1.55, 37.4)], 14.5, 'grey', None); slab(H, [(1.1, 34.1), (1.6, 34.6), (1.6, 37.3), (1.1, 37.8)], 14.62, .14); bulwark(H, mirror([(1.1, 34.1), (1.6, 34.6), (1.6, 37.3), (1.1, 37.8)]), 14.5, 14.78, True); H.door(1.18, FH+.1, 35.6, 'x+', .7, 1.5)
    pod(H, 0, 14.62, 35.9, .35)
    # the house behind, her side wall
    H2 = [(5.1, 11.4), (5.2, 17.4), (3.95, 25.6), (3.8, 27.8), (3.75, 32.6), (2.75, 34.1)]; loft(H, H2, lambda x, z: MN(z)-.1, H2, RD, 'grey', 'deck')
    for s in S2:
        for z in (33.0-.2, 30.1, 27.1, 24.1, 21.5): x = wall_x(H2, z); H.push(T(s*(x+.01), 14.05-.15, z) @ RY(s*(pi/2+ang(H2, z)))); win(.42, .62)(H); H.pop()
        for z in (31.9, 29.6, 24.9, 22.7, 20.6): x = wall_x(H2, z); H.push(T(s*(x+.01), 11.05, z) @ RY(s*(pi/2+ang(H2, z)))); win(.42, .62)(H); H.pop()
        stanchions(H, [(s*2.7, RD, 33.95), (s*3.65, RD, 32.5), (s*3.72, RD, 29.2)], h=1.0, wires=2, every=1.2)
        for z in (35.0, 31.2, 18.1): x = wall_x(H2, z) if z < 34 else 3.36; H.beam((s*(x+.015), MN(z), z), (s*(x+.015), RD if z < 34 else FH, z), .05, .03, 'dark')                                       # the few seams the pictures have
    H.rungs(wall_x(H2, 16.5)+.02, 14.5, 17.1, 16.5, 'x+'); H.rungs(-wall_x(H2, 16.5)-.02, 14.5, 17.1, 16.5, 'x-')
def wall_x(q, z):
    for (a, b), (c, d) in zip(q, q[1:]):
        if b <= z <= d and d > b: return lerp(a, c, (z-b)/(d-b))
def ang(q, z):
    for (a, b), (c, d) in zip(q, q[1:]):
        if b <= z <= d and d > b: return math.atan2(c-a, d-b)
def pod(p, x, y, z, way):
    "the gunnery radar: a cream drum head in a grey yoke, canted up"
    with p.at(T(x, y, z) @ RY(way)):
        p.lathe([(.95, 0), (.95, .12), (.8, .2), (.7, .35), (0, .35)], ax='y', seg=36, mat='grey'); p.box(1.0, 1.2, 1.1, 0, .9, -.35, .12, 'grey'); [p.side([(-.9, .3), (.3, .3), (.45, 1.5), (-.3, 1.75), (-.8, 1.4)], .14, s*.62, mat='grey') for s in S2]
        with p.at(T(0, 1.3, .35) @ RX(-.25)): p.lathe([(0, -.7), (.6, -.7), (.78, -.5), (.78, 0), (.86, .02), (.9, .1), (.9, .75), (.8, 1.0), (.5, 1.12), (0, 1.16)], ax='z', seg=36, mat=CREAM)


# ---- the eight pairs of launchers along her sides --------------------------------------------------------------------------------------------------------------------------
def tubes(out):
    M = P('Vulcan_Tubes'); M.crease = 34; out.append(M)
    for s in S2:
        for x, y, z in TUBES:
            with M.at(T(s*x, y, z) @ RX(-TILT)):
                M.lathe([(0, -12.5), (.9, -12.5), (1.0, -12.35), (1.0, -7.7), (1.05, -7.68), (1.05, -7.45), (1.0, -7.43), (1.0, -6.55), (1.05, -6.53), (1.05, -6.3), (1.0, -6.28), (1.0, -1.5), (1.06, -1.45), (1.08, -1.2), (1.08, -.12), (1.0, -.02)], ax='z', seg=44, mat='grey')
                for z_ in (-7.56, -6.42): M.ring(1.05, .03, 0, 0, z_, 'z', 44, 5, 'dark')
                for a in (.0, .55, -.55): M.push(RZ(a) @ T(0, 1.06, -.55)); M.box(.26, .16, .7, 0, .04, 0, .04, 'dark' if a else 'grey'); M.pop()
                for z_ in (-3.9, -10.6): M.push(RZ(-s*.95) @ T(0, 1.02, z_)); M.beam((0, 0, 0), (0, .3, 0), .1, .2, 'grey'); M.beam((-.0, .22, -.3), (0, .22, .3), .06, .06, 'grey'); M.pop()
                M.box(.16, .22, .5, 0, 1.08, -4.7, .03, 'dark'); M.cube(.05, .05, 6.2, 0, 1.03, -4.6, 'grey')
    C = P('Vulcan_Lids'); C.crease = 30; out.append(C)
    for s in S2:
        for x, y, z in TUBES:
            with C.at(T(s*x, y, z) @ RX(-TILT)): C.lathe([(1.02, -.1), (1.02, .0), (.9, .12), (.55, .2), (0, .22)], ax='z', seg=44, mat='grey'); C.lathe([(.36, .19), (.36, .25), (0, .27)], ax='z', seg=26, mat=CREAM); [C.box(.2, .12, .5, s_*.5, .97, -.08, .03, 'grey') for s_ in S2]
    G = P('Launcher_Frames'); G.crease = 30; out.append(G)
    for s in S2:
        for i, z in enumerate((53.3, 41.8, 30.35, 18.85)):
            X = lambda q: s*(ME(q)-.14); d = lambda q: MN(q)-.06; top = lambda q: lerp(8.15, 10.8, (q-(z-11.2))/10.8); th = -s*.34
            # one plate along her side: its after leg, the long arch, the foot of the next frame; cut as a strip of pieces so the arch is open
            def piece(pts): a = [(X(q), y, q) for q, y in pts]; n = len(a); V = a+[(x+th, y, q) for x, y, q in a]; f = [tuple(range(n)), tuple(range(2*n-1, n-1, -1))]+[(k, n+k, n+(k+1) % n, (k+1) % n) for k in range(n)]; G.add(V, [g[::-1] for g in f] if s > 0 else f, 'grey')
            a, b, c, e = z+.15, z-2.2, z-2.95, z-7.0; E_ = z-11.35
            piece([(b, d(b)), (a, d(a)), (a-.55, top(a-.55)), (c, top(c)), (c, 9.15)]); piece([(c, 9.15), (c, top(c)), (c-.45, top(c-.45)), (c-.45, 9.15)]); piece([(e, 8.15), (c-.45, 9.15), (c-.45, top(c-.45)), (e, top(e))]); piece([(e-.0, 8.15), (e, top(e)), (E_, top(E_)), (E_, 7.75), (E_+1.9, 7.75), (e-1.5, 7.6)])
            piece([(e-1.9, d(e-1.9)), (e-1.5, 7.6), (e-3.2, 7.75), (e-3.2, d(e-3.2))]); piece([(E_+.0, d(E_)), (E_+.55, d(E_)), (E_+.55, 7.75), (E_, 7.75)])
            G.tube([(X(q)+s*.01, top(q), q) for q in (a-.55, c, e, E_)], .06, 6, 'grey')
            # the bearers under each pair: a wall across at the mouths with the tubes' saddles in it, a lower one aft, legs inboard
            for zz, h in ((z-1.7, 11.85-1.7*math.tan(TILT)-.98), (z-9.6, 11.85-9.6*math.tan(TILT)-.98)):
                x0, x1 = 4.95, ME(zz)-.2; v = MN(zz)-.05; n = 18; P_ = [(lerp(x0, x1, k/n), 0) for k in range(n+1)]; yy = []
                for x, _ in P_: m = min(abs(x-8.6), abs(x-6.13)); yy.append(h+1.0-math.sqrt(max(0, 1-min(1, m)**2)) if m < .97 else h+.72)
                lo = v if zz < z-5 else h-.62
                for k in range(n): V = [(s*P_[k][0], lo, zz), (s*P_[k+1][0], lo, zz), (s*P_[k+1][0], yy[k+1], zz), (s*P_[k][0], yy[k], zz)]; W = [(x, y, q-.3) for x, y, q in V]; f = [(0, 1, 2, 3)]; r = [(3, 2, 1, 0)]; G.add(V, f if s > 0 else r, 'grey'); G.add(W, r if s > 0 else f, 'grey'); G.add([V[3], V[2], W[2], W[3]], r if s < 0 else f, 'grey'); G.add([V[0], V[1], W[1], W[0]], f if s < 0 else r, 'grey')
                if zz > z-5: [G.side([(zz+.5, v), (zz-.35, v), (zz-.35, h), (zz+.05, h)], .22, s*x, mat='grey') for x in (5.1, 7.35)]
            G.box(.5, .55, .12, s*8.0, 11.0, z-.0, .02, 'grey') if 0 else None
        for z in (43.6, 42.6, 32.2, 31.2, 20.8, 19.8): G.cube(.03, .3, .75, s*(ME(z)-.12), MN(z)+.28, z, 'black')
    for s in S2:
        for z in (22.2,): pass


# ---- her bridge, and the gallery round it ----------------------------------------------------------------------------------------------------------------------------------
def bridge(out):
    B = P('Bridge'); B.crease = 28; out.append(B)
    F0_ = [(3.9, 25.6), (3.78, 27.8), (2.6, 31.45)]; loft(B, [(5.1, 11.4), (5.2, 17.4)]+F0_, RD-.02, [(5.1, 11.4), (5.2, 17.4)]+F0_, 17.15, 'grey', None)
    lo = [(4.9, 25.9), (5.0, 26.6), (5.05, 29.7), (2.7, 31.85)]; sl = [(4.9, 25.9), (5.05, 26.6), (5.12, 30.0), (2.88, 32.45)]; hi = [(4.7, 25.9), (4.8, 26.6), (4.86, 29.85), (2.75, 32.15)]
    o = mirror(lo); B.add([(x, 17.12, z) for x, z in o], [tuple(range(len(o)))[::-1]], 'grey'); loft(B, lo, 17.12, sl, 19.1, 'grey', None); loft(B, sl, 19.1, hi, BR, 'white', None)
    U = [(5.15, 11.4), (5.3, 15.6), (4.45, 20.4), (4.4, 25.1), (4.7, 25.9)]; loft(B, U, 17.1, U, BR, 'grey', None); deck_plate(B, mirror([(5.15, 11.4), (5.3, 15.6), (4.45, 20.4), (4.4, 25.1)]+hi), BR+.01, .06)
    for s in S2:
        at = lambda y: [(s*lerp(a, c, (y-17.12)/1.98), lerp(b, d, (y-17.12)/1.98)) for (a, b), (c, d) in zip(lo, sl)]; q = at(18.72)
        for t in [(i+.5)/5 for i in range(5)]: on(B, q[2], q[3], t, 18.72, win(.5, .44), .0)
        for t in [(i+.45)/4.2 for i in range(4)]: on(B, q[1], q[2], t, 18.72, win(.52, .44), .0)
        for i in range(4): on(B, (q[3][0], q[3][1]), (0, q[3][1]), (i+.5)/4.2, 18.72, win(.5, .44), .0)
        w = [(s*x, z) for x, z in F0_]; on(B, w[1], w[2], .2, 16.3, win(.42, .5)); on(B, w[1], w[2], .72, 16.3, win(.42, .5)); B.door(s*1.0, RD+.05, 31.45, 'z+', .95, 1.9); B.window(s*2.1, 16.6, 31.46, 'z+', .4, .5)
        B.door(s*4.42, 17.35, 24.2, 'x+' if s > 0 else 'x-', .8, 1.7); hose(B, s*4.53, 18.75, 22.6, 'x'); B.rungs(s*4.7, 17.3, BR, 19.0, 'x+' if s > 0 else 'x-'); B.door(s*5.3, 17.35, 14.4, 'x+' if s > 0 else 'x-', .8, 1.7); B.window(s*5.25, 18.9, 13.0, 'x+' if s > 0 else 'x-', .55, .5); hose(B, s*5.42, 18.9, 15.7, 'x')
        for x, z in ((5.75, 18.2), (5.6, 11.9)): B.lathe([(0, -.2), (.3, -.2), (.42, -.05), (.44, .12), (.36, .22), (0, .25)], s*x, 18.9, z, 'x' if s > 0 else '-x', 26, CREAM)
        # the gallery along her side, its plate wall stepping out and in
        g = [(5.05, 27.0), (6.2, 27.0), (6.2, 24.9), (5.95, 24.3), (6.05, 17.9), (7.0, 17.7), (7.0, 13.9), (6.2, 13.4), (6.15, 11.3), (5.05, 11.3)]; q = [(s*x, z) for x, z in g]; slab(B, (q if s < 0 else q[::-1])+[], 17.2, .14, False); bulwark(B, q, 17.08, 18.3)
        for z in (25.5, 21.2, 15.6, 12.6): B.side([(z-.06, 17.05), (z+.06, 17.05), (z+.06, 16.3), (z-.06, 16.3)], .9, s*5.35, mat='grey') if 0 else B.cube(.28, .2, .5, s*(wall_x([(5.1, 11.4), (5.2, 17.4), (3.9, 25.6)], min(z, 25.5))+.1), 16.95, z, 'dark')
        # the low roof rails, lights and funnels on her bridge
        for a, b, c, d in ((1.5, 30.4, 3.0, 30.4), (1.5, 29.2, 2.9, 29.2), (1.35, 29.3, 1.35, 30.3)): B.tube([(s*a, BR+.2, b), (s*c, BR+.2, d)], .07, 6, 'white'); [B.rod((s*x, BR, z), (s*x, BR+.2, z), .03, 5, 'grey') for x, z in ((a, b), (c, d))]
        B.lathe([(.42, 0), (.38, .3), (.3, .34), (.28, .9), (0, .92)], s*3.7, BR, 27.6, 'y', 22, 'dark'); B.lathe([(.42, 0), (.42, .22), (.32, .28), (.3, .95), (.2, 1.05), (0, 1.06)], s*1.9, BR, 22.6, 'y', 22, 'grey')
        for x, z in ((4.7, 29.6), (2.6, 31.9), (4.62, 26.2), (4.25, 23.6), (4.3, 21.4)): whip(B, s*x, BR, z, 4.4, .6)
        B.lathe([(.16, 0), (.12, .1), (.1, .5)], s*1.1, BR, 32.0, 'y', 12, 'grey'); B.lathe([(0, 0), (.24, .05), (.24, .3), (0, .34)], s*1.1, BR+.62, 31.9, 'z', 16, 'dark')
    B.tube([(4.4, BR+.03, 24.6), (-4.4, BR+.03, 24.6)], .03, 4, 'grey')
    # the missile director on its post over her bridge: grey boxes side by side, a dish at the one end
    with B.at(T(0, BR, 26.3)):
        B.lathe([(.62, 0), (.56, .7), (.36, .9), (.3, 2.5), (.5, 2.6), (.5, 2.75), (0, 2.75)], ax='y', seg=26, mat='grey')
        with B.at(T(0, 3.3, 0) @ RY(.4) @ Matrix.Scale(.84, 4)): B.box(2.6, .8, 1.3, 0, 0, -.25, .05, 'grey'); [B.box(1.1, 1.05, 1.7, s*1.0, .1, .1, .07, 'grey') for s in S2]; B.lathe([(0, .0), (.45, .06), (.8, .24), (.92, .45), (.92, .5), (.8, .3), (.45, .12), (0, .06)], 0, .15, .95, 'z', 30, CREAM); B.rod((0, .15, 1.0), (0, .15, 1.9), .05, 8, 'grey'); B.box(1.9, .22, .7, 0, .72, -.2, .04, 'dark')


# ---- the tower mast and what it carries --------------------------------------------------------------------------------------------------------------------------------------
TLO = [(2.3, 11.5), (3.9, 13.0), (3.9, 19.75)]; THI = [(1.15, 12.9), (1.8, 13.35), (1.8, 16.75)]; TTP = [(.85, 13.3), (1.25, 13.55), (1.28, 16.2)]
def tower(out):
    M = P('Tower_Mast'); M.crease = 28; out.append(M); Y1, Y2 = 28.35, 29.95
    loft(M, TLO, BR-.03, THI, Y1, 'grey', None); loft(M, THI, Y1, TTP, Y2, 'grey', None)
    f = lambda y: [(lerp(a, c, (y-BR)/(Y1-BR)), lerp(b, d, (y-BR)/(Y1-BR))) for (a, b), (c, d) in zip(TLO, THI)]
    for s in S2: a, b = f(20.0)[2], f(28.3)[2]; M.beam((s*(a[0]-.06), 20.0, a[1]+.01), (s*(b[0]-.06), 28.3, b[1]+.01), .2, .07, 'dark')                                 # the dark strip down the corner of its front
    for s in S2:
        # the platforms down its side: the ball's, the director's, the small sight's
        for y, z0, z1, d in ((22.55, 13.6, 16.6, 1.75), (20.3, 12.7, 16.0, 2.5), (19.72, 16.4, 18.3, 1.2)):
            x = f(max(y, BR))[1][0]-.2; c = (z0+z1)/2; q = [(x, z1+.1), (x+d*.75, z1-.2), (x+d, c+.45), (x+d, c-.45), (x+d*.75, z0+.2), (x, z0-.1)]; q = [(s*a, b) for a, b in q]; slab(M, q if s < 0 else q[::-1], y, .13, False); M.tube([(a, y+.1, b) for a, b in q[1:5]], .05, 6, 'grey'); stanchions(M, [(a, y, b) for a, b in q[1:5]], h=.8, wires=2, every=1.0)
            V = [(s*x, y-.13, z1-.3), (s*x, y-.13, z0+.3), (s*(x+d*.8), y-.13, c), (s*(x+.25), y-.95, c)]; M.add(V, [(0, 1, 2), (0, 2, 3), (2, 1, 3), (1, 0, 3)], 'grey')
        M.lathe([(.25, 0), (.25, .35), (.44, .4), (.46, .85), (.7, 1.0)]+[(.73*math.cos(a), 1.5+.73*math.sin(a)) for a in [-.5+i*.25 for i in range(8)]]+[(0, 2.23)], s*4.35, 22.55, 15.1, 'y', 32, CREAM)
        M.lathe([(.85, 0), (.85, .1), (.72, .16), (.72, .85), (.55, .9), (.55, 1.1), (0, 1.1)], s*5.0, 20.3, 14.3, 'y', 32, 'grey'); M.box(.7, .6, .7, s*5.0, 21.65, 14.3, .08, 'grey'); M.lathe([(0, -1.15), (.26, -1.15), (.28, -.4), (.28, .4), (.26, 1.15), (0, 1.15)], s*5.0, 21.7, 14.3, 'z', 20, CREAM)
        M.lathe([(.35, 0), (.35, .5), (.2, .6), (0, .6)], s*4.75, 19.72, 17.3, 'y', 18, 'grey'); M.box(.5, .55, .6, s*4.75, 20.55, 17.3, .08, 'grey'); M.cyl(.2, .12, s*4.75, 20.55, 17.65, 'z', 16, .02, 'dark')
        # the arm out to the side: its cone with a cream cap, its dish
        a, b = (1.4, 27.1, 14.3), (6.5, 27.55, 11.6); M.loft([[(s*x+w*.45, y-h, z+w), (s*x+w*.45, y+h, z+w), (s*x-w*.45, y+h, z-w), (s*x-w*.45, y-h, z-w)] for (x, y, z), w, h in ((a, .8, .62), (b, .28, .3))], 'grey', caps=True); M.beam((s*6.5, 27.55, 11.6), (s*6.95, 27.55, 11.4), .2, .3, 'grey')
        x, y, z = lerp(a[0], b[0], .4), lerp(27.72, 27.85, .4), lerp(a[2], b[2], .4); M.lathe([(.52, 0), (.2, 1.9), (.34, 1.95), (.34, 2.05)], s*x, y-.1, z, 'y', 24, 'grey'); M.lathe([(.34, 0), (.36, .1), (.36, .75), (.28, 1.0), (0, 1.1)], s*x, y+1.95, z, 'y', 24, CREAM); dishr(M, s*lerp(a[0], b[0], .8), 27.75, lerp(a[2], b[2], .8), s*1.2, .55, .9)
        M.beam((s*.35, 25.3, 12.7), (s*.35, 29.2, 9.6), .18, .55, 'grey')
        for y, z in ((24.1, 13.0),): q = [(s*1.5, 14.6), (s*3.2, 13.9), (s*3.6, 12.9), (s*1.5, 12.2)]; slab(M, q if s < 0 else q[::-1], y, .1, False)
    a = [(.5, 23.9, 12.6), (.5, 24.5, 12.6), (0, 24.2, 9.6)]; [M.rod(p, q, .035, 5, 'grey') for s in S2 for p, q in (((s*a[0][0], 23.9, 12.6), a[2]), ((s*a[1][0], 24.5, 12.6), a[2]))]; [M.rod((s*.5*(1-t), lerp(23.9, 24.2, t), lerp(12.6, 9.6, t)), (s*.5*(1-t-.15), lerp(24.5, 24.2, t+.15), lerp(12.6, 9.6, t+.15)), .025, 4, 'grey') for s in S2 for t in (.1, .3, .5, .7)]
    # its front: three platforms one over another, the surface radar's box and mesh, ladders
    fz = lambda y: f(y)[2][1]
    for y, w, d in ((23.3, 1.3, 1.5), (26.3, 1.7, 1.9), (28.3, 1.2, 1.9)): z = fz(y); q = [(-w, z-.1), (-w, z+d*.7), (-w*.6, z+d), (w*.6, z+d), (w, z+d*.7), (w, z-.1)]; slab(M, q[::-1] if 1 else q, y, .13, False); stanchions(M, [(a, y, b) for a, b in q], h=.85, wires=2, every=1.1); [M.beam((s*w*.6, y-.1, z+d*.7), (s*w*.6, y-1.1, z+.2), .07, .1, 'grey') for s in S2]
    z = fz(25.4)+1.3; M.box(1.7, 1.15, 1.9, 0, 25.45, z-.1, .05, 'grey'); M.box(.8, 1.0, 1.0, 0, 26.0, z+1.3, .12, 'grey'); M.lathe([(.2, 0), (.2, 1.2), (.1, 1.25), (0, 1.25)], 0, 25.9, z+2.2, 'y', 16, 'dark')
    c = lambda u, v: ((u-.5)*4.4, 26.2+(v-.5)*3.0+((u-.5)**2)*-.6, z+2.9+.7*(2*v-1)**2+.35*(2*u-1)**2); mesh(M, c, 12, 8); [M.rod((s*.3, 26.0+e*.6, z+1.8), c(.5+s*.16, .5+e*.28), .035, 5, 'dark') for s in S2 for e in (-.5, .6)]; M.tube([(0, 27.6, z+3.5), (0, 28.0, z+3.8), (0, 28.0, z+5.2)], .04, 5, 'dark')
    dishr(M, 0, 28.3, fz(28.3)+1.2, .0, .8, .5); [M.rungs(s*.75, 20.0, 23.2, fz(21.6)+.02, 'z+') for s in (1,)]
    # the platform at its head, its deep beam aft, the lattice pole; the long radar's post and its two flat faces back to back
    o = [(.85, 7.9), (1.25, 8.4), (1.35, 13.0), (1.35, 16.4), (.75, 17.35)]; slab(M, o, 30.15, .14); loft(M, [(.45, 9.0), (.6, 13.6)], 29.0, [(.75, 8.3), (.75, 13.9)], 30.02, 'grey', None); M.add([(x, lerp(29.0, 29.0, 0), z) for x, z in mirror([(.45, 9.0), (.6, 13.6)])], [(3, 2, 1, 0)], 'grey')
    stanchions(M, [(x, 30.15, z) for x, z in mirror([(1.2, 8.6), (1.28, 13.0), (1.28, 16.4), (.7, 17.2)])], h=.9, wires=2, every=1.1)
    M.lathe([(.8, 30.15), (.5, 32.55), (.62, 32.6), (.62, 32.75), (.35, 32.8), (.35, 35.2), (0, 35.3)], 0, 0, 15.1, 'y', 30, 'grey')
    for z0, roll, lean, w, h, sg in ((16.35, .25, .11, 5.25, 2.78, 1), (14.1, .0, -.1, 5.3, 2.84, -1)):
        with M.at(T(0, 34.22, z0) @ RZ(roll) @ RX(lean)):
            M.box(w, h, .16, 0, 0, 0, .03, 'grey'); [M.cube(w*.98, .04, .05, 0, h*(i/8-.5)*.96, sg*.1, 'grey') for i in range(9)]; [M.cube(.05, h*.96, .06, w*(i/8-.5)*.98, 0, -sg*.11, 'dark') for i in range(9)]; [M.cube(w*.96, .06, .06, 0, h*e, -sg*.12, 'dark') for e in (-.3, .3)]
        M.beam((0, 34.2, 15.1), (0, 34.2, z0), .5, .4, 'dark')
    lat(M, 0, 9.5, 30.15, 32.0, .55, .5, 2); lat(M, 0, 9.5, 32.0, 37.9, .32, .2, 9); M.ring(.62, .02, 0, 37.2, 8.3, 'x', 28, 4, 'dark'); M.ring(.62, .02, 0, 37.2, 8.3, 'z', 28, 4, 'dark'); M.rod((0, 36.4, 8.3), (0, 38.0, 8.3), .02, 4, 'dark'); M.rod((-.8, 36.3, 8.5), (.8, 36.3, 8.5), .03, 5, 'grey'); M.rod((0, 36.3, 9.4), (0, 36.3, 7.9), .03, 5, 'grey')
    for s in S2: M.rod((s*.5, 30.1, 8.0), (s*.3, 30.4, 5.6), .025, 4, 'dark'); M.rod((s*.3, 29.6, 8.4), (s*.3, 28.75, 5.6), .025, 4, 'dark'); M.rod((s*.3, 30.9, 5.6), (s*.3, 28.4, 5.6), .025, 4, 'dark'); M.rod((s*.3, 30.9, 6.2), (s*.3, 28.5, 6.2), .025, 4, 'dark')
    back(M); dome(M, .7, 30.3, 12.0, .32, .8)
def back(M):
    "what hangs on the after wall of the tower: two railed stages and the cabinets on them"
    for y, z, w in ((20.6, 11.9, 2.0), (22.6, 12.2, 1.4)): slab(M, [(w, z-1.5), (w, z+.3)], y, .12); stanchions(M, [(w-.05, y, z+.1), (w-.05, y, z-1.4), (-w+.05, y, z-1.4), (-w+.05, y, z+.1)], h=.9, wires=2, every=1.0); M.box(.9, 1.1, .7, w*.45, y+.56, z-.2, .05, 'grey'); [M.beam((e*w*.7, y-.1, z-1.3), (e*w*.7, y-1.2, z), .08, .1, 'grey') for e in S2]
def mesh(p, c, n, m, r=.03, ring=True):
    "an open mesh reflector: its bars alone, as the pictures have it"
    for i in range(n+1): p.tube([c(i/n, j/m) for j in range(m+1)], r, 4, 'dark')
    for j in range(m+1): p.tube([c(i/n, j/m) for i in range(n+1)], r, 4, 'dark')
def lat(p, x, z, y0, y1, w0, w1, n):
    for s in S2:
        for e in S2: p.rod((x+s*w0, y0, z+e*w0), (x+s*w1, y1, z+e*w1), .035, 5, 'grey')
    for i in range(n+1):
        t = i/n; w = lerp(w0, w1, t); y = lerp(y0, y1, t); p.tube([(x+a*w, y, z+b*w) for a, b in ((1, 1), (1, -1), (-1, -1), (-1, 1))], .022, 4, 'grey', closed=True)
        if i < n: k = lerp(w0, w1, (i+1)/n); u = lerp(y0, y1, (i+1)/n); [p.rod((x+a*w, y, z+b*w), (x+c*k, u, z+d*k), .018, 4, 'grey') for a, b, c, d in ((1, 1, 1, -1), (1, -1, -1, -1), (-1, -1, -1, 1), (-1, 1, 1, 1))]


# ---- her waist: the big dome's platform, the pylon, the close-in guns' deck ---------------------------------------------------------------------------------------------------
MP = 8.85
def waist(out):
    W = P('Waist'); W.crease = 30; out.append(W)
    o = [(3.5, -10.6), (8.2, -10.5), (9.75, -9.3), (ME(-7.2)+.04, -7.2), (ME(-1)+.04, -1.0), (ME(3.95)+.02, 3.95), (5.1, 4.9)]; slab(W, [(3.5, 4.9)]+[] if 0 else o, MP, .2)
    for s in S2:
        # the sponson under the guns, rounded at its after end; the open bay before it
        y_ = lambda x, z: MN(z)-.25
        q = [(4.6, -.8), (4.6, -9.6)]+[(8.3+1.55*math.sin(a), -8.3-1.55*math.cos(a)) for a in [pi/2*i/6 for i in range(6)]]+[(ME(z)+.012, z) for z in (-7.2, -5, -3, -.8)]; q = [(s*x, z) for x, z in q]; loft(W, q if s < 0 else q[::-1], y_, q if s < 0 else q[::-1], MP-.18, 'grey', None, False)
        W.cube(.16, MP-MN(0)-.1, .35, s*9.85, (MP+MN(0))/2-.1, 1.0, 'grey'); [W.lathe([(.26, 0), (.26, .7), (.32, .74), (.32, .84), (0, .86)], s*9.1, MN(0), z, 'y', 20, 'grey') for z in (.4, -.5)]
        x0 = ME(3.8)-.14; W.loft([[(s*x0, MP-.2, z0), (s*(x0-.3), MP-.2, z0), (s*(x0-.3), y, z1), (s*x0, y, z1)] for z0, y, z1 in ((3.95, MP-.2, 3.95), (1.1, MP-.35, 1.1))], 'grey', caps=True) if 0 else None
        for z in (-1.95, -8.1): W.lathe([(1.15, MP-.1), (1.15, MP+.1), (1.0, MP+.14), (0, MP+.14)], s*8.85, 0, z, 'y', 40, 'grey')
        stanchions(W, [(s*x, MP, z) for x, z in ((5.4, 3.9), (8.2, 3.2), (7.4, .2), (7.4, -3.2), (7.7, -6.4))], h=.9, wires=2, every=1.3)
        for z in (2.2, .2, -1.8): [rafts(W, s*(4.95+.25*(1-k)), MP+k*.62, z, 'z') for k in (0, 1)]
        for k in (0, 1): rafts(W, s*6.3, MP+.62*k, -6.3, 'z')
        for x, z in ((8.0, 2.4), (8.1, -5.1)): whip(W, s*x, MP, z, 5.2, .5)
        # the pylon at her side with the small radar on its head
        lo = [(5.3, 3.9), (9.95, 3.9), (10.0, 7.9), (5.3, 7.9)]; lo = [(s*x, z) for x, z in lo]; hi = [(s*x, z) for x, z in ((6.3, 3.95), (9.3, 3.95), (9.35, 6.3), (6.3, 6.6))]; g = lambda q: q if s < 0 else q[::-1]; a = [(s*x, z) for x, z in ((8.9, 3.9), (ME(4)-.12, 3.9), (ME(8)-.12, 7.9), (8.9, 7.9))]
        b = [(s*x, z) for x, z in ((6.3, 3.9), (8.9, 3.9), (8.9, 7.2), (6.3, 7.4))]; loft(W, g(a), MN(6)-.1, g([(s*8.0, 3.95), (s*9.3, 3.95), (s*9.35, 6.35), (s*8.0, 6.5)]), 11.75, 'grey', None, False); loft(W, g(b), 9.6, g([(s*6.3, 3.95), (s*8.2, 3.95), (s*8.2, 6.4), (s*6.3, 6.6)]), 11.75, 'grey', None, False)
        V = [(s*x, y, z) for y in (9.6, 9.75) for x, z in ((6.3, 3.9), (8.95, 3.9), (8.95, 7.2), (6.3, 7.4))]; solid(W, V, BOX, 'grey'); W.beam((s*6.5, MN(5), 5.2), (s*6.5, 9.7, 5.2), .3, .6, 'grey')
        q = [(s*x, z) for x, z in ((5.9, 3.3), (9.3, 3.3), (9.75, 3.9), (9.75, 6.3), (9.1, 7.0), (5.9, 7.0))]; slab(W, g(q), 11.95, .2, False, 'grey'); bulwark(W, q, 11.85, 12.2, True); pod(W, s*8.4, 11.95, 5.2, .5*s+.3); W.lathe([(.28, 0), (.28, .5), (.16, .55), (.16, 1.2), (0, 1.22)], s*6.6, 11.95, 4.3, 'y', 16, 'grey')
        for k in range(1): hose(W, s*9.98, 11.0, 4.6, 'x')
        # the tall dome's platform standing out from the house on its waisted leg
        q = [(5.1, 12.7), (7.6, 12.3), (9.0, 12.9), (9.2, 14.2), (10.15, 14.8), (10.15, 17.3), (9.2, 18.1), (5.1, 18.25)]; q = [(s*x, z) for x, z in q]; slab(W, g(q), 12.95, .2, False, 'grey'); bulwark(W, [(s*10.15, 16.1)]+q[5:], 12.8, 14.0); stanchions(W, [(x, 12.95, z) for x, z in q[:5]]+[(s*10.15, 12.95, 16.1)], h=1.0, wires=2, every=1.2); dome(W, s*8.5, 13.4, 15.9, 1.05, 2.9); W.lathe([(.5, 12.9), (.45, 13.4)], s*8.5, 0, 15.9, 'y', 24, 'grey'); W.box(.06, .7, .9, s*10.2, 13.4, 16.6, .01, 'grey')
        c = [(10.3, 1.75), (10.9, 1.05), (11.5, .85), (12.1, .95), (12.6, 1.5), (12.8, 2.1)]; V = [[(s*a, y, 15.9+d*w) for a, d in ((9.9, 1), (9.9, -1), (9.4, -1), (9.4, 1))] for y, w in c]
        for a, b in zip(V, V[1:]): solid(W, a+b, BOX[2:], 'grey')
    # the house abaft the tower, its two roofs, the gallery tubs at its sides
    block(W, [(4.5, 1.2), (4.5, 5.7)], MP-.1, 12.3); block(W, [(4.9, -4.6), (4.9, 1.2)], MP-.1, 15.0); block(W, [(2.4, 5.7), (2.4, 11.5)], MN(8)-.1, 10.6)
    loft(W, [(2.9, 7.0), (2.9, 11.3)], 10.5, [(2.9, 7.0), (2.9, 11.3)], 11.1, 'grey', 'grey'); [W.box(.9, .7, .7, s*2.4, 11.4, 10.6, .05, 'grey') for s in S2]; stanchions(W, [(2.75, 11.1, 10.0), (2.75, 11.1, 7.1), (-2.75, 11.1, 7.1), (-2.75, 11.1, 10.0)], h=.9, wires=2, every=1.3)
    for s in S2:
        q = [(4.5, 2.9), (5.5, 2.5), (6.15, 1.3), (6.1, -.1), (5.6, -.9), (4.9, -.9)]; q = [(s*x, z) for x, z in q]; slab(W, q if s < 0 else q[::-1], 12.0, .14, False); bulwark(W, q, 11.9, 13.0); rafts(W, s*4.0, 12.3, 3.4, 'z'); rafts(W, s*3.2, 12.3, 3.4, 'z')
        W.rungs(s*4.5, MP, 12.2, 3.6, 'x+' if s > 0 else 'x-'); W.door(s*4.9, MP+.05, -2.8, 'x+' if s > 0 else 'x-', .7, 1.7)
        for z, y in ((-1.3, 12.0), (-2.4, 12.2)): W.push(T(s*4.91, y, z) @ RY(s*pi/2)); drum_(.28)(W); W.pop()


# ---- the second mast with its great mesh aerials and the jammers' balls down its sides -----------------------------------------------------------------------------------------
def mast2(out):
    M = P('Second_Mast'); M.crease = 28; out.append(M); Y0, Y1 = MP-.1, 18.85; lo = [(3.95, -9.55), (3.95, .2)]; hi = [(2.05, -8.6), (2.05, -5.4)]
    f = lambda y: lerp(3.95, 2.05, (y-Y0)/(Y1-Y0)); af = lambda y: -9.55 if y < 17.0 else lerp(-9.55, -8.6, (y-17)/(Y1-17)); fr = lambda y: lerp(.2, -5.4, (y-Y0)/(Y1-Y0)); Ys = [Y0, 17.0, Y1]; V = [(x, y, z) for y in Ys for x, z in ((-f(y), af(y)), (-f(y), fr(y)), (f(y), fr(y)), (f(y), af(y)))]
    M.add(V, [(4*i+k, 4*i+(k+1) % 4, 4*i+4+(k+1) % 4, 4*i+4+k) for i in (0, 1) for k in range(4)][::1] if 0 else [(4*i+4+k, 4*i+4+(k+1) % 4, 4*i+(k+1) % 4, 4*i+k) for i in (0, 1) for k in range(4)], 'grey'); slab(M, [(2.15, -8.7), (2.15, -5.3)], Y1+.06, .14)
    M.loft([[(x*w, y, z) for x, z in ((-1, -7.5-d), (-1, -7.5+d), (1, -7.5+d), (1, -7.5-d))][::-1] for y, w, d in ((Y1, .85, .95), (25.25, .5, .62))], 'grey', caps=True); M.lathe([(1.15, 25.25), (1.15, 25.42), (0, 25.45)], 0, 0, -7.4, 'y', 30, 'grey')
    M.lathe([(.36, 25.4), (.36, 26.9), (.3, 27.2), (0, 27.3)], 0, 0, -7.5, 'y', 22, 'dark'); M.box(3.6, .5, .5, 0, 18.3, -6.1, .05, 'grey') if 0 else None
    M.rungs(.0, 14.8, 18.7, -2.6, 'z+') if 0 else None; n = Vector((0, 1, .55)).normalized()
    for k in range(16): y = 15.2+k*.23; z = fr(y)+.05; M.rod((-.3, y, z), (.3, y, z), .025, 4, 'rail')
    for e in (-.3, .3): M.rod((e, 15.1, fr(15.1)+.05), (e, 18.7, fr(18.7)+.05), .03, 4, 'rail')
    M.box(.5, .5, .1, 1.1, 17.0, fr(17.0)+.02, .03, 'dark')
    # the big mesh looking aft, the small one forward of the post, the feed arms of tube round them
    def refl(z0, w, h, y0, yaw, ben, cut):
        R_ = Matrix.Rotation(yaw, 4, 'Y')
        def c(u, v):
            a, b = 2*u-1, 2*v-1; k = 1-cut*max(0, abs(a)-.45)/.55; q = R_ @ Vector((a*w, b*h*k, ben*(a*a*.9+b*b*.55))); return (q.x, y0+q.y, z0+q.z)
        return c
    mesh(M, refl(-9.4, 3.7, 3.35, 25.3, pi+.28, 1.15, .62), 12, 8, .035); mesh(M, refl(-4.4, 3.2, 2.0, 23.9, .28, 1.0, .55), 10, 6, .032)
    M.tube([(.0, 27.1, -7.5), (.0, 28.6, -7.2), (.05, 28.95, -7.5), (.1, 29.25, -9.8), (.2, 22.4, -12.1)], .11, 8, 'dark'); M.tube([(0, 26.7, -7.4), (0, 26.7, -5.2), (0, 26.6, -5.0), (0, 22.9, -4.8), (0, 22.7, -2.6), (0, 22.9, -1.9), (0, 23.5, -1.7), (0, 23.8, -2.1)], .1, 8, 'dark')
    for y, z in ((28.3, -8.2), (23.0, -10.6), (25.4, -8.7)): M.rod((0, 26.2, -7.6), (0, y, z), .05, 5, 'dark')
    [M.rod((s*.3, 25.4, -7.0), (s*1.1, 23.9+e, -4.5), .045, 5, 'dark') for s in S2 for e in (-.8, .8)]
    for s in S2:
        for x, y in ((4.1, 19.35), (4.75, 17.0), (6.2, 13.35), (6.35, 11.35)): ballx(M, x, y, -6.35, s, .88, max(1.0, x-.7-f(min(y, Y1))+.2))
        M.box(1.7, .7, 1.1, s*1.4, 19.35, -6.35, .08, 'grey'); [M.side([(z-.55, y0), (z+.55, y0), (z+.45, y0+.8), (z-.45, y0+.8)], .5, s*(f(17)+.25), mat='grey') for z, y0 in ((-6.35, 16.5),)]
        for z in (-4.9, -8.0): x = f(9.5)+.02; y_ = [(f(y)+.03, y) for y in (9.0, 18.2)]; [M.rod((s*a, y, z+e), (s*b, v, z+e), .03, 4, 'rail') for (a, y), (b, v) in [y_] for e in (-.22, .22)]; [M.rod((s*(f(y)+.03), y, z-.22), (s*(f(y)+.03), y, z+.22), .022, 4, 'rail') for y in [9.2+.34*i for i in range(27)]]
        for y in (11.3, 13.3, 17.2): [M.box(.5, .4, .5, s*(f(y)+.2), y-.1, -6.35+e, .05, 'grey') for e in (-1.5, 1.5)]
        # the two sheltered stages abreast it, each a cone-sided screen on a stage
        for z, x in ((-2.5, 5.6), (-9.1, 5.8)):
            q = [(3.2, z-1.15), (x+.9, z-.9), (x+1.0, z+.9), (3.2, z+1.1)]; q = [(s*a, b) for a, b in q]; slab(M, q if s > 0 and 0 else (q[::-1] if s < 0 else q), 14.2, .13, False, 'grey'); M.tube([(a, 14.25, b) for a, b in q[1:3]], .05, 6, 'grey')
            M.loft([[(s*(x+a*w), y, z+b*w*1.1) for a, b in [(math.cos(t), math.sin(t)) for t in [2*pi*i/20 for i in range(20)]]][::1 if s < 0 else -1] for y, w in ((14.2, .78), (15.9, .55), (16.15, .4))], 'grey', caps=True); M.beam((s*(x-.2), 14.1, z), (s*(3.3), 12.5, z), .12, .25, 'grey')
    # the radar's twin drums at the head of its front
    for s in S2: pass


# ---- her two stacks, side by side ----------------------------------------------------------------------------------------------------------------------------------------------
def stacks(out):
    K = P('Stacks'); K.crease = 30; out.append(K); AN = [(6.2, -17.2), (6.2, -9.7)]
    block(K, AN, MN(-12)-.1, 14.2, 'grey'); slab(K, [(6.5, -17.4), (6.5, -9.5)], 14.28, .16, True, 'grey')
    for s in S2:
        o = lambda w, zf, za, c, x0=.95: [(s*x, z) for x, z in ((x0, za), (x0+w-c, za), (x0+w, za+c), (x0+w, zf-c*1.15), (x0+w-c*1.2, zf), (x0, zf))]; g = lambda q: q[::-1] if s < 0 else q
        fl = lambda q: q if s > 0 else q[::-1]; A = lambda *a: fl([(s*abs(x), z) for x, z in [(abs(u), v) for u, v in o(*a)]])
        loft(K, A(4.42, -13.2, -24.4, .5), MN(-20)-.1, A(4.35, -13.2, -24.3, .7), 9.9, 'grey', None, False); loft(K, A(4.35, -13.2, -24.3, .7), 9.9, A(4.2, -13.35, -23.75, .75), 16.45, 'grey', None, False); loft(K, A(4.2, -13.35, -23.75, .75), 16.45, A(4.15, -13.4, -23.65, .8), 17.3, 'grey', None, False); q = A(4.2, -13.35, -23.75, .75); K.tube([(x*1.002, 16.05, z) for x, z in q], .03, 4, 'dark', closed=True)
        loft(K, A(4.15, -13.4, -23.65, .8), 17.3, A(3.55, -13.95, -23.1, .6, 1.25), 17.85, 'black', None, False); q = A(3.55, -13.95, -23.1, .6, 1.25); K.add([(x, 17.7, z) for x, z in q], [tuple(range(len(q)))], 'black')
        side = 'x+' if s > 0 else 'x-'; X = s*6.21
        with K.at(T(X, 0, 0) @ RY(s*pi/2)):                                                    # z runs to her stern on this face: local x = -z to port
            u = lambda z: -s*z
            K.cube(3.0, 2.9, .05, u(-11.4), 12.1, .02, 'dark'); [K.cube(3.0, .05, .08, u(-11.4), 10.8+.32*i, .05, 'dark') for i in range(9)]; [K.cube(.12, 3.1, .14, u(-11.4)+e, 12.1, .06, 'grey') for e in (-1.55, 1.55)]; [K.cube(3.2, .12, .14, u(-11.4), 12.1+e, .06, 'grey') for e in (-1.5, 1.5)]; K.cube(3.0, 2.7, .05, u(-11.4), 8.5, .02, 'dark')
            [K.box(w, h, .07, u(z), y, .03, .05, 'dark') for z, w, y, h in ((-14.0, .75, 12.5, 1.5), (-15.9, 1.35, 12.5, 1.7), (-14.0, .75, 10.0, 1.2), (-15.9, 1.35, 10.0, 1.7))]; [K.box(1.16, .6, .07, u(-18.0-1.33*i), 10.1, -.84, .05, 'dark') for i in range(5)]; [K.box(1.16, 1.6, .07, u(-18.0-1.33*i), 8.45, -.84, .05, 'dark') for i in range(5)]
            K.cube(7.0, .1, .8, u(-20.8), 7.45, -.5, 'grey'); [K.cube(1.7, .07, .3, u(-13.6), 11.0+e, .12, 'grey') for e in (0, .35)]
        stanchions(K, [(s*6.4, 14.28, -10.9), (s*6.4, 14.28, -14.1)], h=.95, wires=2, every=1.3)
        # the boat in her chocks, the two davits over her
        boat(K, s*8.75, 7.35, -18.4, s)
        for z in (-14.3, -22.7): K.tube([(s*6.2, 9.1, z), (s*7.0, 9.2, z), (s*7.05, 11.0, z), (s*7.3, 11.6, z), (s*8.6, 11.75, z)], .13, 8, 'grey'); K.box(.35, .5, .35, s*8.6, 11.45, z, .06, 'grey'); [K.rod((s*8.6, 11.3, z), (s*(8.6+e), 9.2, z+d), .02, 4, 'rail') for e in (-.6, .7) for d in (-1.2, 1.2)]; K.rod((s*8.6, 11.3, z), (s*8.6, 10.2, z), .05, 6, 'grey')
        for z in (-14.7, -18.3, -21.8): K.side([(z-.15, MN(z)-.05), (z+.15, MN(z)-.05), (z+.15, 7.62), (z-.15, 7.62)], 1.5, s*8.75, mat='grey'); K.cube(.3, .55, .3, s*9.5, 7.75, z, 'grey')
        for z in (-10.9+.0, -12.2): rafts(K, s*8.4, MN(z), z-.2, 'z')
def boat(p, x, y, z, s, L_=11.6, B_=2.55, H_=1.35):
    "an open pulling boat with a square stern, planked, her thwarts in"
    R = []; n = 24; m = 7
    for i in range(n+1):
        t = i/n; u = 2*t-1; b = B_/2*((1-max(0, u)**2.6)**.8*(1-.3*max(0, -u)**2)); k = .55*max(0, u)**4+.14*max(0, -u)**2; h = H_+.42*max(0, u)**2+.12*max(0, -u)**2; zz = u*L_/2
        R.append([(a*max(.03, b)*math.sin(pi/2*min(1, 1.08*v))**.72 if v else 0, k+(h-k)*v**1.5, zz+(.35*v if u > .9 else 0)) for a, v in [(-1, j/m) for j in range(m, 0, -1)]+[(0, 0)]+[(1, j/m) for j in range(1, m+1)]])
    w = 2*m+1; V = [q for r in R for q in r]; F_ = [(i*w+j, i*w+j+1, (i+1)*w+j+1, (i+1)*w+j) for i in range(n) for j in range(w-1)]
    with p.at(T(x, y, z)):
        p.add(V, [f[::-1] for f in F_], 'wood'); p.add([(a*.94, b+.05, c*.985) for a, b, c in V], F_, 'wood'); p.add(R[0], [tuple(range(w))], 'wood'); p.add([(a*.94, b+.05, c+.1) for a, b, c in R[0]], [tuple(range(w))[::-1]], 'wood')
        for a in (0, -1): p.tube([r[a] for r in R], .07, 6, 'wood')
        p.tube([R[0][0], R[0][-1]], .07, 6, 'wood'); p.tube([R[-1][0], R[-1][-1]], .07, 6, 'wood')
        for t in (.06, .25, .42, .6, .78): r = R[round(t*n)]; p.cube(abs(r[-1][0])*1.9, .07, .42, 0, r[-1][1]-.28, r[-1][2], 'wood')
        for j in range(2, m): p.tube([(r[m+j][0]*1.012, r[m+j][1], r[m+j][2]) for r in R[1:-1]], .022, 4, 'wood'); p.tube([(r[m-j][0]*1.012, r[m-j][1], r[m-j][2]) for r in R[1:-1]], .022, 4, 'wood')


# ---- the crane and its house ---------------------------------------------------------------------------------------------------------------------------------------------------
def crane(out):
    C = P('Crane'); C.crease = 30; out.append(C); Y = 9.3
    o = [(-6.2, -24.4), (-6.2, -28.0), (-5.45, -31.6), (-2.95, -32.75), (5.5, -30.0), (5.5, -28.3), (6.2, -27.4), (6.2, -24.4)]; loft(C, [(x*(1 if abs(z) < 28 else .97), z) for x, z in o], MN(-28)-.1, o, Y, 'grey', 'grey', False)
    a, b = (5.45, -29.9), (-2.95, -32.75); [on(C, a, b, t, MN(-30)+.1, dr, .1) for t in (.34, .6)]; on(C, a, b, .1, 8.2, lambda p: p.ring(.42, .08, 0, 0, .08, 'z', 24, 8, 'red'), .1); on(C, a, b, .84, 8.2, lambda p: p.ring(.42, .08, 0, 0, .08, 'z', 24, 8, 'red'), .1)
    stanchions(C, [(6.1, Y, -24.8), (6.1, Y, -27.7), (5.35, Y, -29.7)], h=.95, wires=2, every=1.3); stanchions(C, [(-6.1, Y, -24.8), (-6.1, Y, -28.0), (-5.35, Y, -31.5)], h=.95, wires=2, every=1.3); stanchions(C, [(-5.2, Y, -31.6), (-3.0, Y, -32.55), (-1.4, Y, -32.0)], h=.95, wires=2, every=1.3); C.rungs(5.75, MN(-29), Y, -29.1, 'x+')
    # its foot a pyramid, the turning head, the jib laid forward between the stacks, the gallows over it
    loft(C, [(1.9, -30.4), (1.9, -26.6)], Y-.02, [(1.15, -29.5), (1.15, -27.3)], 10.75, 'grey', 'grey'); C.lathe([(1.25, 10.7), (1.25, 10.95), (1.05, 11.0), (0, 11.0)], 0, 0, -28.5, 'y', 40, 'grey'); C.box(2.7, .22, 3.3, 0, 11.1, -28.9, .05, 'grey')
    J = lambda s, t, d=0: (s*lerp(.8, .55, t), lerp(11.45, 15.6, t)+d, lerp(-29.4, -17.8, t))
    for s in S2: C.beam(J(s, 0), J(s, 1), .2, .42, 'grey'); C.beam(J(s, .0), J(s, .0, -.5), .3, .3, 'grey')
    for i in range(7): t = i/6; C.beam(J(1, t), J(-1, t), .12, .16, 'grey'); C.rod(J(1, t), J(-1, min(1, t+1/6)), .05, 5, 'grey') if i < 6 else None
    for s in S2: C.tube([(s*1.0, 11.2, -28.1), (s*.95, 14.0, -29.9), (s*.75, 15.7, -30.9)], .11, 7, 'grey'); C.tube([(s*1.0, 11.2, -30.3), (s*.85, 15.7, -31.0)], .1, 7, 'grey'); C.rod((s*.98, 13.2, -29.4), (s*.95, 13.0, -30.55), .06, 6, 'grey'); C.rod((s*1.0, 11.4, -30.2), (s*.95, 13.9, -29.8), .05, 6, 'grey')
    C.cyl(.24, 2.0, 0, 15.75, -30.95, 'x', 18, .03, 'grey'); [C.lathe([(.4, -.07), (.3, 0), (.4, .07)], e, 15.75, -30.95, 'x', 22, 'dark') for e in (-.5, 0, .5)]; C.cyl(.42, 1.7, 0, 11.75, -28.3, 'x', 24, .04, 'dark'); [C.cyl(.5, .1, e, 11.75, -28.3, 'x', 24, .02, 'grey') for e in (-.85, .85)]
    for e in (-.3, .3): C.rod((e, 15.95, -30.8), (e*1.4, 15.7, -18.0), .025, 4, 'dark')
    # the control post by it, the two props, the small mast with its lamp
    x, z = 4.9, -31.6; C.tube([(x, MN(z), z), (x, 11.6, z)], .17, 10, 'grey'); C.box(1.3, .9, 1.1, x, 11.7, z, .1, 'grey'); C.box(1.9, .1, 1.7, x, 11.2, z, .03, 'grey'); C.lathe([(.5, 0), (.5, .18), (.3, .3), (0, .32)], x, 12.15, z, 'y', 22, 'grey'); C.box(2.2, .9, 1.0, x-1.6, 10.6, z+.5, .08, 'grey'); C.beam((x, 11.1, z), (x-4.3, 9.8, z+1.5), .12, .14, 'grey')
    for e in (0, 1.05): C.beam((5.5, MN(-33), -32.9-e), (5.15, 9.1, -33.0-e), .2, .2, 'grey'); C.loft([[(5.05, 9.0, -32.9-e), (5.3, 9.0, -32.9-e), (5.3, 9.0, -33.1-e), (5.05, 9.0, -33.1-e)], [(5.1, 9.6, -33.0-e), (5.16, 9.6, -33.0-e), (5.16, 9.6, -33.03-e), (5.1, 9.6, -33.03-e)]], 'grey', caps=True)


# ---- the sixty-four S-300s in their eight drums -------------------------------------------------------------------------------------------------------------------------------
def drums(out):
    D = P('Fort_Drums'); D.crease = 30; out.append(D)
    for s in S2:
        x0 = DRUMS[0][0]; a, b, w = -35.0, -47.2, 2.22; o = [(x0+w*math.cos(t), a+w*math.sin(t)) for t in [pi*i/12 for i in range(13)]]+[(x0+w*math.cos(t), b+w*math.sin(t)) for t in [pi+pi*i/12 for i in range(13)]]; o = [(s*x, z) for x, z in o]; g = o if s < 0 else o[::-1]
        loft(D, g, MN(-40)-.1, g, PLATE, 'grey', None, False); D.add([(x, PLATE, z) for x, z in g], [tuple(range(len(g)))], 'white'); D.tube([(x, PLATE-.03, z) for x, z in g], .06, 6, 'grey', closed=True)
        for x, z in DRUMS: D.ring(2.02, .03, s*x, PLATE+.01, z, 'y', 56, 5, 'dark'); D.box(.85, .62, .7, s*x-.25, PLATE+.3, z+.1, .04, CREAM); D.box(.55, .5, .62, s*x+.42, PLATE+.24, z-.2, .04, 'grey'); D.box(.3, .2, .3, s*x+.1, PLATE+.66, z+.1, .03, 'dark')
    K = P('Fort_Lids'); K.crease = 30; out.append(K)
    for s in S2:
        for x, z in DRUMS:
            for i in range(8): a = pi/8+pi/4*i; K.lathe([(.48, -.02), (.48, .12), (.42, .17), (0, .19)], s*x+1.4*math.sin(a), PLATE, z+1.4*math.cos(a), 'y', 30, CREAM)
    G = P('Loader'); G.crease = 30; out.append(G)
    for z in (-35.4, -38.9, -42.9, -46.9): G.cube(1.5, .07, .12, 0, MN(z)+.05, z, 'white')
    G.box(.42, .28, 6.3, 0, 8.0, -41.4, .04, 'grey'); [(G.beam((s*.45, MN(-41), z), (0, 7.9, z), .1, .12, 'grey'), G.cube(.7, .08, .5, s*.3, MN(-41)+.05, z, 'grey')) for s in S2 for z in (-39.6, -43.2)]; [G.cube(.05, .1, 6.2, e, 8.17, -41.4, 'rail') for e in (-.15, .15)]
    for s in S2:
        for x, z in ((7.3, -41.6), (6.6, -41.6), (7.3, -43.4), (6.6, -43.4), (7.3, -45.2), (6.6, -45.2)): rafts(G, s*x, MN(z), z, 'z')
        for z in (-38.4, -39.5, -43.4+5.0): G.lathe([(.34, 0), (.34, .1), (.26, .14), (0, .15)], s*8.7, MN(z), z, 'y', 22, 'white')


# ---- the after house, the great director, the hangar ------------------------------------------------------------------------------------------------------------------------------
def after(out):
    A = P('After_House'); A.crease = 30; out.append(A); D1, D2 = 9.35, 11.5
    block(A, [(6.65, -59.7), (6.65, -50.3)], MN(-55)-.1, D1); block(A, [(4.6, -59.9), (4.6, -54.6), (4.02, -54.2), (4.02, -50.75)], D1-.02, D2)
    for s in S2:
        for z in (-51.2, -53.3, -54.9, -57.3, -59.0): A.window(s*6.66, 8.45, z, 'x+' if s > 0 else 'x-', .42, .6)
        for x in (1.0, 3.0, 5.2): A.window(s*x, 8.45, -50.29, 'z+', .42, .6)
        A.window(s*2.9, 10.75, -50.74, 'z+', .45, .6); A.window(s*4.03, 10.75, -51.6, 'x+' if s > 0 else 'x-', .45, .6); [A.door(s*4.03, D1+.05, z, 'x+' if s > 0 else 'x-', w, 1.75) for z, w in ((-52.5, .9),)]; A.box(.06, 1.2, .6, s*4.05, 10.6, -53.6, .02, 'dark'); A.box(.06, 1.75, .9, s*4.63, 10.3, -55.3, .02, 'dark'); A.box(.06, .9, .6, s*4.63, 10.8, -56.5, .02, 'dark')
        stanchions(A, [(s*3.9, D2, -54.0), (s*3.9, D2, -50.9), (0, D2, -50.9)], h=.95, wires=2, every=1.3); stanchions(A, [(s*6.5, D1, -59.5), (s*6.5, D1, -50.45), (0, D1, -50.45)], h=.95, wires=2, every=1.4); A.ring(.4, .08, s*6.35, D1+.55, -50.6, 'x', 24, 8, 'white'); A.lathe([(.12, 0), (.12, 1.3), (.4, 1.35), (.4, 1.45), (0, 1.5)], s*5.9, D1, -50.9, 'y', 16, 'grey')
        for z in (-51.5, -53.0, -54.5, -56.6, -58.1, -59.5): [rafts(A, s*7.25, MN(z)+.62*k, z+.35, 'z') for k in (0, 1)]
        for x, z in ((1.3, -52.3), (2.2, -52.3)): A.box(.7, .18, .6, s*x, D2+.1, z, .03, 'white')
        A.rungs(s*2.0, D1, D2, -50.74, 'z+'); A.box(.9, 1.5, .8, s*4.9, MN(-50)+.75, -49.7, .1, 'grey')
        whip(A, s*6.3, D1, -59.2, 6.5, .8)
    loft(A, [(1.0, -50.35), (1.5, -49.6), (1.1, -48.95)], MN(-49)-.05, [(1.0, -50.35), (1.45, -49.6), (1.05, -49.0)], 7.75, 'grey', 'grey')
    # the eight-sided drum, its railed deck; the big director leaning back, its cream dish over her stern
    z0 = -57.3; o = oct(0, z0, 3.15); lo = oct(0, z0, 2.95); A.lathe([(2.1, D2-.02), (2.1, 11.95)], 0, 0, z0, 'y', 40, 'grey'); loft(A, oct(0, z0, 2.5), 11.6, lo, 11.85, 'grey', None, False); loft(A, lo, 11.85, o, 13.75, 'grey', None, False); A.add([(x, 13.75, z) for x, z in o], [tuple(range(8))], 'deck'); A.tube([(x, 13.75, z) for x, z in o], .07, 6, 'grey', closed=True); stanchions(A, [(x*.98, 13.75, z0+(z-z0)*.98) for x, z in o+[o[0]]], h=.9, wires=2, every=1.2); A.rungs(0, D2, 13.7, z0-2.95, 'z-')
    A.lathe([(1.75, 13.7), (1.75, 14.1), (1.55, 14.25), (1.5, 14.55), (0, 14.55)], 0, 0, z0, 'y', 44, 'grey'); [A.side([(z0-1.5, 14.0), (z0+1.1, 14.0), (z0+.6, 14.8), (z0-.1, 15.95), (z0-.8, 15.9)], .4, s*1.75, mat='grey') for s in S2]; [A.box(.8, .5, 1.3, s*2.15, 14.05, z0-.9, .06, 'grey') for s in S2]
    with A.at(T(0, 15.95, z0+.0) @ RY(pi) @ RX(-.38)):
        A.lathe([(0, -1.95), (.85, -1.95), (.98, -1.8), (1.35, .3), (1.55, .72), (1.8, .8), (1.8, 1.0)], ax='z', seg=44, mat='grey'); A.lathe([(1.85, .82), (2.05, .9), (2.08, 1.05)]+[(2.08*math.cos(a)**.8, 1.05+1.45*math.sin(a)) for a in [pi/2*i/12 for i in range(1, 12)]]+[(0, 2.5)], ax='z', seg=48, mat=CREAM); A.lathe([(.2, 2.4), (.2, 2.75), (.1, 2.8), (0, 2.8)], ax='z', seg=16, mat='dark')
    # the hangar, its roof rising aft, the sloped door
    V = []; HB = [(z, w0, w1, y) for z, w0, w1, y in ((-59.9, 2.95, 2.7, 10.45), (-69.1, 2.7, 2.35, 11.3))]
    for (z, w0, w1, y), zf in zip(HB, (-59.9, -70.75)): V += [(-w0, MN(z)-.1, zf), (-w1, y, z), (w1, y, z), (w0, MN(z)-.1, zf)]
    A.add(V, [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6)], 'grey'); A.add([(x, y, z) for x, y, z in V[4:]], [(0, 1, 2, 3)], 'grey'); [A.tube([V[1+k], V[5+k]], .06, 6, 'grey') for k in (0, 1)]
    F_ = lambda u, v, o=.03: (lerp(-2.7, 2.7, u)*lerp(1, .87, v), lerp(6.5, 11.3, v)-o*.3, lerp(-70.75, -69.1, v)-o); P_ = [F_(.04, .03), F_(.96, .03), F_(.96, .96), F_(.04, .96)]; A.add(P_, [(3, 2, 1, 0)], 'smooth'); A.tube(P_, .06, 6, 'grey', closed=True); A.tube([F_(.5, .03, .06), F_(.5, .96, .06)], .03, 5, 'grey')
    for s in S2:
        for v in (.14, .38, .62, .86): a = F_(.5+s*.5, v); A.box(.5, .16, .3, a[0], a[1], a[2], .03, 'white')
        for z in (-69.0, -62.5): A.lathe([(0, -.2), (.3, -.18), (.34, .1), (.34, .22), (0, .2)], s*1.9, 11.75 if z < -65 else 11.2, z, 'z', 20, 'dark') if z < -65 else None; A.rod((s*1.9, 11.2, -68.9), (s*1.9, 11.6, -68.9), .05, 6, 'grey') if z < -65 else None
        A.tube([(s*2.72, 10.0, -60.3), (s*2.66, 10.35, -62.5), (s*2.62, 10.0, -67.2)], .03, 4, 'grey'); [A.box(.06, .75, .9, s*2.87, y, -62.6, .03, 'dark') for y in (8.6, 7.6)]; A.box(.5, .3, .8, s*2.6, 10.3, -66.4, .05, 'grey')
        for x in (.8, 1.0): A.tube([(s*x, 10.45+(z+59.9)*-.0924+.03, z) for z in (-61.5, -66.5)], .02, 4, 'dark')
        A.tube([(s*3.0, 11.2, -58.2), (s*3.35, 6.95, -66.9)], .09, 8, 'grey'); A.box(.35, .5, .35, s*3.35, 6.8, -66.95, .06, 'grey'); A.beam((s*2.6, 11.2, -58.6), (s*3.5, 11.2, -58.2), .12, .2, 'grey')
        q = [(2.5, -61.3), (3.6, -61.3), (4.3, -60.1), (2.5, -59.8)]; q = [(s*a, b) for a, b in q]; slab(A, q if s > 0 else q[::-1], 10.5, .12, False, 'grey')
        osa(A, s*6.1, -61.7, s)
def osa(A, x, z, s):
    "the small missile's tower: an eight-cornered house in two lifts, its cap, the radar with its dishes"
    v = MN(z)-.1; k = lambda w, d, c: [(x+a, z+b) for a, b in ((-w, -d+c), (-w, d-c), (-w+c, d), (w-c, d), (w, d-c), (w, -d+c), (w-c, -d), (-w+c, -d))]
    loft(A, k(1.25, 1.5, .5), v, k(1.25, 1.5, .5), 9.2, 'grey', None, False); A.tube([(a, 7.95, b) for a, b in k(1.27, 1.52, .5)], .035, 4, 'grey', closed=True); loft(A, k(1.25, 1.5, .5), 9.2, k(1.6, 1.85, .5), 9.5, 'grey', None, False); loft(A, k(1.6, 1.85, .5), 9.5, k(.7, .8, .25), 10.0, 'grey', 'grey', False)
    with A.at(T(x, 9.95, z) @ RY(pi-s*.5) @ Matrix.Scale(.95, 4)):
        A.lathe([(.62, -.05), (.62, .12), (.5, .2), (.5, .45), (0, .45)], ax='y', seg=28, mat='grey'); A.box(1.5, 1.15, 1.2, 0, 1.0, -.1, .07, 'grey'); [A.box(.5, .8, .9, e*.98, 1.05, .05, .06, 'grey') for e in S2]
        for e in S2: A.lathe([(0, 0), (.3, .05), (.46, .2), (.48, .26), (.3, .12), (0, .06)], e*.42, .95, .55, 'z', 24, CREAM); A.rod((e*.42, .95, .6), (e*.42, .95, 1.0), .03, 5, 'dark')
        with A.at(T(0, 1.7, -.1) @ RX(-.35)): A.loft([[(a*.95, c, d) for a in (-1, 1)]+[(a*.95, c+.07, d) for a in (1, -1)] for c, d in ((.12, -.6), (.0, 0), (.14, .65))], CREAM, caps=True)
        A.cyl(.09, 1.0, .6, 1.3, .5, 'z', 12, .02, 'dark')


# ---- her quarter: the two wells, the landing deck on its posts ------------------------------------------------------------------------------------------------------------------
PAD = 6.3; PO = [(3.45, -91.15), (5.05, -89.1), (5.05, -80.6), (3.45, -78.85)]
def quarter(out):
    Q = P('Quarterdeck'); Q.crease = 32; out.append(Q); v = 4.0; W_ = MN(-68)
    o = [(3.95, -72.65), (3.95, -71.2), (5.0, -69.6), (7.7, -69.0) if 0 else (6.6, -68.6), (7.7, -66.25), (ME(-65.6)-.04, -65.58)]; loft(Q, o, v, o, W_+.02, 'grey', 'grey')
    for s in S2:
        c = (s*5.0, -69.6); Q.lathe([(2.0, v), (2.0, W_+.0), (2.06, W_+.05), (2.0, W_+.1), (1.5, W_+.12), (1.5, W_+.06), (0, W_+.06)], c[0], 0, c[1], 'y', 52, 'grey'); Q.lathe([(1.42, W_+.06), (1.42, W_+.2), (1.3, W_+.26), (0, W_+.3)], c[0], 0, c[1], 'y', 44, 'grey'); Q.cube(2.7, .02, .03, c[0], W_+.3, c[1], 'dark')
        for a in (.0, .75): t = pi+s*(.05)+s*a*.8-s*.25; Q.push(T(c[0]+2.0*math.sin(t), v+.62, c[1]+2.0*math.cos(t)) @ RY(t)); Q.box(1.1, 1.1, .12, 0, 0, .03, .03, 'grey'); Q.pop()
        Q.door(s*3.3, v+.1, -72.65, 'z-', .8, 1.7); Q.push(T(s*3.96, 6.0, -72.1) @ RY(s*pi/2)); drum_(.17)(Q); Q.pop(); [Q.lathe([(.42, 0), (.42, .14), (.34, .2), (0, .2)], s*x, W_, z, 'y', 22, 'grey') for x, z in ((4.2, -66.6), (3.5, -67.4))]
        stanchions(Q, [(s*9.35, W_, -65.5), (s*7.6, W_+.02, -66.3), (s*6.65, W_+.05, -68.3)]+[(c[0]+s*1.95*math.sin(t), W_+.1, c[1]+1.95*math.cos(t)) for t in (1.2, 1.7, 2.2, 2.7, 3.15)]+[(s*3.85, W_+.05, -72.5), (s*2.9, W_+.05, -72.5)], h=.95, wires=2, every=1.3)
        Q.stairs((s*8.5, v, -69.3), (s*8.5, W_, -65.9), .75); Q.stairs((s*3.3, v, -75.4), (s*3.3, 6.2, -73.4), .7)
    # the long low house down the middle of her quarter, the landing deck over its after half
    loft(Q, [(3.55, -84.5), (3.9, -78.5), (3.9, -74.5), (2.7, -73.0), (2.6, -70.4)], v, [(3.55, -84.5), (3.9, -78.5), (3.9, -74.5), (2.7, -73.0), (2.6, -70.4)], 6.2, 'grey', 'grey')
    for s in S2: stanchions(Q, [(s*3.8, 6.2, -74.6), (s*3.8, 6.2, -78.2)], h=.95, wires=2, every=1.3); [(Q.push(T(s*3.9, 5.5, z) @ RY(s*pi/2)), drum_(.17)(Q), Q.pop()) for z in (-75.3, -75.9, -77.7)]; pass
    # the flying control hut, its faceted windows looking over the landing deck
    hl = [(-2.9, -73.0), (-2.9, -75.4), (-2.15, -76.3), (-.85, -76.3), (-.1, -75.4), (-.1, -73.0)]; c = (-1.5, -74.6); sc = lambda k: [(c[0]+(x-c[0])*k, c[1]+(z-c[1])*k) for x, z in hl]
    g = lambda q: q[::-1]; loft(Q, g(hl), 6.18, g(hl), 7.1, 'grey', None, False); loft(Q, g(hl), 7.1, g(sc(.84)), 8.35, 'grey', None, False); loft(Q, g(sc(.9)), 8.35, g(sc(.62)), 8.75, 'grey', 'grey', False); m = sc(.92)
    for i, t in ((0, .5), (1, .5), (2, .5), (3, .5), (4, .5)): a, b = m[i], m[i+1]; x, z, w = wallspot(a, b, .5); Q.push(T(x, 7.7, z) @ RY(w) @ RX(-.19) @ T(0, 0, .03)); Q.box([1.7, .92, 1.0, .92, 1.7][i], .74, .05, 0, 0, 0, .05, 'glass'); Q.ring(.01, .01, 0, 0, 0, 'z', 4, 4, 'grey') if 0 else None; Q.tube([(a_*[.88, .48, .52, .48, .88][i], b_*.39, .03) for a_, b_ in ((-1, -1), (1, -1), (1, 1), (-1, 1))], .035, 5, 'grey', closed=True); Q.pop()
    Q.loft([[(-2.9, 6.18, z), (.3, 6.18, z), (.3, y, z), (-2.9, y, z)] for z, y in ((-79.3, 6.62), (-76.0, 7.15))], 'grey', caps=True)
    L_ = P('Landing_Deck'); L_.crease = 30; out.append(L_); slab(L_, PO, PAD, .26); q = mirror(PO)
    [L_.beam((-4.6, PAD-.36, z), (4.6, PAD-.36, z), .1, .22, 'grey') for z in (-81.5, -84.0, -86.5, -88.8)]; [L_.beam((x, PAD-.34, -90.6), (x, PAD-.34, -79.3), .1, .2, 'grey') for x in (-3.0, 3.0)]
    for s in S2: L_.lathe([(.3, v), (.3, v+.06), (.2, v+.1), (.2, PAD-.2)], s*3.9, 0, -89.0, 'y', 20, 'grey')
    def disc(r0, r1, z, n=72): V = [(r*math.sin(2*pi*i/n), PAD+.016, z+r*math.cos(2*pi*i/n)) for i in range(n) for r in (r0, r1)]; L_.add(V, [(2*i, 2*i+1, (2*i+3) % (2*n), (2*i+2) % (2*n)) for i in range(n)], 'white')
    disc(3.55, 3.85, -85.0); disc(1.2, 1.45, -85.0); L_.add([(x, PAD+.022, z) for x, z in ((-.14, -91.1), (-.14, -78.9), (.14, -78.9), (.14, -91.1))], [(0, 1, 2, 3)], 'white')
    for a in range(12): t = 2*pi*a/12+.2; L_.lathe([(.14, 0), (.12, .05), (0, .06)], 4.45*math.sin(t) if abs(4.45*math.sin(t)) < 4.7 else 0, PAD, -85+5.1*math.cos(t), 'y', 14, 'white'); L_.lathe([(.12, .018), (0, .02)], 2.5*math.sin(t), PAD, -85+2.5*math.cos(t), 'y', 12, 'black')
    for a, b in ((0, 1), (1, 2), (2, 3), (4, 5), (5, 6), (6, 7), (7, 0)):                                                                                                     # the net frames stood up round it, a hoop to each
        p0, p1 = q[a], q[b]; d = math.hypot(p1[0]-p0[0], p1[1]-p0[1]); n = max(1, round(d/2.2))
        for i in range(n):
            f = lambda t, h: (lerp(p0[0], p1[0], (i+t)/n), PAD+h, lerp(p0[1], p1[1], (i+t)/n)); L_.tube([f(.04, 0), f(.04, .85), f(.1, .98), f(.9, .98), f(.96, .85), f(.96, 0)], .028, 5, 'rail'); L_.rod(f(.04, .5), f(.96, .5), .018, 4, 'rail'); L_.rod(f(.5, 0), f(.5, .98), .02, 4, 'rail'); L_.beam(f(.5, -.1), f(.5, .18), .12, .12, 'grey')
    L_.tube([(0, PAD, -90.9), (0, 11.2, -91.6)], .045, 6, 'grey'); [L_.rod((s*1.6, PAD, -89.9), (0, 8.9, -91.25), .035, 5, 'grey') for s in S2]; L_.box(.25, .3, .25, 0, 10.0, -91.3, .05, 'dark')
    # bollards, chocks, the capstan, the mooring screens at her side
    for s in S2:
        for z in (-73.9, -84.8): x = s*(ME(z)-.75); Q.box(.75, .08, 1.9, x, 4.09, z, .02, 'grey'); [Q.lathe([(.26, .06), (.26, .62), (.32, .66), (.32, .76), (0, .78)], x, 4.05, z+e, 'y', 22, 'grey') for e in (-.52, .52)]
        for z in (-71.3, -87.0): chock(Q, s, z, 4.05)
        with Q.at(T(s*7.25, 4.05, -90.0) @ RY(s*.7)): Q.tube([(0, .02, -.75), (0, .3, -.6), (0, .42, -.35), (0, .42, .35), (0, .3, .6), (0, .02, .75)], .1, 9, 'white')
        Q.lathe([(.62, 0), (.62, .14), (.4, .22), (.34, .8), (.56, .92), (.56, 1.1), (.4, 1.2), (0, 1.22)], s*6.3, 4.05, -76.3, 'y', 30, 'grey'); Q.box(.85, .22, .7, s*5.9, 4.16, -83.6, .05, 'grey')
        q0, q1 = -75.9, -81.3; X = lambda z: s*(ME(z)-.12); V = [(X(q0), 4.0, q0), (X(q1), 4.0, q1)]; Q.beam((X(q0), 5.3, q0), (X(q1), 5.3, q1), .34, .09, 'white'); [Q.beam((X(z), 4.05, z), (X(z), 5.28, z), .3, .07, 'grey') for z in (q0, q1)]; Q.wall([(X(lerp(q0, q1, .27)), lerp(q0, q1, .27)), (X(lerp(q0, q1, .68)), lerp(q0, q1, .68))], 4.05, 5.28, .07)
        [Q.cyl(.09, 1.2, X(z)-s*.05, 4.65, z, 'y', 10, .01, 'grey') for z in [lerp(q0, q1, t) for t in (.05, .1, .15, .2, .25, .72, .77, .82, .87, .92)]]
        stanchions(Q, [(s*(ME(z)-.1), 4.05, z) for z in (-71.9, -73.8, -75.7)], h=.95, wires=2, every=1.8); stanchions(Q, [(s*(ME(z)-.1), 4.05, z) for z in (-81.5, -83.4, -85.3, -87.3)]+[(s*7.2, 4.05, -90.1), (s*6.4, 4.05, -91.0)], h=.95, wires=2, every=1.8)
        stanchions(Q, [(s*(ME(z)-.1), MN(z), z) for z in [lerp(-65.4, -25.2, i/21) for i in range(22)]], h=1.0, wires=2, every=1.9); stanchions(Q, [(s*(ME(z)-.1), MN(z), z) for z in [lerp(-24.0, -10.4, i/7) for i in range(8)]], h=.9, wires=2, every=1.9)
        for z in (-50.0,): x = s*(ME(z)-.7); Q.box(.75, .08, 1.9, x, MN(z)+.04, z, .02, 'grey'); [Q.lathe([(.26, .06), (.26, .62), (.32, .66), (.32, .76), (0, .78)], x, MN(z), z+e, 'y', 22, 'grey') for e in (-.55, .55)]
        chock(Q, s, -53.9, MN(-54))


def rigging(out):
    R = P('Rigging'); R.crease = 40; out.append(R)
    for s in S2:
        for k in (0, .35): R.tube([(s*(1.0+k), 29.9-k, 9.2), (s*(.9+k), 27.6-k, 2.2), (s*(.7+k), 26.1-k, -6.9)], .014, 3, 'dark'); R.tube([(s*(1.5+k), 26.6-k, 12.9), (s*(1.3+k), 22.6-k, 3.0), (s*(1.1+k), 20.6-k, -5.6)], .014, 3, 'dark')
        R.tube([(s*1.2, 20.4, -8.6), (s*1.0, 18.4, -20.0), (s*.9, 16.1, -30.8)], .013, 3, 'dark'); R.tube([(s*.6, 27.9, 11.9), (s*3.4, 19.9, 3.0), (s*4.3, 12.5, 2.4)], .013, 3, 'dark'); R.tube([(s*4.4, BR, 19.5), (s*2.1, 26.0, 13.0)], .013, 3, 'dark')
