"""Steel Currents: Naval Battles. What stands on the Admiral Nakhimov's decks, traced off the owner's four pictures of her (1 Jan 2027); every place below was read through
the cameras solved for them. Flat clean plate in the pictures' own steps, and nothing hung on it that they do not show. Outlines run from aft up her port side. Metres."""
from conde_up import *
from nakhimov_lines import L, TOP, EDGE, FC, MN, QD, ZF0, ZF1, ZA0, ZA1

D1, BD, ROOF, AD, AR = 12.5, 15.2, 23.7, 15.0, 17.4                                     # her shelter deck, the bridge's foot, its roof, the steps of her after house
PL = 10.75                                                                               # the Granits' plate
LAMPS = []
S2 = (1, -1)
ME = L.edge; MD = lambda x, z: L.deck(x, z)


def loft(p, lo, y0, hi, y1, mat='grey', top='deck', mirror_=True, floor=False):
    "flat plate between two outlines of as many corners: walls that lean, and the deck on them"
    a, b = (mirror(lo), mirror(hi)) if mirror_ else (lo, hi); n = len(a); f = (lambda v: v if callable(v) else lambda x, z: v); g0, g1 = f(y0), f(y1)
    V = [(x, g0(x, z), z) for x, z in a]+[(x, g1(x, z), z) for x, z in b]; p.add(V, [(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)], mat)
    p.add(V[n:], [tuple(range(n))], top) if top else None; p.add(V[:n], [tuple(range(n))[::-1]], mat) if floor else None
    if top == 'deck': p.tube([(x, y-.02, z) for x, y, z in V[n:]], .05, 6, 'grey', closed=True)
    return a, b
def block(p, o, y0, y1, top='deck', mirror_=True): return loft(p, o, y0, o, y1, 'grey', top, mirror_)
def slab(p, o, y, th=.16, mirror_=True, mat='deck', under='grey'):
    q = mirror(o) if mirror_ else o; p.prism(q, y-th, y-.012, under, top=False); p.prism(q, y-.013, y, mat, bottom=False); p.tube([(x, y-.03, z) for x, z in q], .045, 6, 'grey', closed=True); return q
def bulwark(p, pts, y0, y1, closed=False, th=.06): p.wall(pts, y0, y1, th, closed=closed); p.tube([(x, y1, z) for x, z in pts], .05, 6, 'grey', closed=closed)
def both(f): [f(s) for s in S2]
def on(p, a, b, t, v, fn, out=.01):
    "draw fn's fitting on a wall from a to b, t of the way along, at height v; x along it, z out of it"
    x, z, w = wallspot(a, b, t); p.push(T(x, v, z) @ RY(w) @ T(0, 0, out)); fn(p); p.pop()
def win(w=.5, h=.62): return lambda p: p.window(0, 0, 0, 'z+', w, h)
def dr(p): p.door(0, 0, 0, 'z+', .72, 1.7)
def drum_(r=.3): return lambda p: (p.lathe([(r, -.02), (r*1.05, .12), (r*.8, .3), (0, .36)], ax='z', seg=18, mat='grey'),)
def grille(w, h, n=6): return lambda p: (p.cube(w, h, .03, 0, 0, .01, 'black'), [p.cube(w, .05, .06, 0, h*((i+.5)/n-.5), .03, 'grey') for i in range(n)], [p.cube(.06, h+.08, .07, q*w/2, 0, .03, 'grey') for q in S2], [p.cube(w+.1, .06, .07, 0, q*h/2, .03, 'grey') for q in S2])
def bitts(p, x, y, z): p.bitts(x, y, z, 0, .2, .7)
def hose(p, x, y, z, side): p.ring(.4, .08, x, y, z, 'x' if side in 'x' else 'z', 24, 8, 'red')
def oct(x, z, rx, rz=None, n=8, turn=.5): rz = rz or rx; return [(x+rx*math.sin(pi-2*pi*(i+turn)/n), z+rz*math.cos(pi-2*pi*(i+turn)/n)) for i in range(n)]
def ball(p, x, y, z, s, r=1.05):
    "a radome: a flattened ball on a short neck"
    p.lathe([(0, 0), (r*.5, 0), (r*.5, .35), (r*.8, .42), (r, .7), (r, .95), (r*.86, 1.3), (r*.5, 1.58), (0, 1.68)], x-s*.3, y, z, 'x' if s > 0 else 'x', 28, 'grey', r=RY(0) if s > 0 else RY(pi))
def canister(p, x, y, z, s, w=.62):
    "four rafts in their canisters, two over two on a frame"
    for v, o in ((.34, .1), (.86, -.22)):
        for e in S2: p.lathe([(0, -.68), (.17, -.68), (.24, -.6), (.24, -.05), (.262, -.05), (.262, .05), (.24, .05), (.24, .6), (.17, .68), (0, .68)], s*(x+o), y+v, z+e*.0+(0 if 0 else e*.0), 'z', 16, 'grey') if e > 0 else None
        p.lathe([(0, -.68), (.17, -.68), (.24, -.6), (.24, .6), (.17, .68), (0, .68)], s*(x+o+.0), y+v+.0, z, 'z', 16, 'grey')
    for e in (-.42, .42): p.beam((s*(x+.36), y, z+e), (s*(x-.5), y+1.12, z+e), .05, .08, 'grey'); p.beam((s*(x-.5), y, z+e), (s*(x-.5), y+1.12, z+e), .05, .06, 'grey')


# ---- her foredeck ------------------------------------------------------------------------------------------------------------------------------------------------------
def foredeck(out):
    F = P('Forecastle'); F.crease = 32; out.append(F)
    b = FC(91.6); block(F, [(-1.25, 90.0), (4.5, 90.0), (4.5, 93.2), (-1.25, 93.2)], b-.1, b+1.05, 'grey', False)                                    # the low box that stands to port
    q = [(6.86, 98.0), (0, 101.6), (-6.86, 98.0)]; V = []
    for x, z in q: v = FC(z); V += [(x, v-.05, z), (x*1.0, v+1.25, z+.35)]
    F.add(V, [(0, 2, 3, 1), (2, 4, 5, 3)], 'grey'); F.add([(x, y, z-.06) for x, y, z in V], [(1, 3, 2, 0), (3, 5, 4, 2)], 'grey'); F.tube([V[1], V[3], V[5]], .06, 7, 'grey')
    for t in [i/7 for i in range(8)]:                                                                                                                  # its brackets
        for s in S2: x, z = 6.7*t*s, 101.5-3.55*t; v = FC(z); F.side([(z-.9, v), (z, v), (z+.3, v+1.15)], .05, x, mat='grey') if hasattr(F, 'side') else 0
    for s in S2:
        bitts(F, s*6.3, FC(106), 106.0); bitts(F, s*7.1, FC(101.8), 101.8); bitts(F, s*2.6, FC(119), 118.4)
        for x, z in ((1.9, 104.4),): v = FC(z); F.lathe([(.95, 0), (.95, .12), (.6, .2), (.52, .75), (.72, .9), (.72, 1.08), (.4, 1.18), (0, 1.2)], s*x, v, z, 'y', 30, 'grey')
        v = FC(109); F.cable([(s*1.9, v-.02+.14, 105.4), (s*2.7, FC(110)+.12, 110.0), (s*4.3, FC(114)+.12, 114.2)], .11)
        x, z = 6.36, 94.4; v = FC(z); F.lathe([(.85, 0), (.85, .16), (.6, .24), (.55, .7), (0, .7)], s*x, v, z, 'y', 26, 'grey')                       # the decoy launchers
        for i in range(2):
            for j in range(5): F.cyl(.1, 1.5, s*x+(j-2)*.25, v+1.05+i*.26, z+.1, 'z', 10, .01, 'grey')
        F.box(1.4, .1, .9, s*x, v+.8, z, .02, 'grey')
        # the walls of the well before the launcher, and the break's slant
    F.tube([(0, FC(125.4), 125.4), (0, FC(125.4)+2.9, 126.0)], .05, 7, 'grey')
    WELL = [(5.3, 79.5), (9.1, ZF0)]
    for s in S2:
        a = [(s*x, z) for x, z in WELL]; V = [(x, MN(z)-.05, z) for x, z in a]+[(x, FC(z), z) for x, z in a]; F.add(V, [(0, 1, 3, 2) if s < 0 else (1, 0, 2, 3)], 'grey'); F.tube([(x, FC(z), z) for x, z in a], .05, 6, 'grey')
        e = ME(ZF0); e1 = ME(ZF1); W = [(s*9.1, FC(ZF0), ZF0), (s*e, FC(ZF0), ZF0), (s*e1, MN(ZF1), ZF1), (s*9.1, MN(ZF0)-.05, ZF0), (s*e, MN(ZF0)-.05, ZF0)]; F.add(W, [(0, 1, 4, 3) if s < 0 else (1, 0, 3, 4)], 'grey'); F.tube([W[0], W[1]], .05, 6, 'grey')
    V = [(5.3, MN(79.5)-.05, 79.5), (-5.3, MN(79.5)-.05, 79.5), (-5.3, FC(79.5), 79.5), (5.3, FC(79.5), 79.5)]; F.add(V, [(0, 1, 2, 3), (3, 2, 1, 0)], 'grey'); F.tube(V[2:], .05, 6, 'grey')


def al_rail(F, pts, y, h=1.0, every=1.9): stanchions(F, [(x, y(z) if callable(y) else y, z) for x, z in pts], h=h, every=every)


