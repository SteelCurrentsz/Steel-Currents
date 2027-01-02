"""Steel Currents: Naval Battles. What stands on the Guangzhou's deck, traced off the owner's three pictures of her (2 Jan 2027); every place below was read through the
cameras solved for them. Flat clean plate in the pictures' own steps, and nothing hung on it that they do not show. Outlines run from aft up her port side. Metres."""
from conde_up import *
from nakhimov_up import loft, block, slab, bulwark, both, on, win, dr, drum_, grille, oct, whip, S2
from slava_up import solid, sid, hose, dome, BOX
from sovremenny_up import one, shelf, reel
from guangzhou_lines import L, TOP, EDGE, MN, STERN

LAMPS = []
ME = L.edge; MD = lambda x, z: L.deck(x, z)
TC, BF, BT = 12.6, 13.05, 15.85                                                          # the terrace abaft her bridge, the bridge's floor, the head of its screen
H2, H3, MDK = 14.85, 17.2, 8.3                                                            # the roofs of the houses on it, the deck round her fore funnel
RA, AD, CD, AH = 6.78, 7.35, 10.25, 6.1                                                  # the gun platform amidships, her after deck, the houses on it, the after gun house
ZT = (46.5, -47.8); Z57 = (35.0, -35.4)
CIWS = [(3.77, RA+1.35, 7.5), (5.1, AD+1.0, -6.1)]
def RF(z): return 9.45+.065*(z-29)                                                        # the fore house's roof climbs with her deck


def red(p, o, y, closed=True, h=.17):
    "the red line along the foot of a house"
    f = y if callable(y) else (lambda x, z: y); n = len(o); q = [o[(i+1) % n] for i in range(n)]
    for (x0, z0), (x1, z1) in list(zip(o, q))[:None if closed else -1]:
        d = math.hypot(x1-x0, z1-z0)
        if d < .05: continue
        nx, nz = (z1-z0)/d*.018, -(x1-x0)/d*.018; m = max(1, round(d/3)); P_ = [(lerp(x0, x1, i/m), lerp(z0, z1, i/m)) for i in range(m+1)]; V = [(x+nx, f(x, z)-.02, z+nz) for x, z in P_]+[(x+nx, f(x, z)+h, z+nz) for x, z in P_]; p.add(V, [(m+1+i, m+2+i, i+1, i) for i in range(m)], 'red')
def two(p, V, G, mat='grey', th=.035):
    "a plate with both its faces, a hand's thickness of steel between them"
    V = [Vector(v) for v in V]; N = [Vector() for v in V]
    for g in G: n = sum(((V[g[i]]-V[g[0]]).cross(V[g[i+1]]-V[g[0]]) for i in range(1, len(g)-1)), Vector()); n.normalize(); [N.__setitem__(i, N[i]+n) for i in g]
    d = [(n.normalized() if n.length else n)*th/2 for n in N]; p.add([tuple(v+e) for v, e in zip(V, d)], list(G), mat); p.add([tuple(v-e) for v, e in zip(V, d)], [g[::-1] for g in G], mat); k = {}
    for g in G:
        for a, b in zip(g, g[1:]+g[:1]): k[(a, b)] = 1
    for a, b in k:
        if (b, a) not in k: p.add([tuple(V[a]-d[a]), tuple(V[b]-d[b]), tuple(V[b]+d[b]), tuple(V[a]+d[a])], [(0, 1, 2, 3)], mat)
def house_(p, o, y0, y1, top='deck', mirror_=True, foot=True):
    loft(p, o, (lambda x, z: y0(x, z)-.08) if callable(y0) else y0-.03, o, y1, 'grey', top, mirror_)
    if foot: red(p, mirror(o) if mirror_ else o, y0)
def rail(p, pts, y, h=.95, every=1.35, wires=2): stanchions(p, [(x, y(x, z) if callable(y) else y, z) for x, z in pts], h=h, wires=wires, every=every)
def bitts_(p, x, z, yaw=0.0, y=None):
    with p.at(T(x, MN(z) if y is None else y, z) @ RY(yaw)): p.box(.5, .1, 1.7, 0, .05, 0, .02, 'dark'); [p.lathe([(.16, .08), (.14, .42), (.24, .46), (.24, .56), (0, .6)], 0, 0, e, 'y', 18, 'dark') for e in (-.48, .48)]
def raft(p, x, y, z, yaw=0.0, tilt=0.0, k=1.0):
    "a yellow raft: a fat ring with red at its ends, slats across it, its grab lines"
    with p.at(T(x, y, z) @ RY(yaw) @ RX(tilt) @ Matrix.Scale(k, 4)):
        q = [(.62*math.sin(a)*(1 if abs(math.sin(a)) < .8 else 1), .98*math.cos(a)) for a in [2*pi*i/36 for i in range(36)]]; n = 12
        for i, (u, v) in enumerate(q):
            a, b = q[i], q[(i+1) % 36]; m = 'red' if abs((a[1]+b[1])/2) > .74 else 'yellow'; t = math.atan2(b[0]-a[0], b[1]-a[1])
            R = [[(c[0]+.2*math.cos(w)*math.sin(f), .2+.2*math.sin(w), c[1]+.2*math.cos(w)*math.cos(f)) for w in [2*pi*j/n for j in range(n)]] for c, f in ((a, 2*pi*i/36), (b, 2*pi*(i+1)/36))]; p.add(R[0]+R[1], [(j, (j+1) % n, n+(j+1) % n, n+j) for j in range(n)], m)
        [p.beam((-.5, .2, e), (.5, .2, e), .1, .04, 'wood') for e in [-.55+.157*i for i in range(8)]]; p.tube([(.86*math.sin(a), .24+.05*math.cos(6*a), 1.22*math.cos(a)) for a in [2*pi*i/48 for i in range(48)]], .018, 4, 'canvas', closed=True)
def capstan(p, x, z, r=.5, y=None): v = MN(z) if y is None else y; p.lathe([(r*1.5, 0), (r*1.5, .1), (r*.95, .16), (r*.8, .6), (r*1.15, .75), (r*1.15, .9), (r*.5, .96), (0, .96)], x, v, z, 'y', 28, 'grey')
def cowl(p, x, y, z, h=.5, r=.16): p.lathe([(r*.6, 0), (r*.6, h*.6), (r, h*.66), (r, h*.85), (r*.5, h), (0, h)], x, y, z, 'y', 14, 'grey')


# ---- her foredeck ------------------------------------------------------------------------------------------------------------------------------------------------------
def turret_ring(F, z, way):
    "the red foot of a 130 mm, drawn out under the barrels, and the ribbed wall on it with its dark floor"
    v = MN(z); k = lambda r, e: [(r*math.sin(a), z+way*(r*math.cos(a)+(e*max(0, math.cos(a))**1.5))) for a in [2*pi*i/56 for i in range(56)]]; v1 = min(MN(z-4), MN(z+4)); lo, mid, wl = k(3.5, .75), k(3.4, .7), k(3.05, .6)
    wind = (lambda o: o) if way < 0 else (lambda o: o[::-1]); lo, mid, wl = wind(lo), wind(mid), wind(wl)
    F.prism(lo, lambda x, q: MN(q)-.1, v+.42, 'red', top=False, bottom=False); F.add([(x, v+.42, q) for x, q in lo]+[(x, v+.42, q) for x, q in wl], [(i, (i+1) % 56, 56+(i+1) % 56, 56+i) for i in range(56)], 'red')
    F.wall(wl, v+.4, v+1.12, .06, closed=True); F.tube([(x, v+1.12, q) for x, q in wl], .05, 6, 'grey', closed=True); F.add([(x, v+.62, q) for x, q in wl], [tuple(range(56))], 'dark')
    for x, q in wl[::2]: e = 1.03; F.beam((x*e, v+.42, z+(q-z)*e), (x*e, v+1.08, z+(q-z)*e), .05, .07, 'grey')
