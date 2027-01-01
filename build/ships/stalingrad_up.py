"""Steel Currents: Naval Battles. The Stalingrad's upperworks, traced off the owner's three pictures of her (1 Jan 2027): a camera was solved for each and the
heights and places below were read through them. A long flat-plated house in low steps; the round bridge tower with its raked glazed gallery and ribbed bulwarks;
the two great slab-sided directors on pillars and the ball-shaped ones about her; two flat-sided funnels under black raked caps; the pole foremast and the
three-legged main mast with the big mesh scanner; the forties' tiers on their strips of bulwark. Outlines run from aft up her port side. Metres."""
from conde_up import *
from stalingrad_guns import raft_

L1, ZP, L2, D1, D2, FD, A3, A4 = 8.6, 10.6, 11.95, 13.5, 15.4, 14.1, 12.2, 10.3         # her decks over one another: low wings, the forties' strips, the stage, before, the bridge's foot, the funnels', aft
LAMPS = []
MD = None                                                                                # her weather deck's height, handed over by stalingrad.py
inv = lambda q: q[::-1]


def tier(p, o, y0, y1, top='deck', every=0, foot=True, rim=True, seams_=(), mirror_=True):
    "one step of her house: flat plate with its laps and stiffeners, a steel deck on it with a low waterway"
    q = mirror(o) if mirror_ else o; p.prism(q, (lambda x, z: y0(x, z)-.12) if callable(y0) else y0-.03, y1-.02, 'grey', top=False, bottom=False); p.prism(q, y1-.14, y1, top, bottom=False)
    if rim: p.tube([(x, y1-.02, z) for x, z in outset(q, .025, True)], .05, 6, 'grey', closed=True)
    lo = y1-2 if callable(y0) else y0
    for v in seams_: p.tube([(x, v, z) for x, z in outset(q, .006, True)], .02, 4, 'grey', closed=True)
    for a, b in zip(q, q[1:]+q[:1]) if every else ():
        l = math.dist(a, b); n = int(l/every)
        for i in range(n):
            x, z, w = wallspot(a, b, (i+.5)/n); v0 = y0(x, z) if callable(y0) else y0; p.push(T(x, 0, z) @ RY(w)); p.cube(.09, y1-v0-.12, .02, 0, (v0+y1)/2, .005, 'grey'); p.pop()
    return q
def louv(p, a, b, t, y, n=2, w=.95, h=1.5, s=S2):
    "her engine rooms' vents: plain dark panels let in flush side by side, each with a few thin slats; no frame stands out"
    x, z, d = wallspot(a, b, t)
    for sg in s:
        for i in range(n):
            e = (i-(n-1)/2)*(w+.28); p.push(T(sg*(x+.005), y, z) @ RY(sg*d) @ T(e, 0, 0)); p.cube(w, h, .012, 0, 0, .004, 'slate'); [p.cube(w, .03, .016, 0, -h/2+h*(k+.5)/6, .006, 'grey') for k in range(6)]; p.pop()
def rail1(p, q, y, **k):
    for s in S2: lines_on(p, side(q, s), y, **{'every': 1.5, **k})
def rib_(p, q, y0, y1, step=.95, closed=False, d=.13):
    "the bulwark of her bridge decks: plate over a skirt that leans in, a broad flat coping, thin upright ribs"
    p.wall(q, lambda x, z: y0, lambda x, z: y1, .05, closed=closed); L_ = Line(list(q)+[q[0]] if closed else list(q)); n = max(1, round(L_.L/step)); e = outset(q, .1, closed)
    p.tube([(x, y1, z) for x, z in e], 1, mat='grey', closed=closed, sq=(.3, .06)) if 'sq' in P.tube.__code__.co_varnames and not closed else p.tube([(x, y1, z) for x, z in e], .07, 6, 'grey', closed=closed); p.tube([(x, y1-.16, z) for x, z in outset(q, .05, closed)], .03, 4, 'dark', closed=closed); p.tube([(x, y0+.02, z) for x, z in outset(q, .03, closed)], .035, 5, 'grey', closed=closed)
    for i in range(n):
        with p.at(L_.frame(L_.L*(i+.5)/n, 0)): p.loft([[(k, y0+.03, .0), (k, y1-.14, .0), (k, y1-.14, d), (k, y0+.1, .03)] for k in (-.022, .022)], 'grey', caps=True)
def bucket(p, x, y, z, yaw=0, r=1.95, h=1.15, mat='deck'):
    "a round tub: a plain ring of plate standing on the deck, three eased knees, a flat lip"
    p.lathe([(r+.04, 0), (r+.04, .06), (r, .1), (r, h-.03), (r-.03, h), (r-.1, h), (r-.1, .07), (0, .07)], x, y, z, 'y', 60, 'grey'); p.lathe([(r-.1, .075), (0, .08)], x, y, z, 'y', 48, mat); [(p.push(T(x, y, z) @ RY(a)), p.cube(.05, h-.1, .16, 0, h/2, r-.17, 'grey'), p.pop()) for a in [2*pi*i/12 for i in range(12)]]


# ---- her directors ----------------------------------------------------------------------------------------------------------------------------------------------------------
def dishset(p, x, y, z, yaw, R=.85, tilt=-.15):
    "the small gunnery radar: a round dish on a fork, its box behind, on a turned post"
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(.55, 0), (.55, .1), (.36, .18), (.27, .5), (.27, .95), (.38, 1.05), (.38, 1.25), (0, 1.28)], 0, 0, 0, 'y', 26, 'grey'); p.box(.95, .18, .5, 0, 1.36, 0, .04, 'grey'); [p.box(.12, .85, .34, s*.44, 1.75, 0, .03, 'grey') for s in S2]
        with p.at(T(0, 1.95, .12) @ RX(tilt)):
            p.box(.66, .62, .8, 0, 0, -.45, .06, 'grey'); p.box(.3, .34, .55, .62, .1, -.3, .03, 'grey'); f = lambda q: .5*q*q/R; n = 30; ks = (.08, .3, .55, .8, 1)
            for q, m in ((0, 'grey'), (-.03, 'grey')): V = [(R*k*math.cos(2*pi*i/n), R*k*math.sin(2*pi*i/n), f(R*k)+q) for k in ks for i in range(n)]; G = [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(len(ks)-1) for i in range(n)]; p.add(V, G if q == 0 else [g[::-1] for g in G], m)
            p.ring(R, .035, 0, 0, f(R), 'z', 34, 6, 'grey'); [p.rod((R*.95*math.cos(a), R*.95*math.sin(a), f(R*.95)), (0, 0, R*.9), .016, 4, 'grey') for a in (.5, 2.6, 4.7)]; p.lathe([(.1, R*.78), (.1, R*.98), (0, R)], 0, 0, 0, 'z', 12, 'grey'); [p.ring(R*k, .01, 0, 0, f(R*k)+.012, 'z', 30, 4, 'grey') for k in (.4, .7)]


def ball(p, x, y, z, yaw, R=1.64, base=True):
    """Her round director: a ball of plate on a turned neck, a band round it a little under its middle; a hooded sight thrown out before, a big light in a raised
    ring on each bow, the red ladder panel between, a cupola on its crown. y: the ball's middle."""
    with p.at(T(x, y, z) @ RY(yaw)):
        if base: p.lathe([(R*.66, -R*1.25), (R*.66, -R*1.15), (R*.58, -R*1.08), (R*.58, -R*.8), (R*.7, -R*.74), (0, -R*.74)], 0, 0, 0, 'y', 44, 'grey')
        pr_ = [(R*math.cos(a), R*math.sin(a)*(1 if a > 0 else .92)) for a in [lerp(-.95, pi/2, i/22) for i in range(23)]]; p.lathe([(0, pr_[0][1])]+pr_[:-1]+[(0, R)], 0, 0, 0, 'y', 64, 'grey')
        p.ring(R*.985, .05, 0, -R*.3, 0, 'y', 56, 6, 'grey'); p.ring(R*.93, .035, 0, -R*.42, 0, 'y', 56, 5, 'dark'); [p.tube([(R*1.004*math.cos(a)*math.sin(t), R*1.004*math.sin(a), R*1.004*math.cos(a)*math.cos(t)) for a in [lerp(-.3, 1.3, k/12) for k in range(13)]], .014, 4, 'grey') for t in [2*pi*i/12+.26 for i in range(12)]]
        # the flat front its eye looks through, a dark round in it, the hood running out over
        p.lathe([(R*.24, R*.84), (R*.24, R*.99), (R*.2, R*1.02), (0, R*1.02)], R*.12, R*.3, 0, 'z', 26, 'grey'); p.lathe([(R*.17, R*1.023), (0, R*1.03)], R*.12, R*.3, 0, 'z', 24, 'dark')
        p.loft([[(a*R, v*R, b*R) for a, v in ((-.62, h), (-.06, h), (-.1, h+.26), (-.56, h+.26))] for b, h in ((.3, .5), (.95, .44), (1.5, .36), (1.72, .24))], 'grey', caps=True); p.box(R*.28, R*.14, R*.3, -R*.34, R*.34, R*1.5, .03, 'dark')
        for s in S2:
            d = (T(0, 0, 0) @ RY(s*1.02) @ RX(-.26))
            with p.at(d):
                p.tube([(R*.4*math.cos(t), R*.4*math.sin(t), R*.93) for t in [lerp(-.3, pi+.3, k/14) for k in range(15)]], .06, 6, 'grey'); p.lathe([(R*.19, R*.9), (R*.19, R*1.2), (R*.165, R*1.24), (0, R*1.25)], 0, 0, 0, 'z', 24, 'grey')
            with p.at(RY(s*.52)): p.cube(R*.22, R*.62, .04, 0, -R*.02, R*.985, 'red'); [p.beam((-R*.1, v*R, R*1.02), (R*.1, v*R, R*1.02), .035, .05, 'grey') for v in (-.26, -.12, .02, .16, .28)]
            p.cube(.5, .05, .4, s*R*.62, R*.76, -.1, 'grey', RZ(-s*.75)) if 'RZ' in globals() else None
        p.lathe([(R*.2, R*.93), (R*.2, R*1.06), (R*.16, R*1.12), (R*.16, R*1.2), (R*.08, R*1.26), (0, R*1.27)], 0, 0, -R*.12, 'y', 20, 'grey'); p.lathe([(R*.08, 0), (R*.08, R*.22), (0, R*.23)], 0, R*1.17, R*.0, 'z', 12, 'dark'); p.box(.34, .2, .3, R*.3, R*.95, -R*.18, .04, 'grey'); p.door(0, -R*.25, -R*1.0, 'z-', .5, .9)