# ---- the missile deck ---------------------------------------------------------------------------------------------------------------------------------------------------
S300 = [(x, z) for z in (61.94, 58.08, 54.2, 50.4) for x in (-6.2, -2.9, 4.2)]
GRAN = [(x, z) for z in (45.9, 42.15, 38.4, 34.65, 30.9) for x in (-5.85, -1.95, 1.95, 5.85)]
def missiles(out):
    M = P('Missile_Deck'); M.crease = 32; out.append(M)
    # the twin launcher in its well: two great tubes side by side on a turning foot
    v = MN(74.5); M.lathe([(1.75, v-.1), (1.75, v+.15), (1.3, v+.35), (1.15, v+1.2), (1.5, v+1.5), (0, v+1.5)], 0, 0, 74.5, 'y', 40, 'grey')
    for s in S2:
        x = s*1.12; c = v+2.75; M.lathe([(0, -5.0), (1.02, -5.0), (1.1, -4.85), (1.1, -4.4), (1.16, -4.38), (1.16, -4.1), (1.1, -4.08), (1.1, 4.0), (1.16, 4.02), (1.16, 4.35), (1.1, 4.37), (1.1, 4.85), (1.02, 5.0), (.85, 5.0), (.85, 4.7), (0, 4.7)], x, c, 74.6, 'z', 40, 'grey')
        for e in (-2.2, 1.6): M.ring(1.13, .05, x, c, 74.6+e, 'z', 36, 6, 'grey')
        M.box(.24, 1.9, 2.6, s*2.3, v+2.0, 74.6, .05, 'grey')
    M.box(1.7, .5, 3.4, 0, v+3.7, 73.6, .05, 'grey'); [M.lathe([(.36, 0), (.36, .1), (.28, .12), (0, .12)], a, v+3.94, 73.6+b, 'y', 22, 'white') for a in (-.42, .42) for b in (-.55, .55)]; M.box(1.0, .3, 2.0, 0, v+3.65, 76.9, .04, 'grey')
    block(M, [(-.5, 64.6), (2.6, 64.6), (2.6, 65.6), (-.5, 65.6)], MN(65)-.05, MN(65)+.9, 'grey', False); M.loft([[(x, MN(66)-.05, 66.4) , (x, MN(66)+1.5, 67.3), (x, MN(66)+1.42, 67.4), (x, MN(66)-.05, 66.6)] for x in (-.6, 2.7)], 'grey', caps=True)   # a screen behind it
    # the revolving launchers' hatches
    for x, z in S300:
        y = MN(z); M.box(2.5, .16, 1.9, x, y+.06, z, .03, 'grey'); M.box(2.2, .22, 1.55, x, y+.2, z, .07, 'grey'); M.cube(.04, .03, 1.5, x, y+.32, z, 'grey'); [M.beam((x-1.2*s, y+.14, z+e), (x-1.02*s, y+.34, z+e), .1, .09, 'grey') for e in (-.5, .5) for s in ((1,) if x < 0 else (-1,))]
    # the Granits' plate with its twenty lids
    q = [(8.0, 28.4), (8.0, 46.9), (6.7, 48.15)]; loft(M, q, lambda x, z: MN(z)-.2, [(x-.12, z-(.12 if z > 47 else 0)) for x, z in q], PL, 'grey', 'deck')
    M = P('Granit_Lids'); M.crease = 10; out.append(M)
    for x, z in GRAN:
        o = [(x-1.7, z-1.1), (x-1.15, z-1.55), (x+1.15, z-1.55), (x+1.7, z-1.1), (x+1.7, z+1.1), (x+1.15, z+1.55), (x-1.15, z+1.55), (x-1.7, z+1.1)][::-1]; i = [(x+(a-x)*.93, z+(b-z)*.93) for a, b in o]
        M.prism(o, PL-.02, PL+.26, 'grey', top=False, bottom=False); M.add([(a, PL+.26, b) for a, b in o]+[(a, PL+.34, b) for a, b in i], [(k, (k+1) % 8, 8+(k+1) % 8, 8+k) for k in range(8)]+[tuple(range(8, 16))], 'grey'); [M.cube(.03, .02, 2.8, x+e, PL+.345, z, 'grey') for e in (-.55, .55)]
        for e in (-.95, .95): M.beam((x+e, PL+.05, z-1.95), (x+e, PL+.3, z-1.2), .14, .16, 'grey')
    M = P('Loading_Gear'); M.crease = 32; out.append(M)
    # loader's crane laid along the port side; the cross bars abreast the first hatches
    a, b, v = (8.6, 64.2), (9.9, 55.4), MN(60); at = lambda t, h: (lerp(a[0], b[0], t), v+h, lerp(a[1], b[1], t))
    for e in (-.45, .45):
        for h in (.95, 1.45): p0, p1 = at(0, h), at(1, h); M.beam((p0[0]+e, *p0[1:]), (p1[0]+e, *p1[1:]), .09, .1, 'grey')
        [M.beam((at(i/10, .95)[0]+e, v+.95, at(i/10, 0)[2]), (at((i+1)/10, 0)[0]+e, v+1.45, at((i+1)/10, 0)[2]), .05, .05, 'grey') for i in range(10)]
    [M.cube(.95, .05, .1, at(i/14, 0)[0], v+1.46, at(i/14, 0)[2], 'grey') for i in range(15)]; [M.box(1.2, h, .5, at(t, 0)[0], v+h/2, at(t, 0)[2], .03, 'grey') for t, h in ((.3, 1.0), (.92, 1.9), (1.02, 1.5))]; M.loft([[(x, v, 65.4), (x, v+1.7, 66.3), (x, v+1.5, 64.2), (x, v, 64.0)] for x in (7.7, 9.4)], 'grey', caps=True)
    for x0, x1 in ((-6.6, -11.3), (5.5, 10.7)):
        s = 1 if x1 > 0 else -1; M.box(1.5, .95, 1.5, x0, MN(64.3)+.47, 64.3, .05, 'dark'); [M.beam((x0+s*.7, MN(64)+.55+h, 64.3+e), (x1, MN(64)+.55+h, 64.3+e), .09, .1, 'grey') for h in (0, .55) for e in (-.35, .35)]; [M.cube(.09, .75, .8, lerp(x0+s*.9, x1, i/6), MN(64)+.8, 64.3, 'grey') for i in range(7)]; M.cube(.2, 1.2, .8, x1, MN(64)+.6, 64.3, 'grey')
    # a tall spray screen along the starboard edge, stayed from within
    q = [(-(ME(z)-.1), z) for z in [lerp(42.6, 68.9, i/12) for i in range(13)]]; [M.wall([q[i], q[i+1]], MN(q[i][1])-.02, MN(q[i][1])+1.25, .05) for i in range(12)]; M.tube([(x, MN(z)+1.25, z) for x, z in q], .05, 6, 'grey'); [M.beam((x+.06, MN(z)+1.1, z), (x+.75, MN(z), z), .05, .08, 'grey') for x, z in q]
    # the close-in guns' houses, flush with her side, stepped
    for s in S2:
        for z0, z1, h in ((36.0, 42.4, 12.0), (30.4, 36.0, 12.55)):
            X = [(z0, 10.0), (z1, 9.9)]; n = 4; zz = [lerp(z0, z1, i/n) for i in range(n+1)]; o = [(ME(z)-.02, z) for z in zz]; i_ = [(9.9, z1), (9.9, z0)] if z1 < 42 else [(10.9, z1), (9.9, z1-1.2), (9.9, z0)]
            if z0 < 31: o = [(ME(z0)-.9, z0)]+[(ME(z0+1.6)-.02, z0+1.6)]+[(ME(z)-.02, z) for z in zz[2:]]
            q = o+i_; q = q if s > 0 else [(-x, z) for x, z in q[::-1]]; loft(M, q, lambda x, z: MN(z)-.1, q, h, 'grey', 'deck', False)
        M.loft([[(s*x, 12.0, 37.6) for x in (10.2, 11.0)]+[(s*x, 12.62, 36.1) for x in (11.0, 10.2)], [(s*x, 11.9, 36.0) for x in (10.2, 11.0)]+[(s*x, 11.95, 36.0) for x in (11.0, 10.2)]], 'grey', caps=True)
        M.door(s*9.9, MN(40)+.05, 40.4, 'x-' if s > 0 else 'x+'); M.door(s*9.9, MN(34)+.05, 34.0, 'x-' if s > 0 else 'x+'); M.rungs(s*9.9, MN(32), 12.5, 32.0, 'x-' if s > 0 else 'x+')
    rails(M)
def rails(M):
    "the loading rails that run round her deck"
    for s in S2:
        q = [(3.2, 73.8-2), (5.2, 69.2), (8.0, 66.9), (10.4, 65.4), (11.0, 62.6), (10.7, 55), (9.4, 46.5), (8.9, 43.0), (8.9, 30.4)]; c = up_curve(q)
        for e in (-.2, .2): M.tube([(s*(x+e), MN(z)+.03, z) for x, z in c], .045, 4, 'dark')
    q = [(9.9, -20.0), (9.6, -37), (10.4, -46.0), (11.2, -58), (10.6, -71.0), (7.5, -75.4), (.01, -75.5)]; c = up_curve(q, 8, 5.0); k = [(7.3, -58.5), (7.6, -66.0), (8.6, -74.3)]
    for s in S2:
        for e in (-.2, .2): M.tube([(s*(x+(e if z > -74 else 0)), MN(z)+.03, z+(0 if z > -74 else e)) for x, z in c], .045, 4, 'dark'); M.tube([(s*(x+e), MN(z)+.03, z) for x, z in k], .045, 4, 'dark')
def up_curve(q, n=6, r=2.2):
    o = [q[0]]
    for a, b, c in zip(q, q[1:], q[2:]):
        u, w = Vector((a[0]-b[0], a[1]-b[1])), Vector((c[0]-b[0], c[1]-b[1])); k = min(r, u.length*.45, w.length*.45); B_ = Vector(b); p0, p1 = B_+u.normalized()*k, B_+w.normalized()*k
        for i in range(n+1): t = i/n; v = p0*(1-t)**2+B_*2*t*(1-t)+p1*t*t; o.append((v.x, v.y))
    return o+[q[-1]]