def foredeck(out):
    F = P('Forecastle'); F.crease = 32; out.append(F); turret_ring(F, ZT[0], 1)
    # the low breakwater in one sweep across her, red at its foot; the control cab let into its port bow, windows on her centreline side
    import nakhimov_lines as nl_; c = nl_.smooth([(0, 56.5), (1.2, 56.4), (2.4, 56.0), (3.7, 54.9), (5.0, 53.7), (5.7, 53.0)]); X = [-5.7+11.4*i/32 for i in range(33)]; h = lambda x: .82-.012*x*x; f0 = [(x, MN(c(abs(x)))-.08, c(abs(x))) for x in X]; f1 = [(x*.985, MN(c(abs(x)))+h(x), c(abs(x))-.16) for x in X]
    two(F, f0+f1, [(i, i+1, 34+i, 33+i) for i in range(32)]); F.tube(f1, .05, 6, 'grey'); two(F, [(x*1.002, y+.0, z+.035) for x, y, z in f0]+[(x*1.002, y+.26, z+.005) for x, y, z in f0], [(i, i+1, 34+i, 33+i) for i in range(32)], 'red', .02)
    for x in X[2:-1:4]: F.beam((x*.97, MN(50), c(abs(x))-1.0), (x*.985, MN(50)+.95*h(x), c(abs(x))-.2), .05, .05, 'grey')
    g = lambda x, z: MN(z)-.05; lo = [(.3, 54.50), (.3, 56.25), (1.3, 56.20), (2.5, 55.80), (3.3, 55.00), (3.3, 54.50)]; V = [(x, g(x, z), z) for x, z in lo]; r = MN(53)+1.9; W = [(.3, r, 54.50), (.55, r-.05, 55.40), (1.3, r-.1, 55.45), (2.2, r-.15, 55.20), (2.9, r-.2, 54.80), (3.1, r-.2, 54.50)]; n = 6
    F.add(V+W, [tuple(reversed(range(n))), tuple(range(n, 2*n))]+[(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)][::1], 'grey') if 0 else F.loft([V, W], 'grey', caps=True)
    for z0, z1 in ((54.62, 55.02), (55.15, 55.60)): u = lambda y, z: (.28+.02*(y-r+1.1), y, z-.28*max(0, (y-r+1.1))*(z-54.50)/1.1*.5); two(F, [u(r-1.0, z0), u(r-1.0, z1), u(r-.25, z1), u(r-.25, z0)], [(0, 1, 2, 3)], 'glass', .02)
    F.ring(.5, .07, 1.35, r+.0, 54.90, 'y', 28, 8, 'red'); F.box(.75, .35, .5, 2.1, r, 54.70, .05, 'dark')
    for x, z in ((-.5, 54.80), (-.4, 54.10)): F.lathe([(.07, 0), (.06, .55), (.2, .58), (.2, .63), (0, .66)], x, MN(z), z, 'y', 12, 'grey')
    for s in S2:
        F.lathe([(.8, -.02), (.74, .16), (.5, .34)], s*.95, MN(58.6), 58.6, 'y', 28, 'red'); F.lathe([(.5, .34), (.48, .8), (.42, 1.0), (.44, 1.14), (.62, 1.22), (.62, 1.5), (.48, 1.62), (.2, 1.64), (0, 1.64)], s*.95, MN(58.6), 58.6, 'y', 32, 'grey'); [F.beam((s*.95+.6*math.cos(a), MN(58.6)+1.24, 58.6+.6*math.sin(a)), (s*.95+.66*math.cos(a), MN(58.6)+1.48, 58.6+.66*math.sin(a)), .1, .1, 'grey') for a in [2*pi*i/8 for i in range(8)]]
        F.cable([(s*1.4, MN(59)+.35, 59.0), (s*1.6, MN(60.5)+.3, 60.4), (s*1.9, MN(62)+.12, 61.8), (s*2.15, MN(63)+.06, 63.0)], .085); F.box(.34, .35, .5, s*1.62, MN(60.5)+.17, 60.5, .05, 'dark'); F.lathe([(.42, 0), (.42, .07), (.26, .09), (0, .07)], s*2.15, MN(63.05), 63.05, 'y', 24, 'dark')
        F.loft([[(s*.95+.42*k*math.cos(a), MN(62.6)+y, 62.6+q+.42*k*math.sin(a)) for a in [2*pi*i/20 for i in range(20)][::-1]] for y, k, q in ((-.03, 1, 0), (.3, .9, -.02), (.62, .62, -.08), (.8, .3, -.12), (.84, .05, -.13))], 'dark', caps=True)
        for z in (56.5, 61.1, 69.9, 44.0): bitts_(F, s*(ME(z)-.68), z, -s*math.atan2(ME(z-1)-ME(z+1), 2))
        for z in (58.7, 66.2): z_ = z; F.push(T(s*(ME(z)-.42), MN(z), z) @ RY(-s*math.atan2(ME(z-1)-ME(z+1), 2))); F.box(.4, .1, 1.5, 0, .05, 0, .02, 'dark'); [F.box(.3, .42, .28, 0, .26, e, .08, 'dark') for e in (-.4, .4)]; F.pop()
        for x, z, k in ((2.5, 64.8, 1), (2.75, 65.8, 1) if s < 0 else (2.6, 65.9, .9), (1.55, 67.1, .6) if s < 0 else (2.2, 67.2, .9)): F.lathe([(a*k, b*k) for a, b in ((.13, -.03), (.13, .22), (.36, .34), (.36, .44), (.2, .52), (0, .54))], s*x, MN(z), z, 'y', 20, 'grey'); F.cyl(.05*k, .1, s*x, MN(z)+.57*k, z, 'y', 8, .01, 'red')
    for x, z in ((.1, 64.7), (.3, 68.0)): F.lathe([(.56, -.03), (.56, .2), (.5, .28), (0, .32)], x, MN(z), z, 'y', 28, 'grey'); F.ring(.16, .03, x, MN(z)+.36, z, 'y', 16, 6, 'red'); [F.beam((x+.5*math.cos(a), MN(z)+.18, z+.5*math.sin(a)), (x+.64*math.cos(a), MN(z)+.14, z+.64*math.sin(a)), .08, .08, 'grey') for a in [2*pi*i/6 for i in range(6)]]
    F.cyl(.8, .55, .9, MN(69.6)+.95, 69.6, 'x', 36, .05, 'dark'); F.cyl(.5, .9, .9, MN(69.6)+.95, 69.6, 'x', 28, .03, 'grey'); [F.beam((.9+e*.5, MN(69.6)-.03, 69.6+q), (.9+e*.5, MN(69.6)+.95, 69.6), .07, .09, 'grey') for e in S2 for q in (-.5, .5)]
    for s in S2:
        rail(F, [(s*(ME(z)-.12), z) for z in (75.2, 73, 70, 66, 62, 58, 54, 50, 46, 42, 38, 34, 31.6)], lambda x, z: MN(z), 1.0, 1.9)
    F.tube([(0, MN(75.6), 75.6), (0, MN(75.6)+6.4, 76.6)], .06, 8, 'grey'); F.rod((0, MN(74), 74.0), (0, MN(75)+2.2, 75.95), .035, 6, 'grey'); F.box(.2, .25, .2, 0, MN(75.6)+4.4, 76.35, .03, 'grey')


# ---- the long fore house and its gun ---------------------------------------------------------------------------------------------------------------------------------------
FO = [(7.42, 28.9), (7.42, 30.2), (3.9, 34.4), (1.85, 39.3)]
def fore(out):
    H = P('Fore_House'); H.crease = 30; out.append(H); g = lambda x, z: MN(z); rf = lambda x, z: RF(z); house_(H, FO, g, rf)
    lo = [(1.85, 39.25), (1.4, 41.1)]; house_(H, lo, g, lambda x, z: RF(z)-.85)
    H.add([(-1.85, RF(39.3)-.9, 39.3), (1.85, RF(39.3)-.9, 39.3), (1.85, RF(39.3), 39.3), (-1.85, RF(39.3), 39.3)], [(0, 1, 2, 3)], 'grey')
    for s in S2:
        q = [(s*x, z) for x, z in FO]; w = lambda i, t: (q[i], q[i+1], t) if s > 0 else (q[i+1], q[i], 1-t)
        for i, t, y, f in ((1, .55, MN(32)+.15, dr), (2, .62, MN(37.5)+.12, dr), (1, .25, 8.5, win(.44, .44)), (2, .12, 8.4, win(.44, .44)), (2, .32, 8.35, win(.44, .44)), (2, .46, 8.4, win(.44, .44))): on(H, *w(i, t), y, f, .015)
        on(H, *w(2, .42), 6.9, lambda p: (p.box(1.0, 1.1, .35, 0, 0, .16, .04, 'grey'),), .0)
        H.rungs(s*2.2, MN(38.3)+.3, RF(38)-.1, 38.1, 'x+' if s > 0 else 'x-')
        rail(H, [(s*x*.97, z) for x, z in ((3.8, 34.5), (1.85, 39.1))], rf, .95) if 0 else None
    # the ribbed ring under the 57 mm, its disc beside it, the locker with a rail on it, the raft by the after edge
    z = Z57[0]; v = RF(z); H.lathe([(1.95, v-.3), (1.95, v+.42), (1.8, v+.46), (0, v+.46)], 0, 0, z, 'y', 56, 'grey'); [H.beam((1.98*math.sin(a), v-.1, z+1.98*math.cos(a)), (1.98*math.sin(a), v+.4, z+1.98*math.cos(a)), .05, .06, 'grey') for a in [2*pi*i/26 for i in range(26)]]
    o = [(1.0, 38.8), (1.35, 39.25), (1.35, 41.0), (1.2, 41.05)]; b = RF(39); loft(H, o, b-.85, o, b+.72, 'grey', 'grey', True, True); H.tube([(x*.94, b+.84, zz) for x, zz in mirror(o)], .03, 5, 'rail', closed=True)
    V = [(1.3, b+.7, 41.05), (-1.3, b+.7, 41.05), (-1.3, b+.05, 41.5), (1.3, b+.05, 41.5)]; two(H, V, [(0, 1, 2, 3)]); [two(H, [(x, b+.7, 41.05), (x, b+.05, 41.5), (x, b+.05, 41.05)], [(0, 1, 2)], 'grey') for x in (-1.3, 1.3)]
    raft(H, -5.1, RF(30), 30.3, .9); raft(H, 5.1, RF(30), 30.3, -.9)
    # the recess behind it: stiffened, a door each side; the bulwark that sweeps down from its roof to cover the boats
    for s in S2:
        for x in (4.4, 5.1, 5.8, 6.5): H.beam((s*x, 7.3, 28.86), (s*x, 9.4, 28.86), .1, .1, 'grey')
        H.door(s*4.3, MN(28.9)+.12, 28.88, 'z-', .7, 1.7); e = lambda z: ME(z)-.03
        top = [(15.6, MN(15.6)+.05), (16.9, 6.72)]+[(z, 6.72+.03*(z-17)) for z in (19, 21, 23, 25)]+[(25+4.3*t, 6.96+2.55*(1-math.cos(pi/2*t))**1.25) for t in (.2, .4, .55, .7, .82, .92, 1)]; n = len(top)
        V = [(s*e(z), MN(z)-.1, z) for z, y in top]+[(s*(e(z) if z < 27 else lerp(e(z), 7.42, min(1, (z-27)/2.0)*min(1, max(0, (y-MN(z))/4)))), y, z) for z, y in top]; G = [(i, i+1, n+1+i, n+i) for i in range(n-1)]
        H.add(V, G if s < 0 else [q[::-1] for q in G], 'grey'); H.add([(x-s*.06, y, z) for x, y, z in V], [q[::-1] for q in G] if s < 0 else G, 'grey'); H.tube([(x-s*.03, y, z) for x, y, z in V[n:]], .05, 6, 'grey')
        q = [(s*e(28.9), MN(28.9)-.05, 28.95), (s*7.42, MN(28.9)-.05, 28.95), (s*7.42, 9.45, 28.95)]; H.add(q+[(a, b_, c-.05) for a, b_, c in q], [(0, 1, 2), (2, 1, 0), (3, 4, 5), (5, 4, 3)], 'grey')
        motorboat(H, s*6.15, 5.72, 21.9, s)
def motorboat(p, x, y, z, s):
    "her motor boat: a hard-nosed hull, a long low cabin glazed fore and aft, a well between"
    L_, n = 9.6, 18; B = lambda t: 1.28*(1-max(0, 2*t-1.05)**2.2)*(.9+.1*min(1, t*4)); R = []
    for i in range(n+1):
        t = i/n; b = max(.04, B(t)); k = .75*max(0, 2*t-1)**2.5; h = 1.15+.35*max(0, 2*t-1)**2; zz = (t-.5)*L_; R.append([(a*b*q, k+(h-k)*v, zz+.25*v*(t > .9)) for a, q, v in ((-1, 1, 1), (-1, .96, .45), (-1, .6, .12), (0, 0, 0), (1, .6, .12), (1, .96, .45), (1, 1, 1))])
    with p.at(T(x, y, z)):
        p.loft(R, 'grey', caps=True); [p.tube([(r[a][0]*1.01, r[a][1]-.05, r[a][2]) for r in R], .06, 6, 'dark') for a in (0, 6)]; d = [r[0][1] for r in R]
        dy = lambda t: (lambda q: lerp(d[int(q)], d[min(n, int(q)+1)], q % 1)-.04)(t*n); K = []                                  # one long low cabin, arched across, open aft of her wheel
        for t, h, w in ((.17, .03, 1.02), (.2, .42, 1.02), (.34, .55, 1.03), (.47, .62, 1.03), (.56, .82, 1.02), (.66, .86, .98), (.76, .6, .9), (.86, .22, .72), (.92, .03, .5)): K.append([(w*a, dy(t)+h*b_, (t-.5)*L_) for a, b_ in ((-1, 0), (-.9, .62), (-.72, .9), (-.35, 1), (.35, 1), (.72, .9), (.9, .62), (1, 0))])
        p.loft(K, 'grey', caps=True); q_ = lambda i, j, u, v: tuple(Vector(K[i][j]).lerp(Vector(K[i+1][j]), u).lerp(Vector(K[i][j+1]).lerp(Vector(K[i+1][j+1]), u), v))
        def pane(i0, i1, j): R_ = [[Vector(q_(i, j, u, v)) for i, u in [(i0, .08)]+[(i, 0) for i in range(i0+1, i1)]+[(i1-1, .92)]] for v in (.12, .9)]; c = Vector((0, d[9], 0)); o = lambda a: tuple(a+(Vector((a.x, a.y-c.y, 0)).normalized()*.018)); m = len(R_[0]); V = [o(a) for r in R_ for a in r]; G = [(k, k+1, m+k+1, m+k) for k in range(m-1)]; p.add(V, G+[g[::-1] for g in G], 'glass')
        for j in (0, 6): pane(1, 3, j); pane(3, 5, j); pane(5, 6, j)
        [pane(5, 7, j) for j in (2, 3, 4)]; p.cube(1.5, .05, .35, 0, d[2]+.01, -3.9, 'dark'); [p.rod((a*.5, dy(.95), 4.3), (a*.5, dy(.95)+.4, 4.3), .02, 5, 'rail') for a in S2]
    for e in (-2.6, 2.4): p.side([(z+e-.12, MN(z)-.02), (z+e+.12, MN(z)-.02), (z+e+.1, y+.32), (z+e-.1, y+.32)], 1.9, x, mat='red')