def kdp(p, x, y, z, yaw, h0=3.4, skirt=True):
    """Her great director: a pillar with a railed stage half way up; on it a broad slab-sided house longer than wide, its ends stepped and its edges cut, two long
    rangefinder tubes thrown out at each end one behind another, sights between them, a tall hooded head on its roof. y: the deck it stands on; h0: its floor over that."""
    with p.at(T(x, y, z) @ RY(yaw)):
        r = 1.02; p.lathe([(r+.24, 0), (r+.24, .08), (r+.1, .18), (r, h0-.5), (r+.18, h0-.28), (r+.3, h0-.02), (0, h0-.02)], 0, 0, 0, 'y', 56, 'grey'); p.ring(r+.05, .035, 0, .32, 0, 'y', 48, 5, 'grey'); p.rungs(0, .1, h0-.5, r+.03, 'z+', .42, .3, .12)
        if skirt: v = h0*.43; p.lathe([(r+.02, v-.22), (1.84, v-.05), (1.84, v+.02), (r, v+.02)], 0, 0, 0, 'y', 56, 'grey'); p.lathe([(1.8, v+.025), (r, v+.03)], 0, 0, 0, 'y', 56, 'deck'); lines_on(p, [(1.78*math.sin(a), 1.78*math.cos(a)) for a in [2*pi*i/20 for i in range(21)]], v+.02, every=.85, h=.95)
        y0 = h0; A = [(1.55, -1.55), (2.05, -1.1), (2.05, 1.1), (1.55, 1.55)]; R = [[(a*e, v, b*f) for a, b in mirror(A)] for v, e, f in ((y0, .9, .8), (y0+.28, 1, .93), (y0+.5, 1.02, 1), (y0+1.55, 1.02, 1), (y0+1.78, .93, .86), (y0+1.86, .8, .7))]; p.loft(R, 'grey', caps=True); [p.tube(q, .022, 5, 'grey', closed=True) for q in (R[1], R[2], R[3])]
        p.loft([[(a*k, v, b*k) for a, b in mirror([(.8, -.85), (1.05, -.5), (1.05, .5), (.8, .85)])] for v, k in ((y0+1.84, 1.1), (y0+2.15, 1.0), (y0+2.22, .88))], 'grey', caps=True)
        for s in S2:                                                                          # the rangefinder's ends: a boxed root, a fat tube, its light turned forward in a square hood
            for zz, l, rr in ((.78, 3.75, .36), (-.62, 3.4, .32)):
                p.box(.7, .74, .66, s*2.25, y0+1.0, zz, .07, 'grey'); p.lathe([(rr+.05, 2.5), (rr+.05, 2.62), (rr, 2.66), (rr, l-.3), (rr+.05, l-.26), (rr+.05, l), (rr-.04, l+.05), (0, l+.05)], 0, y0+1.0, zz, 'x' if s > 0 else '-x', 26, 'grey'); p.box(.4, .42, .2, s*(l-.14), y0+1.0, zz+rr+.02, .04, 'grey'); p.cube(.26, .28, .03, s*(l-.14), y0+1.0, zz+rr+.13, 'glass')
                p.ring(rr+.02, .02, s*(2.66+(l-2.66)*.5), y0+1.0, zz, 'x', 22, 4, 'grey')
            p.box(.5, .12, 1.5, s*2.35, y0+.28, .1, .03, 'grey'); p.tube([(s*2.1, y0+.1, 1.0), (s*2.7, y0-.02, 1.0), (s*2.7, y0-.02, -1.0), (s*2.1, y0+.1, -1.0)], .025, 5, 'rail'); p.cube(.03, .32, .5, s*2.1, y0+1.15, 0.05, 'glass'); p.tube([(s*2.115, y0+.95, -.25), (s*2.115, y0+1.35, -.25), (s*2.115, y0+1.35, .35), (s*2.115, y0+.95, .35)], .022, 4, 'grey', closed=True)
        for x_ in (-1.0, 0, 1.0): p.cube(.36, .2, .04, x_, y0+1.15, 1.56, 'dark'); p.tube([(x_-.22, y0+1.02, 1.58), (x_+.22, y0+1.02, 1.58), (x_+.22, y0+1.28, 1.58), (x_-.22, y0+1.28, 1.58)], .025, 4, 'grey', closed=True); p.box(.56, .05, .18, x_, y0+1.36, 1.64, .015, 'grey')
        for x_ in (-.9, .2, 1.1): p.port(x_, y0+1.15, -1.55, 'z-', .12)
        p.door(-.35, y0+.5, -1.57, 'z-', .55, 1.05); p.lathe([(.42, y0+2.2), (.42, y0+2.4), (.34, y0+2.5), (.34, y0+2.95), (.24, y0+3.15), (0, y0+3.2)], -.15, 0, -.1, 'y', 26, 'grey'); p.box(.5, .62, .4, -.15, y0+2.75, .18, .07, 'grey'); p.cube(.3, .36, .03, -.15, y0+2.8, .395, 'glass'); p.lathe([(.16, 0), (.16, .3), (.1, .38), (0, .4)], .85, y0+2.1, .35, 'y', 16, 'grey'); p.lathe([(.12, 0), (.1, .24), (0, .28)], -1.1, y0+2.05, .5, 'y', 14, 'grey')
        p.tube([(-.9, y0+2.2, -.5), (-.9, y0+2.5, -.5), (.9, y0+2.5, -.5), (.9, y0+2.2, -.5)], .02, 5, 'rail')


# ---- her house, step by step ---------------------------------------------------------------------------------------------------------------------------------------------
W0 = [(3.9, -57.2), (5.8, -55.6), (6.7, -50.2), (7.1, -46.4), (7.3, -43.0), (7.5, -6.5), (8.6, -1.6), (9.3, 1.6), (8.3, 10.3), (5.0, 13.5), (5.5, 14.2), (5.3, 18.1), (3.5, 19.7), (.01, 19.75)]
STRIP = [(7.35, -45.6), (11.9, -44.9), (13.0, -41.4), (12.2, -38.4), (11.6, -35.4), (10.7, -30.3), (13.0, -28.0), (13.2, -25.2), (11.8, -19.9), (13.6, -17.0), (13.5, -14.4), (10.8, -10.5), (11.3, -6.6), (9.2, -1.6)]
F1_ = [(8.5, .9), (11.2, 4.4), (11.3, 7.2), (8.5, 10.7)]                       # the curve of bulwark round the foremost forty-five
G1_ = [(6.7, -50.4), (9.4, -49.2), (10.0, -46.2), (9.6, -43.4), (7.3, -42.9)]
def curve(q, n=5, r=.9):
    "the strip's plate as the picture has it: straight runs with a tight bend where one meets the next"
    o = [q[0]]
    for a, b, c in zip(q, q[1:], q[2:]):
        u, w = Vector((a[0]-b[0], a[1]-b[1])), Vector((c[0]-b[0], c[1]-b[1])); k = min(r, u.length*.4, w.length*.4); p0, p1, B_ = Vector(b)+u.normalized()*k, Vector(b)+w.normalized()*k, Vector(b)
        for i in range(n+1): t = i/n; v = p0*(1-t)**2+B_*2*t*(1-t)+p1*t*t; o.append((v.x, v.y))
    return o+[q[-1]]
