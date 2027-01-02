"""Steel Currents: Naval Battles. KMS Scharnhorst's upperworks, traced off the owner's four pictures of her (2 Jan 2027): one camera each was solved for
them together off where her guns, masts and directors stand, and the places and heights below were read through them. Her long flat-walled house behind Bruno with the
angular conning tower in it; the smooth oval tower with its closed bridge, the lookouts' pod under that and the round foretop over it; the tall boxed director; two domed
directors a side; the funnel under its slanted cap; the hangar with her floats along its roof; and the three-legged mainmast. Plain plate all through. Outlines run up her port side. Metres."""
from common import *
from usn_battleship import side
from bismarck import ov, arc_in
from kriegsmarine import seabee, mattress
import random

P.port_mat = 'white'                                    # her rims are picked out white, as in every picture
D1, D3, D5, TB = 7.7, 12.45, 14.5, 25.65                 # her superstructure deck, the gallery's, the 3.7 cm's by her tower, the foretop's
HY, FL, HR, HT = 14.0, 17.6, 12.5, 13.15                 # the forward house's rim, the funnel's platform, the hangar's wall and its crown
MA, MB_, L2 = 17.1, 20.75, 9.85                          # the lamps' stage and the nest on her mainmast, the after house's deck
ZF, ZT, ZM = -4.95, 13.05, -38.7                         # her funnel's, tower's and mainmast's middles
S2_ = (1, -1); LAMPS = []; MD = None                     # (scharnhorst.py hands over her weather deck)
S10 = [(10.2, 7.7), (13.3, -2.7), (10.2, -13.4)]; S1M = [2.75, -8.15]


# ---- what it is made of -------------------------------------------------------------------------------------------------------------
def at_(q, y, dx=0.0): return [(x+dx, y(x, z) if callable(y) else y, z) for x, z in q]
def body(p, q, y0, y1, mat='grey', lid=True, foot=True):
    "one plain wall round an outline, an eased strip at its foot, a lid on it"
    p.prism(q, y0, y1, mat, bottom=False, top=lid); p.tube(at_(q, (lambda x, z: y0(x, z)+.05) if callable(y0) else y0+.05), .05, 6, 'grey', closed=True) if foot else None
def deck_(p, q, y, th=.14, mat='deck'): p.prism(q, y-th, y-.008, 'grey'); p.prism(q, y-.01, y, mat, bottom=False); p.tube(at_(q, y-.05), .06, 7, 'grey', closed=True)
def plate_(p, q, y0, y1, closed=False, th=.07):
    "a bulwark: one plain plate with a rounded lip"
    f = lambda v: v if callable(v) else (lambda x, z: v); a, b = f(y0), f(y1); p.wall(q, a, b, th, closed=closed); p.tube(at_(q, b), .065, 7, 'grey', closed=closed); p.tube(at_(q, a), .05, 6, 'grey', closed=closed)
def rail_(p, q, y, h=1.0, every=1.35, closed=False):
    "railings as the pictures have them: three thin bars on slim posts"
    a = [Vector(v) for v in at_(q, y)]; a = a+a[:1] if closed else a; [p.tube([v+Vector((0, h*(k+1)/3, 0)) for v in a], .028, 4, 'rail') for k in range(3)]; g = 0.0
    for i, (b, c) in enumerate(zip(a, a[1:])):
        l = (c-b).length
        while g <= l: v = b+(c-b)*(g/max(l, 1e-6)); p.rod(tuple(v), tuple(v+Vector((0, h+.01, 0))), .034, 5, 'rail'); g += every
        g -= l
    p.rod(tuple(a[-1]), tuple(a[-1]+Vector((0, h+.01, 0))), .027, 5, 'rail')
def sweep(p, rings, mat='grey', caps=True): p.loft(rings, mat, caps=caps)
def oval_(hw, hl, z, sq=.0, n=56): return ov(hw, hl, z, n, sq)
def stack(p, rows, z, mat='grey', sq=.0, n=56, caps=True): sweep(p, [[(x, y, c) for x, c in oval_(hw, hl, z+dz, sq, n)] for y, hw, hl, dz in rows], mat, caps)
def hoop(p, hw, hl, z, y, r=.05, sq=.0): p.tube(at_(oval_(hw, hl, z, sq), y), r, 6, 'grey', closed=True)
def ladder(p, x, y0, y1, z, side_): p.rungs(x, y0, y1, z, side_, .42, .33, .12)
def steps(p, a, b, w=.7): p.stairs(a, b, w)
def scut(p, a, b, y, ts, r=.17): ports(p, a, b, y, ts, r)
def ringbuoy(p, x, y, z, ax): p.ring(.36, .075, x, y, z, ax, 22, 8, 'red')
def raft(p, m, w, l):
    "one of her floats stood on edge: a fat oblong ring with a lattice in it"
    r = .17; a, b = w/2-r, l/2-r; c = min(a, b)*.82; q = []
    for sx, sz, t0 in ((1, 1, 0), (1, -1, 1), (-1, -1, 2), (-1, 1, 3)): q += [(sx*(a-c)+c*math.sin(t0*pi/2+pi/2*k/6), sz*(b-c)+c*math.cos(t0*pi/2+pi/2*k/6)) for k in range(7)]
    with p.at(m):
        p.tube([(x, 0, z) for x, z in q], r, 10, 'grey', closed=True); n = 8
        for i in range(1, n): z = lerp(-b, b, i/n); h = a if abs(z) < b-c else a-c+math.sqrt(max(0, c*c-(abs(z)-b+c)**2)); p.beam((-h, 0, z), (h, 0, z), .05, .05, 'grey')
        for x in (-.5*a, 0, .5*a): h = b-.02 if abs(x) < a-c else b-c+math.sqrt(max(0, c*c-(abs(x)-a+c)**2)); p.beam((x, 0, -h), (x, 0, h), .05, .05, 'grey')
def finder(p, x, y, z, half, r=.3, box=(1.1, .95, 1.0), at0=1.6, out=.42):
    "a rangefinder's arms through what carries it, a box at each root and a fat end"
    for s in S2_:
        p.box(box[0], box[1], box[2], x+s*at0, y, z, .08, 'grey'); p.lathe([(r, 0), (r, half-at0-.7), (r*1.22, half-at0-.66), (r*1.22, half-at0), (0, half-at0)], x+s*at0, y, z, 'x' if s > 0 else '-x', 20, 'grey')
        p.lathe([(r*.72, -.01), (r*.72, .02), (0, .02)], x+s*(half-.33), y, z+r*1.2, 'z', 16, 'glass')
def whip(p, x, y, z, h, lean=0.0): p.lathe([(.13, 0), (.13, .25), (.06, .4), (0, .4)], x, y, z, 'y', 10, 'grey'); p.tube([(x, y+.3, z), (x, y+h, z-lean)], .035, 6, 'grey')
def dome(p, x, y0, y, z, R=2.33, r=1.47):
    "one of her domed directors on its stalk: the stalk flares into a fat round head, its finder's eyes in a notch across the crown"
    p.lathe([(r+.12, y0), (r+.12, y0+.1), (r, y0+.22), (r, y-1.1), (r+.14, y-.62), (R-.25, y-.16), (R, y-.1), (R+.02, y+.06), (R-.02, y+.16), (R-.04, y+.22)], x, 0, z, 'y', 52, 'grey')
    n, h = 72, 40; V = []
    for i in range(h):
        t = i/h; e = pi/2*t; u = (R+.06)*math.cos(e)**.86; v = y+.22+2.42*math.sin(e)**.92
        for k in range(n):
            a = 2*pi*k/n; X, Z = u*math.sin(a), u*math.cos(a); w = max(0, min(1, (v-y-1.12)/.1))*max(0, min(1, (Z+.55)/.9)); m = 1.02+.42*max(0, v-y-1.12); X = X-(abs(X)-m)*w*(1 if X > 0 else -1) if abs(X) > m else X; V.append((x+X, v, z+Z))
    V.append((x, y+2.64, z)); p.add(V, [(i*n+k, i*n+(k+1) % n, (i+1)*n+(k+1) % n, (i+1)*n+k) for i in range(h-1) for k in range(n)]+[((h-1)*n+k, (h-1)*n+(k+1) % n, h*n) for k in range(n)], 'grey')
    p.tube([(x+(R+.01)*math.sin(2*pi*k/52), y+.03, z+(R+.01)*math.cos(2*pi*k/52)) for k in range(52)], .055, 6, 'grey', closed=True); s = 1 if x > 0 else -1
    # the notch: a flat brow over each eye, and the eye's short fat tube
    for e in (1, -1):
        X = x+e*1.5; p.lathe([(.3, -1.0), (.3, .62), (.34, .64), (.34, 1.02), (.3, 1.05), (.24, 1.05), (.24, .96), (0, .96)], X, y+1.48, z, 'z', 24, 'grey'); p.lathe([(.23, .97), (0, .98)], X, y+1.48, z, 'z', 18, 'glass')
    p.lathe([(.09, 0), (.09, .42), (0, .44)], x-.9, y+2.2, z-.9, 'y', 10, 'grey')


def solid(p, V, fs, mat='grey'):
    "a flat-sided solid, every face of it turned to look out"
    c = sum((Vector(v) for v in V), Vector())/len(V); o = []
    for f in fs: a = [Vector(V[i]) for i in f]; m = sum(a, Vector())/len(a); n = sum(((a[i]-m).cross(a[(i+1) % len(a)]-m) for i in range(len(a))), Vector()); o.append(tuple(f) if n.dot(m-c) > 0 else tuple(f)[::-1])
    p.add(V, o, mat)