# ---- her bridge ------------------------------------------------------------------------------------------------------------------------------------------------------------
# what the front plate does as it goes down: half breadth against height
SWEEP = [(7.42, 9.42), (7.42, 9.86), (6.6, 10.02), (5.8, 10.28), (5.1, 10.7), (4.62, 11.5), (4.45, 12.3), (4.38, 13.0), (4.35, 15.85)]
WF = [(5.3, 23.3), (6.4, 25.0), (6.5, 26.9), (6.1, 27.7), (4.3, 29.5)]                   # the wing's foot, from aft forward
WT = [(5.4, 23.25), (6.55, 24.95), (6.65, 26.95), (6.2, 27.8), (4.36, 29.56)]                # the head of its plating
WR = [(6.2, 22.9), (6.95, 24.6), (7.1, 26.9), (6.5, 28.15), (4.5, 29.75)]                  # and its rim
def bridge(out):
    B = P('Bridge'); B.crease = 26; out.append(B)
    # the tower: sheer walls from her deck to the wings, the house abaft it up to the terrace
    TW = [(3.5, 22.6), (3.5, 29.0)]; loft(B, TW, lambda x, z: MN(z)-.1, TW, BF-.1, 'grey', None); red(B, [(3.5, 22.6), (3.5, 28.9)], lambda x, z: MN(z), False); red(B, [(-3.5, 28.9), (-3.5, 22.6)], lambda x, z: MN(z), False)
    UH = [(2.7, 17.65), (2.72, 19.6), (3.5, 22.0), (3.5, 22.7)]; house_(B, UH, MDK, TC-.1, None); slab(B, [(2.72, 17.5), (3.9, 20.4), (4.4, 23.9), (3.5, 24.0)], TC, .14)
    # the front plate, curved out at its foot to the house's sides, thick through to the recess
    Z = lambda y: 29.6+.35*max(0, (10.3-y)/.9)**2; n = len(SWEEP)
    fr = [(x, y, Z(y)) for x, y in SWEEP]; B.add([(a*x, y, z) for x, y, z in fr for a in (1, -1)], [(2*i+1, 2*i, 2*i+2, 2*i+3) for i in range(n-1)], 'grey')
    for s in S2:
        V = [(s*x, y, z) for x, y, z in fr]+[(s*x, y, 28.92 if y < 12.9 else 29.5) for x, y, z in fr]; G = [(i, i+1, n+i+1, n+i) for i in range(n-1)]; B.add(V, G if s < 0 else [g[::-1] for g in G], 'grey')
        W = [(s*x, y, 28.92) for x, y, z in fr if y < 13.1]+[(s*3.45, y, 28.92) for x, y, z in fr if y < 13.1]; m = len(W)//2; G = [(i, i+1, m+i+1, m+i) for i in range(m-1)]; B.add(W, G if s > 0 else [g[::-1] for g in G], 'grey')
    B.add([(4.35, BF, 29.52), (-4.35, BF, 29.52), (-4.35, BT, 29.52), (4.35, BT, 29.52)], [(0, 1, 2, 3)], 'grey')      # its inner face, over the floor
    zf = 29.61
    for x in (-1.0, -.02, .95): B.lathe([(.2, 0), (.2, .05), (.15, .07), (.15, .02), (0, .02)], x, 13.25, zf, 'z', 24, 'grey'); B.lathe([(.145, .025), (0, .03)], x, 13.25, zf, 'z', 20, 'glass')
    for x in (-2.2, 2.2): B.box(.55, 1.0, .03, x, 13.1, zf, .01, 'grey')
    for x in (-3.05, -1.65, -.25, 1.15, 2.55): B.side([(zf-.02, 15.5), (zf+.6, 15.5), (zf+.6, 15.35), (zf-.02, 13.9)], .14, x, mat='grey')
    for x, y in ((-3.9, 11.0), (-1.75, 11.15), (1.75, 11.15), (3.9, 11.0)): hose(B, x, y, zf+.07, 'z')
    for s in S2:
        for y in (12.5, 11.95, 11.45): B.cube(.9, .05, .05, s*3.75, y, zf+.02, 'grey')
    # the wings: a floor over the sheer walls, the screen leaning out round it, its posts, the broad rim
    fl = WF+[(-x, z) for x, z in reversed(WF)]; B.prism([(3.4, 22.6)]+WF+[(-x, z) for x, z in reversed([(3.4, 22.6)]+WF)], BF-.13, BF-.01, 'grey', top=False); B.prism([(3.4, 22.6)]+WF+[(-x, z) for x, z in reversed([(3.4, 22.6)]+WF)], BF-.012, BF, 'deck', bottom=False)
    for s in S2:
        a = [(s*x, BF-.1, z) for x, z in WF]; b = [(s*x, 15.48, z) for x, z in WT]; sf = [(s*x, 15.47, z) for x, z in WT]+[(s*x, 15.47, z) for x, z in WR]; B.add(sf, [(i, i+1, 6+i, 5+i) if s > 0 else (5+i, 6+i, i+1, i) for i in range(4)], 'grey'); G = [(i, i+1, 6+i, 5+i) for i in range(4)]; G = G if s > 0 else [g[::-1] for g in G]; G = [g[::-1] for g in G]; B.add(a+b, G, 'grey'); c = Vector((s*4.5, 0, 26))
        B.add([(x-s*.06, y, z-.03) for x, y, z in a+b], [g[::-1] for g in G], 'grey')
        rim = [(s*x, z) for x, z in WR]; B.wall(rim, 15.42, BT, .1); B.tube([(x, 15.44, z) for x, z in rim], .07, 6, 'grey'); B.tube([(x, BT, z) for x, z in rim], .05, 6, 'grey'); B.tube(a, .05, 6, 'grey')
        for (i, t) in ((0, .02), (0, .5), (1, 0), (2, 0), (3, 0), (3, .48)):
            A = Vector(a[i]).lerp(Vector(a[i+1]), t); C = Vector(b[i]).lerp(Vector(b[i+1]), t); o = (A-Vector((c.x, A.y, c.z))).normalized()*.09; B.beam(tuple(A+o), tuple(C+o), .12, .2, 'grey')
        # the sidelight in its box, the long struts under the wing, the lamp's platform abaft it
        B.box(.5, .75, 1.5, s*3.75, 12.25, 27.9, .03, 'grey'); B.cube(.03, .5, .95, s*4.01, 12.25, 27.9, 'dark' if s < 0 else 'red'); LAMPS.append((s*5.9, 15.2, 22.9))
        q = [(s*5.0, 22.0), (s*6.2, 22.0), (s*6.2, 24.0), (s*5.0, 24.3)]; q = q if s > 0 else q[::-1]; B.prism(q, 12.3, 14.15, 'grey'); B.tube([(x, 14.15, z) for x, z in q], .06, 6, 'grey', closed=True)
        for z in (22.3, 23.8): B.beam((s*5.3, 12.35, z), (s*3.52, 10.0, z), .07, .1, 'grey'); B.beam((s*5.9, 12.35, z), (s*3.52, 11.9, z), .07, .1, 'grey')
        B.beam((s*6.3, BF-.1, 26.4), (s*3.52, 10.1, 26.4), .07, .1, 'grey'); B.beam((s*3.5, 12.9, 24.0), (s*5.1, 12.9, 24.0), .4, .1, 'grey')
        B.lathe([(.12, 0), (.1, .5), (.2, .55), (0, .56)], s*5.9, 14.15, 22.9, 'y', 14, 'grey'); B.push(T(s*5.9, 15.0, 22.9) @ RY(s*2.2)); B.lathe([(0, -.35), (.3, -.32), (.42, -.1), (.43, .3), (.38, .3), (.38, .2), (0, .2)], ax='z', seg=28, mat='grey'); B.lathe([(.37, .22), (0, .25)], ax='z', seg=24, mat='white'); B.pop()
        B.rungs(s*3.5, MN(27)+.3, 12.7, 23.3, 'x+' if s > 0 else 'x-'); on(B, *(((s*3.5, 23.5), (s*3.5, 25.5), .5) if s > 0 else ((-3.5, 25.5), (-3.5, 23.5), .5)), MDK+.1, dr, .01); [B.cube(.04, .5, .4, s*3.51, 6.6, z, 'grey') for z in (24.4, 26.4)]
        # bags and gear along the rail, a bench, telephones on the screen's inner face
        for i in range(5): x = s*(.5+.72*i); B.lathe([(0, -.3), (.18, -.28), (.21, 0), (.18, .28), (0, .3)], x, BT+.16, 29.35, 'x', 12, 'dark')
        for x in (.2, 1.55, 2.9, 4.2): B.rod((s*x, BT, 29.55), (s*x, BT+.5, 29.55), .025, 5, 'rail')
        for x, y in ((1.2, 14.7), (2.5, 14.4)): B.box(.35, .5, .16, s*x, y, 29.42, .03, 'grey'); B.ring(.1, .03, s*x, y+.05, 29.32, 'z', 14, 5, 'dark')
        B.box(.8, .5, 1.1, s*4.7, BF+.25, 25.0, .04, 'grey'); B.box(.7, .32, .7, s*1.9, BT+.16, 28.95, .03, 'red') if s < 0 else None; B.lathe([(.18, 0), (.14, .9), (.22, .95), (0, .96)], s*5.3, BF, 26.9, 'y', 14, 'grey'); B.box(.3, .22, .5, s*5.3, BF+1.08, 26.9, .05, 'dark')
    B.tube([(4.45, BT, 29.72), (-4.45, BT, 29.72)], .06, 6, 'grey'); B.box(8.95, .4, .24, 0, 15.66, 29.66, .02, 'grey'); B.beam((-4.2, BT+.5, 29.55), (4.2, BT+.5, 29.55), .03, .03, 'rail')
    B.box(1.1, .95, .6, 0, BF+.47, 28.9, .05, 'grey'); B.box(.5, 1.15, .5, 1.5, BF+.57, 28.7, .05, 'grey'); B.ring(.36, .035, 0, BF+1.1, 28.45, 'z', 24, 6, 'wood'); B.cyl(.06, .35, 0, BF+1.1, 28.6, 'z', 10, .01, 'grey')
    # the house on the terrace with the director's on it, the slanted desk at its shoulder
    o = [(1.0, 19.3), (2.6, 20.3), (3.0, 22.0), (2.9, 25.5), (2.3, 25.9)]; house_(B, o, TC, H2); B.tube([(x, H2, z) for x, z in mirror(o)], .05, 6, 'grey', closed=True)
    for s in S2: B.door(s*2.97, BF+.02, 24.6, 'x+' if s > 0 else 'x-', .68, 1.6); on(B, *(((s*3.0, 22), (s*2.9, 25.5), .2) if s > 0 else ((-2.9, 25.5), (-3.0, 22), .8)), 14.0, win(.5, .5), .01); rail(B, [(s*2.75, 17.7), (s*3.8, 20.4), (s*4.3, 23.7)], TC); B.box(.8, .85, 1.1, s*3.35, TC+.42, 21.6, .04, 'grey')
    rail(B, [(2.6, 17.6), (-2.6, 17.6)], TC); zb = 20.9; z = 19.95; c = oct(0, z, 2.3, n=20, turn=.5); B.prism(c, H2-.02, H3, 'grey', bottom=False, top=False); red(B, c, H2); B.lathe([(2.3, 0), (2.42, .03), (2.42, .05), (0, .05)], 0, H3-.06, z, 'y', 48, 'grey')
    B.lathe([(3.1, H3-.02), (3.12, H3+.06), (3.0, H3+.12), (0, H3+.12)], 0, 0, z, 'y', 56, 'grey'); rail(B, [(3.0*math.sin(a), z+3.0*math.cos(a)) for a in [lerp(2.0, 4.3, i/10) for i in range(11)]], H3+.12, .7, .9, 1)
    for s in S2: V = [(s*.7, H2, 21.0), (s*2.0, H2, 20.5), (s*2.45, H2, 21.9), (s*1.3, H2, 22.6), (s*.6, 16.9, 20.9), (s*1.95, 16.9, 20.35), (s*2.65, 16.5, 22.0), (s*1.3, 16.5, 22.85)]; solid(B, V, BOX, 'grey'); B.beam((s*1.2, 16.85, 21.3), (s*2.1, 16.75, 21.5), .1, .06, 'dark')
    director(out, zb)
    S = P('Searchlight'); S.crease = 30; out.append(S); y = 15.35; zl = 25.2
    S.prism([(.72, zl-.7), (.72, zl+.7), (-.72, zl+.7), (-.72, zl-.7)], BF, 16.15, 'grey'); S.box(1.6, .1, 1.55, 0, 16.17, zl, .02, 'grey'); S.lathe([(.85, 0), (.8, .1), (.4, .3), (.32, .45), (0, .45)], 0, 16.2, zl, 'y', 28, 'dark')
    y = 17.75; S.tube([(-.92, y+.15, zl), (-.92, y-.5, zl), (-.6, y-.95, zl), (-.3, y-1.08, zl), (.3, y-1.08, zl), (.6, y-.95, zl), (.92, y-.5, zl), (.92, y+.15, zl)], .09, 8, 'grey'); S.cyl(.14, 2.0, 0, y, zl, 'x', 14, .02, 'grey')
    S.lathe([(0, -.62), (.5, -.6), (.76, -.35), (.8, .1), (.82, .5), (.82, .62), (.74, .62), (.74, .3), (0, .25)], 0, y, zl, 'z', 40, 'grey'); S.lathe([(.735, .32), (.4, .28), (0, .27)], 0, y, zl, 'z', 36, 'dark')