def house(out):
    A = P('House'); A.crease = 26; out.append(A)
    # her lowest step and the strips of bulwark round the forties on it
    tier(A, W0, MD, L1)
    for q, v0 in ((F1_, L1), (G1_, L1)):
        c = curve(q, 4); c2 = c
        for s in S2: plate_(A, s, c2+[(q[-1][0]-.3, q[-1][1]), (q[0][0]-.3, q[0][1])] if True else q, v0+.015, .16); bulw(A, side(c2, s), v0-.42, v0+.5, 1.3)
        for i in range(1, 4):
            x, z = c2[len(c2)*i//4]
            for s in S2: A.loft([[(s*(x*.985), v0-.16, z+k), (s*7.4, v0-.16, z+k), (s*7.4, v0-1.5, z+k)][::1] for k in (-.05, .05)], 'grey', caps=True)
    # the forties' long deck a step higher, its walls set back under it, slanting wing plates below
    zp = [(6.4, -46.4), (7.35, -46.2)]+[(7.5, -4.0), (8.7, -1.5), (6.4, -1.5)]; tier(A, [(7.3, -46.2), (7.5, -6.5), (8.6, -1.6)], L1-.1, ZP); c = curve(STRIP, 5)
    for s in S2:
        plate_(A, s, [(7.0, -46.4)]+c+[(7.0, -1.5)], ZP+.015, .16); bulw(A, side(c, s), ZP-.42, ZP+.62, 1.25)
        wl = [(7.3, -44.6), (9.3, -43.6), (9.3, -41.0), (10.2, -40.2), (10.2, -36.2), (9.3, -35.4), (9.3, -28.4), (10.4, -27.5), (10.4, -23.2), (9.3, -22.3), (9.3, -15.6), (10.1, -14.7), (10.1, -11.4), (8.9, -9.2), (8.9, -1.7), (7.3, -1.6)]
        A.prism([(s*x, z) for x, z in (wl if s > 0 else wl[::-1])], lambda x, z: MD(x, z)-.1, ZP-.14, 'grey', bottom=False, top=False); A.tube([(s*x, MD(x, z)+.04, z) for x, z in wl], .04, 5, 'grey')
        for z, x in ((-5.4, 8.9), (-17.8, 9.3), (-31.8, 9.3)): A.loft([[(s*(x+h), 6.7, z+a), (s*(x+h), 6.7, z+a+1.15), (s*(x+h), 9.9, z+a-.35), (s*(x+h), 9.9, z+a-1.5)][::s] for a, h in ((0, 0), (0, .05))], 'dark', caps=True); A.tube([(s*(x+.06), 6.7, z), (s*(x+.06), 6.7, z+1.15), (s*(x+.06), 9.9, z-.35), (s*(x+.06), 9.9, z-1.5)], .04, 5, 'grey', closed=True)
        for z in (-25.4, -38.2): slats(A, T(s*((10.4 if z > -30 else 10.2)+.01), 7.9, z) @ RY(s*pi/2), 1.5, 1.2, 9)
        for z, x, v in ((-13.0, 10.1, 8.9), (-20.4, 9.3, 8.6), (-29.4, 9.3, 8.6), (-34.2, 9.3, 8.9), (-3.2, 8.9, 8.8)): A.port(s*(x+.02), v, z, 'x+' if s > 0 else 'x-', .15)
        pass
    # the stage and the long middle step
    M = [(3.2, -55.0), (5.0, -53.4), (5.2, -44.2), (6.9, -41.6), (6.95, -35.8), (5.3, -34.2), (5.2, -4.2), (7.0, -3.8), (7.8, .3), (4.5, 2.9), (4.15, 8.3), (3.62, 8.4)]
    tier(A, M, L1-.1, L2); tier(A, [(3.3, -34), (3.3, 8.2), (3.62, 15), (3.62, 20), (3.5, 21.6), (2.9, 22.9), (1.65, 23.6), (.01, 23.9)], MD, D1)
    rail1(A, [(4.1, 8.2), (4.15, 2.9), (7.5, .3), (6.8, -3.5)], L2); rail1(A, [(6.8, -35.9), (6.75, -41.5), (5.1, -44.1), (4.95, -53.2)], L2)
    # before: S1's round shelf standing out over her nose
    z1 = 20.9; A.lathe([(3.3, D1-.95), (3.4, D1-.7), (3.85, D1-.2), (3.9, D1-.12), (3.9, D1), (0, D1)], 0, 0, z1, 'y', 72, 'grey'); A.lathe([(3.85, D1+.005), (0, D1+.01)], 0, 0, z1, 'y', 72, 'deck'); a_ = [lerp(-2.45, 2.45, i/24) for i in range(25)]; lines_on(A, [(3.8*math.sin(a), z1+3.8*math.cos(a)) for a in a_], D1, every=1.2); rail1(A, [(3.55, 11.2), (3.55, 17.4)], D1)
    [A.lathe([(2.05, D1), (2.05, D1+.34), (1.95, D1+.4), (0, D1+.4)], 0, 0, 20.5, 'y', 60, 'grey') for _ in (0,)]
    # the bridge's foot: its deck runs forward as a round shelf on a drum to carry S2
    B = [(3.3, -8.6), (3.5, -.7), (3.5, 2.5), (2.9, 2.7), (3.1, 7.2), (3.3, 10.3), (.01, 10.35)]; tier(A, B, D1-.1, D2); z2 = 12.9; A.lathe([(2.55, D1-.02), (2.55, D1+.1), (2.45, D1+.16), (2.45, D2-.5), (3.65, D2-.14), (3.7, D2-.1), (3.7, D2), (0, D2)], 0, 0, z2, 'y', 72, 'grey'); A.lathe([(3.65, D2+.005), (0, D2+.01)], 0, 0, z2, 'y', 72, 'deck'); lines_on(A, [(3.6*math.sin(a), z2+3.6*math.cos(a)) for a in [lerp(-2.2, 2.2, i/24) for i in range(25)]], D2, every=1.2); rail1(A, [(3.2, 9.6), (3.0, 7.2), (2.95, 2.9), (3.42, 2.6), (3.42, -.7)], D2)
    A.lathe([(2.05, D2), (2.05, D2+.34), (1.95, D2+.4), (0, D2+.4)], 0, 0, 12.2, 'y', 60, 'grey')
    for s in S2:
        A.stairs((s*3.0, D1, 14.6), (s*3.0, D2, 11.9), .6); A.push(T(s*2.45*math.sin(1.9), 0, z2+2.45*math.cos(1.9)) @ RY(s*1.9)); A.pop()
        for x, z in ((1.5, 16.9), (2.2, 16.9)): A.box(.42, .3, 2.1, s*x, D1+.17, z, .04, 'grey')
        for x, z in ((1.4, 8.3), (2.1, 8.1)): A.box(.42, .3, 2.0, s*x, D2+.17, z, .04, 'grey')
        for y, x, z, l in ((D1-.35, 3.75, 15.2, 4.2), (D2-.3, 3.42, 5.6, 3.4), (D2-.3, 3.45, 9.0, .4)): A.lathe([(0, -l/2-.08), (.1, -l/2), (.17, -l/2+.06), (.17, l/2-.06), (.1, l/2), (0, l/2+.08)], s*x, y, z, 'z', 16, 'grey')    # paravane booms and rammers slung along her side
    # the funnels' deck, aft of the bridge, and the long after step
    F_ = [(3.5, -50.2), (4.9, -48.0), (4.75, -8.2), (3.3, -7.2)]; tier(A, F_, L2-.1, FD); rail1(A, [(3.4, -50.1), (4.8, -47.9), (4.65, -12.0)], FD); tier(A, [(3.0, -55.6), (4.3, -54.2), (4.9, -50.0)], L2-.1, A3, rim=True)
    z6 = -56.3; A.lathe([(2.4, A4), (2.4, A3-.75), (3.1, A3-.14), (3.15, A3), (0, A3)], 0, 0, z6, 'y', 64, 'grey'); A.lathe([(3.1, A3+.005), (0, A3+.01)], 0, 0, z6, 'y', 64, 'deck'); lines_on(A, [(3.05*math.sin(a), z6-3.05*math.cos(a)) for a in [lerp(-2.0, 2.0, i/18) for i in range(19)]], A3, every=1.1); A.lathe([(2.05, A3-.3), (2.05, A3), (1.95, A3+.02), (0, A3+.02)], 0, 0, -53.4, 'y', 56, 'grey')
    tier(A, [(3.7, -61.6), (4.2, -58.8), (5.9, -56.0), (6.2, -50.4)], MD, A4); z5 = -62.2; A.lathe([(3.55, MD(0, -62)-.3), (3.55, A4-.6), (3.95, A4-.14), (4.0, A4), (0, A4)], 0, 0, z5, 'y', 72, 'grey'); A.lathe([(3.95, A4+.005), (0, A4+.01)], 0, 0, z5, 'y', 72, 'deck'); lines_on(A, [(3.9*math.sin(a), z5-3.9*math.cos(a)) for a in [lerp(-1.9, 1.9, i/22) for i in range(23)]], A4, every=1.2); rail1(A, [(4.1, -58.9), (5.8, -56.0), (6.1, -51.0)], A4)
    openings(A)
    return A


def openings(A):
    "her vents, doors, scuttles, ladders, lockers: where the pictures have them"
    for a, b, t, v, n in (((7.5, -6.5), (8.6, -1.6), .5, 7.2, 2), ((9.3, 1.6), (8.3, 10.3), .26, 7.15, 3), ((7.1, -46.4), (6.7, -50.2), .5, 7.3, 3), ((5.8, -55.6), (6.7, -50.2), .4, 7.6, 2)): louv(A, a, b, t, v, n, .7, 1.5)
    for a, b, t, v, n in (((3.3, 8.2), (3.62, 15), .22, 10.0, 3), ((3.3, 8.2), (3.62, 15), .9, 10.4, 2), ((5.2, -44.2), (5.0, -53.4), .45, 10.9, 2)): louv(A, a, b, t, v, n, .75, 1.6)
    for z0, z1, v, n in ((-9.4, -12.4, 13.05, 3), (-22.4, -25.0, 13.05, 2), (-37.0, -40.0, 13.05, 3), (-44.4, -46.4, 13.05, 2)): louv(A, (4.8, z0), (4.8, z1), .5, v, n, .7, 1.35)
    for s in S2:
        # lockers along the foot of the tall wall, the louvred box beside them, fire hoses, doors
        for z, w in ((10.6, 1.5), (8.9, 1.5)): A.box(.7, 1.0, w, s*3.95, L1+.52, z, .05, 'grey'); pass
        A.box(.95, 2.1, 1.6, s*4.15, L1+1.06, 12.6, .05, 'grey'); [A.cube(.012, 1.5, .09, s*4.63, L1+1.1, 12.6+k, 'slate') for k in (-.5, -.3, -.1, .1, .3, .5)]
        for z in (.9, -.9): A.box(.75, 1.0, 1.3, s*8.15, L1+.52, z-1.0, .05, 'grey')
        for a, b, v, ts in ((W0[10], W0[11], MD(5, 16)+.1, (.35,)), (W0[8], W0[7], MD(8, 5)+.1, (.6,)), (W0[0], W0[1], MD(4, -56)+.1, (.5,))): doors(A, a, b, v, ts, .72, 1.7, (s,))
        doors(A, (5.2, -4.2), (5.2, -34.2), ZP+.06, (.12, .5, .86), .7, 1.25, (s,)); doors(A, (7.0, -3.8), (7.8, .3), L1+.08, (.2,), .7, 1.7, (s,)); doors(A, (4.9, -48), (4.75, -8.2), L2+.06, (.1, .55, .8), .68, 1.6, (s,))
        for z in (17.4, 11.0, 4.6): scut(A, (3.5, z+.01), (3.5, z-.01), .5, 12.4, .16, (s,))
        for a, b, v, n in ((W0[10], W0[11], 7.6, 2), (W0[9], W0[8], 7.5, 2), (W0[8], W0[7], 7.9, 3), (W0[6], W0[5], 7.9, 1), ((3.1, 7.2), (3.3, 10.3), 14.7, 1), ((3.3, -8), (3.5, -.7), 14.6, 2), ((7.8, .3), (4.5, 2.9), 10.3, 2), ((6.95, -35.8), (6.9, -41.6), 11.2, 2), ((6.2, -50.4), (5.9, -56), 9.4, 3), ((4.9, -50), (4.3, -54.2), 11.3, 2), ((4.8, -18), (4.8, -36), 13.2, 4), ((4.2, -58.8), (3.7, -61.6), 9.2, 1)): [scut(A, a, b, (i+.5)/n, v, .16, (s,)) for i in range(n)]
        for x, y0, y1, z, a in ((8.62, MD(8, 9), L1, 8.9, 1.25), (5.28, L2-1.3, L2, -20, pi/2), (4.83, L2, FD, -16.2, pi/2), (4.83, L2, FD, -30.5, pi/2), (6.2, MD(6, -51), A4, -51.6, 1.5), (5.05, A4, L2, -50.2, pi/2), (8.0, MD(8, -4), L1, -4.4, 1.35), (5.5, MD(5, 15), L1, 15.1, pi/2), (7.35, L1, L2, -1.8, 1.4)): ladder_(A, s*x, y0, y1+.9, z, s*a)
        for z in (-15.2, -24.6, -42.2): A.box(.6, .85, 1.0, s*5.6, ZP+.45, z, .05, 'grey')
        for z in (-6.9, -19.0, -31.6, -38.4): hosereel(A, s*5.5, ZP, z, s*pi/2, .34, .5)
        for z in (-10.2, -21.4, -30.8, -42.6): mushroom(A, s*7.0, ZP, z, .26, .5)
        mushroom(A, s*5.0, L1, 16.6, .26, .5); ready_box(A, s*4.5, L1, 17.6, 1.0, .7, .5, s*pi/2); mushroom(A, s*6.8, L1, 11.0, .28, .45); [A.lathe([(.16, 0), (.16, .7), (.24, .74), (.24, .9), (0, .94)], s*8.9, MD(8.9, 9.6), 9.6-k*.5, 'y', 14, 'grey') for k in (0, 1)]
        A.box(.1, .5, 1.9, s*8.66, 7.7, 8.4, .02, 'dark') ; [A.beam((s*8.72, v, 7.5), (s*8.62, v, 9.3), .05, .05, 'grey') for v in (7.45, 7.7, 7.95)]                                            # the scrambling net rolled against her side
        # rafts up on end against her walls, and the yellow drums; lifebelts
        for x, z in ((8.95, -7.9), (10.15, -12.2), (10.45, -24.3)): A.push(T(s*(x+.05), MD(x, z)+1.85, z) @ RY(s*pi/2) @ RX(pi/2)); raft_(A, 0, 0, 0, 0, 2.1, .95); A.pop()
        for x, z in ((9.9, -16.6), (9.9, -29.6), (5.4, 20.4)): drumbin(A, s*x, MD(x, z), z, .4, 1.35)
        for x, y, z in ((4.88, FD-1.1, -33.4),): A.ring(.3, .07, s*x, y, z, 'x', 20, 8, 'red')


# ---- her bridge tower -------------------------------------------------------------------------------------------------------------------------------------------------------
ZC, RC = 3.3, 3.4                                                                        # the round tower's middle and radius
def bridge(out):
    A = P('Bridge_Tower'); A.crease = 26; out.append(A)
    A.lathe([(RC+.06, D2), (RC+.06, D2+.1), (RC, D2+.16), (RC, 25.25), (0, 25.25)], 0, 0, ZC, 'y', 96, 'grey')
    H1 = [(3.05, -7.3), (3.35, -7.0), (3.42, 3.2)]; A.prism(mirror(H1), D2-.05, 25.25, 'grey', bottom=False); H2 = [(2.35, -7.3), (2.7, -4.8), (3.05, 2.9), (.95, 4.0)]; A.prism(mirror(H2), 25.1, 27.3, 'grey', bottom=False, top=False); pass
    A.prism(mirror([(2.45, -7.4), (2.8, -4.8), (3.15, 2.95), (.98, 4.1)]), 27.2, 27.3, 'deck'); A.tube([(x, 27.26, z) for x, z in mirror([(2.45, -7.4), (2.8, -4.8), (3.15, 2.95), (.98, 4.1)])], .05, 6, 'grey', closed=True); rail1(A, [(2.3, -3.6), (2.72, -3.5), (3.06, 2.85), (.95, 3.98)], 27.3, every=1.1)
    for s in S2:
        # the upright fin of plate on her side with the red lamps over it
        A.box(1.35, 8.1, .5, s*3.42, 19.3, .4, .03, 'grey'); A.box(.16, .34, 1.7, s*4.15, 23.62, .5, .03, 'red'); A.box(.3, .3, .34, s*4.15, 23.62, -.55, .03, 'dark')
        for z, v in ((-1.6, 18.7), (-4.4, 18.7), (-2.6, 22.0), (-5.4, 22.0), (-3.4, 24.5)): scut(A, (3.38, z-.01), (3.38, z+.01), .5, v, .16, (s,))
        for z, v in ((-1.9, 26.4), (.4, 26.4), (-4.0, 26.5)): scut(A, (2.86, z-.01), (2.86, z+.01), .5, v, .15, (s,))
        doors(A, (3.4, -6), (3.4, -.5), D2+.08, (.3,), .7, 1.65, (s,)); doors(A, (2.7, -4.8), (3.05, 2.9), 25.35, (.3,), .66, 1.5, (s,)); ladder_(A, s*2.9, 25.3, 28.2, 1.9, s*1.5)
        for a, v in ((.9, 17.6), (.5, 23.8)): A.push(T(0, 0, ZC) @ RY(s*a)); A.port(0, v, RC-.06, 'z+', .16); A.pop()
    for x, v in ((-1.9, 17), (1.8, 17.2), (-.7, 19.4), (1.3, 21.6), (-1.7, 23.6)): A.port(x, v, -7.3, 'z-', .16)
    A.door(.2, FD+.1, -7.3, 'z-', .72, 1.65); A.prism([(x, z) for x, z in mirror([(3.25, -7.28), (3.25, -6.9)])], FD-.05, D2, 'grey', top=False, bottom=False)
    # the closed bridge: five faces of raked lights thin-framed all round, the plates over them lean in to the tower, a ribbed skirt leaning in under
    B = P('Bridge'); B.crease = 20; out.append(B); lo = [(3.86, -4.0), (3.86, 4.66), (1.56, 8.13)]; up_ = [(3.12, -4.0), (3.1, 4.38), (1.0, 7.24)]; ft = [(3.75, -4.0), (3.75, 4.5), (1.3, 7.95)]; hd = [(3.0, -4.0), (3.0, 4.2), (.7, 6.3)]
    R = lambda q, v: [(x, v, z) for x, z in mirror(q)]; n = 6; B.loft([R(ft, 19.35), R([(a+.04, b+.03) for a, b in lo], 19.75), R([(a+.06, b+.05) for a, b in lo], 20.72)], 'grey', caps=False); B.loft([R(lo, 20.72), R(up_, 22.1)], 'glass', caps=False); B.loft([R(up_, 22.1), R([(a*.93, b-.1) for a, b in up_], 22.32), R(hd, 22.5)], 'grey', caps=True); B.prism([(x, z) for x, z in mirror(ft)], 19.3, 19.37, 'grey')
    for q, v, r in (([(a+.1, b+.08) for a, b in lo], 20.74, .09), ([(a+.06, b+.05) for a, b in lo], 20.5, .035), (up_, 22.1, .07), ([(a+.03, b+.03) for a, b in ft], 19.4, .035)): B.tube(R(q, v), r, 6, 'grey')
    mid = [(lerp(a[0], b[0], .24)+.015, lerp(a[1], b[1], .24)+.012) for a, b in zip(lo, up_)]; B.tube(R(mid, lerp(20.72, 22.1, .24)), .022, 5, 'grey'); ql, qu, qf = mirror(lo), mirror(up_), mirror([(a+.05, b+.04) for a, b in lo])
    for i in range(5):
        l = math.dist(ql[i], ql[i+1]); m = {0: 9, 1: 6, 2: 5, 3: 6, 4: 9}[i]
        for k in range(m+1): t = k/m; B.tube([(lerp(ql[i][0], ql[i+1][0], t), 20.74, lerp(ql[i][1], ql[i+1][1], t)), (lerp(qu[i][0], qu[i+1][0], t), 22.1, lerp(qu[i][1], qu[i+1][1], t))], .045 if 0 < k < m else .065, 5, 'grey')
        L_ = Line([qf[i], qf[i+1]]); m = max(2, round(l/.85))
        for k in range(m):
            with B.at(L_.frame(L_.L*(k+.5)/m, 0)): B.loft([[(e, 19.42, -.1), (e, 20.5, 0), (e, 20.5, .12), (e, 19.5, -.02)] for e in (-.02, .02)], 'grey', caps=True)
    for s in S2:
        # its gallery carried on aft along her side with the little ribbed wing at its end, a searching light on it
        q = [(3.4, -4.3), (4.86, -4.2), (4.75, 3.3)]; g = [(3.45, -4.2), (4.55, -4.2), (4.1, -1.0), (3.8, 3.3), (3.45, 3.5)]; plate_(B, s, g, 19.5, .14); rib_(B, side([(4.58, -4.0), (4.12, -1.0), (3.86, 3.2)], s), 19.4, 20.72, .9); w = [(3.5, -5.4), (4.9, -5.2), (5.0, -3.9), (3.5, -3.8)]; plate_(B, s, w, 20.2, .14); rib_(B, side(w, s), 19.9, 21.25, .5); B.lathe([(.3, -.35), (.34, -.2), (.34, .2), (.3, .35), (0, .35)], s*4.6, 21.6, -4.4, 'z', 20, 'grey')
        pelorus(B, s*4.35, 20.2, -4.6); horn(B, s*4.9, 21.45, -4.1, s*1.4)
    # the open bridge over it: a ribbed bulwark on a leaning skirt, its deck planked; a wing of the same at each after side with a step between
    O = P('Open_Bridge'); O.crease = 22; out.append(O); op = [(3.05, 2.6), (3.05, 4.95), (1.62, 7.5)]; of = [(3.1, 2.6), (3.05, 4.9), (1.1, 7.0)]; O.loft([R([(3.0, 2.6), (2.95, 4.6), (1.0, 6.6)], 24.85), R(of, 25.15), R(op, 25.3)], 'grey', caps=True); O.prism(mirror([(a-.06, b-.04) for a, b in op]), 25.28, 25.31, 'wood', bottom=False); rib_(O, mirror(op), 25.15, 26.42, .62)
    q = [(3.2, 1.0), (3.25, 2.4)]
    for s in S2:
        w = [(2.6, -7.9), (3.35, -7.6), (3.75, -4.4), (3.3, .6), (2.9, .7)]; plate_(O, s, w, 25.3, .14); rib_(O, side([(2.6, -7.85)]+w[1:], s), 25.0, 26.42, .7); [O.loft([[(s*2.9, 25.16, z+k), (s*3.5, 25.16, z+k), (s*2.9, 24.3, z+k)] for k in (-.03, .03)], 'grey', caps=True) for z in (-6.4, -3.6, -1.0)]
        # the lookouts' stage lower down: bulwarked forward, bare and railed abaft
        k = [(3.35, -7.6), (3.5, -7.5), (4.35, -2.0), (4.0, 1.7), (3.45, 3.7), (3.3, 3.75)]; plate_(O, s, k, 23.3, .14); bulw(O, side([(4.35, -2.0), (4.0, 1.7), (3.5, 3.6)], s), 22.95, 24.05, .8); O.tube([(s*a, 24.07, b) for a, b in ((4.42, -2.0), (4.07, 1.7), (3.55, 3.65))], .085, 6, 'dark'); lines_on(O, side([(3.45, -7.4), (4.3, -2.1)], s), 23.3, every=1.0)
        for x, z, a in ((3.75, .9, 1.3), (3.95, -1.2, 1.5)): fn.big_glasses(O, s*x, 23.3, z, s*a)
        O.lathe([(.06, 0), (.05, .9), (.3, .95), (.32, 1.4), (.2, 1.5), (0, 1.5)], s*3.8, 23.3, -3.6, 'y', 16, 'grey'); target_post(O, s*3.7, 23.3, -5.4, s*1.7)
        for x, z, a in ((2.6, 5.2, .6), (2.7, 3.5, 1.2), (3.2, -2.2, 1.5), (3.2, -5.4, 1.8)): fn.big_glasses(O, s*x, 25.31, z, s*a)
        pelorus(O, s*1.5, 25.31, 6.4); stand_box(O, s*2.4, 25.31, 4.3, s*1.1); horn(O, s*3.1, 26.6, 4.6, s*1.3); horn(O, s*3.5, 26.6, -5.8, s*1.5)
        # the searchlight's stage low on her after quarter, standing out on a knee
        g = [(3.4, -7.1), (4.5, -7.0), (5.05, -5.9), (4.95, -4.2), (4.2, -3.2), (3.4, -3.1)]; plate_(O, s, g, 17.5, .16); lines_on(O, side(g[:-1], s), 17.5, every=.9); O.loft([[(s*3.38, 17.33, -6.6), (s*4.9, 17.33, -6.0), (s*4.8, 17.33, -4.2), (s*3.38, 17.33, -3.6)], [(s*3.38, 16.0, -5.6), (s*3.5, 16.0, -5.5), (s*3.5, 16.0, -4.7), (s*3.38, 16.0, -4.6)]], 'grey', caps=False); LAMPS.append((s*4.35, 17.5, -5.2, s*pi/2)); projector(O, s*4.35, 17.5, -5.2, s*pi/2)
        for k_ in range(3): O.rod((s*3.1, 27.3, -2.4+k_*1.5), (s*3.1, 27.3+.0, -2.4), .01, 4, 'rail') if False else None
    for x, z in ((0, 8.1),): target_post(O, .7, 25.31, 6.9, .2)
    # before her, the ball-shaped director on its neck in the open bridge; the great one on the roof abaft; the box the foremast stands on
    D = P('Directors_Fore'); D.crease = 30; out.append(D); D.lathe([(1.3, 25.3), (1.3, 25.42), (1.2, 25.5), (1.2, 26.75), (0, 26.75)], 0, 0, 5.35-.35, 'y', 52, 'grey'); ball(D, 0, 27.95, 5.0, 0); kdp(D, 0, 27.3, -.75, .3, 3.0)
    C = P('Mast_House'); C.crease = 26; out.append(C); b = [(1.32, -7.35), (1.32, -3.95)]; C.prism(mirror(b), 27.25, 29.2, 'grey', bottom=False); C.prism(outset(mirror(b), .06, True), 29.14, 29.24, 'deck'); walls(C, b, 27.3, 29.1, 1.2, .05); rail1(C, [(1.26, -7.3), (1.26, -4.0)], 29.24, every=.9); lines_on(C, [(1.26, -4.0), (-1.26, -4.0)], 29.24, every=.9); ladder_(C, .9, 27.3, 30.1, -3.93, 0); C.door(-.4, 27.35, -3.94, 'z+', .62, 1.5)
    for s in S2: C.beam((s*1.3, 29.0, -7.0), (s*2.5, 29.05, -7.3), .08, .1, 'grey'); C.lathe([(.05, 0), (.05, .35), (.16, .42), (.16, .66), (0, .74)], s*2.5, 29.05, -7.3, 'y', 14, 'grey'); hosereel(C, s*2.0, 27.3, -6.2, s*pi/2, .3, .4) if s > 0 else ready_box(C, s*2.0, 27.3, -6.0, .9, .6, .45, pi/2)


# ---- her funnels ---------------------------------------------------------------------------------------------------------------------------------------------------------------
HW, HL = 3.08, 3.55
def rrect(w, l, r, z, n=7):
    "a flat-sided ring with its four corners eased, from aft round by port"
    q = []
    for a, b, t in ((1, -1, -90), (1, 1, 0), (-1, 1, 90), (-1, -1, 180)): q += [(a*(w-r)+r*math.cos(math.radians(t+90*i/n)), z+b*(l-r)+r*math.sin(math.radians(t+90*i/n))) for i in range(n+1)]
    return q
def funnels(out):
    for nm, z0, fw in (('Funnel_Fore', -13.2, True), ('Funnel_After', -26.0, False)):
        A = P(nm); A.crease = 30; out.append(A); r = .95; q = lambda e=0.0, k=0.0: rrect(HW+e, HL+e, r+e, z0); R = lambda o, v: [(x, v(z) if callable(v) else v, z) for x, z in o]
        A.loft([R(q(), FD-.03), R(q(), 22.3), R(q(-.1), 22.75), R(q(-.34), 23.1), R(q(-.52), 23.22)], 'grey', caps=True)
        # the black cap on it: higher before than aft, leaning out, open at its head
        C = P(nm+'_Cap'); C.crease = 30; out.append(C); cq = lambda e, d=0.0: [(x*(HW-.55+e)/HW, z0+d+(z-z0)*(HL-.5+e)/HL) for x, z in rrect(HW, HL, r, z0)]; tp = lambda o=0.0: (lambda z: lerp(23.75, 25.45, (z-(z0-HL+.3))/(2*HL-.6))+o)
        C.loft([R(cq(0), 23.15), R(cq(.05), 23.3), R(cq(.14), tp(-.1)), R(cq(.22), tp(-.06)), R(cq(.22), tp(.04)), R(cq(.02), tp(.04)), R(cq(-.06), lambda z: tp()(z)-1.5)], 'black', caps=False); C.prism([(x, z) for x, z in cq(-.07)], 23.16, 23.25, 'black')
        for k in (.35, .7): C.tube([(x, lerp(23.3, tp()(z), k), z) for x, z in cq(.05+.09*k)], .025, 5, 'dark', closed=True)
        for x in (-1.25, 0, 1.25): C.loft([[(x+e, tp(d)(z), z) for e, d in ((-.05, -.55), (.05, -.55), (.05, -.06), (-.05, -.06))] for z in (z0-HL+.75, z0+HL-.75)], 'black', caps=True)
        for t in (.2, .4, .6, .8): z = lerp(z0-HL+.6, z0+HL-.6, t); C.beam((-2.4, tp(-.25)(z), z), (2.4, tp(-.25)(z), z), .1, .4, 'black')
        for i in range(9): z = lerp(z0-HL+.6, z0+HL-.6, (i+.5)/9); C.rod((-2.4, tp(-.02)(z), z), (2.4, tp(-.02)(z), z), .025, 5, 'dark')
        for i in range(12): x = lerp(-2.3, 2.3, (i+.5)/12); C.rod((x, tp(-.02)(z0-HL+.5), z0-HL+.5), (x, tp(-.02)(z0+HL-.5), z0+HL-.5), .022, 4, 'dark')
        for s in S2: C.rungs(0, 0, .1, 0, 'z+', .1, .1, .1) if False else [C.rod((s*(HW-.34), v, z0+2.0), (s*(HW-.34), v, z0+2.36), .018, 4, 'dark') for v in [23.4+.3*i for i in range(5)]]
        # footrails round it in five rows, stood off on pegs; the seams of its plates
        for v in (16.9, 18.3, 19.8, 21.1, 22.2):
            A.tube([(x, v, z) for x, z in q(.17)], .018, 5, 'rail', closed=True); o, oo = q(0), q(.17); [A.rod((o[i][0], v, o[i][1]), (oo[i][0], v, oo[i][1]), .014, 4, 'rail') for i in range(0, 32, 2)]
            for s in S2: [A.rod((s*HW, v, z0+zz), (s*(HW+.17), v, z0+zz), .014, 4, 'rail') for zz in (-1.6, -.5, .6, 1.7)]
        for s in S2:
            # its louvred openings: three squares and two long rows
            for zz in (-1.9, -.7, .5): A.push(T(s*(HW+.005), 20.95, z0+zz) @ RY(s*pi/2)); A.cube(.52, .55, .02, 0, 0, .005, 'dark'); A.tube([(-.28, -.3, .02), (.28, -.3, .02), (.28, .3, .02), (-.28, .3, .02)], .03, 4, 'grey', closed=True); A.pop()
            for v in (19.1, 20.0):
                for zz in (-2.35, -1.45, -.55, .35, 1.25): A.push(T(s*(HW+.005), v, z0+zz) @ RY(s*pi/2)); A.cube(.74, .66, .02, 0, 0, .004, 'dark'); [A.beam((-.37, e, .03), (.37, e, .03), .03, .06, 'grey') for e in (-.24, -.12, 0, .12, .24)]; A.tube([(-.39, -.35, .03), (.39, -.35, .03), (.39, .35, .03), (-.39, .35, .03)], .028, 4, 'grey', closed=True); A.pop()
            ladder_(A, s*(HW+.02), FD, 23.6, z0+2.05 if not fw else z0-1.35, s*pi/2); [A.tube([(s*(HW+.34), v, (z0+2.05 if not fw else z0-1.35)+k) for k in (-.3, .3)], .016, 4, 'rail') for v in [16+.9*i for i in range(7)]]
        d = 1 if fw else -1
        # the swept casing at the one's fore foot, the other's after: a broad duct that leans up into the funnel
        prof = [(FD-.03, 4.6), (FD+.6, 4.4), (15.9, 3.2), (17.3, 1.5), (18.5, .5), (19.4, 0.0)] if fw else [(FD+.9, 4.2), (FD+1.3, 4.0), (16.2, 2.5), (17.0, 1.2), (17.6, .4), (17.9, 0)]; w = [2.75, 2.75, 2.75, 2.7, 2.6, 2.45] if fw else [2.5, 2.5, 2.45, 2.4, 2.3, 2.2]
        sec = lambda v, o, hw: [(s*a, v-b*.12, z0+d*(HL-.6+(o+.6)*c)) for s, a, b, c in [(1, hw, 0, 0), (1, hw, 0, .55), (1, hw*.94, 0, .8), (1, hw*.78, 0, .95), (1, hw*.5, 0, 1), (-1, hw*.5, 0, 1), (-1, hw*.78, 0, .95), (-1, hw*.94, 0, .8), (-1, hw, 0, .55), (-1, hw, 0, 0)]]
        Z = [sec(v, o, h) for (v, o), h in zip(prof, w)]; A.loft(Z if d > 0 else [q_[::-1] for q_ in Z], 'grey', caps=True); [A.tube(z_[1:-1], .02, 4, 'grey') for z_ in Z[1:5]]
        if fw:
            for s in S2: A.cube(1.4, .9, .5, s*1.5, FD+2.0, z0+HL+2.2, 'black', RX(.5)) if False else None
            # a small stage half way up each side with a steam-pipe pot, the yellow float by the ladder on its port side
            for s in S2:
                A.lathe([(.9, 17.35), (1.15, 17.5), (1.15, 17.58), (0, 17.58)], s*(HW+.15), 0, z0-2.6, 'y', 30, 'deck'); A.lathe([(.6, 17.6), (.6, 18.4), (.5, 18.5), (.18, 18.55), (0, 18.55)], s*(HW+.3), 0, z0-2.5, 'y', 24, 'grey'); A.box(.9, 3.3, 1.5, s*(HW-.1+.1), FD+1.65, z0-2.6, .1, 'grey'); A.loft([[(s*(HW-.02), 20.3, z0-1.9), (s*(HW+.8), 20.3, z0-1.9), (s*(HW+.8), 20.3, z0-.6), (s*(HW-.02), 20.3, z0-.6)], [(s*(HW-.02), 20.38, z0-1.9), (s*(HW+.8), 20.38, z0-1.9), (s*(HW+.8), 20.38, z0-.6), (s*(HW-.02), 20.38, z0-.6)]], 'deck', caps=True); A.lathe([(.2, 20.4), (.2, 22.2), (.14, 22.3), (0, 22.32)], s*(HW+.45), 0, z0-.95, 'y', 16, 'yellow')
        else: A.lathe([(.3, 0), (.3, .5), (.36, .6), (.3, .8), (0, .85)], 0, 17.0, z0-HL-1.5, 'y', 18, 'grey') if False else None
    B = P('Funnel_Boxes'); B.crease = 28; out.append(B)
    for s in S2:
        for z0, z1, x1, n in ((-18.4, -11.0, 4.0, 5), (-34.6, -27.0, 4.05, 5)):
            q = [(2.6, z0), (x1, z0+.02), (x1, z1), (2.6, z1)]; B.prism([(s*x, z) for x, z in (q if s > 0 else q[::-1])], FD-.02, 15.6, 'grey', bottom=False); B.prism([(s*x, z) for x, z in (q if s > 0 else q[::-1])], 15.58, 15.66, 'deck', bottom=False); B.tube([(s*x, 15.63, z) for x, z in q], .045, 6, 'grey'); slats(B, T(s*(x1+.01), FD+.85, lerp(z0, z1, .28)) @ RY(s*pi/2), .9, 1.05, 6); [slats(B, T(s*(x1+.01), FD+.85, lerp(z0, z1, .46+.12*i)) @ RY(s*pi/2), .62, 1.05, 5) for i in range(4)]; B.rungs(0, 0, 0, 0, 'z+', .1, .1, .1) if False else None
            mushroom(B, s*3.6, 15.66, z1-.6, .24, .7); ladder_(B, s*(x1+.03), FD, 16.5, lerp(z0, z1, .88), s*pi/2)
        raft_(B, s*3.6, 15.68, -17.4, .1, 2.0, 1.2)
        for z in (-9.6, -12.9+.0): pass
        raft_(B, s*4.1, FD, -9.9, .03, 2.9, 1.1); raft_(B, s*4.05, FD, -20.4, .1, 2.6, 1.1); raft_(B, s*3.9, FD, -22.6, .2, 2.2, 1.1); mushroom(B, s*4.3, FD, -24.4, .25, .6); B.box(.7, .12, .8, s*4.2, FD+.06, -25.4, .03, 'grey')


# ---- abaft her funnels ---------------------------------------------------------------------------------------------------------------------------------------------------------
def after(out):
    A = P('After_Tower'); A.crease = 26; out.append(A); t = [(.5, -44.5), (1.2, -44.25), (1.8, -43.7), (2.15, -42.8), (2.3, -41.6), (2.3, -38.2), (2.1, -37.1), (1.65, -36.3), (1.1, -35.85), (.5, -35.65)]; A.prism(mirror(t), FD-.02, 18.0, 'grey', bottom=False); A.prism(outset(mirror(t), .05, True), 17.94, 18.03, 'deck'); rail1(A, [(x-.06, z) for x, z in t], 18.03, every=1.1)
    for s in S2:
        for z, v in ((-38.6, 17.0), (-41.4, 17.1), (-39.8, 15.1)): scut(A, (2.25, z-.01), (2.25, z+.01), .5, v, .15, (s,))
        doors(A, t[4], t[5], FD+.08, (.75,), .66, 1.6, (s,)); ladder_(A, s*2.28, FD, 18.9, -40.8, s*1.55); w = [(2.1, -41.0), (3.9, -40.8), (4.1, -39.2), (4.0, -35.6), (2.1, -34.9)]; plate_(A, s, w, 15.5, .15); bulw(A, side(w, s), 15.35, 16.4, 1.0); [A.loft([[(s*2.2, 15.33, z+k), (s*3.8, 15.33, z+k), (s*2.2, 14.3, z+k)] for k in (-.04, .04)], 'grey', caps=True) for z in (-40.0, -37.6, -35.8)]
        LAMPS.append((s*3.2, 15.5, -36.6, s*pi/2)); projector(A, s*3.2, 15.5, -36.6, s*pi/2); fn.big_glasses(A, s*3.4, 15.5, -38.9, s*1.6); dishset(A, s*5.9, L2, -38.4, s*1.9, .9); target_post(A, s*3.3, 15.5, -40.2, s*1.9)
        dishset(A, s*5.5, L2, -1.6, s*1.2, .85); [A.lathe([(.85, 0), (.85, .3), (.78, .36), (.7, .3), (.7, .12), (0, .12)], s*x, L2, z, 'y', 30, 'grey') for x, z in ((6.9, -.8), (6.1, -40.6))]; A.lathe([(.62, FD-1.6), (.62, FD+1.0), (.9, FD+1.2), (.95, FD+1.32), (0, FD+1.32)], s*5.6, 0, -22.3, 'y', 34, 'grey'); lines_on(A, [(s*5.6+.88*math.sin(a), -22.3+.88*math.cos(a)) for a in [2*pi*i/12 for i in range(13)]], FD+1.32, every=.7, h=.7); dishset(A, s*5.6, FD+1.32, -22.3, s*1.0, .85)
    for z, w_ in ((-44.5, .7),): A.door(.2, FD+.1, z, 'z-', w_, 1.6)
    A.box(.9, .9, .7, 1.2, 18.5, -36.9, .05, 'grey'); A.box(.6, .8, .6, -1.3, 18.45, -36.8, .05, 'grey')
    D = P('Directors_After'); D.crease = 30; out.append(D); kdp(D, 0, 18.03, -41.4, pi+.35, 2.6, False); D.lathe([(1.45, FD), (1.45, FD+.12), (1.3, FD+.2), (1.3, FD+.95), (1.9, FD+1.02), (1.95, FD+1.1), (0, FD+1.1)], 0, 0, -47.2, 'y', 54, 'grey'); D.lathe([(1.9, FD+1.105), (0, FD+1.11)], 0, 0, -47.2, 'y', 54, 'deck'); lines_on(D, [(1.85*math.sin(a), -47.2+1.85*math.cos(a)) for a in [2*pi*i/18 for i in range(19)]], FD+1.1, every=.9, h=.9); ball(D, 0, 17.3, -47.2, pi)
    for s in S2:                                                                         # the two abreast on her weather deck, each on a flared pillar with a railed stage round it
        x, z = s*13.2, -20.6; v = MD(13.2, z); D.lathe([(1.5, v-.1), (1.5, v+.06), (1.4, v+.12), (1.22, v+1.7), (1.3, v+1.9), (2.05, v+2.2), (2.1, v+2.3), (0, v+2.3)], x, 0, z, 'y', 54, 'grey'); D.lathe([(2.05, v+2.305), (0, v+2.31)], x, 0, z, 'y', 54, 'deck'); lines_on(D, [(x+2.0*math.sin(a), z+2.0*math.cos(a)) for a in [2*pi*i/18 for i in range(19)]], v+2.3, every=.95, h=.85); ball(D, x, v+4.35, z, s*.5, 1.55); D.push(T(x, 0, z) @ RY(s*2.6)); D.door(0, v+.15, 1.34, 'z+', .62, 1.4); D.pop()
    # her quadruple twenty-fives' round nests: four on her weather deck forward and two right aft, eight small ones up beside her funnels
    N = P('Nests'); N.crease = 30; out.append(N)
    from stalingrad import NESTS, UPNEST
    for x, z in NESTS: bucket(N, x, MD(x, z), z)
    for x, y, z in UPNEST:
        s = 1 if x > 0 else -1; w = [(-1.35, -1.3), (1.15, -1.35), (1.35, -.9), (1.35, .9), (1.15, 1.35), (-1.35, 1.3)]; q = [(x+s*a, z+b) for a, b in w]; q = q if s > 0 else q[::-1]; N.prism(q, y-.95, y-.01, 'grey'); N.prism(q, y-.012, y, 'deck', bottom=False); N.wall([(x+s*a, z+b) for a, b in w], lambda x_, z_: y-.02, lambda x_, z_: y+.72, .05); N.tube([(x+s*a, y+.73, z+b) for a, b in w], .035, 6, 'grey')
        b0 = y-.95; low = L2 if y > 13 else ZP; N.cube(1.9, y-.955-low, 1.95, x-s*.15, (y-.955+low)/2, z, 'grey')
    boats(out)


def davit(p, s, x, z, yd, xo, yo, lean=.0):
    "a gravity davit as the picture has it: a splayed trackway foot of two flanged legs, a curved arm up and out, its fall"
    p.loft([[(s*(x-1.2), yd, z+k), (s*(x-.95), yd, z+k), (s*(x+.1), yd+2.0, z+k), (s*(x-.15), yd+2.0, z+k)] for k in (-.12, .12)], 'grey', caps=True); p.loft([[(s*(x+.75), yd, z+k), (s*(x+1.0), yd, z+k), (s*(x+.15), yd+2.1, z+k), (s*(x-.08), yd+2.1, z+k)] for k in (-.12, .12)], 'grey', caps=True); p.beam((s*(x-1.2), yd+.08, z), (s*(x+1.0), yd+.08, z), .3, .12, 'grey')
    a = [(x, yd+1.9), (x-.1, yd+2.9), (x+.15, yd+3.7), (xo-.1, yo+.05), (xo, yo)]; p.tube([(s*u, v, z) for u, v in a], 1, mat='grey', sq=(.2, .26)) if 'sq' in P.tube.__code__.co_varnames else p.tube([(s*u, v, z) for u, v in a], .12, 8, 'grey'); p.lathe([(.12, -.06), (.12, .06), (0, .06)], s*xo, yo-.06, z, 'z', 12, 'dark')
def boats(out):
    B = P('Boats'); B.crease = 30; out.append(B)
    for s in S2:
        for zc, x in ((-12.6, 14.5), (-28.6, 14.4)):
            yd = MD(14.0, zc); yk = yd+1.35; B.whaleboat(s*x, yk, zc, 8.4, 2.3, 1.15, 0 if True else pi, False, 'grey', (.25, .75)); [davit(B, s, x-.9, zc+e, yd, x+.15, yd+4.3) for e in (-3.1, 3.1)]; [B.rod((s*(x+.15), yd+4.25, zc+e), (s*(x+.0), yk+1.05, zc+e*.96), .025, 5, 'white') for e in (-3.1, 3.1)]; B.tube([(s*(x+1.18), yk+1.0, zc-3.0), (s*(x+1.18), yk+.2, zc), (s*(x+1.18), yk+1.0, zc+3.0)], .035, 5, 'white'); [B.box(1.5, .14, .22, s*(x-.1), yd+1.27, zc+e, .03, 'grey') for e in (-1.9, 1.9)]; [B.beam((s*(x-.1), yd, zc+e), (s*(x-.1), yd+1.25, zc+e), .1, .14, 'grey') for e in (-1.9, 1.9)]
        # the forward pair on the planks inside the two bent davits; a second by her foremost turret
        for zc, x in ((17.0, 13.6), (68.6, 9.4)):
            yd = MD(x, zc); a = math.atan2(SIDE(zc-2)-SIDE(zc+2), 4); B.whaleboat(s*x, yd+.3, zc, 6.6, 1.9, .95, -s*a, zc > 40, 'grey' if zc < 40 else 'canvas', ()); [B.cube(1.5, .3, .16, s*x, yd+.16, zc+e, 'dark') for e in (-1.7, 1.7)]
            for e, d in ((-3.4, 1), (3.0, 1)): xe = SIDE(zc+e)-.3; f = [(0, 0), (0, 1.35), (.35, 1.9), (1.15, 2.0), (1.9, 1.6), (2.5, .9)]; B.tube([(s*(xe-.05*k), MD(xe, zc+e)+v, zc+e+(h if e < 0 else -h)) for k, (h, v) in enumerate(f)], .11, 9, 'grey'); B.box(.34, .5, .34, s*xe, MD(xe, zc+e)+.25, zc+e, .04, 'grey')
    # aft a dark launch in chocks outboard of the guns; inboard the white picket boat under the crane's jib
    for s in S2:
        for x, z, a in ((11.0, -48.0, .26), (6.9, -58.6, .2)):
            v = MD(x, z)
            with B.at(T(s*x, v, z) @ RY(s*a)):
                if z > -50: launch(B, 0, .45, 0, 9.0, 2.5, 1.3, 'dark'); [B.cube(2.2, .5, .18, 0, .24, e, 'grey') for e in (-2.6, 2.4)]
                else: picket(B, 0, .45, 0, 9.4, 2.4); [B.cube(1.9, .5, .2, 0, .24, e, 'red') for e in (-2.8, 2.8)]
    for s in S2:
        a, b = s*9.0, -53.9; v = MD(9.0, b); B.lathe([(1.0, v-.05), (1.0, v+.06), (.62, v+.12), (.55, v+1.1), (1.0, v+1.2), (1.05, v+1.3), (0, v+1.3)], a, 0, b, 'y', 40, 'grey'); B.lathe([(.9, v+2.5), (1.25, v+2.6), (1.25, v+2.68), (0, v+2.68)], a, 0, b, 'y', 40, 'deck'); B.loft([[(a+e*k, v+h, b+f*k) for e, f in ((-.5, -.48), (-.5, .48), (.5, .48), (.5, -.48))] for h, k in ((1.28, 1), (2.6, .9), (4.2, .55), (4.5, .5))], 'grey', caps=True); [B.beam((a+e*.5, v+1.5, b+f*.49), (a-e*.3, v+4.1, b+f*.3), .05, .05, 'dark') for e in S2 for f in S2]; B.box(1.5, .8, 1.2, a-s*.2, v+1.75, b+1.1, .06, 'grey'); [B.lathe([(0, -.45), (.38, -.45), (.38, -.38), (.22, -.36), (.22, .36), (.38, .38), (.38, .45), (0, .45)], a+e, v+1.9, b+1.8, 'x', 18, 'dark') for e in (-.55, .55)]; B.lathe([(.3, v+4.4), (.3, v+4.7), (.12, v+4.9), (0, v+4.9)], a, 0, b, 'y', 20, 'grey')
        tip = (s*6.0, v+1.55, -65.4); h = (a, v+2.0, b-.6); J = lambda t, u, w: (lerp(h[0], tip[0], t)+u*lerp(.75, .2, t), lerp(h[1], tip[1], t)+w, lerp(h[2], tip[2], t)); n = 12                                                             # its jib laid aft: two flat lattice sides, drawn in to the point
        for u in S2: B.beam(J(0, u, 0), J(1, u, 0), .12, .16, 'grey'); B.beam(J(0, u, .1), J(.3, u, .85), .08, .1, 'grey'); B.beam(J(.3, u, .85), J(1, u, .1), .08, .1, 'grey'); [B.rod(J(i/n, u, 0), J((i+.5)/n, u, max(.1, .85*(1-abs((i+.5)/n-.3)/.7) if i/n > .25 else .85*(i+.5)/n/.3)), .03, 5, 'grey') for i in range(n)]
        for i in range(n+1): B.rod(J(i/n, -1, 0), J(i/n, 1, 0), .03, 5, 'grey'); i < n and B.rod(J(i/n, -1, 0), J((i+1)/n, 1, 0), .025, 4, 'grey')
        B.tube([(a, v+4.8, b), J(.45, 0, .8), J(1, 0, .2)], .022, 5, 'rail'); B.lathe([(.14, -.3), (.2, -.1), (.1, .2), (0, .22)], tip[0], tip[1]-.35, tip[2], 'y', 12, 'dark')
        B.box(.5, 1.2, .5, tip[0], v+.75-.05, tip[2]+.8, .05, 'grey')


def hullform_(p, x, y, z, L_, W_, H_, mat, deckmat, n=14):
    "a boat's shell: fine forward, a flat transom aft; its bow looks aft as hers do"
    R = []
    for i in range(n+1):
        t = i/n; w = W_/2*(min(1, (1-t)*1.9+.02)**.62)*(1-.1*(1-t)**3); sh = H_*(1+.22*t*t); k = .05+.62*max(0, t-.72)**1.6*2.2
        R.append([(x+a*w, y+b*sh if b > 0 else y+k*H_, z-L_/2*(2*t-1)*-1 if False else z+L_/2*(1-2*t)) for a, b in ((.04, 0), (.62*(1-t*.3), .22), (.93, .5), (1, 1), (-1, 1), (-.93, .5), (-.62*(1-t*.3), .22), (-.04, 0))])
    p.loft(R, mat, caps=True); p.tube([r[3] for r in R], .05, 6, 'grey'); p.tube([r[4] for r in R], .05, 6, 'grey'); p.add([v for r in R for v in (tuple(Vector(r[3])+Vector((0, .012, 0))), tuple(Vector(r[4])+Vector((0, .012, 0))))], [(2*i, 2*i+2, 2*i+3, 2*i+1)[::-1] for i in range(n)], deckmat); return R
def launch(p, x, y, z, L_, W_, H_, mat):
    "a big open launch: a decked bow, benches round its well, an engine box"
    hullform_(p, x, y, z, L_, W_, H_, mat, 'wood'); v = y+H_; q = rrect(W_*.34, L_*.3, .3, z+.4); p.prism([(x+a, b) for a, b in q], v+.01, v+.2, 'grey', top=False); p.tube([(x+a, v+.2, b) for a, b in q], .05, 6, 'wood', closed=True); p.prism([(x+a*.92, z+.4+(b-z-.4)*.95) for a, b in q], v+.02, v+.03, 'dark', bottom=False); [p.box(W_*.62, .08, .3, x, v+.14, z+e, .02, 'wood') for e in (-1.6, -.3, 2.4)]; p.box(.9, .55, 1.5, x, v+.3, z+1.1, .06, 'grey'); p.tube([(x-.5, v, z-L_*.4), (x-.3, v+.4, z-L_*.45), (x+.3, v+.4, z-L_*.45), (x+.5, v, z-L_*.4)], .02, 5, 'rail')
def picket(p, x, y, z, L_, W_):
    "the admiral's picket boat: white over a varnished deck, a long cabin with a raised wheelhouse, rails round her stern"
    hullform_(p, x, y, z, L_, W_, 1.2, 'wood', 'wood'); v = y+1.2; q = lambda w, a, b: [(x-w, z+a), (x-w, z+b), (x+w, z+b), (x+w, z+a)]
    for w, a, b, h0, h1, k in ((.95, -2.4, 2.6, 0, .78, .9), (.8, -.9, .9, .76, 1.42, .84)): p.loft([[(e, v+h0, f) for e, f in q(w, a, b)], [(x+(e-x)*k, v+h1, z+(f-z)*.95) for e, f in q(w, a, b)]], 'white', caps=True); [p.cube(.02, (h1-h0)*.42, .5, x+s*(w*lerp(1, k, .6)+.012), v+lerp(h0, h1, .6), z+lerp(a, b, t), 'glass') for s in S2 for t in ((.15, .35, .55, .75) if h0 == 0 else (.25, .7))]; p.box(2*w*k+.12, .05, (b-a)*.95+.14, x, v+h1+.02, z+(a+b)/2*.95, .02, 'white')
    p.cube(1.2, .34, .02, x, v+1.14, z-.9, 'glass'); p.ring(.28, .06, x, v+1.5, z+.4, 'y', 18, 7, 'red'); p.rail([(x-1.0, v, z+L_*.34), (x-.95, v, z+L_*.47), (x+.95, v, z+L_*.47), (x+1.0, v, z+L_*.34)], .6, 2, .7); p.rod((x, v+1.44, z-.3), (x, v+2.5, z-.3), .025, 5, 'rail')


# ---- her masts ------------------------------------------------------------------------------------------------------------------------------------------------------------------
def stage(p, o, y, th=.12, rail_=True, e=.8, knees=()):
    q = mirror(o); p.prism(q, y-th, y-.01, 'grey'); p.prism(q, y-.012, y, 'deck', bottom=False); p.tube([(x, y-.05, z) for x, z in q], .035, 5, 'grey', closed=True)
    if rail_: lines_on(p, q+q[:1], y, every=e, h=.95)
def yard(p, y, z, w, drop=1.15, r=.13):
    "a yard with the light frame that hangs under it for the halyards, knees in to the pole, small lanterns at its ends"
    for s in S2:
        p.tube([(0, y, z), (s*w, y-.05, z)], r, 9, 'grey'); p.rod((s*.3, y-1.9, z), (s*2.6, y-.1, z), .05, 6, 'grey'); p.tube([(s*(w-.1), y-.1, z), (s*(w-.5), y-drop, z), (s*.35, y-drop+.1, z)], .03, 5, 'grey'); [p.rod((s*lerp(.8, w-.45, i/8), y-.08, z), (s*lerp(.8, w-.45, i/8), y-drop+.04, z), .018, 4, 'grey') for i in range(9)]; p.box(.22, .7, .22, s*w, y+.32, z, .04, 'grey'); p.rod((s*w, y+.6, z), (s*w, y+1.5, z), .02, 5, 'rail'); p.rod((s*w*.62, y, z), (s*w*.62, y+1.5, z), .03, 5, 'grey'); p.beam((s*w*.62-.4, y+1.4, z), (s*w*.62+.4, y+1.4, z), .05, .08, 'grey')
def cagelad(p, x, y0, y1, z, dz=-1):
    "a ladder up the pole's back in a cage of hoops"
    [p.rod((x+e*.21, y0, z), (x+e*.21, y1, z), .022, 5, 'rail') for e in S2]; v = y0+.3
    while v < y1: p.rod((x-.21, v, z), (x+.21, v, z), .014, 4, 'rail'); v += .33
    v = y0+1.6
    while v < y1: p.tube([(x-.21, v, z), (x-.34, v, z+dz*.35), (x, v, z+dz*.68), (x+.34, v, z+dz*.35), (x+.21, v, z)], .014, 4, 'rail'); v += .95
    [p.rod((x+e, y0+1.6, z+dz*d), (x+e, y1, z+dz*d), .012, 4, 'rail') for e, d in ((-.34, .35), (0, .68), (.34, .35))]
def barradar(p, x, y, z, yaw, w=1.5):
    "a small searching radar: a slatted trough on a turned post"
    with p.at(T(x, y, z) @ RY(yaw)): p.lathe([(.3, 0), (.3, .1), (.2, .2), (.16, .9), (.26, .96), (.26, 1.2), (0, 1.22)], 0, 0, 0, 'y', 20, 'grey'); p.loft([[(a, 1.45+h, b) for h, b in ((-.3, .2), (-.34, .02), (-.1, -.22), (.2, -.2), (.34, .1), (.3, .2), (.1, -.06), (-.1, -.06))] for a in (-w/2, w/2)], 'grey', caps=True); p.box(.35, .3, .6, 0, 1.3, .35, .05, 'grey')
def masts(out):
    F = P('Foremast'); F.crease = 36; out.append(F); zf = -6.7; r = .62; F.lathe([(r+.12, 29.2), (r+.12, 29.4), (r, 29.5), (r, 38.6), (.55, 41.2), (.42, 41.8), (.4, 43.2), (0, 43.2)], 0, 0, zf, 'y', 36, 'grey'); [F.ring(r+.01, .022, 0, v, zf, 'y', 32, 5, 'grey') for v in (31.4, 33.6, 37.6)]; cagelad(F, 0, 29.3, 41.6, zf-r-.06); F.tube([(.35, 29.3, zf+r), (.35, 38.4, zf+r)], .05, 7, 'dark'); F.tube([(-.45, 29.3, zf+r-.1), (-.45, 38.4, zf+r-.1)], .05, 7, 'dark')
    stage(F, [(.7, zf-.9), (.75, zf+.6), (.62, zf+2.3), (.62, zf+3.9)], 35.4); F.loft([[(a, v, z) for a, v in ((-.5, 35.28), (.5, 35.28), (.4, h), (-.4, h))] for z, h in ((zf+.5, 34.2), (zf+3.7, 34.75))], 'grey', caps=True); barradar(F, 0, 35.4, zf+3.2, .6, 1.6); F.lathe([(.1, 0), (.12, .3), (0, .32)], 0, 34.35, zf+3.9, 'y', 12, 'white')
    yard(F, 38.9, zf+.72, 7.9); stage(F, [(.9, zf-3.2), (1.15, zf-1.5), (1.15, zf+1.4), (.8, zf+2.6)], 41.85)
    for s in S2:
        for e, z in ((1, zf+2.3), (-1, zf-2.9)): F.beam((s*.35, 39.6, zf+e*.5), (s*.8, 41.7, z), .12, .16, 'grey')
        F.tube([(s*3.6, 38.9, zf+.72), (s*1.1, 41.7, zf+.9)], .06, 7, 'grey'); F.lathe([(.2, 0), (.24, .1), (.24, .5), (.16, .62), (0, .64)], s*.95, 41.85, zf-2.2, 'y', 16, 'grey')
    # her navigating scanner on the head, the slim topmast abaft it with its drums
    F.lathe([(.4, 43.1), (.5, 43.25), (.5, 43.45), (.2, 43.55), (.18, 43.9), (0, 43.95)], 0, 0, zf, 'y', 22, 'grey'); W_, H_ = 2.5, .62; f = lambda t, v: (W_*t, 44.35+H_*v-.25*t*t, zf-.1+.7*t*t+.25*v*v)
    for i in range(15): F.tube([f(2*i/14-1, 2*k/6-1) for k in range(7)], .016 if i % 7 else .035, 4, 'grey')
    for k in range(7): F.tube([f(2*i/14-1, 2*k/6-1) for i in range(15)], .014 if k % 6 else .035, 4, 'grey')
    F.rod((0, 43.7, zf), (0, 44.3, zf+.9), .035, 5, 'grey'); F.box(.5, .2, .24, 0, 44.3, zf+.95, .03, 'grey'); zt = zf-2.9; F.lathe([(.18, 41.8), (.15, 44.5), (.11, 47.0), (.07, 48.0), (0, 48.05)], 0, 0, zt, 'y', 16, 'grey')
    for y, r_, h in ((43.6, .34, .7), (45.2, .3, .6), (46.5, .26, .5)): F.lathe([(.1, 0), (r_, .06), (r_, h), (.1, h+.06)], 0, y, zt, 'y', 20, 'grey')
    F.beam((-1.1, 44.8, zt), (1.1, 44.8, zt), .06, .08, 'grey'); [F.lathe([(.09, 0), (.09, .36), (0, .4)], s*1.1, 44.8, zt, 'y', 10, 'grey') for s in S2]; F.beam((0, 43.2, zt), (0, 42.5, zf-.3), .07, .09, 'grey')
    M = P('Main_Mast'); M.crease = 36; out.append(M); z0, z1 = -35.4, -36.3; mz = lambda y: lerp(z0, z1, (y-FD)/(41.5-FD)); M.tube([(0, FD, mz(FD)), (0, 40.0, mz(40))], .55, 28, 'grey'); M.lathe([(.55, 39.0), (.6, 39.3), (1.35, 41.0), (1.42, 41.3), (1.42, 41.42), (0, 41.42)], 0, 0, mz(41), 'y', 40, 'grey'); cagelad(M, 0, 18.5, 41.0, z1-.66+.1)
    for s in S2: M.tube([(s*.3, 31.0, mz(31)+.25), (s*2.75, 15.5, -31.7)], .32, 18, 'grey'); M.lathe([(.5, 15.45), (.5, 15.7), (.34, 15.9)], s*2.75, 0, -31.7, 'y', 24, 'grey'); M.box(.9, .5, .9, s*2.75, 15.4, -31.7, .05, 'grey')
    M.beam((-1.2, 25.0, -33.6), (1.2, 25.0, -33.6), .2, .26, 'grey'); stage(M, [(.8, -38.9), (.95, -37.0), (.95, -35.0), (.7, -34.0)], 25.3); stage(M, [(.75, -39.3), (1.1, -37.2), (1.1, -34.8), (.8, -33.8)], 31.4); [M.beam((s*.6, 24.1, -36.4), (s*.7, 25.15, -38.6), .09, .13, 'grey') for s in S2]; [M.beam((s*.6, 30.0, -36.5), (s*.7, 31.25, -39.0), .09, .13, 'grey') for s in S2]
    barradar(M, 0, 25.3, -38.2, 2.5, 1.5); M.beam((-4.0, 25.05, -34.6), (4.0, 25.05, -34.6), .1, .14, 'grey'); [M.lathe([(.05, 0), (.05, .3), (.17, .4), (.17, .62), (0, .7)], s*3.9, 25.1, -34.6, 'y', 14, 'grey') for s in S2]
    M.lathe([(.28, 0), (.28, .1), (.2, .2), (.18, 1.5), (.24, 1.6), (0, 1.65)], 0, 31.4, -38.4, 'y', 18, 'grey'); q = lambda a, v: (1.25*a, 33.2+.62*math.sin(v), -38.5-.5*math.cos(v)+.35)                                   # the rolled mesh aerial on the upper stage
    for i in range(13): M.tube([q(2*i/12-1, lerp(-1.35, 1.35, k/8)) for k in range(9)], .014 if i % 6 else .03, 4, 'grey')
    for k in range(9): M.tube([q(-1, lerp(-1.35, 1.35, k/8)), q(1, lerp(-1.35, 1.35, k/8))], .014 if k % 8 else .03, 4, 'grey')
    for s in S2: M.lathe([(.2, 0), (.2, 1.1), (.14, 1.2), (.14, 1.7), (0, 1.75)], s*.75, 31.4, -34.6, 'y', 16, 'grey')
    yard(M, 36.9, mz(37)+.66, 7.1); stage(M, [(.95, -38.0), (1.3, -36.9), (1.3, -35.3), (.95, -34.2)], 37.7)
    for s in S2: M.lathe([(.36, 0), (.36, .9), (.44, .98), (.44, 1.35), (.34, 1.5), (0, 1.52)], s*.95, 37.7, -36.9 if s > 0 else -35.3, 'y', 22, 'grey')
    lines_on(M, [(1.38*math.sin(a), mz(41)+1.38*math.cos(a)) for a in [2*pi*i/16 for i in range(17)]], 41.42, every=.7, h=.95)
    for s in S2: M.beam((s*.9, 41.3, mz(41)), (s*3.9, 41.25, mz(41)-.3), .1, .12, 'grey'); M.tube([(s*3.8, 41.2, mz(41)-.3), (s*3.4, 40.1, mz(41)-.3), (s*1.3, 40.15, mz(41)-.1)], .03, 5, 'grey'); [M.rod((s*x, 41.2, mz(41)-.25), (s*x, 40.15, mz(41)-.25), .018, 4, 'grey') for x in (1.6, 2.2, 2.8, 3.4)]; M.box(.2, .75, .2, s*3.9, 41.6, mz(41)-.3, .04, 'grey')
    # the great mesh scanner: a broad bow of wire, deep in the middle and drawn down at its ends, on a stout post
    zc = mz(41); M.lathe([(.55, 41.4), (.55, 41.6), (.42, 41.75), (.36, 43.0), (.5, 43.1), (.5, 43.35), (0, 43.4)], 0, 0, zc, 'y', 28, 'grey'); M.push(T(0, 44.1, zc) @ RY(-.55)); W_ = 3.9; g = lambda t, v: (W_*t, .35+(1.15*(1-abs(t)**1.7*.62))*v-.75*t*t, -.55+1.35*t*t+.55*v*v)
    n, m = 32, 12; [M.tube([g(2*i/n-1, 2*k/m-1) for k in range(m+1)], .018 if i % 8 else .045, 4, 'grey') for i in range(n+1)]; [M.tube([g(2*i/n-1, 2*k/m-1) for i in range(n+1)], .018 if k % 6 else .04, 4, 'grey') for k in range(m+1)]; [M.rod(g(a*.55, b*.75), (0, -.4+.5*b, -1.0), .035, 5, 'grey') for a in S2 for b in S2]; M.box(.7, .9, .5, 0, -.1, -.95, .06, 'grey'); M.rod((0, -.6, -.6), (0, -.2, 1.7), .05, 6, 'grey'); M.box(.9, .22, .26, 0, -.12, 1.75, .04, 'grey'); M.pop()
    M.lathe([(.1, 43.3), (.1, 45.9), (.3, 45.95), (.3, 46.05), (.06, 46.1), (.06, 46.5), (.34, 46.55), (0, 46.6)], 0, 0, zc-.9, 'y', 14, 'grey')
    # aerial whips about her houses
    W = P('Whips'); W.crease = 30; out.append(W)
    for x, y, z, h in ((1.6, 29.2, -4.4, 5.2), (-1.9, 27.3, 2.2, 4.2), (.9, 29.7, 4.2, 4.5), (3.4, 15.66, -18.0, 5.2), (-3.4, 15.66, -18.0, 5.2), (3.7, 15.66, -31.0, 5.2), (-3.7, 15.66, -28.2, 5.2), (1.9, 18.0, -43.2, 4.0), (-1.9, 18.0, -37.6, 4.6)): W.lathe([(.09, 0), (.09, .25), (.035, .34), (.018, h), (0, h)], x, y, z, 'y', 8, 'grey')


def rigging(out):
    R = P('Rigging'); R.crease = 40; out.append(R); st = lambda a, b: stay(R, a, b); zf, zm = -6.0, -35.6
    for s in S2:
        for k in range(3): st((s*(7.7-.3*k), 38.9, zf), (s*(6.9-.3*k), 36.9, zm))                                                   # the aerials from yard to yard
        for k in range(6): st((s*(1.2+.55*k), 37.8, zf), (s*(2.0+.18*k), 27.3, -5.6-.25*k))                                         # halyards down to her flag deck
        for k in range(6): st((s*(3.6+.5*k), 37.8, zf), (s*(3.0+.15*k), 23.4, -7.2))
        for k in range(7): st((s*(1.4+.6*k), 35.8, zm), (s*(1.9+.3*k), FD+.9, -40.4-.3*k))
        st((s*7.6, 38.8, zf), (s*3.0, 26.5, 2.0)); st((s*7.8, 38.9, zf), (s*4.4, FD+1.5, -12)); st((s*6.9, 36.8, zm), (s*2.9, 24.0, -24.0)); st((s*6.9, 36.8, zm), (s*4.6, FD+.9, -47.6)); st((s*3.9, 41.2, -36.5), (s*4.0, FD+.9, -45.5))
        st((s*.9, 41.8, -4.2), (s*2.2, 27.4, 3.0)); st((s*.5, 46.8, -9.6), (s*6.6, 39.0, zf))
    for x in (-.35, .35): st((x, 46.9, -9.6), (x, 42.0, -35.2))
    st((0, 42.0, -4.1), (0, 29.7, 4.6))
SIDE = None