# ---- her superstructure deck and the platforms of her 10.5 cm ------------------------------------------------------------------------
def lobe(z, r, cut, base):
    "how far out her gun platform reaches abreast z: a round under each twin, hollowed round the single 15 cm between them"
    x = base; a, b = S10[1]; a -= .75; x = max(x, a+math.sqrt(r[1]**2-(z-b)**2)) if abs(z-b) < r[1] else x
    for i in (0, 2):
        a, b = S10[i]; d = abs(z-b); x = max(x, a+math.sqrt(r[i]**2-d*d)) if d < r[i] else x
    for c in S1M:
        d = abs(z-c)
        if d < cut: x = min(x, max(base, 13.45-math.sqrt(cut*cut-d*d)))
    return x
def lobes(z0, z1, *a, n=230): return [(lobe(lerp(z0, z1, i/n), *a), lerp(z0, z1, i/n)) for i in range(n+1)]
TOP = lobes(-16.75, 11.2, (3.5, 3.45, 3.35), 3.95, 9.55); FOOT = lobes(-15.9, 10.3, (2.5, 2.2, 2.45), 4.75, 8.55)
def deck_one(out, fore, aft, S15):
    "fore and aft: her superstructure's outline before and abaft the platforms, as scharnhorst.py lays it round her 15 cm twins"
    A = P('Superstructure_Deck'); out.append(A); A.crease = 30; on = MD; o = aft+[(8.55, -17.0)]+FOOT+[(8.5, 11.4)]+fore; m = mirror(o); A.prism(m, lambda x, z: on(x, z)-.06, D1-.06, 'grey', bottom=False, top=False); A.tube(at_(m, lambda x, z: on(x, z)+.05), .05, 6, 'grey', closed=True)
    q = aft+[(7.4, -17.1), (9.55, -16.8)]+TOP+[(8.9, 11.4)]+fore; deck_(A, mirror(q), D1, .2, 'wood'); deck_(A, mirror([(0, -17.0), (9.4, -17.0)]+TOP+[(8.9, 11.35), (0, 11.35)])[1:-1] if False else [(x, z) for x, z in [(9.4, -17.0)]+TOP+[(8.9, 11.35)]]+[(-x, z) for x, z in ([(9.4, -17.0)]+TOP+[(8.9, 11.35)])[::-1]], D1+.03, .28, 'deck')
    # the walls under her rounds flare up into the platform
    for s in S2_:
        for i in (0, 2): x, z = S10[i]; r = 2.5; A.lathe([(r, D1-1.3), (r+.12, D1-.9), (r+.75, D1-.3), (r+.8, D1-.2)], s*x, 0, z, 'y', 48, 'grey')
        for t, i, r in ((.5, 0, 2.5), (1.15, 0, 2.5), (2.2, 2, 2.45), (1.6, 2, 2.45)): x, z = S10[i]; A.push(T(s*x, 0, z) @ RY(s*t)); A.port(0, 6.75, r+.0, 'z+', .18); A.pop()
        for t in (1.05, 1.57, 2.1): A.push(T(s*12.55, 0, -2.7) @ RY(s*t)); A.port(0, 6.75, 2.2, 'z+', .18); A.pop()
        A.lathe([(2.2, D1-1.3), (2.32, D1-.9), (2.95, D1-.3), (3.0, D1-.2)], s*12.55, 0, -2.7, 'y', 48, 'grey')
        ringbuoy(A, s*(10.2+2.62*math.sin(.95)), 6.3, 7.7+2.62*math.cos(.95), 'x'); ringbuoy(A, s*(10.2+2.6*math.sin(2.0)), 6.3, -13.4+2.6*math.cos(2.0), 'x')
        r_ = [(s*(x-.1), z) for x, z in TOP[2:-2]]; rail_(A, r_, D1+.03, .95, 1.25)
        for x, z in S10: A.lathe([(1.62, -.02), (1.62, .28), (1.5, .36), (1.5, .45), (0, .45)], s*x, D1, z, 'y', 44, 'grey')
        steps(A, (s*8.0, on(8.0, -20.6), -20.6), (s*8.0, D1, -17.7), .8); steps(A, (s*7.55, on(7.5, 26.6), 26.6), (s*7.55, D1, 24.2), .74)
        # the plain run of wall abreast the hangar and the after house, with its scuttles and doors
        for a, b in zip(aft, aft[1:]):
            l = math.dist(a, b)
            if l > 6 and abs(a[0]-b[0]) < 5: k = max(2, int(l/2.1)); scut(A, a, b, 6.75, [(i+.5)/k for i in range(k) if i != k//2], .17) if s > 0 else None; doors(A, a, b, D1-1.95, [(k//2+.5)/k], .68, 1.55) if s > 0 else None
        for a, b in zip(fore, fore[1:]):
            l = math.dist(a, b)
            if l > 6: k = 5; scut(A, a, b, 6.75, [(i+.5)/k for i in range(k)], .17) if s > 0 else None
        rail_(A, [(s*(x-.12), z) for x, z in aft[1:3]], D1, .95, 1.6); rail_(A, [(s*(x-.12), z) for x, z in aft[-2:]], D1, .95, 1.6); rail_(A, [(s*(x-.12), z) for x, z in fore[-5:]], D1, .95, 1.5)
        # the crates along the hangar's foot, each with its open lattice
        for i in range(5): z = -18.6-2.35*i; x = s*6.0; A.box(.7, 1.75, 1.9, x, D1+.9, z, .05, 'grey'); [A.cube(.03, 1.0, .07, x+s*.36, D1+.95, z+e, 'grey') for e in (-.45, -.15, .15, .45)]; [A.cube(.03, .07, 1.0, x+s*.36, D1+.95+e, z, 'grey') for e in (-.4, -.13, .13, .4)]
        for z in (-45.0, 33.0, 20.0): A.box(.8, .75, 1.3, s*5.6, D1+.38, z-1.2, .05, 'grey')
    A.lathe([(1.62, -.02), (1.62, .28), (1.5, .36), (1.5, .45), (0, .45)], 0, D1, -55.2, 'y', 44, 'grey')


# ---- the long house behind Bruno, her conning tower in it, the gallery down its sides ------------------------------------------------------
HO = [(5.05, 6.2), (5.05, 21.0), (5.95, 22.4), (5.95, 29.9), (2.35, 35.2), (0, 35.3)]
GA = [(6.1, 23.9), (6.3, 20.6), (7.85, 14.0), (7.85, 6.4), (7.3, 5.6), (5.05, 5.6)]
def house(out):
    B = P('Bridge'); out.append(B); B.crease = 26; o = mirror(HO); body(B, o, D1-.02, D3-.1, lid=False); deck_(B, o, D3, .12, 'wood')
    f = [(5.95, 29.3), (5.95, 29.9), (2.35, 35.2), (0, 35.3)]; plate_(B, mirror(f)[:-1] if False else f[:-1]+[(-x, z) for x, z in f[:-1][::-1]], D3-.15, HY, th=.1)
    for a, b, ts in (((5.95, 29.9), (2.35, 35.2), (.3, .62)), ((5.95, 22.4), (5.95, 29.9), (.12, .36, .62, .86)), ((5.05, 6.2), (5.05, 21.0), (.06, .2, .5, .58, .74, .9))): scut(B, a, b, 11.35, ts); scut(B, a, b, 9.3, [t*.94+.02 for t in ts])
    doors(B, (5.05, 6.2), (5.05, 21.0), D1+.1, (.36,), .74, 1.7); scut(B, (2.35, 35.2), (0, 35.3), 9.3, (.2, .55)); B.port(0, 11.35, 35.3, 'z+', .17)
    for s in S2_:
        X = 'x+' if s > 0 else 'x-'; ladder(B, s*5.95, D1+.3, D3-.1, 28.6, X)
        rail_(B, [(s*5.88, 29.3), (s*5.88, 24.0)], D3, 1.05, .9); ringbuoy(B, s*5.98, D3+.55, 25.4, 'x')
        # the gallery: its deck, the one long bulwark along it, open brackets under it
        g = [(5.0, 23.9)]+GA; q = side(g, s); deck_(B, q, D3, .16, 'wood'); top = lambda x, z: lerp(13.1, 13.65, (z-5.6)/18.3); w = side([(5.95, 23.9)]+GA[:-1]+[(6.6, 5.6)], s); plate_(B, w, D3-.62, top, th=.08)
        u = side([(5.0, 23.8), (6.05, 23.8), (6.25, 20.6), (7.78, 14.0), (7.78, 6.4), (7.25, 5.68), (5.0, 5.68)], s); B.prism(u, D3-.6, D3-.5, 'grey')
        for z in (22.0, 18.2):
            x0 = 5.0 if z < 21 else 5.3; x1 = 6.25; [B.rod((s*x1, D3-.6, z+e), (s*x1, D3-2.0, z+e), .035, 6, 'rail') for e in (-.75, .75)]; B.cube(1.15, .05, 1.5, s*(x0+x1)/2, D3-2.0, z, 'grey'); [B.rod((s*x1, D3-v, z-.75), (s*x1, D3-v, z+.75), .022, 5, 'rail') for v in (1.0, 1.5)]; B.rod((s*(x0+.1), D3-2.0, z), (s*x1, D3-.65, z), .03, 5, 'rail')
        for z in (16.0, 12.2, 8.6): x1 = min(7.5, 6.3+(20.6-z)*.24); B.side([(z-.05, D3-.6), (z+.05, D3-.6), (z+.05, D3-.7), (z-.05, D3-.7)], .1, s*5.5, mat='grey') if False else B.tube([(s*5.05, D3-1.9, z), (s*x1, D3-.62, z)], .06, 7, 'grey')
        # the 3.7 cm's stand by her tower's foot, its bulwark carried up against the tower
        scut(B, (5.0, 15.0), (5.0, 18.3), 13.4, (.15, .78)) if s > 0 else None
        rail_(B, [(s*4.92, 17.2), (s*4.92, 15.0), (s*4.7, 14.7), (s*2.4, 14.7)], D5, 1.0, .9); steps(B, (s*5.75, D3, 19.5), (s*5.55, D5, 17.4), .62) if False else ladder(B, s*5.0, D3+.2, D5, 16.0, X); B.lathe([(.95, -.02), (.95, .07), (0, .07)], s*4.35 if False else s*3.9, D5, 16.6, 'y', 32, 'grey')
        # the winch that serves her derrick, on a column by the gallery's end
        x, z = s*6.3, 7.9; B.lathe([(.55, D3), (.55, D3+1.2), (.95, D3+1.65), (.95, D3+1.7)], x, 0, z, 'y', 26, 'grey'); B.box(1.5, .42, 3.5, x, D3+1.9, z, .06, 'grey'); [B.lathe([(.62, -.05), (.62, 0), (.5, .02), (.5, .3), (.62, .32), (.62, .37), (0, .37)], x+s*.0-.16, D3+2.72, z-.75-e, 'x', 26, 'grey') for e in (0,)]
        for e in (-.95, -.25, .45): B.lathe([(0, -.05), (.62, -.05), (.62, .02), (.48, .04), (.48, .4), (.62, .42), (.62, .49), (0, .49)], x, D3+2.7, z+e-.25, 'z', 28, 'white' if e < .4 else 'grey')
        B.box(.9, .8, 1.0, x, D3+2.5, z+1.15, .08, 'grey')
        for x_, z_ in ((3.6, 27.5), (4.9, 23.2), (4.4, 11.6), (4.3, 8.0)): B.box(.7, .8, 1.1, s*x_, D3+.42, z_, .05, 'grey')
    k = mirror([(4.75, 14.6), (5.0, 15.0), (5.0, 18.3), (4.4, 19.0)]); body(B, k, D3-.01, D5-.06); deck_(B, k, D5, .12, 'wood'); w = [(5.0, 17.4), (5.0, 18.3), (4.4, 19.0), (1.9, 19.0)]; plate_(B, w+[(-x, c) for x, c in w[::-1]], D5-.1, lambda x, z: D5+2.0-1.45*min(1, max(0, (abs(x)-1.9)/2.6)), th=.08); [B.port(x, 13.4, 19.0, 'z+', .17) for x in (-3.4, -1.2, 1.2, 3.4)]
    # her conning tower: an angular nose with its slits, the round after part under a fat eased rim
    n = [(1.75, 35.0-.35), (1.95, 34.6), (3.3, 31.0), (3.35, 27.6)]; r = [(3.35*math.sin(t), 25.6+3.4*math.cos(t)) for t in [lerp(.95, 2.0, k/8) for k in range(9)]]
    c = [(x, z) for x, z in arc_in(0, 25.6, 3.35, 0, 90, 14)] if False else [(3.35*math.sin(t), 25.6+3.35*math.cos(t)) for t in [lerp(pi-.06, pi/2, k/16) for k in range(17)]]+[(3.35, 30.2), (3.2, 31.4), (1.9, 34.35)]; m = mirror(c); y0, y1 = D3, D3+1.95
    up = lambda x, z: y1+(.5 if z < 31.3 else lerp(.5, .02, min(1, (z-31.3)/3.0))); B.prism(m, y0, y1, 'grey', bottom=False, top=False); k = lambda f: [(x*f, up(x, z), 26.5+(z-26.5)*f) for x, z in m]
    B.loft([at_(m, y1), [(x*.985, y1+(up(x, z)-y1)*.72, 26.5+(z-26.5)*.985) for x, z in m], k(.93), k(.5)], 'grey', caps=True); B.tube(at_(m, y1-.02), .04, 6, 'grey', closed=True)
    B.lathe([(3.38, 0), (3.5, .12), (3.5, .42), (3.3, .68), (2.7, .86), (2.0, .9), (0, .9)], 0, D3+2.0, 25.6, 'y', 64, 'grey')
    for s in S2_:
        for a, b, ts in (((1.9, 34.35), (3.2, 31.4), (.3, .75)),):
            for t in ts: x, z, w_ = wallspot(a, b, t); B.push(T(s*x, D3+1.55, z) @ RY(s*w_)); B.cube(.75, .3, .08, 0, 0, .03, 'grey'); B.cube(.6, .15, .04, 0, 0, .07, 'black'); B.pop()
    [(B.cube(.62, .3, .08, x, D3+1.55, 34.38, 'grey'), B.cube(.48, .15, .04, x, D3+1.55, 34.43, 'black')) for x in (-1.1, 0, 1.1)]
    z = 24.1; B.lathe([(1.85, 0), (1.85, .12), (1.72, .16), (1.72, 2.1), (1.76, 2.14), (1.76, 2.26), (1.6, 2.32), (0, 2.38)], 0, 15.35, z, 'y', 60, 'grey'); finder(B, 0, 16.55, z+.2, 4.45, .27, (.9, 1.0, 1.05), 1.55)
    B.lathe([(.16, 0), (.12, .1), (.1, .75), (.34, .8), (.34, .9), (0, .92)], -.5, 17.7, z-.3, 'y', 16, 'grey'); B.rod((.5, 17.7, z), (.5, 18.5, z), .05, 7, 'grey'); B.beam((.5, 18.5, z-1.0), (.5, 18.55, z+1.0), .1, .08, 'grey')


# ---- her tower ------------------------------------------------------------------------------------------------------------------------------
TW = (2.1, 3.33, .42)                                    # the trunk: half broad, half long, how square
def tower_(out):
    B = P('Tower'); out.append(B); B.crease = 30; z = ZT; hw, hl, sq = TW; y = D3
    stack(B, [(y, hw*1.02, hl*1.01, 0), (19.6, hw, hl, 0), (TB+.2, hw, hl, 0)], z, sq=sq, caps=False); [hoop(B, hw, hl, z, v, .035, sq) for v in (14.5, 17.4, 23.3, 24.9)]
    for s in S2_:
        for v, q in ((24.0, .9), (13.6, .3), (16.3, .5), (16.3, -.9)): x, c, w_ = spot(hw, hl, z, sq, q); B.push(T(s*x, v, c) @ RY(s*w_)); B.port(0, 0, 0, 'z+', .17); B.pop()
        x, c, w_ = spot(hw, hl, z, sq, -.1); B.push(T(s*x, D3+.1, c) @ RY(s*w_)); B.door(0, 0, 0, 'z+', .74, 1.7); B.pop(); ladder(B, s*hw*.995, 15.0, 19.4, 14.6, 'x+' if s > 0 else 'x-')
    # the lookouts' tub under her bridge: round before, a narrower neck back to the tower, a rounded shelter on it open at both its ends
    zc = 19.2; q = ring_of(0, zc, 1.0, n=44); B.loft([[(x*r, v, zc+(c-zc)*r) for x, c in q] for v, r in ((17.42, 1.42), (17.5, 1.5), (18.6, 1.64), (18.78, 1.74), (18.88, 1.76), (18.9, 1.6), (18.72, 1.58))], 'grey', caps=True)
    B.prism([(1.42, 14.4), (1.45, 18.6), (-1.45, 18.6), (-1.42, 14.4)], 17.5, 18.86, 'grey'); h = [(20.45, 18.7), (20.52, 19.1), (20.38, 19.42), (20.05, 19.58), (18.9, 19.72), (17.9, 19.74), (17.9, 18.7)]; B.side(h, 2.5, 0, mat='grey'); [B.side([(19.2+(a-19.2)*1.02, 19.2+(b-19.2)*1.04) for a, b in h], .09, x, mat='grey') for x in (-1.24, -.4, .4, 1.24)]
    for s in S2_: B.cube(.05, .62, 1.0, s*1.28, 19.15, 19.55, 'black'); [B.beam((s*1.3, 18.84, 19.02+e), (s*1.3, 19.48, 19.02+e), .06, .08, 'grey') for e in (0, 1.06)]; B.beam((s*1.3, 19.48, 19.0), (s*1.3, 19.48, 20.1), .06, .08, 'grey')
    for s in S2_:
        for a, b in (((.9, 20.2), (.7, 17.2)), ((.9, 18.4), (1.3, 20.0)), ((1.3, 17.6), (1.9, 16.2))): B.rod((s*a[0], 17.5, a[1]), (s*b[0], 14.6, b[1]), .05, 7, 'grey')
        B.rod((s*1.2, 17.5, 16.6), (s*1.2, 14.6, 16.9), .05, 7, 'grey')
    # her bridge, flat-sided: a broad front bowed by no more than half a metre, a hard corner each side, straight sides; five windows before, two a side
    BY, BE = 19.6, 21.72; e_ = .1; F = [(3.35, 13.45), (3.35, 17.1-e_), (3.35-e_*.35, 17.1), (3.35-e_*1.3, 17.16), (1.7, 17.78), (.6, 18.05), (0, 18.08)]; o = mirror(F)
    B.prism(o, BY+.08, BE, 'grey', bottom=False, top=False); B.loft([[(x*.985, BY, 15.4+(c-15.4)*.985) for x, c in o], at_(o, BY+.08)], 'grey', caps=False); B.add(at_([(x*.985, 15.4+(c-15.4)*.985) for x, c in o], BY), [tuple(range(len(o)))[::-1]], 'grey'); B.tube(at_(o, BY+.36), .03, 5, 'grey', closed=True)
    # the roof: eaves eased in, then flat slopes up to a narrow flat that runs back into the tower, its hips plain to see
    R1 = [(2.35, 13.45, 22.12), (1.55, 17.25, 22.42), (1.5, 17.32, 22.43), (1.4, 17.36, 22.43), (.9, 17.55, 22.45), (.4, 17.62, 22.46), (0, 17.64, 22.46)]; m1 = R1+[(-x, c, v) for x, c, v in R1[::-1] if x > 0]; ev = lambda k, v: [(x*k, v, 15.2+(c-15.2)*k) for x, c in o]
    for a, b in ((ev(1, BE), ev(1.012, BE+.03)), (ev(1.012, BE+.03), ev(.985, BE+.13)), (ev(.985, BE+.13), [(x, v, c) for x, c, v in m1])): n = len(a); B.add(list(a)+list(b), [(i, i+1, n+i+1, n+i) for i in range(n-1)], 'grey')
    B.add([(x, v, c) for x, c, v in m1], [tuple(range(len(m1)))], 'grey'); B.add([(3.35, BY+.08, 13.45), (3.35, BE, 13.45), (2.35, 22.12, 13.45), (-2.35, 22.12, 13.45), (-3.35, BE, 13.45), (-3.35, BY+.08, 13.45)], [(0, 1, 2, 3, 4, 5), (5, 4, 3, 2, 1, 0)], 'grey')
    def light(x, c, way, w, h=.68):
        "one of her windows: dark glass in a stout pale frame with eased corners"
        with B.at(T(x, 21.3, c) @ RY(way)): a, b, r = w/2, h/2, .09; B.cube(w, h, .04, 0, 0, 0, 'glass'); q = [(X*(a-r)+r*math.cos(t), Y*(b-r)+r*math.sin(t)) for X, Y, t0 in ((1, 1, 0), (-1, 1, pi/2), (-1, -1, pi), (1, -1, 3*pi/2)) for t in [t0+pi/2*i/4 for i in range(5)]]; B.tube([(u, v, .03) for u, v in q], .05, 7, 'white', closed=True)
    def fz(x): x = abs(x); return next(lerp(a[1], b[1], (a[0]-x)/(a[0]-b[0])) for a, b in zip(F[3:], F[4:]) if b[0] <= x <= a[0])
    for x in (-2.38, -1.19, 0, 1.19, 2.38): light(x, fz(x)+.02, math.atan2(fz(abs(x)-.1)-fz(abs(x)+.1), .2)*(1 if x > 0 else -1) if x else 0, .88)
    for s in S2_: [light(s*3.37, c, s*pi/2, .96) for c in (16.5, 15.42)]; B.lathe([(0, 0), (.16, .03), (.2, .12), (.16, .24), (0, .28)], s*1.9, 21.98, 17.35, 'z', 16, 'white') if s < 0 else None
    for s in S2_:
        q = side([(2.0, 13.45), (3.35, 13.45), (3.35, 9.5), (3.0, 8.9), (2.4, 8.6), (.9, 8.6)], s); B.prism(q, 19.6, 19.78, 'deck'); plate_(B, side([(3.35, 13.45), (3.35, 9.5), (3.0, 8.9), (2.4, 8.6), (1.4, 8.6)], s), 19.6, 21.15)
        # the wing: a flat-sided box hung out from her side, its under edge cut away aft, a dark rim on it
        y0, y1 = 19.72, 21.15; X = 5.5; fl = [(10.5, 20.22), (11.1, y0), (12.7, y0), (12.7, y1), (10.5, y1)]; inn = [(10.2, 20.22), (10.8, y0), (13.7, y0), (13.7, y1), (10.2, y1)]; V = [(s*X, v, c) for c, v in fl]+[(s*3.35, v, c) for c, v in inn]
        fs = [(0, 1, 2, 3, 4), (0, 5, 6, 1), (1, 6, 7, 2), (2, 7, 8, 3), (4, 9, 5, 0)]; solid(B, V, fs); q = [(s*3.35, 13.7), (s*X, 12.7), (s*X, 10.5), (s*3.35, 10.2)]; B.tube(at_(q, y1), .085, 7, 'grey'); B.prism(q if s < 0 else q[::-1], 20.2, 20.3, 'deck')
        V = [(s*3.35, y0, 12.9), (s*5.2, y0, 12.2), (s*2.05, 18.1, 12.6), (s*3.35, y0, 11.6), (s*5.2, y0, 11.4), (s*2.05, 18.1, 11.9)]; fs = [(0, 1, 2), (3, 5, 4), (1, 4, 5, 2), (0, 2, 5, 3)]; solid(B, V, fs)
        B.box(.62, .8, .55, s*4.7, 21.15, 11.7, .05, 'grey'); [B.lathe([(.14, 0), (.1, .1), (.09, .9), (.2, .95), (.2, 1.2), (0, 1.25)], s*x, 20.3, c, 'y', 14, 'grey') for x, c in ((4.1, 12.4), (5.0, 11.0))]
    # the lamp's stage over it: round before, drawn back in a wedge to the tower
    zl = 18.75; g = [(2.0, 14.4), (2.0, 16.1), (1.75, 16.9), (1.5, 17.7), (1.5, 18.2)]+[(1.62*math.cos(t), zl+1.62*math.sin(t)) for t in [lerp(-.2, pi/2, i/14) for i in range(15)]]; m = mirror(g); tp = lambda x, c: 22.75+.67*max(0, min(1, (18.3-c)/1.9))
    B.prism(m, 22.5, tp, 'grey'); B.tube(at_(m, tp), .05, 6, 'grey', closed=True); rail_(B, [(x*.97, c) for x, c in m if c > 17.0], 22.75, 1.0, .75); LAMPS.append((0, 22.75, zl)); B.lathe([(1.0, -.02), (1.0, .08), (0, .08)], 0, 22.75, zl, 'y', 32, 'grey'); [B.rod((s*1.3, 23.0, 17.9), (s*1.2, 24.9, 16.2), .03, 6, 'grey') for s in S2_]
    # her foretop: a wide round gallery with a flared lip, dark aerial panels let into its side, a low round house on it
    g = [(3.0, 7.6), (3.75, 8.4), (4.5, 11.4)]+[(5.3*math.cos(t), 13.0+5.3*math.sin(t)) for t in [lerp(-.14, pi/2, i/24) for i in range(25)]]; m = mirror(g); k = lambda v, e: [(a, v, b) for a, b in outset(m, e, True)]
    deck_(B, m, TB, .14); B.loft([[(x*.5, TB-.19, 13.05+(c-13.05)*.6) for x, c in m], k(TB-.16, 0)], 'grey', caps=False); B.loft([k(TB-.16, 0), k(TB+1.15, .03), k(TB+1.4, .24), k(TB+1.47, .24), k(TB+1.47, .1), k(TB+1.1, -.07), k(TB, -.07)], 'grey', caps=False)
    B.tube(k(TB+1.45, .25), .05, 6, 'dark', closed=True)
    for a in (.49, 1.43, -.49, -1.43):
        with B.at(T(5.34*math.sin(a), TB+.55, 13.0+5.34*math.cos(a)) @ RY(a)): B.cube(1.02, 1.0, .05, 0, 0, .0, 'dark'); [B.lathe([(.17, 0), (.15, .05), (0, .07)], e*.17, e*.17, .02, 'z', 16, 'grey') for e in (-1, 1)]; B.beam((-.14, -.14, .05), (.14, .14, .05), .05, .05, 'grey')
    B.lathe([(2.95, 0), (2.95, 1.95), (2.86, 2.15), (2.55, 2.27), (0, 2.3)], 0, TB, 13.4, 'y', 60, 'grey')
    for s in S2_:
        B.rod((s*5.1, TB+.2, 12.3), (s*10.6, TB+.2, 11.5), .05, 7, 'grey'); B.rod((s*4.0, TB+.1, 9.2), (s*9.4, TB-.15, 7.2), .045, 7, 'grey'); [B.lathe([(.26, 0), (.3, .3), (.3, .5), (.2, .68), (0, .72)], s*x, v, c, 'y', 18, 'grey') for x, v, c in ((2.2, TB+2.15, 12.2), (1.6, TB+2.15, 15.2))]
        B.box(1.3, 1.5, 1.6, s*3.1, TB+.75, 8.9, .08, 'grey') if False else None; [B.box(.7, .85, .8, s*x, TB+.45, c, .06, 'grey') for x, c in ((4.5, 14.6), (3.6, 16.3), (1.3, 17.5))]
    plate_(B, [(3.0, 7.4), (2.6, 7.2), (-2.6, 7.2), (-3.0, 7.4)], TB-.14, TB+1.5, th=.1); [B.box(1.0, 1.1, .9, x, TB+1.95, 8.2, .06, 'grey') for x in (-1.6, 1.6)]
    q = [(1.5, 7.3), (1.1, 5.0), (-1.1, 5.0), (-1.5, 7.3)]; deck_(B, q, TB-.35, .09); rail_(B, q, TB-.35, 1.0, .9); [B.side([(7.3, TB-.45), (5.1, TB-.45), (7.3, TB-1.5), (9.6, TB-1.9), (9.6, TB-.45)], .07, x, mat='grey') for x in (-.9, .9)]
    # her main director: a neck, the finder's arms, a tall plain box under a flared lip, the radar's mattresses on its face
    z = 12.6; b = [(1.6, z-1.75), (1.72, z-1.6), (1.72, z+1.5), (1.58, z+1.7)]; bx = lambda v, e=0, k=1: [(x*k, v, c) for x, c in outset(mirror(b), e, True)]
    B.lathe([(1.4, 0), (1.4, .3), (1.46, .32), (1.46, .5)], 0, TB+2.25, z, 'y', 48, 'grey'); B.loft([[(x*.84, 28.3, z+(c-z)*.84) for x, c in mirror(b)], [(x*.86, 28.6, z+(c-z)*.86) for x, c in mirror(b)], [(x*.86, 30.55, z+(c-z)*.86) for x, c in mirror(b)]], 'grey', caps=True)
    B.loft([bx(30.5), bx(33.7), bx(33.86, .22), bx(33.98, .22)], 'grey', caps=True); B.tube(bx(33.92, .22), .05, 6, 'grey', closed=True); B.tube(bx(32.4, .0), .025, 5, 'grey', closed=True); finder(B, 0, 29.95, z+.3, 5.6, .29, (1.05, 1.0, 1.1), 1.75)
    for s in S2_: B.port(s*1.72, 32.1, z+.2, 'x+' if s > 0 else 'x-', .2); B.box(.45, 2.9, .5, s*1.3, 32.1, z-1.9, .05, 'grey'); [B.beam((s*1.1, v, z+1.6), (s*1.1, v, z+2.1), .1, .12, 'grey') for v in (32.2, 33.5)]; [B.lathe([(.07, 0), (.07, .3), (.28, .34), (.28, .42), (0, .42)], s*.9, 33.98, z+e, 'y', 14, 'grey') for e in (.9,)]
    grid(B, 0, 32.83, z+2.12, 3.9, 1.98, 4, 1); grid(B, 0, 31.25, z+1.9, 3.1, .75, 4, 1); q = [(1.6, z+1.3), (1.6, z+2.3), (-1.6, z+2.3), (-1.6, z+1.3)]; deck_(B, q, 29.75, .08); rail_(B, q, 29.75, 1.0, .7)
    # abaft her trunk: the round-backed trunk of her uptakes' casing, two small stages, and the pole foremast on a bracket
    q = [(1.55, 9.9), (1.55, 7.7)]; B.loft([[(x, v, c) for x, c in mirror([(.9, lerp(7.1, 8.2, k)), (1.5, lerp(7.5, 8.6, k)), (1.55, 10.2)])] for v, k in ((D3, 0), (17.2, 0), (17.9, .25), (18.35, .6), (18.55, 1))], 'grey', caps=True)
    for v, z1, w in ((18.85, 5.7, 1.25), (16.3, 6.9, 2.7)): q = [(w, 9.9), (w, z1+.6), (w-.5, z1), (-w+.5, z1), (-w, z1+.6), (-w, 9.9)]; deck_(B, q, v, .11); rail_(B, q, v, 1.0, .9)
    B.lathe([(.75, 0), (.75, .5), (.5, .95), (0, 1.1)], .0, 18.85, 8.4, 'y', 24, 'grey'); ladder(B, .6, D3+.3, 16.2, 7.1, 'z-')
    z = 6.35; B.lathe([(.3, 18.1), (.3, 18.5), (.27, 18.6), (.19, 35.0), (.19, 35.1), (0, 35.1)], 0, 0, z, 'y', 18, 'grey'); B.lathe([(.09, 35.0), (.05, 39.0), (0, 39.0)], 0, 0, z, 'y', 10, 'grey'); B.tube([(-2.4, 35.05, z), (2.4, 35.05, z)], .07, 8, 'grey'); B.tube([(-1.1, 36.5, z), (1.1, 36.5, z)], .045, 7, 'grey')
def spot(hw, hl, z, sq, q):
    "a place on the trunk's side: q from -1 aft to 1 forward; x, z and the way it faces"
    o = [(x, c) for x, c in oval_(hw, hl, z, sq, 240) if x >= 0]; i = min(range(len(o)), key=lambda j: abs(o[j][1]-z-q*hl)); a, b = o[max(0, i-1)], o[min(len(o)-1, i+1)]; d = (b[0]-a[0], b[1]-a[1]); w = math.atan2(d[1], -d[0]); n = (math.sin(w), math.cos(w)); w += pi if n[0]*o[i][0]+n[1]*(o[i][1]-z) < 0 else 0; return o[i][0]+.01*math.sin(w), o[i][1]+.01*math.cos(w), w
def grid(p, x, y, z, w, h, nx, ny, way=0):
    "a radar mattress: a flat dark plate in squares, in its frame"
    with p.at(T(x, y, z) @ RY(way)):
        p.cube(w, h, .1, 0, 0, 0, 'dark'); [p.beam((lerp(-w/2, w/2, i/nx), -h/2, .07), (lerp(-w/2, w/2, i/nx), h/2, .07), .045, .06, 'grey') for i in range(nx+1)]; [p.beam((-w/2, lerp(-h/2, h/2, i/ny), .07), (w/2, lerp(-h/2, h/2, i/ny), .07), .045, .06, 'grey') for i in range(ny+1)]


# ---- her funnel -----------------------------------------------------------------------------------------------------------------------------
FW, FH = 2.55, 4.65
def funnel(out):
    U = P('Funnel'); out.append(U); U.crease = 32; z = ZF
    h = [(4.2, D1+.02+2.2), (4.2, 3.9)]; o = [(3.55, -9.9), (3.9, -9.2), (3.9, 2.4), (3.2, 4.2), (0, 4.3)]; body(U, mirror(o), D1-.01, 10.4); deck_(U, mirror(o), 10.45, .1); scut(U, (3.9, -9.2), (3.9, 2.4), 9.0, (.12, .3, .5, .7, .88)); doors(U, (3.9, -9.2), (3.9, 2.4), D1+.1, (.4,), .74, 1.7)
    rows = [(10.4, FW+.95, FH+1.6, 1.6), (11.4, FW+.6, FH+1.1, 1.1), (12.6, FW+.28, FH+.55, .55), (13.9, FW+.08, FH+.13, .13), (15.0, FW, FH, 0), (20.5, FW, FH, 0)]; stack(U, rows, z, n=72, caps=False); [hoop(U, FW+.02, FH+.02, z, v, .04) for v in (15.0, 16.6, 19.2)]
    # the lip round its head with the short vents standing on it, and the cap inside that, cut off on a slant
    stack(U, [(20.3, FW, FH, 0), (20.5, FW+.45, FH+.5, 0), (20.62, FW+.5, FH+.55, 0), (20.72, FW+.5, FH+.55, 0), (20.74, FW-.5, FH-.6, 0)], z, n=72, caps=False); hoop(U, FW+.47, FH+.52, z, 20.68, .05); rail_(U, oval_(FW+.42, FH+.46, z, n=48), 20.7, .62, 1.0, True)
    for k in range(30):
        t = 2*pi*(k+.5)/30
        if k % 5 != 2: U.lathe([(.15, 0), (.15, .58), (0, .6)], (FW+.14)*math.sin(t), 20.7, z+(FH+.16)*math.cos(t), 'y', 12, 'dark')
    cw, ch = FW-.22, FH-.52; top = lambda c: lerp(21.45, 23.45, (c-(z-ch))/(2*ch)); q = oval_(cw, ch, z, n=72); i_ = oval_(cw-.12, ch-.12, z, n=72)
    U.loft([at_(q, 20.7), [(x, top(c), c) for x, c in q], [(x, top(c), c) for x, c in i_], at_(i_, 19.2)], 'dark', caps=False); U.tube([(x, top(c), c) for x, c in q], .07, 7, 'dark', closed=True); U.add(at_(i_, 19.2), [tuple(range(len(i_)))], 'black')
    for e in (-.62, -.2, .2, .62): c = z+e*ch; w = cw*math.sqrt(1-e*e); U.beam((-w, top(c)-.12, c), (w, top(c)-.12, c), .09, .12, 'dark')
    U.beam((0, top(z-ch)-.12, z-ch+.05), (0, top(z+ch)-.12, z+ch-.05), .09, .12, 'dark')
    # the platform round it: a narrow walk, a round for a lamp out at each side, the fourfold 2 cm's on a tongue aft
    g = oval_(FW+1.05, FH+.95, z, n=72); g = [(x, c) for x, c in g if x >= 0]; g = sorted(g, key=lambda a: a[1]); hull_ = []
    for x, c in [(lerp(0, 1, 0), 0)][:0]+[(None, lerp(-14.3, .6, i/120)) for i in range(121)]:
        d = (c-z)/(FH+.95); a = (FW+1.05)*math.sqrt(1-d*d) if abs(d) < 1 else 0; d = c+5.0; a = max(a, 4.7+math.sqrt(1.75**2-d*d)) if abs(d) < 1.75 else a; d = abs(c+5.0); a = max(a, 4.7+1.2-(d-1.75)*1.3) if 1.75 <= d < 3.2 and a < 5.9 else a; a = max(a, 2.35 if c > -13.6 else 2.35-(-13.6-c)*1.1) if c < -7.5 else a; hull_.append((a, c))
    m = mirror([(x, c) for x, c in hull_ if x > .02]); deck_(U, m, FL, .18); U.loft([[(x*.72, FL-.75, z+(c-z)*.74 if c > -9.9 else lerp(-9.0, -9.6, (-9.9-c)/4.4)) for x, c in m], at_(m, FL-.16)], 'grey', caps=False); r = [(x-.09, c) for x, c in hull_[3:-1]]; [rail_(U, side(r, s), FL, 1.05, 1.0) for s in S2_]; rail_(U, [(hull_[3][0]-.09, hull_[3][1]), (-hull_[3][0]+.09, hull_[3][1])], FL, 1.05, 1.0)
    for s in S2_:
        LAMPS.append((s*4.75, FL, -5.0)); U.lathe([(.95, -.02), (.95, .1), (0, .1)], s*4.75, FL, -5.0, 'y', 30, 'grey'); ladder(U, s*(FW+.0), 11.5, FL-.2, -3.2, 'x+' if s > 0 else 'x-'); U.tube([(s*(FW+.14), 13.0, -5.4), (s*(FW+.14), FL-.2, -5.4)], .07, 8, 'grey'); U.tube([(s*2.0, FL-1.0, -13.9), (s*1.9, FL-1.15, -13.0), (s*1.7, FL-.9, -9.4)], .07, 8, 'grey')
        for c in (-1.4, -7.4): x, cc, w_ = spot(FW, FH, z, 0, (c-z)/FH); U.push(T(s*x, 18.6, cc) @ RY(s*w_)); U.port(0, 0, 0, 'z+', .13); U.pop()
        # the derrick's jib laid up against the platform: a flat-sided box boom with its hoops
        a, b = Vector((s*5.5, 12.95, 5.9)), Vector((s*6.3, FL+1.0, -3.0)); U.lathe([(.5, D3), (.5, D3+.15), (.34, D3+.2), (.34, D3+.9), (0, D3+.95)], a.x, 0, a.z, 'y', 22, 'grey'); boom(U, [a, a+(b-a)*.5, b], (.26, .42, .2), .34)
        U.lathe([(.35, -.06), (.35, .06), (0, .06)], b.x, b.y-.1, b.z, 'x', 20, 'grey')
    # the round-topped trunk at its back, down to the hangar's roof
    U.loft([[(x, v, c) for x, c in mirror([(1.6, lerp(-11.45, -9.9, k)), (2.0, lerp(-10.9, -9.7, k)), (2.0, -8.9)])] for v, k in ((D1+2.5, 0), (14.4, 0), (15.3, .12), (16.0, .4), (16.35, .75), (16.45, 1))], 'grey', caps=True); U.lathe([(.2, 0), (.2, .5), (.3, .55), (0, .7)], 0, 16.3, -10.0, 'y', 14, 'grey')
def boom(p, pts, hs, w, every=1.5):
    "a box jib: two plated cheeks with lightening gaps, so deep at its heel, middle and head"
    n = len(pts)-1; L_ = [(pts[0]-pts[0]).length]; R = []
    for i in range(n+1):
        a, b = pts[max(0, i-1)], pts[min(n, i+1)]; d = (b-a).normalized(); rt = d.cross(Vector((0, 1, 0))).normalized(); up = rt.cross(d).normalized(); R.append((pts[i], rt, up, hs[i]))
    for e in (-1, 1): p.loft([[tuple(c+rt*(e*w/2+q*.045)+up*(v*h)) for q, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for c, rt, up, h in R], 'grey', caps=True)
    for (a, rt, up, h), (b, _, _, k) in zip(R, R[1:]):
        m = max(1, int((b-a).length/every))
        for j in range(m+1): t = j/m; c = a+(b-a)*t; v = lerp(h, k, t)*.92; p.beam(tuple(c-rt*w/2+up*v), tuple(c+rt*w/2+up*v), .28, .05, 'grey'); p.beam(tuple(c-rt*w/2-up*v), tuple(c+rt*w/2-up*v), .28, .05, 'grey')


# ---- her directors and boats amidships, her big cranes -----------------------------------------------------------------------------------------
def boats(out):
    A = P('Boats'); out.append(A); A.crease = 32
    for s in S2_:
        dome(A, s*6.0, D1, 16.35, 11.9); dome(A, s*7.45, D1, 12.35, -8.35)
        x, z = s*7.0, -.3; launch(A, x, 10.5, z, 11.8, 3.0, 2.0); [A.side([(z+e-.14, 9.9), (z+e+.14, 9.9), (z+e+.1, 11.1), (z+e-.1, 11.1)], 2.6, x, mat='grey') for e in (-3.1, 3.1)]
        for e in (-3.1, 3.1): A.beam((x-1.4, 9.85, z+e), (x+1.4, 9.85, z+e), .22, .24, 'grey'); [A.rod((x+q, D1, z+e), (x+q, 9.8, z+e), .09, 10, 'grey') for q in (-1.15, 1.15)]; A.rod((x-1.1, D1+.1, z+e), (x+1.1, 9.7, z+e), .04, 6, 'grey')
        # two pulling boats, one over the other, on a bracket off the hangar's side
        A.whaleboat(s*6.9, 10.95, -21.3, 8.2, 2.15, 1.0, yaw=0, cover=False, gripes=(-2.4, 2.4), mat='grey'); A.whaleboat(s*6.7, 12.15, -21.6, 6.2, 1.8, .8, yaw=0, cover=False, mat='grey'); [(A.beam((s*5.2, 10.85, -21.3+e), (s*7.9, 10.85, -21.3+e), .14, .2, 'grey'), A.rod((s*5.2, 9.4, -21.3+e), (s*7.5, 10.75, -21.3+e), .07, 7, 'grey')) for e in (-2.5, 2.5)]
        A.whaleboat(s*6.7, 11.0, -14.4, 5.4, 1.75, .8, yaw=0, cover=False, mat='grey'); [A.beam((s*5.2, 10.9, -14.4+e), (s*7.5, 10.9, -14.4+e), .12, .16, 'grey') for e in (-1.5, 1.5)]
        # reels and boxes about the funnel's foot
        A.box(1.4, 1.2, 1.4, s*5.3, D1+.65, -11.6, .06, 'grey'); A.box(1.0, .9, 1.6, s*5.2, D1+.5, 3.2, .06, 'grey'); A.lathe([(.42, -.4), (.42, .4), (0, .4)], s*5.9, D1+.7, 5.0, 'x', 20, 'grey')
def launch(p, x, y, z, L_, W_, H_):
    "one of her big boats: a full round-sterned hull in pale grey, red decks, the cockpit's rails and the cuddy's low roof"
    n, m = 20, 7
    def at(t, u): k = max(0, t); j = max(0, -t); return W_/2*(1-.97*k**2.6)*(1-.34*j**3)*(math.sin(pi/2*min(1, 1.08*u))**.62 if u else .05), lerp(.5*k**4, H_*(1+.2*k*k), u), t*L_/2-.07*L_*(1-u)*k**3
    with p.at(T(x, y, z)):
        R = [[at(-1+2*i/n, j/m) for j in range(m+1)] for i in range(n+1)]; w = m+1
        for s in S2_: p.add([(s*a, b, c) for r in R for a, b, c in r], [((i*w+j, i*w+j+1, (i+1)*w+j+1, (i+1)*w+j) if s > 0 else (i*w+j, (i+1)*w+j, (i+1)*w+j+1, i*w+j+1)) for i in range(n) for j in range(m)], 'white'); p.tube([(s*r[-1][0], r[-1][1], r[-1][2]) for r in R], .07, 7, 'grey'); p.tube([(s*(r[-2][0]+.01), r[-2][1], r[-2][2]) for r in R], .035, 5, 'grey')
        p.add(list(R[0])+[(-a, b, c) for a, b, c in R[0]], [(j+1, j, w+j, w+j+1) for j in range(m)], 'white'); p.add([(s*r[-1][0], r[-1][1]-.04, r[-1][2]) for r in R for s in S2_], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(n)], 'red')
        o = lambda a, b, k: mirror([(at(a, 1)[0]*k, a*L_/2), (at(b, 1)[0]*k, b*L_/2)]); p.prism(o(.12, .5, .72), H_*.95, H_+.62, 'red'); p.prism(o(-.12, .12, .66), H_*.95, H_+1.05, 'red', top=False); p.prism([(a*1.06, b) for a, b in o(-.13, .13, .66)], H_+1.05, H_+1.13, 'red'); p.prism(o(-.72, -.2, .68), H_*.9, H_+.05, 'red')
        for e in (-.5, 0, .5): p.cube(.44, .4, .03, e*1.3, H_+.75, .12*L_/2+.02, 'glass')
        for t in (-.25, -.4, -.55, -.7): a = at(t, 1); q = a[0]*.86; p.tube([(-q, a[1], a[2]), (-q*.94, a[1]+.75, a[2]), (-q*.5, a[1]+1.02, a[2]), (q*.5, a[1]+1.02, a[2]), (q*.94, a[1]+.75, a[2]), (q, a[1], a[2])], .025, 5, 'rail')
        for s in S2_: p.tube([(s*at(t, 1)[0]*.9, at(t, 1)[1]+.5, at(t, 1)[2]) for t in (.3, .5, .7, .86)], .022, 5, 'rail'); [p.rod((s*at(t, 1)[0]*.9, at(t, 1)[1], at(t, 1)[2]), (s*at(t, 1)[0]*.9, at(t, 1)[1]+.5, at(t, 1)[2]), .022, 5, 'rail') for t in (.3, .5, .7, .86)]
def cranes(out):
    C = P('Cranes'); out.append(C); C.crease = 30; on = MD
    for s in S2_:
        x, z = 11.3, -28.3; y = on(x, z); C.box(2.6, .3, 3.0, s*x, y+.15, z, .05, 'grey'); C.lathe([(.8, .3), (.8, .55), (.55, .7), (.5, 1.5), (0, 1.5)], s*x, y, z, 'y', 30, 'grey'); [C.lathe([(.5, -.3), (.5, -.25), (.34, -.24), (.34, .24), (.5, .25), (.5, .3), (0, .3)], s*(x+q), y+.95, z-.5, 'x', 24, 'grey') for q in (-.95, .95)]
        t = Vector((s*(x-.5), 10.55, z-.9)); [C.beam((s*(x+a), y+.3, z+b), tuple(t+Vector((s*a*.12, 0, b*.12))), .16, .16, 'grey') for a, b in ((-1.05, -1.1), (1.05, -1.1), (-.85, 1.0), (.85, 1.0))]; C.lathe([(0, -.42), (.3, -.3), (.42, 0), (.3, .3), (0, .42)], t.x, t.y+.2, t.z, 'y', 22, 'grey'); [C.beam(tuple(Vector((s*(x+a), lerp(y+.3, 10.5, k), z+b*(1-k)))), tuple(Vector((s*(x-a*.2), lerp(y+.3, 10.5, k), z-b*(1-k)))), .07, .07, 'grey') for a, b, k in ((-.5, 1.0, .45),)]
        boom(C, [Vector((s*(x-.1), y+1.5, z+.3)), Vector((s*10.0, 9.9, -22.0)), Vector((s*8.95, 12.55, -14.9)), Vector((s*8.6, 12.95, -13.2)), Vector((s*8.2, 12.5, -11.3))], (.5, .62, .55, .44, .2), .62, 2.0); C.lathe([(.4, -.1), (.4, .1), (0, .1)], s*8.2, 12.35, -11.1, 'x', 20, 'grey'); C.tube([tuple(t), (s*8.95, 13.15, -14.9)], .03, 5, 'rail')


# ---- her hangar, its catapult's seat and the floats along its roof --------------------------------------------------------------------------------
HG = 5.15
def hangar(out, V):
    "V: where the fourfold 2 cm beside it stand"; V = V[:3]
    A = P('Hangar'); out.append(A); A.crease = 26; o = [(4.6, -37.9), (HG, -37.3), (HG, -12.2), (4.6, -11.6)]; body(A, mirror(o), D1-.01, HR, lid=False); hh = lambda x: HR+(HT-HR)*(1-min(1, max(0, (abs(x)-3.6)/(HG-3.6)))**1.3)
    xs = [HG, 4.9, 4.5, 4.05, 3.6]; xs = xs+[0]+[-x for x in xs[::-1]]; A.loft([[(x*(1-.1*e), HR, c)]*1+[(q*(1-.1*e), hh(q), c) for q in xs]+[(-x*(1-.1*e), HR, c)] for c, e, x in ((-37.9, 1, HG), (-37.3, 0, HG), (-12.2, 0, HG), (-11.6, 1, HG))], 'grey', caps=True)
    A.tube(at_(mirror([(x+.05, c) for x, c in o]), HR+.0), .09, 7, 'grey', closed=True)
    for s in S2_:
        X = 'x+' if s > 0 else 'x-'
        for i in range(6): raft(A, T(s*(HG+.22), HR+.62, -12.55-2.86*i) @ RZ(s*-pi/2+s*.06), 1.5, 2.6); [A.beam((s*HG, HR-.05, -12.55-2.86*i+e), (s*(HG+.42), HR-.12, -12.55-2.86*i+e), .08, .1, 'grey') for e in (-.8, .8)]
        scut(A, (HG, -37.3), (HG, -12.2), 11.5, (.2, .44, .66, .86)) if s > 0 else None; scut(A, (HG, -37.3), (HG, -12.2), 9.9, (.16, .36, .48, .58)) if s > 0 else None
        # the recessed door near its after end, under a rounded head
        q = [(-34.6+a, b) for a, b in [(1.15, D1+.1), (1.15, D1+3.4)]+[(.35+.8*math.cos(t), D1+3.4+.8*math.sin(t)) for t in [pi/2*k/6 for k in range(7)]]+[(-.9, D1+4.2), (-1.15, D1+3.9), (-1.15, D1+.1)]]; A.side(q if s > 0 else q, .22, s*(HG+.06), mat='grey'); A.side([(a*.93+-34.6*.07, D1+.1+(b-D1-.1)*.95) for a, b in q], .06, s*(HG+.19), mat='smooth')
        ladder(A, s*HG, D1+.3, HR, -32.4, X); rail_(A, [(s*(HG-.1), -29.6), (s*(HG-.1), -37.2), (s*4.6, -37.8), (s*.4, -37.8)], HR+.05, 1.0, 1.35)
        for c in (-16.5, -21.5): A.box(1.5, .5, 1.0, s*2.6, HT+.15, c, .12, 'grey')
        # the catapult officer's stand out at the side on struts, and the fourfold 2 cm's tub under it
        x, z, v = V; q = side([(HG, -26.6), (6.6, -26.6), (7.2, -27.4), (7.2, -29.3), (6.6, -30.1), (HG, -30.1)], s); deck_(A, q, 13.2, .12); plate_(A, side([(HG, -26.6), (6.6, -26.6), (7.2, -27.4), (7.2, -29.3), (6.6, -30.1), (HG, -30.1)], s), 13.1, 13.75); rail_(A, side([(HG, -26.65), (6.55, -26.65), (7.12, -27.4), (7.12, -29.3), (6.55, -30.05), (HG, -30.05)], s), 13.7, .65, 1.1)
        for c in (-27.1, -29.6): A.beam((s*6.7, D1, c), (s*6.7, 13.1, c), .22, .26, 'grey') if c > -28 else A.beam((s*8.2, D1, c-.9), (s*6.9, 13.1, c), .18, .22, 'grey')
        r = 2.15; A.lathe([(.55, D1), (.55, v-1.6), (1.1, v-.75), (r, v-.1), (r+.04, v-.02), (r, v), (0, v)], s*x, 0, z, 'y', 44, 'grey'); c = [(s*x+r*math.sin(t), z+r*math.cos(t)) for t in [s*lerp(-.5, 3.64, k/28) for k in range(29)]]; rail_(A, c, v, .95, .75); A.tube(at_(c, v+.95), .05, 7, 'grey'); A.wall(c, v, v+.34, .04)
    # her doors aft, and the turntable on the roof; the girder on it trains, and is the game's own
    A.cube(6.4, 4.1, .12, 0, D1+2.1, -37.92, 'grey'); [A.cube(.08, 4.0, .06, -3.2+.8*i, D1+2.1, -38.0, 'grey') for i in range(9)]
    z = -28.5; A.lathe([(2.05, HT-.1), (2.05, HT+.14), (1.85, HT+.24), (1.6, HT+.5), (1.55, 14.2), (1.7, 14.32), (0, 14.32)], 0, 0, z, 'y', 48, 'grey')


# ---- her mainmast, tripod ------------------------------------------------------------------------------------------------------------------------
def mainmast(out):
    N = P('Mainmast'); out.append(N); N.crease = 30; z = ZM; N.lathe([(.7, D1), (.7, D1+.1), (.5, D1+.2), (.47, D1+.5), (.44, 17.0), (.36, 26.3), (.25, 26.5), (.2, 37.0), (.12, 44.5), (.05, 49.9), (0, 49.9)], 0, 0, z, 'y', 24, 'grey'); ladder(N, 0, D1+.6, 36.0, z-.34, 'z-')
    for s in S2_: a, b = Vector((s*4.15, D1, -34.3)), Vector((s*.3, 25.9, z+.45)); N.tube([a, b], .26, 16, 'grey'); N.lathe([(.5, 0), (.5, .08), (.33, .16), (.3, .45)], a.x, D1, a.z, 'y', 22, 'grey')
    N.lathe([(.55, 25.2), (.62, 25.3), (.62, 26.0), (.5, 26.1)], 0, 0, z+.12, 'y', 24, 'grey')
    # the lamps' stage: a broad bulwarked platform, open-railed at its sides, a lamp out on each wing
    o = [(0, -35.8), (2.9, -35.9), (4.1, -36.8), (4.3, -37.6), (4.2, -40.6), (3.1, -42.0), (1.3, -42.6), (0, -42.6)]; m = [(-x, c) for x, c in o[1:-1][::-1]]+o[:1]+o[1:-1]+o[-1:]; deck_(N, m, MA, .18); w = lambda a: plate_(N, a, MA-.14, MA+1.55, th=.09)
    w([(-4.25, -38.6), (-4.3, -37.6), (-4.1, -36.8), (-2.9, -35.9), (2.9, -35.9), (4.1, -36.8), (4.3, -37.6), (4.25, -38.6)][::-1]); w([(3.1, -42.0), (1.3, -42.6), (-1.3, -42.6), (-3.1, -42.0)][::-1])
    for s in S2_:
        rail_(N, [(s*4.22, -38.6), (s*4.15, -40.6), (s*3.1, -41.95)], MA, 1.5, .95); LAMPS.append((s*2.75, MA, -39.3)); N.lathe([(.95, -.02), (.95, .1), (0, .1)], s*2.75, MA, -39.3, 'y', 30, 'grey'); [N.side([(z+e*.5, MA-2.4), (z+e*.5+.06, MA-2.4), (z+e*2.6, MA-.18), (z+e*.5, MA-.18)][::1 if e > 0 else -1], .08, s*.35, mat='grey') for e in (-1, 1)]; N.rod((s*.35, MA-2.6, z), (s*3.6, MA-.18, -38.6), .1, 9, 'grey'); N.rod((s*.35, MA-2.6, z), (s*2.4, MA-.18, -41.4), .08, 8, 'grey')
    q = [(1.3, -41.6), (1.3, -39.9), (-1.3, -39.9), (-1.3, -41.6)]; deck_(N, q, MA-2.1, .08, 'dark'); rail_(N, q, MA-2.1, 1.0, .8, True)
    # the nest, railed all round, and the small stage over it with its aerials
    o = [(0, -41.0), (1.3, -40.9), (2.1, -40.0), (2.1, -37.6), (1.4, -36.8), (0, -36.7)]; m = o+[(-x, c) for x, c in o[1:-1][::-1]]; m = mirror(o[1:-1]+[]) if False else m; deck_(N, m, MB_, .12); rail_(N, m, MB_, 1.25, .95, True); N.loft([[(x*.2, MB_-.75, z+(c-z)*.2) for x, c in m], [(x*.9, MB_-.1, z+(c-z)*.9) for x, c in m]], 'grey', caps=False)
    q = [(1.0, -40.8), (1.0, -39.0), (-1.0, -39.0), (-1.0, -40.8)]; deck_(N, q, 23.3, .1); rail_(N, q, 23.3, 1.0, .8, True); [N.side([(z-.3, 22.5), (z-.3, 23.2), (-40.7, 23.2)], .06, s*.5, mat='grey') for s in S2_]; N.lathe([(.1, 0), (.1, 1.4), (0, 1.4)], 0, 23.3, -40.2, 'y', 10, 'grey'); N.box(.75, .75, .4, 0, 25.0, -40.2, .04, 'grey'); N.ring(.62, .05, 0, 24.2, -41.35, 'z', 28, 7, 'grey'); [N.beam((-.6*math.cos(t), 24.2-.6*math.sin(t), -41.35), (.6*math.cos(t), 24.2+.6*math.sin(t), -41.35), .05, .05, 'grey') for t in (0, pi/3, 2*pi/3)]
    # her long yard with the wire bar slung under it
    v = 36.6; y_ = z-.25; N.tube([(-8.1, v+.12, y_), (0, v, y_), (8.1, v+.12, y_)], .085, 8, 'grey'); [(N.tube([(s*8.0, v, y_), (s*7.4, v-.55, y_), (s*.6, v-.55, y_)], .025, 5, 'rail'), [N.rod((s*x, v, y_), (s*x, v-.55, y_), .02, 4, 'rail') for x in (1.6, 2.8, 4.0, 5.2, 6.4)], N.rod((s*5.9, v, y_), (s*5.9, v+.75, y_), .03, 6, 'grey'), [N.beam((s*5.9-.35, v+e, y_), (s*5.9+.35, v+e, y_), .05, .05, 'grey') for e in (.55, .78)]) for s in S2_]
    N.tube([(0, v, y_), (0, v+.1, y_-3.6)], .06, 7, 'grey'); N.lathe([(.34, v-.15), (.34, v+.15), (.2, v+.2)], 0, 0, z, 'y', 18, 'grey')


# ---- her after house and the director on it ---------------------------------------------------------------------------------------------------------
def after_house(out):
    A = P('After_House'); out.append(A); A.crease = 26; o = [(1.5, -51.5), (3.9, -49.6), (4.5, -47.6), (4.5, -42.0), (2.6, -39.4), (2.5, -38.9)]; body(A, mirror(o), D1-.01, L2-.1, lid=False); d = [(1.7, -51.9), (4.3, -49.9), (5.05, -47.7), (5.05, -41.9), (3.3, -39.2), (3.2, -38.3)]; deck_(A, mirror(d), L2, .16, 'wood')
    b = lambda a: [(x, c) for x, c in a]; q = [(2.2, -38.3)]+d[::-1]; q = q+[(-x, c) for x, c in q[::-1]]; plate_(A, q, L2-.16, L2+1.0, th=.09); k = lambda e, v: [(x, v, c) for x, c in outset(mirror(d), e, True)]; A.loft([[(x*.9, L2-.55, -45+(c+45)*.93) for x, c in mirror(d)], k(.0, L2-.15)], 'grey', caps=False)
    scut(A, (4.5, -47.6), (4.5, -42.0), D1+1.35, (.5,)); doors(A, (4.5, -42.0), (2.6, -39.4), D1+.1, (.5,), .72, 1.7)
    for s in S2_:
        x, c, w_ = wallspot((3.9, -49.6), (4.5, -47.6), .5); A.push(T(s*x, D1+1.05, c) @ RY(s*w_)); [(A.cube(1.7, .16, .12, 0, v, .06, 'grey')) for v in (-.55, -.25, .05, .35)]; A.pop(); x, c, w_ = wallspot((1.5, -51.5), (3.9, -49.6), .55); A.push(T(s*x, D1+1.05, c) @ RY(s*w_)); [(A.cube(1.9, .16, .12, 0, v, .06, 'grey')) for v in (-.55, -.25, .05, .35)]; A.pop()
        A.box(.7, .7, .9, s*4.3, L2+.38, -45.4, .06, 'grey'); A.box(.7, .8, .8, s*3.2, L2+.42, -50.2, .06, 'grey'); A.lathe([(.95, -.02), (.95, .07), (0, .07)], s*2.75, L2, -41.3, 'y', 32, 'grey'); A.lathe([(.42, D1), (.42, L2-.1)], s*5.0, 0, -43.4, 'y', 20, 'grey'); whip(A, s*.35, L2, -52.0, 4.3, 1.9) if s > 0 else None
        plate_(A, side([(6.5, -47.2), (3.9+2.6, -43.0), (5.2, -42.4)], s), D1, D1+1.05, th=.08) if False else None
    # the after conning tower, round, with an eased roof; on it the director's two drums, finder and mattress
    c = [(2.55*math.sin(t), -46.6+3.25*math.cos(t)) for t in [lerp(pi-.05, .05, i/22) for i in range(23)]]; m = mirror(c); r = lambda v, f: [(x*f, v, -46.6+(q+46.6)*f) for x, q in m]; A.loft([r(L2, 1), r(L2+1.05, 1), r(L2+1.3, .97), r(L2+1.5, .88), r(L2+1.58, .6)], 'grey', caps=True); A.tube(r(L2+1.05, 1.0), .05, 6, 'grey', closed=True)
    [(A.push(T(2.56*math.sin(t), L2+.85, -46.6+3.26*math.cos(t)) @ RY(t)), A.cube(.6, .14, .05, 0, 0, .02, 'black'), A.pop()) for t in (2.3, 2.75, -2.3, -2.75, 1.5, -1.5)]
    z = -45.2; A.lathe([(1.72, 0), (1.72, .1), (1.6, .14), (1.6, 2.72), (1.64, 2.76), (1.64, 2.86), (1.55, 2.9), (1.55, 5.25), (1.45, 5.34), (0, 5.4)], 0, L2+1.5, z, 'y', 56, 'grey'); finder(A, 0, L2+3.1, z-.2, 4.5, .28, (1.1, 1.0, 1.1), 1.55); grid(A, 0, L2+5.55, z-2.25, 4.5, 2.15, 9, 5, pi); [A.beam((s*1.0, L2+v, z-1.0), (s*1.0, L2+v, z-2.2), .1, .12, 'grey') for s in S2_ for v in (4.9, 5.9)]
    r = [(1.45*math.sin(t), z+1.45*math.cos(t)) for t in [2*pi*i/22 for i in range(22)]]; rail_(A, r, L2+6.85, .8, .9, True); [A.beam((-.45, L2+6.9+a, z-1.3), (.45, L2+6.9+b, z-1.3), .05, .05, 'grey') for a, b in ((.5, 1.7), (1.7, .5), (.3, .3), (1.9, 1.9))]; [A.beam((e, L2+6.85, z-1.3), (e, L2+8.8, z-1.3), .06, .06, 'grey') for e in (-.45, .45)]


# ---- what stands on her weather deck beside them -------------------------------------------------------------------------------------------------------
def deckgear(out):
    F = P('Deck_Gear'); out.append(F); F.crease = 30; on = MD
    for s in S2_:
        # the swan-necked air trunk up Bruno's barbette
        a = [Vector((s*5.55, v, c)) for v, c in ((5.2, 46.0), (6.6, 46.0), (7.35, 45.8), (7.95, 45.3), (8.35, 44.6), (8.55, 43.7), (8.6, 42.6), (8.6, 40.2))]; R = []
        for i, c in enumerate(a): d = (a[min(len(a)-1, i+1)]-a[max(0, i-1)]).normalized(); up = Vector((0, -d.z, d.y)) if False else d.cross(Vector((1, 0, 0))).normalized(); R.append([tuple(c+Vector((q*.55, 0, 0))+up*(e*.62)) for q, e in ((-.8, -1), (.8, -1), (1, -.8), (1, .8), (.8, 1), (-.8, 1), (-1, .8), (-1, -.8))])
        F.loft(R, 'grey', caps=True); F.cube(.85, .95, .04, s*5.55, 8.6, 40.19, 'black')
        # the long locker at her deck's edge abreast the after 15 cm, a rail along its top
        x, z = 12.9, -35.5; y = on(x, z); F.box(1.0, 1.3, 7.7, s*x, y+.66, z, .05, 'grey'); [(F.tube([(s*(x+e), y+1.5, z-3.7), (s*(x+e), y+1.5, z+3.7)], .025, 5, 'rail'), [F.rod((s*(x+e), y+1.3, z+c), (s*(x+e), y+1.5, z+c), .022, 5, 'rail') for c in (-3.7, -1.85, 0, 1.85, 3.7)]) for e in (-.42, .42)]
        for x, z, w, h, l in ((11.0, 21.0, 2.0, 1.35, 1.5), (9.6, 23.3, 1.2, 1.3, 1.2), (8.5, -42.6, .8, .8, 1.6), (8.5, -48.4, .9, .8, 1.5), (8.1, 30.9, 1.0, 1.0, 1.5)): y = on(x, z); F.box(w, h, l, s*x, y+h/2, z, .06, 'grey')
        x, z = 11.0, 21.0; y = on(x, z)+1.35; [F.lathe([(.3, 0), (.3, .25), (.42, .28), (.42, .55), (0, .58)], s*(x+e), y, z, 'y', 20, 'grey') for e in (-.5, .5)]
        for z in (52.0, 20.0, -53.0, -78.0): ringbuoy(F, s*(min(13.9, 13.9)), on(13, z)+.55, z, 'x') if False else None