# ---- the houses before her bridge, the shelter deck beside it ------------------------------------------------------------------------------------------------------
A_ = [(10.2, 20.0), (10.45, 24.56), (7.75, 27.3), (6.4, 29.2), (5.4, 29.6)]
B_ = [(4.35, 15.5), (4.57, 21.65), (6.23, 22.45), (6.38, 26.46), (3.5, 28.3)]
C_ = [(2.3, 16.9), (3.05, 24.0), (1.75, 25.4)]
def fore(out):
    H = P('Fore_House'); H.crease = 30; out.append(H)
    lo = [(x+.15 if z < 29 else x, z) for x, z in A_]; loft(H, [(9.7, 4.0)]+[(10.2, 12.0)]+lo, lambda x, z: MN(z)-.1, [(9.7, 4.0), (10.2, 12.0)]+A_, D1-.14, 'grey', None)
    o = [(9.75, 2.35), (10.8, 2.5), (10.85, 4.4), (13.3, 4.6), (13.35, 12.0), (13.3, 18.95), (10.2, 19.75), (10.45, 24.6), (7.75, 27.3), (6.4, 29.2), (5.4, 29.62)]; slab(H, o, D1, .2)
    for s in S2:
        q = [(s*x, z) for x, z in A_]; on(H, q[0], q[1], .5, MN(22)+.1, dr); on(H, q[0], q[1], .18, D1-.75, drum_(.27)); on(H, q[0], q[1], .85, D1-.75, drum_(.27))
        # her side carried up to the shelter deck, with the square openings along it
        ys = lambda z: MN(z); x_ = lambda z: s*(ME(z)-.03)
        wins = [(18.0, 20.0-.9)]; zs = [18.95, 17.6, 15.9, 15.5, 14.0, 13.6, 11.9, 11.3, 8.6, 8.2, 6.9]
        def strip(z0, z1, a, b): V = [(x_(z0)+e, a if not callable(a) else a(z0), z0) for e in (0, -s*.12)]+[(x_(z1)+e, a if not callable(a) else a(z1), z1) for e in (0, -s*.12)]; W = [(x_(z0)+e, b, z0) for e in (0, -s*.12)]+[(x_(z1)+e, b, z1) for e in (0, -s*.12)]; H.loft([[V[0], V[1], W[1], W[0]], [V[2], V[3], W[3], W[2]]], 'grey', caps=True)
        strip(18.95, 6.4, lambda z: MN(z)-.1, 10.65); strip(18.95, 6.4, 11.95, D1); [strip(a, b, 10.65, 11.95) for a, b in ((18.95, 18.5), (17.3, 16.9), (15.6, 15.15), (13.7, 13.2), (10.7, 10.3), (7.9, 7.4), (6.9, 6.4))]
        H.loft([[(x_(z)+e, y, z) for e in (0, -s*.12)]+[(x_(z2)+e, y, z2) for e in (-s*.12, 0)] for y, z, z2 in ((MN(5)-.1, 6.5, 4.8), (D1, 6.5, 5.9))], 'grey', caps=True)
    # the next tier and the small house on it, both with a white line at the foot
    loft(H, [(4.35, 15.5), (4.7, 21.5), (6.7, 22.48), (6.87, 26.9), (3.9, 29.0)], D1-.02, B_, BD-.02, 'grey', 'deck'); loft(H, [(2.7, 16.4), (3.45, 24.2), (2.0, 25.8)], BD-.02, C_, 17.42, 'grey', 'deck')
    for s in S2:
        q = [(s*x, z) for x, z in B_]; on(H, q[3], q[4], .4, 13.9, win(.42, .62), .16); on(H, q[3], q[4], .6, 13.9, win(.42, .62), .16); on(H, q[2], q[3], .3, 14.3, drum_(.25), .15); on(H, q[2], q[3], .62, 14.5, drum_(.22), .12); hose(H, s*6.72, 13.9, 25.0, 'x'); on(H, q[0], q[1], .66, D1+.1, dr, .2); H.rungs(s*4.55, D1, BD, 18.2, 'x+' if s > 0 else 'x-', off=.2); H.box(.9, .9, .5, s*6.5, D1+.45, 27.6, .04, 'grey')
        q = [(s*x, z) for x, z in C_]; on(H, q[0], q[1], .12, 16.7, drum_(.25), .22); on(H, q[0], q[1], .88, 16.7, drum_(.25), .22); on(H, q[0], q[1], .5, 16.7, grille(.7, .6, 4), .2)
        H.box(1.3, .12, .9, s*3.9, BD+.1, 26.4, .03, 'grey')
    # the stepped platforms of the two small mountings before it
    block(H, [(1.3, 24.8), (1.3, 27.6), (.7, 28.4)], BD, 17.3, None); slab(H, [(1.25, 27.1), (2.15, 28.2), (2.15, 29.0), (1.2, 29.8)], 17.42, .12); loft(H, [(1.75, 22.7), (1.6, 26.4)], 17.4, [(1.45, 23.5), (1.45, 26.5)], 19.3, 'grey', None); slab(H, [(1.57, 23.5), (1.75, 26.2), (1.3, 27.6), (.5, 28.3)], 19.42, .12)
    for y, z in ((17.42, 28.7), (19.42, 26.9)): mount_(H, 0, y, z)
    # the lidded drum by each side, in its screen
    for s in S2:
        c = (s*8.9, 16.8); o = oct(*c, 2.85); loft(H, oct(*c, 3.05), D1-.02, o, 14.45, 'grey', None, False); H.add([(x, 14.45, z) for x, z in o], [tuple(range(8))], 'dark'); i = oct(*c, 2.45); loft(H, i, 14.4, [(c[0]+(x-c[0])*.93, c[1]+(z-c[1])*.93) for x, z in i], 14.95, 'grey', 'grey', False)
        k = [p for p in o if (p[0]-c[0])*s < 1.0]; k = k if len(k) > 4 else o[:5]; idx = [j for j in range(8) if (o[j][0]-c[0])*s < 1.3]; r = next(j for j in idx if (j-1) % 8 not in idx); q = [o[(r+j) % 8] for j in range(len(idx))]; bulwark(H, q, 14.4, 15.55)
        for a, b in ((-.9, .5), (.3, -.6), (.9, .7)): H.box(.5, .16, .36, c[0]+a, 15.02, c[1]+b, .03, 'grey')
        H.box(2.0, .9, 1.6, s*9.6, D1+.42, 20.2-.2, .25, 'grey')
def mount_(H, x, y, z, yaw=0):
    "a small optical mounting: a drum, a cross-head, two dark boxes and a lens ahead"
    with H.at(T(x, y, z) @ RY(yaw)): H.lathe([(.42, 0), (.42, .1), (.28, .18), (.26, .8), (.45, .9), (.45, 1.0), (0, 1.0)], ax='y', seg=24, mat='grey'); H.box(2.1, .62, 1.0, 0, 1.3, 0, .06, 'dark'); H.box(1.1, .5, 1.3, 0, 1.78, .05, .06, 'grey'); [H.cyl(.2, .5, q*.75, 1.35, .7, 'z', 16, .02, 'dark') for q in S2]; H.lathe([(.22, 0), (.22, .25), (.12, .38), (0, .4)], 0, 2.03, -.1, 'y', 16, 'grey'); [H.rod((q*1.05, 1.3, 0), (q*1.55, 1.3, .25), .035, 5, 'grey') for q in S2]; [H.box(.24, .2, .2, q*1.6, 1.3, .28, .03, 'dark') for q in S2]