def director(out, z):
    "the gun director: a shallow cone, a flat-sided drum with a round crown, the rangefinder's box out to one side, a drum on its shoulder"
    D = P('Director'); D.crease = 28; out.append(D); y = H3+.12; D.lathe([(1.35, 0), (1.3, .15), (.62, .75), (.55, 1.1), (0, 1.1)], 0, y, z, 'y', 40, 'grey'); y += 1.05
    w = [(1.75*math.sin(a), z+1.95*math.cos(a)) for a in [2*pi-2*pi*(i+.5)/16 for i in range(16)]]; lv = [(0, .8), (.25, .98), (.3, 1), (1.45, 1), (1.5, .97), (2.0, .9), (2.5, .76), (2.85, .55), (3.05, .3)]
    D.loft([[(x*k, y+h, z+(q-z)*k) for x, q in w] for h, k in lv], 'grey', caps=True); D.lathe([(.55, 0), (.5, .1), (0, .12)], 0, y+3.02, z, 'y', 24, 'grey')
    for s in S2:
        D.cyl(.32, .5, s*1.8, y+1.7, z-.5, 'x', 22, .05, 'grey'); D.box(.5, .4, .3, s*.85, y+2.35, z+1.25, .06, 'grey', RX(-.5)); D.cube(.3, .2, .03, s*.85, y+2.45, z+1.43, 'glass')
    D.loft([[(x*k, y+.72+(h-.72)*k, z+q) for x, h in ((-.62, .1), (-.72, .3), (-.72, 1.15), (-.55, 1.35), (.55, 1.35), (.72, 1.15), (.72, .3), (.62, .1))] for q, k in ((1.2, 1), (3.55, 1), (3.85, .84), (3.95, .6))], 'grey', caps=True); D.cube(.5, .22, .8, 0, y+.02, z+2.7, 'dark'); [D.cyl(.15, .25, q*.35, y+1.38, z+2.5, 'x', 14, .02, 'grey') for q in S2]; [D.box(1.1, 1.1, .05, 0, 0, 0, .02, 'grey', RY(a) @ T(0, y+.9, 0)) if 0 else None for a in (0,)]
    D.lathe([(.46, 0), (.46, .8), (.4, .9), (0, .92)], -.75, y+2.45, z-1.0, 'y', 28, 'grey'); D.lathe([(.13, 0), (.13, .05), (0, .05)], .0, y+1.9, z+1.82, 'z', 16, 'black')


# ---- the deck round her fore funnel, the funnel, the tripod that stands over it -----------------------------------------------------------------------------------------
def funnel_(F, y0, foot, ytop, rim, lip, cz=None):
    "an oval trunk between two sections, a black band round its head, the cap cut aslant. foot and rim: z of the middle, half length, half breadth, slope; lip: y, z, half length, half breadth, slope"
    n = 48; A = [2*pi-2*pi*i/n for i in range(n)]; E = lambda y, z, l, w, s: [(w*math.sin(a), y+s*l*math.cos(a), z+l*math.cos(a)) for a in A]
    a, b = E(y0, *foot), E(ytop, *rim); lo = [[tuple(lerp(p[i], q[i], t) for i in range(3)) for p, q in zip(a, b)] for t in (0, .25, .5, .75, .97)]; F.loft(lo, 'grey', caps=False)
    z, l, w, s = rim; R = lambda k, d: E(ytop+d, z, l*k, w*k, s); F.loft([R(.99, -.12), R(1.045, -.1), R(1.045, .16), R(.97, .2)], 'dark', caps=False); y, *q = lip; top = E(y, *q); q2 = [q[0], q[1]*.93, q[2]*.93, q[3]]; inn = E(y-.02, *q2)
    F.loft([R(.97, .18), top, inn, E(ytop-1.2, z, l*.84, w*.84, s*.6)], 'black', caps=False); V = E(ytop-1.15, z, l*.85, w*.85, s*.6); F.add(V, [tuple(range(n))], 'black'); F.tube(top, .05, 6, 'dark', closed=True); return E
def amid(out):
    M = P('Mid_House'); M.crease = 30; out.append(M)
    o = [(1.7, 10.2), (2.5, 10.5), (3.05, 11.1), (3.15, 11.7), (3.65, 13.0), (4.08, 13.5), (4.08, 20.5), (3.5, 22.65)]; house_(M, o, lambda x, z: MN(z), MDK)
    for s in S2:
        Q = lambda z0, z1, x=4.08: ((s*x, z0), (s*x, z1), .5) if s > 0 else ((-x, z1), (-x, z0), .5)
        on(M, *Q(16.6, 18.6), MN(18)+.12, dr, .01); M.beam((s*4.33, MN(15), 15.3), (s*4.33, MDK-.1, 15.3), .05, .1, 'grey') if 0 else None; M.box(.9, 1.5, .9, s*4.6, MN(14)+.75, 14.1, .04, 'grey'); [M.cube(.04, .5, .45, s*4.31, 7.0, z, 'grey') for z in (19.6, 20.2)] if 0 else None
        rail(M, [(s*3.05, 11.8), (s*3.57, 13.0), (s*4.0, 13.55), (s*4.0, 20.4), (s*3.6, 22.3)], MDK); M.lathe([(.35, -.42), (.35, -.38), (.2, -.36), (.2, .36), (.35, .38), (.35, .42), (0, .42)], s*3.3, MDK+.5, 17.2, 'x', 20, 'dark'); [M.cyl(.42, .05, s*(3.3+e), MDK+.5, 17.2, 'x', 22, .01, 'grey') for e in (-.42, .42)]; M.box(1.1, .1, .8, s*3.3, MDK+.05, 17.2, .02, 'grey')
        M.box(.9, 1.15, 1.9, s*3.95-s*.35, MDK+.57, 20.3, .04, 'grey') if 0 else M.box(.75, 1.15, 1.9, s*3.15, MDK+.57, 19.4, .04, 'grey'); hose(M, s*4.08, MDK+.55, 14.0, 'x')
        # the derrick that leans from its foot up to the bridge's wing, its tackle
        M.lathe([(.16, 0), (.14, .7), (0, .75)], s*3.75, MDK, 15.0, 'y', 14, 'grey'); M.tube([(s*3.75, MDK+.6, 15.0), (s*4.5, 13.7, 22.6)], .08, 8, 'grey'); M.tube([(s*4.5, 13.7, 22.55), (s*4.5, 11.3, 22.55)], .025, 5, 'dark'); M.lathe([(0, 0), (.13, .12), (.13, .4), (0, .55)], s*4.5, 10.9, 22.55, 'y', 10, 'dark'); M.tube([(s*4.5, 13.7, 22.6), (s*2.3, 15.2, 15.6)], .025, 5, 'dark')
        incl(M, (s*4.5, MN(12)+.02, 11.2), (s*4.45, MDK+.05, 13.4), .6)
    E = funnel_(M, 7.2, (12.2, 2.3, 2.05, 0.0), 14.75, (11.3, 2.95, 2.45, .3), (15.8, 11.15, 2.35, 1.85, .7)); funnel_bars(M, 11.2, 1.95, 1.6, 15.0, .6)
    hoop(M, [(2.34*math.sin(a), 11.95+.1*math.cos(a), 11.65+2.72*math.cos(a)) for a in [2*pi*i/40 for i in range(40)]], 0.05, 'grey', 11.65, True, 0.5)
    for s in S2: hoop(M, [(s*(2.52*math.sin(a)+.1), 15.2+.9*math.cos(a), 11.3+3.05*math.cos(a)) for a in [lerp(.35, 2.7, i/14) for i in range(15)]], 0.03, 'rail', 11.3, False, 0.6); M.box(.75, 1.5, 1.0, s*2.5, 13.2, 13.1, .1, 'grey')
    q = [(-2.0, 10.2), (-2.2, 12.0), (-3.3, 12.0), (-3.1, 10.1)]; M.prism(q[::-1], 11.95, 12.05, 'grey'); rail(M, [(-3.05, 10.15), (-3.25, 11.95), (-2.5, 11.95)], 12.05, .8, .8, 1); M.rungs(-2.2, MDK+.2, 11.9, 12.6, 'x-'); M.lathe([(.2, 0), (.12, .35), (.05, .4), (0, .4)], -2.3, 13.75, 12.3, '-x', 16, 'wood')
    V = [(1.9, MDK-.02, 12.9), (1.9, MDK-.02, 15.9), (-1.9, MDK-.02, 15.9), (-1.9, MDK-.02, 12.9), (.5, 11.5, 13.3), (.5, 11.5, 14.4), (-.5, 11.5, 14.4), (-.5, 11.5, 13.3)]; solid(M, V, BOX, 'grey')             # the pyramid before it
    for s in S2: V = [(s*2.2, MDK, 10.5), (s*2.95, MDK, 11.1), (s*3.0, MDK, 11.9), (s*2.25, MDK, 11.5), (s*2.2, MDK+1.75, 10.5), (s*2.95, MDK+1.05, 11.1), (s*3.0, MDK+1.05, 11.9), (s*2.25, MDK+1.75, 11.5)]; solid(M, V, BOX, 'grey')
    # the low platform about the two guns, its fore edge drawn round
    W = P('Gun_Platform'); W.crease = 30; out.append(W); q = [(2.2, 3.4), (4.0, 3.6), (4.0, 5.6), (5.0, 6.0), (6.1, 7.2), (5.8, 9.1), (4.9, 10.4), (3.7, 11.5)]; w = [(2.2, 3.5), (3.9, 3.7), (3.95, 5.5), (4.5, 6.6), (4.45, 8.9), (4.0, 10.2), (3.3, 11.3)]; house_(W, w, lambda x, z: MN(z), RA-.05, None); slab(W, q, RA, .5); red(W, mirror(q), RA-.5, h=.0) if 0 else None
    for s in S2:
        x, _, z = CIWS[0]; skirt(W, s*x, RA, z, 1.35)
        rail(W, [(s*4.0, 3.7), (s*4.0, 5.55), (s*5.0, 5.95), (s*6.0, 7.2), (s*5.7, 9.1), (s*4.85, 10.3)], RA); W.box(.75, .6, .6, s*5.15, RA+.3, 9.4, .03, 'dark'); hose(W, s*4.06, RA+.55, 4.5, 'x')
        incl(W, (s*3.3, MN(1)+.02, 1.4), (s*3.3, RA+.02, 3.5), .6, 'red')
        for i, (yy, zz) in enumerate(((.38, 4.13), (.38, 4.73), (.9, 4.43))): W.lathe([(0, -.68), (.2, -.68), (.3, -.58), (.3, .58), (.2, .68), (0, .68)], s*2.95, RA+yy, zz, 'x', 18, 'white')
        [W.beam((s*(2.95+e), RA, 3.75), (s*(2.95+e), RA+.8, 3.75), .06, .06, 'grey') for e in (-.4, .4)]; [W.beam((s*(2.95+e), RA, 5.2), (s*(2.95+e), RA+.8, 5.2), .06, .06, 'grey') for e in (-.4, .4)]; [W.beam((s*(2.95+e), RA+.07, 3.7), (s*(2.95+e), RA+.07, 5.25), .06, .1, 'grey') for e in (-.4, .4)]
    W.box(1.7, .75, 1.6, 0, RA+.37, 5.4, .03, 'wood'); reel(W, 0, RA, 4.0, 0.0, .42, .9)
    tubes_(out); foremast(out)