# ---- her bridge --------------------------------------------------------------------------------------------------------------------------------------------------------
LOB = [(6.95, -5.9), (6.55, 3.6), (6.4, 11.4), (4.9, 14.4), (0, 14.95)]; HIB = [(4.1, -3.85), (5.3, 5.6), (5.85, 11.6), (3.1, 13.5), (0, 13.75)]
def bridge(out):
    R = P('Bridge'); R.crease = 28; out.append(R)
    at = lambda v: [(lerp(a, c, (v-15)/(ROOF-15)), lerp(b, d, (v-15)/(ROOF-15))) for (a, b), (c, d) in zip(LOB, HIB)]
    # the deck it stands on, out to the walk along its side and aft to the after house
    o = [(6.75, -34.3), (7.1, -23.8), (6.0, -16.4), (9.35, -16.4), (9.35, 5.4), (8.35, 10.3), (8.35, 12.75), (5.8, 13.95), (4.3, 16.2)]; slab(R, o, BD, .2); i_ = [(6.55, -34.3), (6.9, -23.8), (6.4, -16.4), (6.9, 4.0), (7.9, 10.3), (7.9, 12.4), (5.3, 13.6), (4.2, 15.4)]; loft(R, i_, D1-.05, i_, BD-.1, 'grey', None)
    loft(R, at(15.1), BD-.02, at(ROOF-.9), ROOF-.9, 'grey', None); n = [(a+.06*(1 if a else 0), b) for a, b in at(ROOF-.9)]; loft(R, at(ROOF-.9), ROOF-.9, HIB, ROOF, 'grey', 'deck'); R.tube([(x, 20.0, z) for x, z in [(s*a, b) for s in (1,) for a, b in at(20.0)]], .03, 5, 'grey')
    R.tube([(-x, 20.0, z) for x, z in at(20.0)], .03, 5, 'grey')
    for s in S2:
        W = lambda v: [(s*a, b) for a, b in at(v)]
        q = W(ROOF-.55); [on(R, q[3], q[4], t, ROOF-.6, win(.62, .5)) for t in (.16, .5, .84)]; [on(R, q[2], q[3], t, ROOF-.6, win(.5, .5)) for t in (.1, .3, .5, .7, .9)]; [on(R, q[1], q[2], t, ROOF-.6, win(.62, .46)) for t in (.55, .72, .89)]; [on(R, q[0], q[1], t, ROOF-.75, win(.55, .44), .12) for t in (.4, .62, .76, .95)]
        q = W(21.0); [on(R, q[2], q[3], t, v, win(.42, .66)) for t, v in ((.3, 21.2), (.62, 20.7))]; q = W(18.3); [on(R, q[2], q[3], t, v, win(.42, .66)) for t, v in ((.14, 18.9), (.45, 18.4), (.78, 17.8))]; [on(R, q[3], q[4], t, v, win(.5, .7)) for t, v in ((.34, 20.6), (.7, 20.8))]; on(R, q[3], q[4], .45, 16.9, win(.5, .7))
        q = W(20.0); [on(R, q[1], q[2], t, 19.9, win(.5, .62)) for t in (.45, .78)]; q = W(16.6); [on(R, q[1], q[2], t, 16.7, win(.5, .66)) for t in (.36, .8)]; [on(R, q[1], q[2], t, BD+.05, dr) for t in (.05, .22)]; [on(R, q[0], q[1], t, 16.9, win(.5, .62)) for t in (.3, .6)]
        q = W(19.6); [on(R, q[0], q[1], t, 18.25, dr) for t in (.62,)]; q = W(19.4); [on(R, q[0], q[1], t, 19.5, win(.5, .6)) for t in (.72, .9)]; q = W(22); on(R, q[0], q[1], .2, 20.75, dr); on(R, q[0], q[1], .84, 23.05, drum_(.24)); hose(R, s*5.15, 22.3, .4, 'x'); hose(R, s*6.95, 16.6, -4.0, 'x')
        # the two galleries one over the other at each side, the upper one's wing going further out
        for y0, y1, g, inn in ((20.65, 21.9, [(5.2, -5.1), (8.0, -5.1), (9.3, -3.8), (9.3, -1.35), (7.75, -.4), (7.8, 5.85), (6.0, 6.8)], [(5.6, 6.8), (4.6, -5.1)]), (18.05, 19.3, [(6.0, -1.5), (7.7, -.5), (7.55, 4.6), (6.1, 5.45)], [(5.8, 5.4), (5.4, -1.5)])):
            q = [(s*x, z) for x, z in g]; a = (q+[(s*x, z) for x, z in inn]); a = a if s > 0 else a[::-1]; slab(R, a, y0, .14, False); bulwark(R, q, y0-.14, y1)
        R.lathe([(0, -.1), (.75, 0), (.95, .5), (.8, 1.0), (.3, 1.3), (0, 1.35)], s*8.45, 20.9, -2.6, 'y', 26, 'grey')
        # the wedge of deck abaft them, the wing of the house over it, the gangway to the mast
        a = [(s*x, z) for x, z in ((4.2, -7.4), (8.9, -7.2), (8.9, -4.7), (5.5, -3.2), (4.2, -3.2))]; a = a if s > 0 else a[::-1]; slab(R, a, 19.0, .16, False); R.add([(s*6.4, 15.2, -6.0), (s*6.4, 18.85, -6.9), (s*6.0, 18.85, -3.4), (s*6.9, 15.2, -5.6)], [(0, 1, 2, 3), (3, 2, 1, 0)], 'grey')
        g = [(5.0, -7.9), (6.65, -7.1), (6.65, -5.1), (4.9, -4.2)]; q = [(s*x, z) for x, z in g]; a = q+[(s*3.6, -4.2), (s*3.6, -7.9)]; a = a if s > 0 else a[::-1]; slab(R, a, 24.0, .12, False); bulwark(R, q, 23.9, 25.05)
        a = [(s*x, z) for x, z in ((4.1, -11.0), (5.6, -11.0), (5.6, -7.0), (4.1, -7.0))]; a = a if s > 0 else a[::-1]; slab(R, a, 21.35, .14, False); bulwark(R, [(s*5.6, -11.0), (s*5.6, -7.0)], 21.2, 22.5); R.stairs((s*7.6, BD, -11.0), (s*7.6, 19.0, -7.4), .8)
        # a small round platform at the front's corner, with its glasses on a stand
        c = (s*5.5, 13.6); q = [(c[0]+1.75*math.sin(s*(a)), c[1]+1.75*math.cos(a)) for a in (-.9, -.35, .2, .75, 1.3, 1.9)]; a = q+[(s*4.6, 12.4), (s*3.6, 13.3)]; a = a if (a[1][0]-a[0][0])*(a[2][1]-a[1][1])-(a[1][1]-a[0][1])*(a[2][0]-a[1][0]) > 0 else a[::-1]; slab(R, a, 18.0, .16, False); R.lathe([(.5, 0), (.5, .1), (.3, .2), (.24, 1.1), (0, 1.1)], s*6.0, 18.0, 14.2, 'y', 18, 'grey'); R.box(1.3, .5, .8, s*6.0, 19.35, 14.2, .05, 'dark'); [R.cyl(.15, 1.1, s*6.0+e, 19.5, 14.4, 'z', 12, .02, 'dark') for e in (-.35, .35)]; R.rungs(s*4.0, BD, 18.0, 14.72, 'z+')
        # the bandstand on its pillar at the head of her side, its radar box and its dish
        a = [(9.35, 5.4), (13.45, 5.45), (13.5, 9.0), (12.3, 10.5), (9.2, 10.6)]; q = [(s*x, z) for x, z in a]; slab(R, q if s > 0 else q[::-1], 15.15, .22, False); bulwark(R, [(s*9.35, 5.4), (s*13.45, 5.45), (s*13.5, 9.0), (s*12.3, 10.5), (s*9.2, 10.6)], 14.95, 16.4)
        lo = [(11.9, 6.0), (13.05, 6.0), (13.05, 8.2), (11.9, 8.2)]; hi = [(10.2, 5.5), (13.4, 5.5), (13.45, 9.6), (10.2, 9.9)]; f = lambda q: [(s*x, z) for x, z in (q if s > 0 else q[::-1])]; loft(R, f(lo), D1-.02, f(lo), 14.0, 'grey', None, False); loft(R, f(lo), 14.0, f(hi), 14.98, 'grey', None, False)
        R.box(1.9, 1.5, 1.9, s*10.9, 15.9, 8.6, .08, 'grey'); R.box(1.6, 1.2, 1.5, s*10.9, 17.25, 8.6, .08, 'grey'); R.box(1.9, .8, 1.0, s*10.9, 18.15, 8.9, .06, 'dark'); R.box(.5, .9, .5, s*11.5, 18.9, 8.3, .05, 'dark'); R.lathe([(.5, -.4), (.5, .0), (.95, .1), (1.05, .55), (.9, 1.05), (.5, 1.35), (0, 1.45)], s*12.3, 15.6, 6.7, 'y', 30, 'grey')
        # the walk along her side from there to the stack, a bulwark at its edge
        bulwark(R, [(s*9.35, -11.7), (s*9.35, 5.4)], BD-.15, 16.5)
    # the house at the back of its roof, windows round it
    lo = [(3.0, -9.8), (5.1, -8.0), (5.1, -3.7), (2.4, -1.9)]; hi = [(2.2, -9.5), (4.1, -7.8), (4.1, -3.6), (1.7, -2.2)]; loft(R, lo, ROOF-.3, hi, 26.5, 'grey', 'deck'); block(R, [(4.6, -9.4), (4.6, -3.9)], BD, ROOF, 'deck')
    for s in S2:
        q = [(s*(a+c)/2, (b+d)/2) for (a, b), (c, d) in zip(lo, hi)]; [on(R, q[1], q[2], t, 25.55, win(.56, .5), .0) for t in (.12, .36, .88)]; on(R, q[1], q[2], .62, 24.1, dr, .12); [on(R, q[2], q[3], t, 25.55, win(.56, .5), .0) for t in (.25, .7)]; on(R, q[0], q[1], .5, 25.55, win(.56, .5), .0)
    # the fore missile director on its ringed deck
    director(R, 4.05, ROOF, 24.45, 0); R.lathe([(3.3, ROOF-.05), (3.5, ROOF+.35), (3.75, ROOF+.6)], 0, 0, 4.05, 'y', 40, 'grey')
    R.box(1.1, .9, 1.1, 2.4, ROOF+.45, 11.0, .12, 'grey'); R.lathe([(.4, 0), (.4, .3), (0, .36)], 2.4, ROOF+.9, 11.0, 'y', 18, 'dark')
    for x, z, h in ((-.6, 12.8, 3.6), (1.4, 12.9, 4.2), (3.0, 9.2, 4.6), (-3.2, 8.6, 4.4), (4.9, .6, 4.6), (4.4, -1.6, 4.6)): whip(R, x, ROOF, z, h)
def whip(p, x, y, z, h, lean=0): p.lathe([(.12, 0), (.12, .2), (.05, .4), (0, .4)], x, y, z, 'y', 10, 'grey'); p.tube([(x, y+.3, z), (x, y+h, z-lean)], .022, 5, 'dark')
def director(R, z, y0, y, way):
    "the big missile director: an eight-sided drum on a round deck, its neck canted over, the great dome looking out of it"
    R.lathe([(3.78, y-.16), (3.8, y-.1), (3.8, y), (0, y)], 0, 0, z, 'y', 48, 'deck'); R.ring(3.8, .06, 0, y-.05, z, 'y', 48, 6, 'grey')
    o = oct(0, z, 2.95); loft(R, o, y-.02, [(x*.985, z+(b-z)*.985) for x, b in o], y+2.3, 'grey', 'grey', False); R.tube([(x*1.01, y+2.3, z+(b-z)*1.01) for x, b in o], .07, 6, 'grey', closed=True); R.lathe([(2.2, y+2.28), (2.1, y+2.75), (0, y+2.75)], 0, 0, z, 'y', 40, 'grey')
    with R.at(T(0, 0, z) @ RY(way)):
        R.door(0, y+.15, 2.72, 'x+', .74, 1.6) if 0 else None; R.push(RY(pi/2)); R.door(0, y+.15, 2.7, 'z+', .74, 1.6); R.pop(); R.push(RY(-pi/2)); R.door(0, y+.15, 2.7, 'z+', .74, 1.6); R.pop()
        with R.at(T(0, y+4.15, -.75) @ RX(-.5) @ Matrix.Scale(.9, 4)):
            R.lathe([(0, -2.3), (1.3, -2.3), (1.95, -1.9), (2.15, -1.2), (2.15, .75), (2.25, .8), (2.25, 1.0), (2.12, 1.05)], ax='z', seg=48, mat='grey'); R.lathe([(2.12, .95)]+[(2.12*math.cos(a), 1.05+1.95*math.sin(a)) for a in [pi/2*i/12 for i in range(12)]]+[(0, 3.0)], ax='z', seg=48, mat='dark')
        for s in S2: R.loft([[(s*(1.15+e), y+2.6, a), (s*(1.15+e), y+4.6, b), (s*(1.15+e), y+4.6, c), (s*(1.15+e), y+2.6, d)] for e, a, b, c, d in ((0, 1.5, .9, -1.5, -1.9), (1.05, 1.3, .6, -1.2, -1.7))], 'grey', caps=True)
        [R.cyl(.34, 1.1, s*2.05, y+3.0, .95, 'z', 18, .04, 'grey') for s in S2]


# ---- the tower mast and her two great aerials ------------------------------------------------------------------------------------------------------------------------
def tower(out):
    M = P('Mast_Tower'); M.crease = 28; out.append(M)
    a = [(2.3, -19.4), (2.5, -23.6), (6.85, -23.8), (6.4, -16.0), (5.6, -9.2)]; b = [(1.15, -20.4), (1.2, -22.2), (2.9, -22.2), (3.1, -16.6), (2.45, -12.0)]; loft(M, a, BD-.05, b, 32.3, 'grey', None)
    f = lambda v: [(lerp(p[0], q[0], (v-BD)/(32.3-BD)), lerp(p[1], q[1], (v-BD)/(32.3-BD))) for p, q in zip(a, b)]
    for v in (18.2, 21.2, 24.2, 27.2, 29.8): [M.tube([(s*(x+.0), v, z) for x, z in f(v)[1:]], .035, 5, 'grey') for s in S2]                          # the white weld lines round it
    # its head: wider over a ledge, drawn in to the top, with a nose aft that carries two dark panes
    slab(M, [(1.3, -23.6), (3.5, -23.0), (3.75, -16.6), (3.0, -11.5)], 32.35, .14); c = [(1.75, -25.4), (3.0, -22.0), (3.2, -16.6), (2.55, -11.9)]; d = [(1.46, -22.9), (1.75, -21.6), (2.0, -17.2), (1.55, -13.1)]
    loft(M, [(1.2, -22.5), (2.9, -22.4), (3.05, -16.6), (2.4, -12.0)], 30.2, c, 33.0, 'grey', None); loft(M, c, 33.0, d, 37.3, 'grey', None); slab(M, [(1.7, -24.4), (2.6, -23.0), (2.4, -17.0), (1.9, -12.6)], 37.42, .16)
    for s in S2: V = [(s*(.16+k*lerp(1.3, 1.05, t)), lerp(33.35, 36.95, t), lerp(-25.24, -23.1, t)-.02) for t in (0, 1) for k in (0, 1)]; M.add(V, [(0, 1, 3, 2) if s < 0 else (1, 0, 2, 3)], 'glass'); M.tube([V[0], V[1], V[3], V[2]], .06, 6, 'grey', closed=True)
    # two round decks with their drums before and abaft, and the neck of the aerials' post
    for z, y, k in ((-8.9, 38.3, 0), (-21.0, 38.45, 1)):
        o = oct(0, z, 2.35, n=10); slab(M, o, y, .14, False); M.lathe([(0, y-.9), (.5, y-.8), (1.6, y-.14)], 0, 0, z, 'y', 24, 'grey') if not k else block(M, [(-1.3, z-1.5), (1.3, z-1.5), (1.3, z+1.5), (-1.3, z+1.5)], 37.4, y-.13, None, False); M.lathe([(1.2, y-.01), (1.2, y+.9), (1.05, y+1.15), (0, y+1.15)], 0, 0, z, 'y', 30, 'grey'); [M.cube(.18, .05, 1.5, q*.5, y+1.17, z, 'dark') for q in (-1, 0, 1)]
    M.box(1.0, .5, 4.4, 0, 37.55, -11.0, .05, 'grey'); M.lathe([(2.35, 37.4), (2.3, 37.7), (1.05, 40.2), (.98, 40.35), (.92, 44.4), (.92, 45.0), (0, 45.0)], 0, 0, -15.1, 'y', 14, 'grey')
    # what hangs on its side: ladders, doors, platforms, the ball radomes in pairs
    for s in S2:
        W = lambda v: [(s*x, z) for x, z in f(v)]; X = lambda v, z: (lambda q: (lambda t: lerp(q[3][0], q[2][0], t) if z < q[3][1] else lerp(q[3][0], q[4][0], (z-q[3][1])/(q[4][1]-q[3][1])))((q[3][1]-z)/(q[3][1]-q[2][1])))(f(v))
        for z, v0, v1 in ((-12.4, 15.3, 28.4), (-20.0, 15.3, 32.0)):
            for e in S2: M.tube([(s*(X(v, z)+.16), v, z+e*.24) for v in (v0, (v0+v1)/2, v1)], .05, 5, 'dark')
            n = int((v1-v0)/.34); [M.rod((s*(X(lerp(v0, v1, i/n), z)+.16), lerp(v0, v1, i/n), z-.24), (s*(X(lerp(v0, v1, i/n), z)+.16), lerp(v0, v1, i/n), z+.24), .03, 4, 'dark') for i in range(n+1)]
        for v, z0, z1, w in ((24.1, -19.4, -14.8, 1.1), (18.0, -19.4, -13.9, 1.1)):
            x0, x1 = X(v, z0), X(v, z1); q = [(s*(x0-.3), z0), (s*(x0+w), z0), (s*(x1+w), z1), (s*(x1-.3), z1)]; slab(M, q if s > 0 else q[::-1], v, .1, False, 'dark')
        for v, z in ((29.35, -14.6), (27.3, -14.6), (22.85, -16.3), (20.7, -16.3)): ball(M, s*(X(v, z)+.95), v, z, s); [M.box(1.0, .5, .5, s*(X(v, z)+.3), v, z+e, .05, 'dark') for e in (-1.1, 1.1)]; M.box(1.1, .12, 2.6, s*(X(v-.9, z)+.3), v-.92, z, .03, 'grey')
        for v, z in ((25.05, -17.6), (18.95, -19.6), (15.25, -19.0)): M.push(T(s*(X(v+.8, z)+.03), v, z) @ RY(s*pi/2) @ RX(-.226)); M.door(0, 0, 0, 'z+'); M.pop()
        for v, z, h in ((20.1, -21.6, 2.3), (17.2, -21.8, 1.2)): M.push(T(s*(X(v, z)+.06), v, z) @ RY(s*pi/2) @ RX(-.226)); grille(1.6, h, 10 if h > 2 else 6)(M); M.pop()
        hose(M, s*(X(16.7, -17.0)+.1), 16.7, -17.0, 'x')
        for v, z in ((21.5, -10.6), (24.4, -10.9), (18.5, -10.3)): M.push(T(s*(X(v, z)+.03), v, z) @ RY(s*pi/2)); win(.4, .5)(M); M.pop()
        # boxes and pots about its head
        for x, y, z, w, h, l in ((3.3, 32.4, -11.2, .9, 1.7, .9), (3.4, 32.4, -13.3, .6, .9, .6), (3.55, 32.4, -17.4, .8, 1.3, .9), (3.2, 32.4, -22.4, .9, 1.9, .9), (3.0, 32.4, -21.0, .6, 1.0, .6)): M.loft([[(s*x+a*w/2*k, v, z+b*l/2*k) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for v, k in ((y, 1), (y+h, .8))], 'dark', caps=True)
        q = [(s*2.2, -18.3), (s*3.6, -18.3), (s*3.6, -15.9), (s*2.2, -15.9)]; slab(M, q if s > 0 else q[::-1], 34.9, .1, False); [M.loft([[(s*3.0-.35*k, v, z-.35*k), (s*3.0+.35*k, v, z-.35*k), (s*3.0+.35*k, v, z+.35*k), (s*3.0-.35*k, v, z+.35*k)] for v, k in ((34.9, .8), (36.5, 1.1))], 'dark', caps=True) for z in (-17.5, -16.6)]; M.box(1.7, 1.3, 1.1, s*2.2, 35.4, -10.9, .04, 'dark'); M.box(2.0, .1, 1.5, s*2.2, 34.7, -10.8, .02, 'grey')
        M.box(1.3, 1.5, 1.7, s*2.6, 29.6, -23.2, .05, 'dark'); M.box(1.9, .1, 2.1, s*2.5, 28.8, -23.2, .02, 'grey')
        # the yards, boxed in lattice plate
        M.beam((s*1.8, 32.9, -11.0), (s*5.6, 32.5, -7.2), .5, .55, 'grey'); M.beam((s*2.0, 31.0, -11.0), (s*4.4, 30.3, -8.0), .5, .6, 'grey'); M.beam((s*1.4, 34.1, -11.0), (s*.3, 33.7, -7.7), .5, .5, 'grey')
        # halyards from the yard
        [M.tube([(s*(4.6+.2*i), 32.4, -8.1+.2*i), (s*(6.6+.5*i), 24.1, -6.2+.3*i)], .014, 3, 'dark') for i in range(4)]
    M.beam((0, 32.4, -7.5), (0, 35.9, -7.5), .6, .7, 'grey')
    aerials(out)
def lattice(A, u, v, c, n=(8, 5)):
    "a mesh reflector: thin plate with its bars over it. c(s, t) gives the place"
    V = [c(i/n[0], j/n[1]) for i in range(n[0]+1) for j in range(n[1]+1)]; w = n[1]+1; F_ = [(i*w+j, i*w+j+1, (i+1)*w+j+1, (i+1)*w+j) for i in range(n[0]) for j in range(n[1])]; A.add(V, F_, 'grey'); A.add([tuple(Vector(q)+u) for q in V], [f[::-1] for f in F_], 'grey')
    for i in range(0, n[0]+1, v): A.tube([tuple(Vector(c(i/n[0], j/n[1]))+u*2.2) for j in range(w)], .035, 4, 'dark'); A.tube([tuple(Vector(c(i/n[0], j/n[1]))-u*1.2) for j in range(w)], .03, 4, 'dark')
    for j in range(0, w, v): A.tube([tuple(Vector(c(i/n[0], j/n[1]))+u*2.2) for i in range(n[0]+1)], .035, 4, 'dark'); A.tube([tuple(Vector(c(i/n[0], j/n[1]))-u*1.2) for i in range(n[0]+1)], .03, 4, 'dark')
def aerials(out):
    A = P('Aerials'); A.crease = 24; out.append(A); Z = -15.1
    A.lathe([(1.0, 44.9), (1.1, 45.1), (1.1, 45.5), (.7, 45.8), (.6, 46.6), (.75, 47.0), (.5, 47.5), (0, 47.6)], 0, 0, Z, 'y', 20, 'grey'); A.box(.6, 1.5, .5, 0, 48.2, Z, .05, 'grey'); A.box(1.6, .18, 2.6, 0, 46.2, Z+.7, .04, 'grey')
    # the great one: a tall reflector laid back twenty degrees, hollow across, pointed at head and foot; its feed a frame that runs up before it
    lo, hi = Vector((0, 39.9, -10.5)), Vector((0, 50.2, -14.0)); d = (hi-lo).normalized(); n = Vector((0, -d.z, d.y)); n = n if n.z > 0 else -n; H_ = (hi-lo).length; ln = lambda q: lambda t: next(lerp(a[1], b[1], (t-a[0])/(b[0]-a[0])) for a, b in zip(q, q[1:]) if t <= b[0]+1e-9); half = ln([(0, 1.9), (.42, 4.05), (.55, 4.05), (1, 2.0)]); dep = lambda x: .72*abs(x)
    def c(t, q): w = half(t); x = (2*q-1)*w; return tuple(lo+d*(H_*t)+n*dep(x)+Vector((x, 0, 0)))
    for s in S2: lattice(A, -n*.05, 1, lambda t, q, s=s: (lambda w: tuple(lo+d*(H_*t)+n*(.72*w)+Vector((s*w, 0, 0))))(lerp(.3, half(t), q)), (12, 5))        # two flat leaves set to one another like an open book, a slit between them
    A.beam(tuple(lo-n*.12), tuple(hi-n*.12), .22, .12, 'grey')
    f0, f1 = lo+n*2.75+d*.9, hi+n*2.75+d*.9
    for q in (-.32, .32): A.beam(tuple(f0+Vector((q, 0, 0))), tuple(f1+Vector((q, 0, 0))), .2, .2, 'grey')
    [A.rod(tuple(f0+(f1-f0)*t+Vector((-.32, 0, 0))), tuple(f0+(f1-f0)*t+Vector((.32, 0, 0))), .05, 5, 'grey') for t in [i/12 for i in range(13)]]; [A.rod(tuple(f0+(f1-f0)*t), tuple(lo+d*(H_*t)), .055, 6, 'dark') for t in (.02, .3, .7)]
    a = hi+d*1.0; A.tube([tuple(a-n*.2+Vector((.0, -2.6, -.3))), tuple(a-n*.2), tuple(a+n*.3+d*.35), tuple(a+n*2.9+d*.35), tuple(a+n*3.4+d*.1), tuple(a+n*3.4-d*.9), tuple(a+n*2.8-d*1.1)], .17, 9, 'grey'); A.beam(tuple(a+n*.1+d*.45), tuple(a+n*2.9+d*.45), .9, .3, 'grey'); A.beam(tuple(a+n*.6+d*.5), tuple(a+n*.6+d*2.0), .55, .55, 'grey')
    for s in S2: A.beam((s*.5, 46.0, Z+.9), tuple(lo+d*(H_*.28)+Vector((s*1.0, 0, -.1))), .22, .5, 'grey'); A.beam((s*.5, 46.4, Z+.6), tuple(lo+d*(H_*.72)+Vector((s*.9, 0, -.1))), .18, .3, 'grey'); A.loft([[(s*(.85+e), 46.1, Z+1.9), (s*(.85+e), 46.1, Z+.6), (s*(.85+e), 42.2, Z+3.9)] for e in (0, .1)], 'grey', caps=True)
    A.tube([(0, 46.5, Z+.5), (0, 49.4, Z+.55), (0, 50.0, Z+1.3)], .16, 8, 'grey')
    # the lesser one abaft it, a broad hollow plate looking aft and up, its horn on an arm below
    o = Vector((0, 44.6, -19.4)); d = Vector((0, .87, .5)).normalized(); n = Vector((0, .5, -.87)).normalized(); half = ln([(0, 2.2), (.25, 3.3), (.5, 3.8), (.75, 3.3), (1, 1.7)])
    def c2(t, q): w = half(t); x = (2*q-1)*w; return tuple(o+d*((t-.5)*5.4)+n*(.12*x*x+.09*((t-.5)*5.4)**2)+Vector((x, 0, 0)))
    V = [c2(i/10, j/10) for i in range(11) for j in range(11)]; F_ = [(i*11+j, i*11+j+1, (i+1)*11+j+1, (i+1)*11+j) for i in range(10) for j in range(10)]; A.add(V, F_, 'grey'); A.add([tuple(Vector(q)-n*.14) for q in V], [f[::-1] for f in F_], 'grey'); rim = [c2(i/10, 0) for i in range(11)]+[c2(1, j/10) for j in range(1, 11)]+[c2(1-i/10, 1) for i in range(1, 11)]+[c2(0, 1-j/10) for j in range(1, 10)]; A.tube([tuple(Vector(q)-n*.07) for q in rim], .1, 6, 'grey', closed=True)
    for s in S2: A.loft([[(s*(.6+e), 47.0, Z-.5), (s*(1.3+e), 45.6, Z-3.4), (s*(1.5+e), 42.3, Z-3.3), (s*(1.1+e), 42.3, Z-2.2), (s*(.6+e), 44.6, Z-.7)] for e in (0, .12)], 'grey', caps=True)
    A.box(1.6, 2.6, 1.2, 0, 44.6, -17.6, .1, 'grey'); A.tube([(0, 46.3, Z-.6), (0, 46.3, Z-2.4), (0, 45.9, Z-2.8), (0, 42.1, Z-2.8), (0, 41.7, Z-3.3), (0, 41.6, Z-5.0), (0, 41.9, Z-7.3), (0, 42.5, Z-7.9)], .17, 9, 'grey'); A.loft([[(x, y, z) for x, y in ((-w, v-h), (w, v-h), (w, v+h), (-w, v+h))] for z, w, h, v in ((Z-7.4, .9, .5, 43.0), (Z-7.9, .7, .35, 42.9))], 'grey', caps=True); A.loft([[(-.9, 41.5, Z-3.6), (.9, 41.5, Z-3.6), (.9, 41.9, Z-3.4), (-.9, 41.9, Z-3.4)], [(-.3, 41.9, Z-7.3), (.3, 41.9, Z-7.3), (.3, 42.1, Z-7.3), (-.3, 42.1, Z-7.3)]], 'grey', caps=True)


# ---- her waist: the stacks, boats, rafts -----------------------------------------------------------------------------------------------------------------------------
def waist(out):
    W = P('Waist'); W.crease = 30; out.append(W)
    o = [(8.35, -34.2), (9.0, -22.4), (9.95, -14), (9.95, 2.4)]; slab(W, o, D1, .18); i_ = [(7.6, -34.2), (8.2, -22.4), (8.9, -14), (8.9, 2.4)]; loft(W, i_, lambda x, z: MN(z)-.1, i_, D1-.1, 'grey', None)
    for s in S2:
        f = lambda q: [(s*x, z) for x, z in (q if s > 0 else q[::-1])]
        # the stack at her side with its head of plate, joined to the walk
        loft(W, f([(10.7, -15.5), (13.0, -15.5), (13.08, -12.4), (10.7, -12.4)]), MN(-14)-.1, f([(10.75, -15.3), (13.05, -15.2), (13.05, -12.6), (10.8, -12.6)]), 14.8, 'grey', None, False); loft(W, f([(10.8, -15.2), (13.05, -15.2), (13.05, -12.6), (10.8, -12.6)]), 14.8, f([(10.0, -16.0), (13.3, -15.4), (13.3, -12.2), (10.0, -11.8)]), 15.2, 'grey', None, False)
        h = [(6.3, -17.2), (10.6, -16.6), (13.35, -15.2), (13.35, -12.2), (9.35, -11.7), (6.3, -11.7)]; slab(W, f(h), BD+.02, .2, False); bulwark(W, [(s*x, z) for x, z in ((7.2, -17.1), (10.6, -16.6), (13.35, -15.2), (13.35, -12.2), (9.35, -11.7))], BD-.15, 16.45)
        W.lathe([(1.25, BD), (1.25, 16.6), (1.15, 16.65), (1.12, 18.5), (1.2, 18.55), (1.2, 18.75), (1.0, 18.75), (1.0, 18.2), (0, 18.2)], s*12.0, 0, -13.75, 'y', 36, 'dark'); [W.box(.06, .8, 2.6, s*13.12, v, -13.9, .01, 'black') for v in (13.0, 14.1)]
        # the davits bent in over the deck and out again, the covered boat between them
        for z in (-.1, -9.3): q = [(13.0, MN(z)+.02), (12.6, 10.6), (11.2, 12.6), (10.55, 13.8), (10.75, 15.1), (11.5, 16.1), (12.4, 16.5)]; [W.beam((s*a[0], a[1], z), (s*b_[0], b_[1], z), .3, .62, 'grey') for a, b_ in zip(q, q[1:])]; [W.tube([(s*(x+.13), y, z+e) for x, y in q], .07, 6, 'grey') for e in (-.3, .3)]; [W.beam((s*x, y, z-.24), (s*x, y, z+.24), .09, .12, 'dark') for x, y in q[1:]]; W.box(.9, .2, 1.1, s*12.9, MN(z)+.1, z, .03, 'grey'); W.beam((s*9.0, D1+.05, z), (s*10.6, 13.9, z), .14, .16, 'grey')
        b = [(8.95, -6.3), (11.1, -6.3), (11.1, -1.0), (8.95, -1.0)]; loft(W, f(b), MN(-3)-.02, f([(9.1, -6.2), (10.7, -6.2), (10.7, -1.1), (9.1, -1.1)]), 12.35, 'grey', 'white', False); W.cube(.05, .07, 5.3, s*11.05, 11.2, -3.65, 'grey'); [W.cube(.08, 3.1, .12, s*10.95, MN(-3)+1.5, z, 'grey') for z in (-5.6, -3.7, -1.7)]
        for z in (17.9, 15.9, 13.9, 11.9, 9.9): canister(W, 12.7, D1, z, s)
        for z in (3.3, 1.5, -1.6, -3.5, -5.4, -7.3): canister(W, 12.35, MN(z), z, s)
        for z in (28.2, 25.8, -18.8, -20.8): canister(W, 12.0 if z > 0 else 12.4, MN(z), z, s)
        c = [(7.1, -29.5), (9.1, -29.5), (9.1, -24.8), (7.1, -24.8)]; loft(W, f(c), D1, f(c), 14.65, 'grey', 'grey', False); [W.cube(.05, 2.05, .07, s*9.13, 13.6, z, 'grey') for z in (-27.9, -26.3)]
        for z in (-25.0, -32.0): q = [(12.6, MN(z)), (12.3, 10.4), (11.2, 11.8), (11.3, 13.0), (12.2, 13.5)]; W.tube([(s*x, y, z) for x, y in q], .1, 7, 'grey'); W.box(.6, .16, .7, s*12.6, MN(z)+.08, z, .03, 'grey')
        W.loft([[(s*(x), MN(-33)+a, -33.4+b) for a, b in ((0, 0), (0, 1.0), (1.3, .5))] for x in (11.9, 12.05)], 'grey', caps=True)
        # the crane and its latticed jib laid forward; the boat under it
        z = -42.7; x = s*10.5; v = MN(z); W.box(2.0, .3, 2.2, x, v+.14, z, .05, 'grey'); W.loft([[(x+a, y, z+b) for a, b in ((-.75, -.9), (.75, -.9), (.75, .8*k), (-.75, .8*k))] for y, k in ((v+.28, 1), (v+3.3, .5))], 'grey', caps=True); W.box(1.2, .9, 1.4, x, v+3.5, z+.1, .06, 'grey'); j0, j1 = Vector((x, v+2.2, z+.9)), Vector((s*7.2, 17.9, -31.0))
        for e in S2:
            for k in (0, .8): W.beam(tuple(j0+Vector((e*.5, k, 0))), tuple(j1+Vector((e*.22, k*.35, 0))), .17, .2, 'grey')
            [W.beam(tuple(j0.lerp(j1, i/9)+Vector((e*lerp(.5, .22, i/9), 0 if i % 2 else lerp(.8, .28, i/9), 0))), tuple(j0.lerp(j1, (i+1)/9)+Vector((e*lerp(.5, .22, (i+1)/9), lerp(.8, .28, (i+1)/9) if i % 2 else 0, 0))), .1, .1, 'grey') for i in range(9)]
        [W.cube(1.0-.06*i, .06, .1, *tuple(j0.lerp(j1, i/9)), 'grey') for i in range(10)]; W.rod(tuple(j1), (j1.x, 15.2, j1.z), .02, 4, 'dark'); W.box(.3, .4, .3, j1.x, 15.0, j1.z, .04, 'dark')
        W.whaleboat(s*8.3, v+.5, -38.3, 5.6, 1.9, .9); [W.box(1.5, .5, .16, s*8.3, v+.25, zz, .02, 'grey') for zz in (-40.2, -36.4)]
        # the two big drums between mast and after house
    for x, y, z in ((-.9, 16.75, -31.6), (-.9, 18.35, -30.6)): W.lathe([(0, -1.9), (.5, -1.85), (.78, -1.5), (.8, 1.5), (.5, 1.85), (0, 1.9)], x, y, z, 'x', 26, 'grey'); [W.ring(.82, .04, x+e, y, z, 'x', 26, 5, 'grey') for e in (-.9, .9)]
    for x in (-2.0, .2): W.loft([[(x+e, BD, z) for e in (-.1, .1)]+[(x+e, 17.9, z2) for e in (.1, -.1)] for z, z2 in ((-33.0, -31.6), (-29.8, -29.9))], 'grey', caps=True)
    for s in S2:
        # the rocket throwers on her quarter with their blast screen, two low lids and a drum farther aft
        v = MN(-53); W.lathe([(.6, 0), (.6, .12), (.35, .2), (.3, .8), (0, .8)], s*10.6, v, -53.0, 'y', 20, 'grey')
        with W.at(T(s*10.6, v+1.15, -53.0) @ RY(s*.9) @ RX(-.35)): [W.cyl(.13, 1.7, (i-1)*.42, j*.4, 0, 'z', 14, .02, 'grey') for i in range(3) for j in range(2)]; W.box(1.3, .12, .5, 0, .2, 0, .02, 'grey')
        W.loft([[(s*(9.4+a), v, -50.6+a*1.2), (s*(9.4+a+.1), v+1.1, -50.9+a*1.2), (s*(9.4+a), v+1.05, -51.0+a*1.2), (s*(9.4+a-.1), v, -50.7+a*1.2)] for a in (0, 1.6)], 'grey', caps=True)
        for z in (-62.0, -70.0): W.box(1.5, .45, 1.7, s*8.9, MN(z)+.2, z, .06, 'dark'); W.box(1.5, .1, .7, s*8.9, MN(z)+.46, z+.3, .03, 'grey')
        W.lathe([(0, -.5), (.4, -.5), (.4, .5), (0, .5)], s*9.1, MN(-66)+.42, -66.3, 'x', 20, 'grey')
    for s in S2:
        for z in (21.0, -24.0, -45.5, -80.5): bitts(W, s*(ME(z)-1.0), MN(z), z)


# ---- her after house, its mast and director ------------------------------------------------------------------------------------------------------------------------
def after(out):
    H = P('After_House'); H.crease = 30; out.append(H)
    lo = [(1.0, -62.2), (3.4, -62.0), (7.0, -56.6), (7.2, -53.0), (7.0, -45.0), (6.7, -34.3), (5.9, -34.1)]; mid = [(1.0, -61.8), (2.9, -61.6), (6.45, -56.45), (6.55, -53.0), (6.85, -45.0), (6.6, -36.0), (5.8, -34.9)]; loft(H, lo, lambda x, z: MN(z)-.1, mid, AD, 'grey', 'deck')
    top = [(3.6, -53.2), (5.6, -51.4), (6.3, -48.0), (6.72, -44.5), (6.5, -37.9), (5.75, -35.5)]; loft(H, [(3.7, -53.3), (6.2, -52.6), (6.65, -48.0), (6.85, -44.5), (6.6, -37.4), (5.8, -34.95)], AD-.3, top, AR, 'grey', 'deck'); loft(H, [(.9, -61.4), (3.55, -56.9), (4.15, -54.0), (4.15, -50.0)], AD-.02, [(.85, -61.2), (3.45, -56.8), (4.0, -54.0), (4.0, -50.0)], 17.3, 'grey', 'deck')
    lo2, hi2 = [(.8, -62.7), (2.2, -60.7), (3.1, -57.2), (2.5, -55.2)], [(.35, -62.9), (1.1, -61.2), (2.5, -57.8), (2.0, -55.5)]; loft(H, [(.9, -61.9), (2.4, -60.2), (3.1, -57.2), (2.4, -55.2)], AD, lo2, 16.9, 'grey', None); loft(H, lo2, 16.9, hi2, 18.55, 'grey', 'deck')
    for s in S2:
        W = lambda q: [(s*x, z) for x, z in q]; q = W([(.85, -62.75), (2.1, -60.8), (3.1, -57.4)]); [on(H, q[0], q[1], t, 17.75, win(.6, .8), .0) for t in (.25, .72)]; on(H, q[1], q[2], .3, 17.7, win(.6, .7), .0); q = W([(2.9, -61.6), (6.45, -56.45), (6.55, -53.0), (6.85, -45.0), (6.6, -36.0)]); [on(H, q[0], q[1], t, 13.9, win(.5, .6), .12) for t in (.3, .55)]; [on(H, q[1], q[2], t, 14.0, win(.5, .6), .1) for t in (.3, .65)]
        [on(H, q[3], q[4], t, v, win(.5, .62), .06) for t, v in ((.02, 13.2), (.28, 13.2), (.28, 15.2))]; on(H, q[3], q[4], .68, 15.5, grille(2.9, 2.0, 10), .12); [on(H, q[3], q[4], t, 16.75, drum_(.24), .02) for t in (.5, .72)]; [on(H, q[2], q[3], t, MN(-50)+.1, dr, .28) for t in (.25, .8)]; on(H, q[2], q[3], .5, 13.3, win(.5, .62), .14); on(H, q[2], q[3], .62, 14.7, dr, .05); hose(H, s*7.05, 11.0, -49.5, 'x'); H.rungs(s*7.0, MN(-55), AD, -55.0, 'x+' if s > 0 else 'x-')
        a = [(6.2, -52.6), (7.7, -52.2), (7.85, -48.2), (6.4, -47.1)]; q = W(a); slab(H, q if s > 0 else q[::-1], 14.55, .14, False); bulwark(H, q, 14.4, 15.65)
        H.box(1.2, .2, 1.2, s*5.0, AR+.1, -44.9, .04, 'grey'); H.lathe([(.3, AR+.1), (.3, AR+1.0), (0, AR+1.0)], s*5.0, 0, -44.9, 'y', 16, 'grey'); H.lathe([(0, -.75), (.75, -.75), (.82, -.6), (.82, .55), (.6, .75), (0, .8)], s*5.0, AR+1.75, -44.9, 'x', 26, 'grey')
        H.lathe([(.35, AR), (.35, AR+.12), (.22, AR+.2), (.2, AR+1.1), (0, AR+1.1)], s*4.6, 0, -40.0, 'y', 16, 'grey'); H.box(.9, .5, .7, s*4.6, AR+1.35, -40.0, .05, 'dark')
    # the gun house abaft it
    g = [(4.9, -73.0), (3.0, -72.9), (5.1, -67.9), (5.3, -56.8)]; g = [(0, -72.5), (2.75, -72.5), (5.0, -67.9), (5.35, -57.0)]; G = [(0, -73.05), (3.0, -73.05), (5.0, -67.5), (5.3, -56.6)]; q = mirror(g)
    o = [(4.6, -72.9), (4.95, -67.9), (5.35, -57.0)]; loft(H, [(4.9, -73.1), (5.05, -67.9), (5.45, -57.0)], lambda x, z: MN(z)-.1, o, 12.0, 'grey', 'deck')
    for s in S2:
        q = [(s*x, z) for x, z in o]; [on(H, q[1], q[2], t, 10.9, drum_(.24), .05) for t in (.12, .22, .32)]; [hose(H, s*(5.1+.15*k), 10.8, z, 'x') for k, z in ((.5, -61.5), (.2, -65.0))]; on(H, q[1], q[2], .86, MN(-58)+.1, dr, .08); [hose(H, s*a, 10.7, -73.12, 'z') for a in (1.5, 3.4)]
    # the trunk the after mast and director stand on
    loft(H, [(3.0, -53.4), (3.3, -36.1)], AR-.05, [(2.2, -52.6), (2.5, -36.9)], 18.9, 'grey', 'deck'); [(on(H, (s*2.9, -52), (s*3.0, -37), t, 18.2, drum_(.22), .0), ) for s in S2 for t in (.25, .4)]
    A = P('After_Mast'); A.crease = 28; out.append(A); Z = -41.4
    loft(A, [(2.3, -45.6), (2.4, -38.7)], 18.85, [(.95, -42.9), (.95, -40.2)], 27.6, 'grey', None); loft(A, [(.95, -42.9), (.95, -40.2)], 27.6, [(1.5, -43.4), (1.5, -39.6)], 28.5, 'grey', None); slab(A, oct(0, Z, 3.0, 2.9, 10), 28.65, .16, False); A.tube([(s*x, 22.6, z) for s, x, z in ((1, 1.8, -44.8), (1, 1.85, -38.4), (-1, 1.85, -38.4), (-1, 1.8, -44.8))], .035, 5, 'grey', closed=True)
    for s in S2:
        for x in (-.55, .55): A.tube([(s*(2.55-.0), 18.9, Z+x), (s*1.15, 27.4, Z+x)], .03, 5, 'rail')
        [A.rod((s*lerp(2.55, 1.15, i/24), lerp(18.9, 27.4, i/24), Z-.55), (s*lerp(2.55, 1.15, i/24), lerp(18.9, 27.4, i/24), Z-.9), .02, 4, 'rail') for i in range(25)]
        q = [(s*1.3, -44.0), (s*2.9, -43.6), (s*2.9, -39.2), (s*1.3, -38.8)]; slab(A, q if s > 0 else q[::-1], 25.3, .1, False); [A.loft([[(s*2.5-.4*k, v, z-.35*k), (s*2.5+.4*k, v, z-.35*k), (s*2.5+.4*k, v, z+.35*k), (s*2.5-.4*k, v, z+.35*k)] for v, k in ((25.3, .5), (26.4, 1))], 'dark', caps=True) for z in (-42.9, -41.4, -39.9)]
        for y, l in ((28.4, 5.4), (27.5, 5.8), (25.6, 5.0)): A.beam((s*.6, y, -42.9), (s*l*.55, y+.25, -47.2), .26, .34, 'grey')
        A.beam((s*.8, 27.3, -40.2), (s*3.4, 26.6, -38.4), .24, .3, 'grey')
        A.tube([(s*3.05, 25.0, -47.2), (s*3.05, 33.2, -47.2)], .05, 6, 'grey')
    # the plate aerial, back to back with its horn, turned a little to port; the raked post beside it with a flat spread of dipoles
    with A.at(T(0, 28.65, -40.9) @ RY(1.1)):
        A.lathe([(.55, 0), (.55, .15), (.36, .25), (.34, 3.6), (.5, 3.7), (.5, 4.1), (0, 4.1)], 0, 0, 0, 'y', 24, 'grey'); A.box(1.0, .9, 1.2, 0, 3.9, 0, .06, 'grey')
        def c(t, q): x, y = (2*q-1)*2.35, (t-.5)*4.3; return (x, 3.3+y, 1.15+.05*x*x-.1*y)
        lattice(A, Vector((0, 0, -.05)), 1, c, (7, 7)); [A.beam((e*1.3, 1.5, .95), (e*1.3, 5.2, .7), .12, .1, 'grey') for e in S2]; [A.beam((-1.3, y, .85), (1.3, y, .85), .12, .1, 'grey') for y in (2.0, 3.4, 4.9)]; A.box(1.8, .22, .5, 0, 5.75, .9, .03, 'grey'); A.lathe([(0, -2.9), (.55, -2.9), (.75, -2.6), (.82, -1.5), (1.05, -.9), (.6, -.3), (0, -.3)], 0, 4.4, 0, 'z', 26, 'grey'); A.tube([(0, 3.4, -.4), (0, 2.9, -1.1), (0, 2.9, -2.2), (0, 3.6, -2.6)], .12, 8, 'grey')
    A.loft([[(x, y, z) for x, z in ((-.35, z-.4), (.35, z-.4), (.35, z+.5), (-.35, z+.5))] for y, z in ((21.0, -38.3), (28.8, -36.5), (32.9, -36.3))], 'grey', caps=True); A.beam((0, 21.0, -38.3), (0, 18.9, -37.9), .7, .9, 'grey')
    A.tube([(0, 32.9, -36.3), (0, 34.4, -35.6)], .07, 6, 'grey'); A.tube([(0, 32.9, -36.3), (0, 34.3, -37.4)], .06, 6, 'grey'); q = [(0, 34.75, -31.6), (1.1, 34.35, -37.6), (-1.1, 34.35, -37.6)]; A.tube(q, .07, 6, 'grey', closed=True); A.tube([(0, 34.75, -31.6), (0, 34.35, -37.6)], .06, 6, 'grey'); [A.rod((-w, lerp(34.75, 34.35, t), lerp(-31.6, -37.6, t)), (w, lerp(34.75, 34.35, t), lerp(-31.6, -37.6, t)), .035, 5, 'dark') for t, w in [(i/12, 1.35-.07*i*.4) for i in range(1, 13)]]
    loft(H, [(3.3, -54.2), (3.3, -47.2)], AR-.02, [(2.5, -53.2), (2.5, -48.2)], 20.6, 'grey', 'grey'); H.lathe([(2.6, 19.8), (2.7, 20.6), (3.9, 21.3)], 0, 0, -50.7, 'y', 40, 'grey'); director(H, -50.7, 19, 21.5, pi)
    mount_(H, 0, 18.55, -59.4, pi); [whip(H, x, y, z, h) for x, y, z, h in ((2.2, AR, -53.2, 6.5), (4.6, 12.0, -62.5, 6.8), (-4.4, 12.0, -66.0, 6.5), (4.6, 12.0, -71.5, 6.5), (-5.6, MN(-74), -74.0, 13.0), (-8.6, MN(-60), -60.0, 13.0), (-9.6, MN(-81), -81.0, 13.0), (-9.4, MN(-50), -50.0, 12.0), (6.1, AR, -37.5, 6), (-6.1, AR, -41, 6))]


# ---- her quarterdeck -----------------------------------------------------------------------------------------------------------------------------------------------------
def quarter(out):
    Q = P('Quarterdeck'); Q.crease = 32; out.append(Q); y0, y1 = QD(ZA0)-.05, MN(ZA0)
    V = [(13.55, y0, ZA0), (-13.55, y0, ZA0), (-13.55, y1, ZA0), (13.55, y1, ZA0)]; Q.add(V, [(0, 1, 2, 3)], 'grey'); Q.tube(V[2:], .05, 6, 'grey')                       # the break
    Q.add([(x, lerp(y0+.1, y1-.1, v), ZA0-.02) for v in (0, 1) for x in (2.4, -2.4)], [(0, 1, 3, 2)], 'grey'); [hose(Q, x, 8.5, ZA0-.1, 'z') for x in (5.2, 7.6, -5.2, -7.6, 10.2, -10.2)]
    for s in S2:
        Q.stairs((s*11.6, QD(-85), -86.2), (s*11.6, y1, ZA0), .8)
        # the after close-in guns' houses, in two steps, a screen curved up before them
        for z0, z1, h, x0, x1 in ((-97.7, -91.6, 8.55, 8.0, 12.2), (-102.2, -97.7, 7.75, 8.4, 12.4)):
            q = [(x0, z0), (x1, z0), (x1, z1), (x0, z1)]; q = [(s*x, z) for x, z in (q if s > 0 else q[::-1])]; loft(Q, q, QD(z0)-.05, [(a-math.copysign(.1, a-s*(x0+x1)/2), b) for a, b in q], h, 'grey', 'deck', False)
        Q.loft([[(s*x, y, z) for x in (7.8, 12.3)]+[(s*x, y, z-.12) for x in (12.3, 7.8)] for y, z in ((QD(-90)-.02, -91.2), (8.2, -91.0), (8.9, -90.6), (9.35, -89.9))], 'grey', caps=True); Q.door(s*8.0, QD(-94)+.05, -94.2, 'x-' if s > 0 else 'x+', .7, 1.2)
        v = QD(-103.6); Q.lathe([(0, -.6), (.48, -.6), (.48, .6), (0, .6)], s*11.2, v+.6, -103.9, 'x', 22, 'grey'); [Q.cube(.08, 1.1, .9, s*11.2+e, v+.5, -103.9, 'grey') for e in (-.66, .66)]; Q.cube(.06, 1.5, 2.2, s*12.6, v+.7, -103.6, 'grey')
        for x, z in ((11.9, -106.5), (11.3, -114.0), (8.7, -122.4)): bitts(Q, s*x, QD(z), z)
        F = Q; [F.beam((s*x, QD(-90)+.03, -93.0) if 0 else (s*x, QD(z0)+.03, z0), (s*x, QD(z1)+.03, z1), .32, .07, 'grey') for x, z0, z1 in ((3.0, -93.0, -117.6),)]
    Q.beam((.0, QD(-101)+.03, -100.8), (0, QD(-117)+.03, -117.6), .32, .07, 'grey')
    # the hangar's lift, and the raised hatch right aft
    o = [(3.5, -100.5), (3.5, -85.4)]; Q.tube([(x, QD(z)+.03, z) for x, z in mirror(o)], .05, 5, 'dark', closed=True); [Q.beam((x, QD(-86)+.02, -85.5), (x, QD(-100)+.02, -100.4), .05, .03, 'dark') for x in (-1.1, 1.1)]
    o = [(4.3, -125.8), (4.3, -121.2)]; loft(Q, o, QD(-123)-.05, [(4.1, -125.7), (4.1, -121.5)], QD(-123)+.55, 'grey', 'deck')
    # the landing circle
    v = QD(-112.3)+.012; R_ = 5.0; n = 72; V = [(r*math.sin(2*pi*i/n), QD(-112.3+r*math.cos(2*pi*i/n))+.02, -112.3+r*math.cos(2*pi*i/n)) for i in range(n) for r in (R_, R_+.3)]; Q.add(V, [(2*i, 2*i+1, (2*i+3) % (2*n), (2*i+2) % (2*n)) for i in range(n)], 'white')
    for k in range(8): a = pi/4*k+pi/8; c, s_ = math.sin(a), math.cos(a); p = lambda r, w: (r*c+w*s_, QD(-112.3+r*s_-w*c)+.02, -112.3+r*s_-w*c); Q.add([p(6.6, -.12), p(9.6, -.12), p(9.6, .12), p(6.6, .12)], [(0, 1, 2, 3)], 'white')
    o = oct(0, -112.3, 6.3); Q.tube([(x, QD(z)+.02, z) for x, z in o], .035, 4, 'white', closed=True)
    # the ensign's staff on its three legs, raked aft
    a, b = (0, QD(-124.6)+.5, -124.4), (0, 12.95, -126.6); Q.tube([a, b], .06, 7, 'grey'); [Q.rod((x, QD(-124)+.55, z), (0, 10.0, -125.5), .045, 6, 'grey') for x, z in ((2.4, -122.4), (-2.4, -122.4), (1.9, -125.4), (-1.9, -125.4))]


def rigging(out):
    R = P('Rigging'); R.crease = 40; out.append(R)
    for s in S2:
        for k in (0, .5): R.tube([(s*(.8+k), 32.2-k*.6, -24.6), (s*(.9+k), 27.0-k*.3, -33.2), (s*(.6+k), 22.4-k*.3, -38.6)], .016, 3, 'dark')
        R.tube([(s*1.2, 30.6, -23.6), (s*1.0, 17.5, -36.8)], .014, 3, 'dark'); R.tube([(s*3.0, 32.2, -22.4), (s*4.4, 17.5, -31.2+2)], .014, 3, 'dark') if 0 else None
    for i in range(1, 8): t = i/8; p = lambda x, k: (x, lerp(32.2, 22.4, t)-k*.4-(.45*math.sin(pi*t)), lerp(-24.6, -38.6, t)); R.rod(p(.85, 0), p(1.3, .5), .012, 3, 'dark'); R.rod(p(-.85, 0), p(-1.3, .5), .012, 3, 'dark')