def skirt(p, x, y, z, h):
    "the slatted cone a 30 mm stands on, its apron and the brown feet round it"
    k = .36*h; p.lathe([(1.5, 0), (1.46, k), (1.42, k+.02)], x, y-.01, z, 'y', 40, 'grey'); p.lathe([(1.42, k), (1.0, h), (0, h)], x, y, z, 'y', 40, 'dark')
    for i in range(20): a = 2*pi*i/20; c, d = math.sin(a), math.cos(a); p.beam((x+1.43*c, y+k, z+1.43*d), (x+1.01*c, y+h-.02, z+1.01*d), .05, .05, 'canvas'); p.beam((x+1.5*c, y, z+1.5*d), (x+1.47*c, y+k, z+1.47*d), .05, .05, 'canvas')
    for i in range(0, 20, 2): a = 2*pi*(i+.5)/20; c, d = math.sin(a), math.cos(a); V = [(x+1.47*c, y, z+1.47*d), (x+1.78*c, y, z+1.78*d), (x+1.47*c, y+.3, z+1.47*d)]; two(p, V, [(0, 1, 2)], 'red')
def hoop(p, V, r, mat, cz, closed=False, d=.45, n=5):
    "a rail bent round a trunk, and the short stays that hold it off"
    p.tube(V, r, 5, mat, closed=closed); m = len(V)
    for i in range(0, m, max(1, m//n)) if closed else range(1, m, max(1, (m-2)//n)):
        x, y, z = V[i]; e = Vector((-x, 0, cz-z)).normalized()*d; p.rod((x, y, z), (x+e.x, y-.03, z+e.z), r*.8, 5, mat)
def funnel_bars(M, z, l, w, y, s):
    for t in (-.45, .0, .45): x = w*1.07*math.sqrt(1-t*t); M.tube([(-x, y+s*l*t, z+l*t), (x, y+s*l*t, z+l*t)], .05, 6, 'dark')
    M.ring(.35, .04, 0, y+.03, z, 'y', 20, 5, 'dark'); [M.tube([(w*.95*math.sin(a), y+s*l*math.cos(a)*.95, z+l*.95*math.cos(a)), (-w*.95*math.sin(a), y-s*l*math.cos(a)*.95, z-l*.95*math.cos(a))], .03, 5, 'dark') for a in (.0, .8, -.8)]
def incl(p, a, b, w, mat='grey'):
    "a sloping ladder between two places in one fore and aft plane"
    a, b = Vector(a), Vector(b); n = max(3, round(abs(b.y-a.y)/.27))
    for e in S2: p.beam(tuple(a+Vector((e*w/2, 0, 0))), tuple(b+Vector((e*w/2, 0, 0))), .05, .16, mat); p.tube([tuple(a+Vector((e*w/2, .0, 0))), tuple(a.lerp(b, .08)+Vector((e*w/2, .9, 0))), tuple(b+Vector((e*w/2, .85, 0))), tuple(b+Vector((e*w/2, 0, .05)))], .022, 5, 'rail')
    for i in range(1, n): c = a.lerp(b, i/n); p.cube(w, .035, .2, c.x, c.y, c.z, mat)


# ---- the fixed tubes, three a side, ribbed, on triangular feet ---------------------------------------------------------------------------------------------------------------
FISH = [(7.25, 5.74, 15.0), (7.25, 5.74, 11.15), (7.25, 5.74, 7.35)]; FA = .19; FL = 9.2       # each mouth's middle; how far it points out; its length
def tubes_(out):
    A = P('Tubes'); A.crease = 32; out.append(A)
    for s in S2:
        for x, y, z in FISH:
            with A.at(T(s*x, y, z) @ RY(s*FA)):
                p_ = [(0, -1.2), (.4, -1.2), (.4, -.02), (.5, -.02), (.5, -.2), (.45, -.22)]
                for c in (-.9, -1.6, -2.1, -3.6, -4.1, -5.4, -6.7, -8.0): p_ += [(.44, c+.07), (.495, c+.05), (.495, c-.05), (.44, c-.07)]
                p_ += [(.44, -FL+.3), (.48, -FL+.26), (.48, -FL+.05), (.4, -FL), (0, -FL-.02)]; A.lathe(p_[::-1], ax='z', seg=32, mat='grey'); A.lathe([(.39, -1.1), (.39, -.03)][::-1], ax='z', seg=28, mat='white'); A.box(.3, .2, .8, 0, .5, -FL+.7, .04, 'grey'); A.box(.3, .22, .3, 0, .52, -3.85, .04, 'grey'); [A.cyl(.07, .1, .3*math.cos(a), .3*math.sin(a), -FL-.05, 'z', 10, .01, 'grey') for a in (.3, 1.6, 2.9, 4.4)]
                for q, w_ in ((-1.85, .75), (-7.3, .75)): V = [(-w_, MN(z)-y-.02), (w_, MN(z)-y-.02), (.3, -.28), (-.3, -.28)]; A.loft([[(a, h, q+e) for a, h in V] for e in (-.05, .05)], 'grey', caps=True); A.beam((0, MN(z)-y-.02, q-.55), (0, -.4, q-.05), .07, .1, 'grey'); A.beam((-.5, -.33, q), (.5, -.33, q), .3, .12, 'grey')



# ---- the two tripods ----------------------------------------------------------------------------------------------------------------------------------------------------------
def leg(p, a, b, r0, r1, dark=None):
    "a mast's leg, black over the height `dark`"
    a, b = Vector(a), Vector(b); m = [0, 1] if dark is None else sorted({0, 1, min(1, max(0, (dark-a.y)/(b.y-a.y)))})
    for t, u in zip(m, m[1:]): p.tube([tuple(a.lerp(b, t)), tuple(a.lerp(b, u))], [lerp(r0, r1, t), lerp(r0, r1, u)] if 0 else lerp(r0, r1, (t+u)/2), 16, 'grey' if dark is None or a.lerp(b, (t+u)/2).y < dark else 'dark')
def yard(p, x, y, z, w, m='grey', d=.55):
    "a latticed yard: three chords drawn together at its ends, and its lacing"
    for s in S2:
        e = (s*w, y, z); A = [(s*x, y, z-.3), (s*x, y, z+.3), (s*x, y-d, z)]; [p.rod(a, e, .035, 6, m) for a in A]; n = max(3, round((w-x)/.7)); q = lambda i, t: tuple(Vector(A[i]).lerp(Vector(e), t))
        for i in range(n): a, b = i/n, (i+.5)/n; [p.rod(q(j, a), q(2, b), .018, 4, m) for j in (0, 1)]; [p.rod(q(2, b), q(j, (i+1)/n), .018, 4, m) for j in (0, 1)] if i < n-1 else None; p.rod(q(0, a), q(1, a), .018, 4, m)
def foremast(out):
    M = P('Foremast'); M.crease = 30; out.append(M); D = 12.4; hd = lambda s: (s*.5, 23.6, 15.9); ft = lambda s: (s*2.1, MDK, 15.3); at = lambda s, y: tuple(Vector(ft(s)).lerp(Vector(hd(s)), (y-MDK)/(23.6-MDK)))
    for s in S2: leg(M, ft(s), hd(s), .27, .19, D); M.lathe([(.5, 0), (.5, .1), (.3, .2), (0, .2)], s*2.1, MDK, 15.3, 'y', 18, 'grey')
    a0, a1 = Vector((0, 16.6, 12.9)), Vector((0, 23.4, 14.5)); leg(M, a0, a1, .25, .18, 0)
    for s in S2: M.tube([(s*.25, 15.9, 12.9), at(s, 15.6)], .15, 10, 'dark'); M.tube([(s*.05, 20.1, 13.7), at(s, 20.25)], .1, 8, 'dark'); M.tube([at(s, 16.0), (0, 20.0, 13.7)], .07, 7, 'dark'); M.tube([at(s, 20.3), (0, 23.2, 14.4)], .07, 7, 'dark')
    M.tube([at(1, 20.25), at(-1, 20.25)], .12, 10, 'dark'); M.tube([at(1, 15.6), at(-1, 15.6)], .12, 10, 'dark'); M.tube([at(1, 15.9), at(-1, 20.0)], .07, 7, 'dark'); M.tube([at(-1, 20.6), at(1, 23.0)], .07, 7, 'dark')
    for s in S2: q = at(s, 20.25); M.side([(q[2]-.05, 19.6), (q[2]+.05, 19.6), (q[2]+.05, 20.9), (q[2]-.05, 20.9)], .5, q[0]*.9, mat='dark')
    # the platform at its head, a radar on an arm each way, the yards
    o = [(.5, 11.7), (.75, 13.2), (1.5, 14.0), (1.5, 16.2), (.75, 17.0), (.5, 20.3)]; slab(M, o, 24.1, .12, True, 'grey'); rail(M, [(x, z) for x, z in o], 24.1, .9, 1.2); rail(M, [(-x, z) for x, z in o], 24.1, .9, 1.2); [M.beam((s*.3, 24.0, z), (s*.3, 23.0, 15.2+(z-15.2)*.25), .07, .1, 'dark') for s in S2 for z in (19.4, 12.3)]
    yard(M, .5, 22.4, 15.3, 5.0, 'dark'); [whip(M, s*3.3, 22.4, 15.3, 3.4, .3) for s in S2]; [M.lathe([(.11, -.6), (.15, -.5), (.15, .1), (0, .15)], s*3.3, 22.4, 15.3, 'y', 12, 'dark') for s in S2]
    for z, k in ((19.5, 1.0), (12.3, .8)):
        with M.at(T(0, 24.1, z)): M.lathe([(.3, 0), (.26, .35), (.2, .4), (.2, .7), (0, .72)], ax='y', seg=20, mat='grey'); M.box(.6*k, .45*k, .5*k, 0, .9, 0, .05, 'grey'); M.box(2.1*k, .34*k, .22*k, 0, 1.22, .28, .06, 'grey')
    M.lathe([(.55, 24.05), (.55, 25.0), (.5, 25.1), (.35, 25.7), (.28, 25.8), (0, 25.8)], 0, 0, 15.3, 'y', 28, 'dark'); M.tube([(0, 25.6, 15.0), (0, 27.6, 14.4)], .14, 10, 'dark'); M.tube([(0, 27.5, 14.4), (0, 30.2, 13.5)], .06, 7, 'dark'); yard(M, .1, 28.4, 14.15, 1.9, 'dark', .3)
    for s in S2: M.box(.25, .3, .25, s*.5, 27.0, 14.55, .03, 'grey'); M.rod((0, 27.0, 14.55), (s*.5, 27.0, 14.55), .03, 5, 'dark'); [M.tube([(s*x, 22.35, 15.3), (s*x1, TC+.1, 18.6)], .012, 4, 'dark') for x, x1 in ((2.1, 1.6), (2.7, 1.9), (3.9, 2.2))]


# ---- her after deck, the box tripod, the red pedestal ---------------------------------------------------------------------------------------------------------------------------
AO = [(4.0, -28.0), (4.3, -16.2), (5.4, -14.3), (5.4, -13.0), (6.2, -12.1), (7.6, -9.3), (7.6, -7.0), (6.6, -4.9), (4.7, -4.4), (4.7, -3.4)]
def after(out):
    M = P('After_House'); M.crease = 30; out.append(M); g = lambda x, z: MN(z); house_(M, AO, g, AD)
    for s in S2:
        rail(M, [(s*4.2, -16.2), (s*5.3, -14.3), (s*5.3, -13.0), (s*6.1, -12.0), (s*7.5, -9.3), (s*7.5, -7.0), (s*6.5, -5.0), (s*4.8, -4.5)], AD); M.rod((s*8.15, MN(-8.8), -8.8), (s*7.55, AD, -8.8), .05, 6, 'grey')
        M.box(1.0, 1.1, 1.5, s*4.1, MN(-2.8)+.55, -2.6, .04, 'grey'); incl(M, (s*2.6, MN(-1)+.02, -1.2), (s*2.6, AD+.02, -3.3), .6); hose(M, s*4.77, AD-1.0, -3.9, 'x')
        # the slatted screen in her rail, lockers by it, winches
        x = ME(-13.5)-.1
        for z in [-15.3+.33*i for i in range(12)]: M.beam((s*x, MN(z)+.12, z), (s*x, MN(z)+1.4, z), .05, .16, 'grey')
        [M.beam((s*x, MN(-15)+h, -15.5), (s*x, MN(-15)+h, -11.5), .07, .07, 'grey') for h in (.1, 1.42)]; M.wall([(s*x, -11.5), (s*(x+.01), -8.9)], MN(-12), MN(-12)+1.42, .05); M.tube([(s*x, MN(-12)+1.42, -11.5), (s*(x+.01), MN(-12)+1.42, -8.9)], .045, 6, 'grey')
        capstan(M, s*6.6, -19.5, .36); M.box(1.2, .9, .8, s*6.2, MN(-17)+.45, -17.2, .04, 'grey')
        rail(M, [(s*(ME(z)-.12), z) for z in (14.9, 10, 5, 0, -5, -8.8)], g, 1.0, 1.9); rail(M, [(s*(ME(z)-.12), z) for z in (-15.7, -18.5, -22, -27, -32, -37, -42, -47, -52, -57, -62, -65.4)], g, 1.0, 1.9)
        [bitts_(M, s*(ME(z)-.7), z, 0) for z in (-2.0, -23.5, -57.5, -64.0)]
    # the tripod with the hut between its legs
    T_ = P('Mainmast'); T_.crease = 30; out.append(T_); A0, A1 = (0, AD, -6.7), (0, 21.25, -6.4); leg(T_, A0, A1, .3, .2, None); F_ = lambda s, y: tuple(Vector((s*3.35, AD, -3.35)).lerp(Vector((s*.4, 20.9, -5.0)), (y-AD)/13.55))
    for s in S2: leg(T_, F_(s, AD), F_(s, 20.9), .25, .17, None); T_.tube([(0, 14.5, -6.55), F_(s, 14.5)], .12, 9, 'grey'); T_.tube([(0, 18.0, -6.5), F_(s, 18.0)], .1, 8, 'grey'); T_.tube([(0, 11.0, -6.6), F_(s, 11.0)], .11, 8, 'grey'); T_.tube([(0, 14.7, -6.5), F_(s, 17.9)], .06, 7, 'grey'); T_.tube([(0, 18.1, -6.5), F_(s, 20.6)], .05, 7, 'grey'); T_.tube([F_(s, 14.6), F_(-s, 17.9)], .06, 7, 'grey')
    for y in (11.0, 14.5, 18.0): T_.tube([F_(1, y), F_(-1, y)], .11, 8, 'grey')
    w = [(.7, -6.5), (2.1, -3.45)]; loft(T_, w, 10.95, [(.7, -6.5), (2.05, -3.5)], 13.7, 'grey', None, True, True); V = [(.7, 13.7, -6.5), (2.05, 13.7, -3.5), (-2.05, 13.7, -3.5), (-.7, 13.7, -6.5), (0, 14.2, -4.9)]; T_.add(V, [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], 'grey')
    for s in S2: T_.side([(-4.2, 10.95), (-6.2, 10.95), (-6.45, 10.2), (-6.45, 9.0), (-6.2, 9.9), (-5.5, 10.5), (-4.2, 10.6)][::-1], .05, s*1.1, mat='grey') if 0 else None; T_.beam(F_(s, 9.0), (s*1.5, 10.95, -4.3), .1, .12, 'grey')
    T_.door(0, 11.1, -3.48, 'z+', .7, 1.7); o = [(.9, -9.1), (1.5, -8.2), (1.5, -5.4), (.9, -4.5)]; slab(T_, o, 21.3, .14, True, 'grey'); rail(T_, mirror(o)+[(.85, -9.1)], 21.3, .9, 1.0); yard(T_, .3, 19.2, -5.2, 3.5); [whip(T_, s*3.4, 19.2, -5.2, 1.7) for s in S2]
    T_.lathe([(.34, 21.28), (.3, 22.0), (.24, 22.1), (.24, 23.5), (.3, 23.6), (0, 23.6)], 0, 0, -6.4, 'y', 20, 'grey'); T_.tube([(0, 21.28, -8.6), (0, 25.2, -9.3)], .05, 6, 'grey'); yard(T_, .05, 24.3, -9.1, 1.4, 'grey', .2)
    R = P('Search_Radar'); R.crease = 30; out.append(R); c = (.2, 24.15, -5.9); R.box(.9, .6, .8, 0, 23.85, -6.3, .05, 'grey')
    for s in S2: R.lathe([(0, -.28), (.55, -.28), (.9, -.12), (1.0, .12), (1.02, .3), (.96, .3), (.85, .1), (.5, -.08), (0, -.12)], s*1.02, 24.25, -5.6, 'z', 36, 'grey'); R.rod((s*1.02, 24.25, -5.7), (s*1.02, 24.25, -4.5), .04, 6, 'grey'); R.box(.25, .2, .25, s*1.02, 24.25, -4.5, .03, 'grey'); [R.rod((s*1.02+.75*math.cos(a), 24.25+.75*math.sin(a), -5.42), (s*1.02, 24.25, -4.55), .018, 4, 'grey') for a in (.8, 2.4, 4.0, 5.5)]
    R.beam((-1.1, 24.25, -5.95), (1.1, 24.25, -5.95), .16, .2, 'grey')
    # the houses on that deck, the finned column with the red eight-sided platform on it
    Q = [(2.2, -12.75), (3.9, -12.6), (3.9, -11.3), (2.9, -10.6), (1.75, -10.2), (1.75, -8.4)]; house_(M, Q, AD, CD); AB = 9.05; house_(M, [(1.9, -14.1), (4.35, -14.1), (4.35, -12.35), (3.0, -12.35)], AD, AB); M.door(0, AD+.05, -8.38, 'z+', .7, 1.65); x, z, _ = CIWS[1][0], CIWS[1][2], 0; [skirt(M, s*x, AD, z, 1.0) for s in S2]
    for s in S2:
        rail(M, [(s*2.05, -13.95), (s*3.3, -13.95)], AB); rail(M, [(s*3.8, -12.5), (s*3.8, -11.3), (s*2.9, -10.7)], CD)
        # a pair of machine guns behind two tall plates, flared at the head
        for o in ([(4.3, -14.0), (4.3, -12.5)], [(4.3, -12.5), (2.9, -12.5)]):
            n = (.28, 0) if o[0][0] == o[1][0] else (0, .28); V = [(s*(x+n[0]*k), y, z+n[1]*k) for y, k in ((AB-.02, 0), (10.5, 0), (11.1, 1)) for x, z in o]; G = [(0, 1, 3, 2), (2, 3, 5, 4)]; two(M, V, G)
        x, z = s*3.35, -13.35; M.lathe([(.6, 0), (.6, .06), (.2, .1), (.17, 1.05), (.24, 1.1), (0, 1.15)], x, AB, z, 'y', 18, 'grey'); M.box(.28, .3, .9, x, AB+1.35, z, .05, 'dark'); [M.cyl(.045, 1.3, x+e*.1, AB+1.42, z-.9, 'z', 10, .01, 'gun') for e in S2]; M.box(.06, .3, .5, x+.25, AB+1.5, z+.3, .02, 'dark')
    zc = -10.8; zk = zc+.42; M.lathe([(.56, CD-.02), (.52, 12.2), (.56, 13.2), (0, 13.2)], 0, 0, zk, 'y', 32, 'grey')
    for i in range(6): a = 2*pi*(i+.5)/6; u = lambda r, y: (r*math.sin(a), y, zk+r*math.cos(a)); V = [u(.4, CD), u(1.5, CD), u(1.12, CD+.28), u(.72, 12.0), u(.62, 13.25), u(.4, 13.25)]; e = Vector((math.cos(a), 0, -math.sin(a)))*.03; M.add([tuple(Vector(v)+e) for v in V]+[tuple(Vector(v)-e) for v in V], [(0, 1, 2, 3, 4, 5), (11, 10, 9, 8, 7, 6)], 'grey')
    o = oct(0, zc, 2.25); M.prism(o, 13.24, 13.42, 'red'); rail(M, o+[o[0]], 13.42, .9, 1.7); o = oct(0, zc, 1.02); M.prism(o, 13.4, 14.55, 'grey', bottom=False); M.door(0, 13.45, zc+.95, 'z+', .5, 1.0); M.loft([[(x*k, y, zc+(q-zc)*k) for x, q in o] for y, k in ((14.55, 1.04), (14.7, 1.0), (14.8, .7), (14.95, .55))], 'grey', caps=True); M.box(.75, .62, .9, -1.2, 13.73, zc+1.0, .03, 'grey'); ladder_(M, 0, CD+.02, 14.3, zc-2.35)
    c = 15.95; M.tube([(-.66, c, zc), (-.6, 15.3, zc), (-.3, 15.05, zc), (.3, 15.05, zc), (.6, 15.3, zc), (.66, c, zc)], .12, 8, 'grey')
    M.lathe([(0, -.68), (.35, -.66), (.6, -.45), (.7, -.1), (.74, .35), (.74, .52), (.66, .62), (.4, .7), (0, .72)], 0, c, zc, 'z', 40, 'dark'); x, z = .9, zc+1.9; M.tube([(x, 13.42, z), (x, 18.3, z-.1)], .05, 6, 'grey'); [M.rod((x, 18.2, z-.1), (x+1.1*math.cos(a), 18.65, z-.1+1.1*math.sin(a)), .018, 4, 'grey') for a in (.4, 1.7, 3.0, 4.4, 5.6)]
def ladder_(p, x, y0, y1, z, w=.42):
    "an upright ladder standing by itself"
    [p.rod((x+e*w/2, y0, z), (x+e*w/2, y1, z), .025, 5, 'grey') for e in S2]; [p.rod((x-w/2, y, z), (x+w/2, y, z), .016, 4, 'grey') for y in [y0+.3*i for i in range(1, int((y1-y0)/.3))]]; [p.rod((x+e*w/2, 13.3, z), (x+e*w/2, 13.3, z+.3), .025, 5, 'grey') for e in S2]


# ---- her after funnel, the dish on its house, the boats, the lattice mast -----------------------------------------------------------------------------------------------------
def aft(out):
    F = P('After_Funnel'); F.crease = 30; out.append(F); E = funnel_(F, AD-.03, (-18.8, 3.3, 3.0, 0.0), 12.5, (-20.5, 3.05, 2.85, .28), (13.55, -20.7, 2.45, 1.85, .24)); funnel_bars(F, -20.9, 1.95, 1.5, 13.1, .24)
    F.beam((-1.6, 13.55, -19.6), (1.6, 13.55, -19.6), .28, .16, 'dark'); F.lathe([(3.0, AD-.02), (1.2, 10.6), (0, 10.7)], 0, 0, -17.1, 'y', 40, 'grey'); [hoop(F, [(s*(2.95*math.sin(a)+.25), 13.1+.8*math.cos(a), -20.5+3.3*math.cos(a)) for a in [lerp(.4, 2.8, i/14) for i in range(15)]], 0.03, 'rail', -20.5, False, 0.7) for s in S2]; hoop(F, [(3.02*math.sin(a), 11.3+.55*math.cos(a), -20.05+3.25*math.cos(a)) for a in [2*pi*i/40 for i in range(40)]], 0.035, 'grey', -20.05, True, 0.5)
    [(whip(F, s*2.9, 11.5, -17.6, 6.5), F.beam((s*2.95, 11.5, -17.55), (s*1.6, 11.3, -18.9), .12, .14, 'grey')) for s in S2]
    for s in S2: V = [(s*3.1, AD, -20.6), (s*4.0, AD, -19.6), (s*4.0, AD, -17.2), (s*3.0, AD, -16.6), (s*2.95, 9.9, -20.4), (s*3.5, 9.9, -19.5), (s*3.5, 9.9, -17.6), (s*2.9, 9.9, -17.0)]; solid(F, V, BOX, 'grey'); F.box(.7, .5, .4, s*3.55, 10.1, -18.5, .05, 'grey') if 0 else None; F.rungs(s*3.05, AD+.2, 12.0, -21.2, 'x+' if s > 0 else 'x-'); [F.rod((s*3.17, y, -21.2+e), (s*2.5, y, -21.2+e), .025, 5, 'grey') for y in (AD+.3, 9.4, 11.4) for e in (-.2, .2)]; [F.rod((s*3.17, AD+.1, -21.2+e), (s*3.17, 12.0, -21.2+e), .025, 5, 'grey') for e in (-.2, .2)]
    D = P('Dish_House'); D.crease = 30; out.append(D); house_(D, [(4.0, -28.9), (4.0, -22.4)], AD, 8.6); u = [(2.65, -26.9), (2.65, -24.6), (2.0, -23.8)]; house_(D, u, 8.6, 11.2); D.tube([(x, 11.2, z) for x, z in mirror(u)], .06, 6, 'grey', closed=True); rail(D, [(x, z) for x, z in mirror(u)], 11.2, .9, 1.1)
    for s in S2: D.door(s*2.67, 8.65, -25.6, 'x+' if s > 0 else 'x-', .7, 1.65); rail(D, [(s*3.9, -28.8), (s*3.9, -22.5)], 8.6); D.lathe([(.72, 0), (.72, .95), (.68, 1.2), (.5, 1.5), (.25, 1.64), (0, 1.68)], s*3.3, 8.6, -24.4, 'y', 28, 'grey'); D.door(s*4.02, AD+.0-2.6 if 0 else MN(-25)+.12, -25.5, 'x+' if s > 0 else 'x-', .7, 1.7)
    loft(D, [(1.5, -26.3), (1.5, -24.9), (1.1, -24.4)], 11.19, [(1.2, -26.0), (1.2, -25.1), (.9, -24.8)], 11.55, 'grey', 'grey'); D.tube([(-.6, 12.9, -25.5), (-.55, 12.2, -25.5), (0, 11.9, -25.5), (.55, 12.2, -25.5), (.6, 12.9, -25.5)], .1, 8, 'grey'); D.lathe([(.3, 11.5), (.22, 11.95), (0, 11.95)], 0, 0, -25.5, 'y', 20, 'grey')
    D.push(T(0, 12.8, -25.3) @ RY(pi-.5) @ RX(-.1) @ Matrix.Scale(.85, 4)); D.lathe([(0, -.95), (.45, -.95), (.62, -.8), (.66, -.3), (.9, .5), (.95, .75), (.88, .75), (.6, .0), (0, -.1)], ax='z', seg=40, mat='grey'); D.pop()
    boats(out); lattice_mast(out)
def boats(out):
    B = P('Boats'); B.crease = 30; out.append(B); y = 6.5
    for s in S2:
        q = [(4.5, -30.4), (7.2, -30.0), (7.2, -19.8), (4.5, -19.3)]; shelf(B, s, q, y, .14); rail(B, [(s*7.1, -29.9), (s*7.1, -19.9)], y, .9, 1.7)
        for z in (-29.6, -26.8, -24.0, -21.0): B.beam((s*6.95, MN(z)-.05, z), (s*6.95, y-.1, z), .1, .1, 'grey'); B.beam((s*4.0, MN(z)+1.6, z), (s*4.6, y-.1, z), .08, .1, 'grey'); B.beam((s*4.6, y-.1, z), (s*3.95, y-.1, z), .1, .12, 'grey')
        whaler(B, s*5.85, 7.25, -24.3, 7.6, 2.0); [B.side([(z-.1, y-.02), (z+.1, y-.02), (z+.08, 7.5), (z-.08, 7.5)], 1.5, s*5.85, mat='red') for z in (-26.4, -22.3)]
        for z in (-27.6, -21.1): B.tube([(s*4.75, y, z), (s*4.75, 8.9, z), (s*4.95, 9.7, z), (s*5.4, 10.05, z), (s*5.85, 9.85, z)], .11, 9, 'grey'); B.lathe([(.28, 0), (.28, .3), (.2, .35), (0, .35)], s*4.75, y, z, 'y', 16, 'grey'); B.tube([(s*5.85, 9.8, z), (s*5.85, 8.15, z+(-.3 if z > -24 else .3))], .025, 5, 'dark')
        raft(B, s*6.75, y+.75, -19.7, pi/2, 1.15, .85); incl(B, (s*6.2, MN(-31.5)+.02, -32.4), (s*6.2, y, -30.2), .6)
def whaler(p, x, y, z, L_, B_):
    "a boat with two sharp ends, its thwarts in"
    n, m = 22, 6; R = []
    for i in range(n+1):
        t = i/n; u = 2*t-1; b = max(.03, B_/2*(1-abs(u)**2.4)**.85); h = .85+.35*abs(u)**2.5; k = .5*abs(u)**5; R.append([(a*b*(math.sin(pi/2*v)**.75 if v else 0), k+(h-k)*v**1.6, u*L_/2) for a, v in [(-1, j/m) for j in range(m, 0, -1)]+[(0, 0)]+[(1, j/m) for j in range(1, m+1)]])
    w = 2*m+1; V = [q for r in R for q in r]; G = [(i*w+j, i*w+j+1, (i+1)*w+j+1, (i+1)*w+j) for i in range(n) for j in range(w-1)]
    with p.at(T(x, y, z)):
        p.add(V, [g[::-1] for g in G], 'grey'); p.add([(a*.94, b+.05, c*.985) for a, b, c in V], G, 'wood'); [p.tube([r[a] for r in R], .05, 6, 'grey') for a in (0, -1)]; [p.cube(abs(R[i][-1][0])*1.9, .05, .3, 0, R[i][-1][1]-.22, R[i][-1][2], 'wood') for i in (4, 14, 17)]; p.box(.9, .55, 1.3, 0, .5, -.4, .06, 'grey'); p.box(1.3, .1, 1.1, 0, .82, 2.55, .03, 'grey')
def lattice_mast(out):
    M = P('After_Mast'); M.crease = 30; out.append(M); y0, y1 = MN(-31), 14.0; c0, c1 = (-31.0, 2.1, 1.5), (-31.3, 1.05, .85)
    o = [(3.0, -32.6), (3.0, -28.85)]; house_(M, o, lambda x, z: MN(z), 7.5) if 0 else None
    at = lambda s, t, y: (lambda k: Vector((s*lerp(c0[1], c1[1], k), y, lerp(c0[0], c1[0], k)+t*lerp(c0[2], c1[2], k))))((y-y0)/(y1-y0)); N = [(1, 1), (1, -1), (-1, -1), (-1, 1)]; Y = [lerp(y0, y1, t) for t in (0, .2, .38, .54, .68, .8, .91, 1)]
    for s, t in N: M.tube([tuple(at(s, t, y0-.05)), tuple(at(s, t, y1))], .085, 8, 'grey')
    for (a, b) in zip(N, N[1:]+N[:1]):
        for i in range(7):
            p, q, r, u = at(*a, Y[i]), at(*b, Y[i]), at(*a, Y[i+1]), at(*b, Y[i+1]); M.rod(tuple(r), tuple(u), .045, 6, 'grey'); M.rod(tuple(p), tuple(u), .035, 5, 'grey'); M.rod(tuple(q), tuple(r), .035, 5, 'grey')
    V = [tuple(at(s, -1, y)) for y in (y0, 9.3) for s in S2]; M.add(V+[(x, y, z+.04) for x, y, z in V], [(1, 0, 2, 3), (4, 5, 7, 6)][::1], 'grey'); M.add(V+[(x, y, z+.04) for x, y, z in V], [(3, 2, 0, 1), (6, 7, 5, 4)], 'grey')
    slab(M, [(1.9, -33.0), (1.9, -29.6)], 14.1, .12, True, 'grey'); rail(M, [(1.8, -32.9), (1.8, -29.7), (-1.8, -29.7), (-1.8, -32.9), (1.8, -32.9)], 14.1, .9, 1.1)
    for s, t in N: M.tube([(s*.9, 14.1, -31.3+t*.75), (s*.35, 18.7, -31.9+t*.3)], .06, 7, 'grey')
    for i in range(4):
        k0, k1 = i/4, (i+1)/4; P4 = [[Vector((s*.9, 14.1, -31.3+t*.75)).lerp(Vector((s*.35, 18.7, -31.9+t*.3)), k) for s, t in N] for k in (k0, k1)]
        for j in range(4): M.rod(tuple(P4[0][j]), tuple(P4[1][(j+1) % 4]), .03, 5, 'grey'); M.rod(tuple(P4[1][j]), tuple(P4[1][(j+1) % 4]), .035, 5, 'grey'); M.rod(tuple(P4[0][(j+1) % 4]), tuple(P4[1][j]), .03, 5, 'grey')
    M.box(.95, .1, .95, 0, 18.75, -31.9, .03, 'grey'); M.tube([(0, 18.7, -31.9), (0, 20.5, -32.0)], .05, 7, 'grey'); [M.rod((-.35, y, -31.97), (.35, y, -31.97), .02, 4, 'grey') for y in (19.3, 19.7, 20.1)]
    yard(M, .8, 15.3, -31.4, 4.0); [whip(M, s*3.85, 15.3, -31.4, 1.5) for s in S2]; yard(M, .6, 16.4, -31.6, 2.1, 'grey', .3)
    for s in S2: [M.rod((s*2.0+e, 16.4, -31.6), (s*2.0+e, 19.4, -31.8), .016, 4, 'rail') for e in (-.12, .12)]; [M.rod((s*2.0-.12, y, -31.7), (s*2.0+.12, y, -31.7), .014, 4, 'rail') for y in (17.1, 17.9, 18.7, 19.4)]; [M.lathe([(.1, 0), (.13, -.2), (0, -.3)], s*x, 15.2, -31.4, 'y', 10, 'grey') for x in (1.9, 2.7, 3.4)]
    M.lathe([(.28, 14.1), (.24, 14.5), (.18, 14.6), (.18, 15.4), (0, 15.4)], 0, 0, -30.1, 'y', 16, 'grey'); M.box(.6, .5, .6, 0, 15.6, -30.1, .05, 'grey'); M.box(2.6, .75, .4, 0, 16.15, -29.95, .12, 'grey')
    # a drum each side on an arm before it, two searchlight frames lower down
    for s in S2: M.beam((s*1.2, 12.3, -30.0), (s*2.6, 12.45, -29.7), .09, .12, 'grey'); M.beam((s*1.5, 11.0, -29.8), (s*2.5, 12.4, -29.7), .06, .08, 'grey'); M.lathe([(.62, 0), (.66, .05), (.66, 1.45), (.58, 1.52), (0, 1.52)], s*2.6, 12.45, -29.7, 'y', 28, 'grey')
    M.box(1.2, .9, .08, .1, 10.6, -28.9, .02, 'dark'); [M.beam((.1-.6, 10.15+.3*i, -28.85), (.1+.6, 10.15+.3*i, -28.85), .04, .05, 'grey') for i in range(4)]; M.beam((0, 10.5, -28.95), (0, 10.5, -29.9), .08, .1, 'grey'); M.beam((1.75, 10.38, -29.97), (-1.75, 10.38, -29.97), .1, .1, 'grey')


# ---- the after gun house and her quarterdeck -------------------------------------------------------------------------------------------------------------------------------
def quarter(out):
    H = P('After_Gun_House'); H.crease = 30; out.append(H); g = lambda x, z: MN(z); lo = [(3.15, -42.2), (4.5, -38.7)]; house_(H, lo, g, 5.6); hi = [(2.6, -39.9), (4.6, -38.75), (5.4, -37.0), (5.4, -33.2)]; house_(H, hi, g, AH); z = Z57[1]
    H.lathe([(1.95, AH-.03), (1.95, AH+.42), (1.8, AH+.46), (0, AH+.46)], 0, 0, z, 'y', 56, 'grey'); [H.beam((1.98*math.sin(a), AH, z+1.98*math.cos(a)), (1.98*math.sin(a), AH+.4, z+1.98*math.cos(a)), .05, .06, 'grey') for a in [2*pi*i/26 for i in range(26)]]
    o = [(1.5, -42.15), (2.3, -41.6), (2.3, -40.6), (1.7, -40.0)]; house_(H, o, 5.6, 8.1, 'deck', True, False); rail(H, mirror([(x*.95, q) for x, q in o])+[(1.42, -42.1)], 8.1, .2, .9, 1)
    for s in S2:
        q = [(s*x, zz) for x, zz in lo+[(5.4, -37.0), (5.4, -33.2)]]; w = lambda i, t: (q[i], q[i+1], t) if s > 0 else (q[i+1], q[i], 1-t)
        for i, t, y, f in ((0, .75, MN(-40)+.12, dr), (2, .75, 5.2, win(.42, .42)), (2, .2, 5.2, win(.42, .42))): on(H, *w(i, t), y, f, .012)
        H.rungs(s*5.41, MN(-36)+.1, AH, -36.0, 'x+' if s > 0 else 'x-'); raft(H, s*5.0, AH+.75, -34.3, pi/2, 1.2); raft(H, s*3.6, AH+.02, -38.3, .4) if s > 0 else None; rail(H, [(s*3.05, -42.05), (s*4.4, -38.75)], 5.6); rail(H, [(s*4.6, -38.6), (s*5.3, -37.0), (s*5.3, -33.3)], AH)
        # the sloping plate and the open stand abaft the mast
        V = [(s*3.5, AH, -33.22), (s*5.38, AH, -33.22), (s*5.38, MN(-32), -31.2), (s*3.5, MN(-32), -31.2)]; two(H, V, [(0, 1, 2, 3)]); two(H, [(s*5.38, AH, -33.22), (s*5.38, MN(-32), -31.2), (s*5.38, MN(-33)-.05, -33.22)], [(0, 1, 2)], 'grey'); two(H, [(s*3.5, AH, -33.22), (s*3.5, MN(-32), -31.2), (s*3.5, MN(-33)-.05, -33.22)], [(0, 1, 2)], 'grey')
        H.box(1.4, 1.1, 1.3, s*3.2, MN(-33)+.5, -32.9, .04, 'grey') if 0 else None; H.box(1.1, .9, 1.1, s*3.2, MN(-28.6)+.45, -29.6, .04, 'grey')
    Q = P('Quarterdeck'); Q.crease = 32; out.append(Q); turret_ring(Q, ZT[1], -1)
    b = [(2.0, -61.0), (2.35, -60.5), (2.35, -58.0), (2.0, -57.5)]; house_(Q, b, g, 6.0); Q.door(0, MN(-57)+.1, -57.48, 'z+', .7, 1.6); rail(Q, mirror([(x*.95, zz) for x, zz in b])+[(1.9, -61)], 6.0, .3, .9, 1); [on(Q, *(((s*2.35, -60.5), (s*2.35, -58), .5) if s > 0 else ((-2.35, -58), (-2.35, -60.5), .5)), 5.2, win(.42, .42), .01) for s in S2]
    for s in S2:
        # the depth-charge racks under their outboard plates, the winches, the smoke floats about her stern
        q = [(z, lerp(6.05, 5.45, (-65.6-z)/6.6)) for z in (-65.6, -67.8, -70.0, -72.2)]; q = [(z, x+.28) for z, x in q]; f = lambda z: next(lerp(a[1], b_[1], (a[0]-z)/(a[0]-b_[0])) for a, b_ in zip(q, q[1:]) if z >= b_[0]-1e-6)
        for z0, z1 in ((-65.6, -72.2),): W = [(s*(f(z)+d), y, z) for d, y in ((0, MN(-69)-.03), (-.05, MN(-69)+1.25)) for z in (z0, -67.8, -70.0, z1)]; G = [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6)]; two(Q, W, G); Q.tube(W[4:], .045, 6, 'grey')
        for d in (.35, 1.25): [Q.beam((s*(f(-65.8)-d), MN(-66)+h, -65.8), (s*(f(-72)-d), MN(-72)+h*.75, -72.0), .06, .08, 'grey') for h in (.22, .85)]; [Q.beam((s*(f(z)-d), MN(z)-.02, z), (s*(f(z)-d), MN(z)+.85, z), .06, .06, 'grey') for z in (-66.2, -68.2, -70.2, -71.8)]
        for i in range(8): z = -66.4-.68*i; Q.cyl(.3, .8, s*(f(z)-.8), MN(z)+.56-.01*i, z, 'x', 18, .03, 'dark')
        capstan(Q, s*3.0, -74.3, .42); bitts_(Q, s*4.0, -73.2, s*.5)
        for a in range(4): x, z = ((5.6, -72.7), (5.1, -74.0), (4.3, -75.0), (3.1, -75.9))[a]; Q.cyl(.24, .75, s*(x-.35), MN(z)+.28, z+.3, 'y' if a % 2 else 'x', 14, .03, 'grey')
        rail(Q, [(s*(x-.1), z+.08) for x, z in STERN[1:5]], g, 1.0, 1.4); rail(Q, [(s*(ME(z)-.12), z) for z in (-65.5, -69, -72.2)], g, 1.0, 1.9)
        x = s*1.15; Q.box(.75, .06, 1.9, x, MN(-75)+.02, -75.1, .01, 'dark'); [Q.beam((x+e*.42, MN(-75)+.05, -76.1), (x+e*.42, MN(-75)+.05, -74.1), .06, .1, 'grey') for e in S2]
    for z in (-63.7, -66.6): capstan(Q, 0, z, .45)
    Q.box(1.1, .22, 1.1, 0, MN(-70.6)+.1, -70.6, .03, 'red'); Q.box(1.5, .6, .9, 0, MN(-68.7)+.3, -68.7, .04, 'grey'); Q.tube([(0, MN(-76.5), -76.5), (0, MN(-76)+7.2, -77.7)], .055, 8, 'grey'); [Q.rod((s*.7, MN(-75.5), -75.4), (0, MN(-76)+2.6, -76.95), .03, 6, 'grey') for s in S2]


def rigging(out):
    R = P('Rigging'); R.crease = 30; out.append(R); w = lambda a, b, sag=.0, r=.016: R.tube([tuple(Vector(a).lerp(Vector(b), t)-Vector((0, sag*4*t*(1-t), 0))) for t in [i/8 for i in range(9)]], r, 4, 'dark')
    for s in S2: w((s*1.7, 28.35, 14.15), (s*1.2, 24.32, -9.1), .5); w((s*4.6, 22.4, 15.3), (s*3.3, 19.22, -5.2), .4); w((s*1.2, 24.3, -9.1), (s*1.95, 16.42, -31.6), .4); w((s*.5, 23.6, 16.1), (s*3.9, 16.0, 29.62), .2)
