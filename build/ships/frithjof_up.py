"""Steel Currents: Naval Battles. KMS Frithjof's upperworks (Remodeled), traced off the owner's five pictures of her (Jan 2027): one
camera each was solved for them off where her stem, stern, masts and directors stand, and the places and heights below were read through
them. A tall flat-walled block behind Bruno with an angular conning tower in its roof; the smooth oval tower with its closed bridge, the
lookouts' pod under that and the round foretop over it; the tall boxed director with its mattress forward; two ball directors a side; the
funnel under its slanted cap, her launches beside it; the barrel-roofed hangar with its floats and the track on top; a three-legged
mainmast; the after house. Plain plate all through. Outlines run up her port side. Metres."""
from common import *
from usn_battleship import side
from bismarck import arc_in
from scharnhorst_up import at_, deck_, plate_, rail_, sweep, stack, oval_, hoop, ladder, steps, ringbuoy, boom, solid, spot, whip
from kurfurst_up import arc
from hannover_up import M_, chest, reel
from traced import body as body_, plate3
from beowulf_up import eye, along, cutter, vent, barred, pane, mush, sight, floats, trunks, locker_, seat_, wallspot

D1, D3, D5, TB = 6.5, 11.85, 13.45, 24.55                # her low house's deck, the block's roof, the gun stand before her tower, the foretop's floor
HR, HT, FL, L2 = 11.55, 12.5, 16.2, 8.85                 # the hangar's wall and its crown, the funnel's platform, the after house's roof
MA, MB_ = 15.9, 19.9                                     # the lamps' stage and the nest on her mainmast
ZF, ZT, ZM = -6.3, 12.15, -40.2                          # her funnel's, tower's and mainmast's middles
S2_ = (1, -1); LAMPS = []; MD = None; GUNS = {}          # (frithjof.py hands over her weather deck and her guns)


def body(p, q, y0, y1, mat='grey', lid=True):
    "one plain wall round an outline, a dark foot to it, a lid on it"
    p.prism(q, y0, y1, mat, bottom=False, top=lid); f = (lambda x, z: y0(x, z)+.08) if callable(y0) else y0+.08; p.tube(at_(q, f), 1, mat='dark', sq=(.05, .2), closed=True) if callable(y0) else None
def whole(q): return mirror(q)
def pipe(p, pts, r=.07, mat='grey'): p.tube(pts, r, 8, mat)
def bars(p, a, b, ys, s):
    "slim stiffening bars run level along a wall"
    for y in ys: x0, z0, w = wallspot(a, b, .0); x1, z1, _ = wallspot(a, b, 1.0); d = (.03*math.sin(w), .03*math.cos(w)); p.tube([(s*(x0+d[0]), y, z0+d[1]), (s*(x1+d[0]), y, z1+d[1])], .035, 6, 'smooth')
def bottles(p, x, y, z, n, mat, s=1, h=1.5, pitch=.3, yaw=0.0):
    "gas bottles stood in a row"
    with p.at(T(x, y, z) @ RY(yaw)): [p.lathe([(.13, 0), (.13, h*.84), (.06, h*.93), (.06, h), (0, h)], (i-(n-1)/2)*pitch, 0, 0, 'y', 14, mat) for i in range(n)]
def aldis(p, x, y, z, yaw=0.0):
    "a pair of short sighting glasses in a white cradle on a box"
    with p.at(T(x, y, z) @ RY(yaw)): p.box(.62, .5, .5, 0, .25, 0, .05, 'smooth'); p.lathe([(.13, .5), (.1, .7), (.16, .78), (.16, .86), (0, .88)], 0, 0, 0, 'y', 16, 'smooth'); [p.lathe([(.12, -.3), (.13, -.1), (.13, .24), (.1, .3), (0, .3)], e, .96, 0, 'z', 16, 'smooth') for e in (-.16, .16)]; p.box(.5, .14, .2, 0, 1.1, 0, .04, 'smooth')


def bx_(p, x, y, z, w, h, l, yaw=0.0):
    "a plain locker stood at (x, z) on y"
    with p.at(T(x, y, z) @ RY(yaw)): p.box(w, h, l, 0, h/2-.01, 0, .05, 'grey'); p.box(w+.05, .05, l+.05, 0, h, 0, .02, 'grey')


# ---- her low house, the gun platforms on their drums in her waist -----------------------------------------------------------------------------
LOW = [(2.0, -60.6), (5.95, -53.3), (5.95, -50.0), (5.75, -43.9), (5.7, -41.9), (6.45, -41.2), (6.8, -40.0), (6.8, -33.6), (5.95, -32.6), (5.95, -19.6)]
FORE = [(5.95, 9.9), (5.95, 24.3), (6.0, 30.2), (6.9, 31.3), (7.1, 33.6), (6.85, 36.0), (6.2, 37.3), (4.9, 37.9), (4.4, 40.7)]
def lobe(z, r, cut, base):
    "how far out her gun platform reaches abreast z: a round under each twin, hollowed round the 5.5 cm's tubs between them"
    x = base
    for (a, b), q in zip(GUNS['dp128'], r):
        d = abs(z-b); x = max(x, a+math.sqrt(q*q-d*d)) if d < q else x
    for a, c in GUNS['aa55']:
        d = abs(z-c)
        if d < cut: x = min(x, max(base, a-math.sqrt(cut*cut-d*d)))
    return min(x, 14.55)
def lobes(z0, z1, *a, n=230): return [(lobe(lerp(z0, z1, i/n), *a), lerp(z0, z1, i/n)) for i in range(n+1)]
def low_house(out):
    A = P('Superstructure_Deck'); out.append(A); A.crease = 30; on = MD; G = GUNS['dp128']
    TOP = lobes(-18.95, 9.75, (3.1, 3.2, 3.25), 2.75, 7.8); FOOT = lobes(-18.3, 9.7, (3.05, 2.35, 2.35), 2.95, 7.6)
    o = LOW+[(7.2, -19.2)]+FOOT+[(7.2, 9.85)]+FORE; A.prism(whole(o), lambda x, z: on(x, z)-.08, D1-.06, 'grey', bottom=False, top=False); A.tube(at_(whole(o), lambda x, z: on(x, z)+.1), 1, mat='dark', sq=(.05, .24), closed=True)
    deck_(A, whole(LOW+[(5.95, -19.0), (5.9, 9.9)]+FORE[1:]), D1, .2, 'wood'); deck_(A, whole([(0, -19.0), (7.8, -19.0)]+TOP+[(7.8, 9.8), (0, 9.8)]), D1+.03, .24, 'deck')
    T_ = [(x, z) for x, z in TOP if z > -18.7 and z < 9.6]; mid = G[1][1]
    for s in S2_:
        # the fore drum's wall is carried up into a bulwark as far as the middle gun; abaft that two wires run round the rim
        w = [(s*(x-.03), z) for x, z in T_ if z > mid+2.2]; plate_(A, w, D1-.05, D1+.92, th=.08); A.tube(at_([(s*(x+.02), z) for x, z in T_ if z > mid+2.2], D1-.25), .05, 6, 'grey')
        rail_(A, [(s*(x-.12), z) for x, z in T_ if z < mid+2.3], D1+.03, 1.0, 1.25)
        for i, (x, z) in enumerate(G):
            A.lathe([(1.7, -.02), (1.7, .16), (1.6, .22), (0, .22)], s*x, D1+.03, z, 'y', 48, 'grey')
            if i: r = 2.35; A.lathe([(r, D1-1.0), (r+.14, D1-.7), (r+.75, D1-.28), (r+.8, D1-.2)], s*min(x, 12.1), 0, z, 'y', 56, 'grey') if i == 2 else None
            R = (3.06, 2.37, 2.37)[i]; [eye(A, s*(x+(R+.01)*math.sin(t)), 5.3, z+(R+.01)*math.cos(t), s*t, .16) for t in ((1.9,), (), (1.0,))[i]]
        for z in (mid-1.0, mid+1.0): eye(A, s*(min(14.55, G[1][0]+math.sqrt(2.35**2-1))+.01), 5.3, z, s*pi/2, .17)
        x, z = G[0]; ringbuoy(A, s*(x+3.13*math.sin(1.0)), 5.0, z+3.13*math.cos(1.0), 'x'); x, z = G[2]; ringbuoy(A, s*(x+2.42*math.sin(1.2)), 5.0, z+2.42*math.cos(1.2), 'x')
        bottles(A, s*12.35, on(12.3, 4.9), 4.35, 3, 'red', h=1.35, yaw=s*.5); bottles(A, s*12.5, on(12.5, -13.3), -13.4, 3, 'red', h=1.35, yaw=s*-.5); bottles(A, s*12.55, on(12.5, -14.9), -14.7, 2, 'blue', h=1.7, yaw=s*1.2)
        # the gangplanks laid from her deck to the drums' feet
        for (a, b), (c, d) in (((12.2, 5.1), (13.9, 4.1)), ((12.0, -17.3), (13.6, -19.0))): A.beam((s*a, on(a, b)+.75, b), (s*c, on(c, d)+.08, d), .42, .06, 'dark')
        # the plain walls: lights, doors, a bank of slats, the ladder up
        along(A, ((5.95, 10.4), (5.95, 24.0)), 5.35, (.1, .3, .52, .74, .93)) if s > 0 else None
        if s > 0:
            along(A, ((5.95, -50.0), (5.75, -43.9)), 5.45, (.04, .12, .22, .34, .62, .74, .9), .2); along(A, ((2.0, -60.6), (5.95, -53.3)), 5.45, (.1, .2, .3, .4, .74, .84, .93), .2); along(A, ((5.95, -53.3), (5.95, -50.0)), 5.55, (.14, .86), .18); along(A, ((6.8, -33.6), (6.8, -40.0)), 5.5, (.3, .7)); along(A, ((5.95, -32.6), (5.95, -19.6)), 5.45, (.1, .36, .5, .74))
            doors(A, (5.95, -32.6), (5.95, -19.6), 4.1, (.24, .62), .7, 1.6); doors(A, (5.95, -53.3), (5.95, -50.0), 4.15, (.5,), .7, 1.6); doors(A, (5.95, 10.4), (5.95, 24.0), 4.1, (.42, .84), .7, 1.6)
            [vent(A, (5.95, -32.6), (5.95, -19.6), a, b, 4.5, 5.5, 3, 1) for a, b in ((.82, .97),)]; [vent(A, (-5.95, -32.6), (-5.95, -19.6), a, b, 4.5, 5.5, 3, 1) for a, b in ((.82, .97),)]
        ladder(A, s*4.35, 4.2, D1, -55.9, 'z-') if False else None
        x, z, w = wallspot((2.0, -60.6), (5.95, -53.3), .58); A.push(T(s*x, 0, z) @ RY(s*w)); A.rungs(0, 4.1, D1+.0, .02, 'z+', .42, .33, .12); A.pop()
        steps(A, (s*7.35, on(7.3, 27.4), 27.4), (s*6.35, D1, 30.6), .74) if False else steps(A, (s*6.6, on(6.6, 26.2), 26.2), (s*6.45, D1, 30.1), .74)
        steps(A, (s*7.7, on(7.7, -22.4), -22.4), (s*7.7, D1, -19.1), .78); plate_(A, [(s*a, b) for a, b in ((5.75, -43.7), (5.7, -41.9), (6.45, -41.2), (6.8, -40.0))], D1-.05, D1+1.0, th=.07)
        # railings along the low deck, the screens about the light guns on it
        rail_(A, [(s*(x-.1), z) for x, z in LOW[:2]]+[(s*5.85, -50.6)], D1, 1.0, 1.5); rail_(A, [(s*(x-.1), z) for x, z in LOW[6:]], D1, 1.0, 1.5); rail_(A, [(s*(x-.1), z) for x, z in FORE[3:]], D1, 1.0, 1.4)
        q = [(5.9, -50.0), (5.72, -43.9), (4.9, -43.7)]; plate_(A, [(s*a, b) for a, b in q], D1-.05, D1+.9, th=.07); plate_(A, [(s*5.9, -50.0), (s*4.6, -50.1)], D1-.05, D1+.8, th=.07)
        [pipe(A, [(s*6.02, 5.0, -48.9+e), (s*5.95, 7.9, -46.7+e)], .13) for e in (0, .75)]; bx_(A, s*5.2, D1, -51.2, 1.1, .8, 1.6, 0); bx_(A, s*5.1, D1, -42.7, .8, .9, 1.0, 0)
        for x, z in [(s*q[0], q[1]) for q in GUNS['low']]: seat_(A, x, D1, z, .95)
        [(A.box(1.5, 1.0, 1.0, s*x, D1+.5, z, .06, 'grey')) for x, z in ((5.9, 33.6),)]; bx_(A, s*6.1, D1, 36.0, 1.0, .9, 1.5, 0); locker_(A, s*6.3, D1, 34.9, 1.5, .8, 1.0, s*.3)
        reel(A, s*5.85, D1, 31.6, .8, 1.1, 'x')
        # the carley rafts on their racks along the hangar's foot, oars lashed across
        for z in (-20.6, -24.0, -28.6, -31.3):
            x = s*6.3; A.push(T(x, D1+1.15, z) @ RZ(s*-.1)); q = [(.0, a, b) for a, b in [(c*.72+.26*math.cos(t), d*.5+.26*math.sin(t)) for c, d, t0 in ((1, 1, 0), (-1, 1, pi/2), (-1, -1, pi), (1, -1, 3*pi/2)) for t in [t0+pi/2*k/4 for k in range(5)]]]; A.tube([(0, a, b) for _, a, b in q], .17, 10, 'smooth', closed=True); A.cube(.05, 1.5, 1.2, -s*.1, 0, 0, 'dark'); [A.tube([(s*.08, -.9, b), (s*.08, .35, b)], .035, 6, 'wood') or A.box(.05, .55, .16, s*.08, .6, b, .02, 'wood') for b in (-.28, .26)]; A.pop(); [A.beam((s*5.9, on(6, z)+.1 if False else D1-.3, z+e), (s*6.25, D1+.3, z+e), .08, .1, 'grey') for e in (-.5, .5)]
    A.lathe([(1.7, -.02), (1.7, .16), (1.6, .22), (0, .22)], 0, D1, GUNS['c128'], 'y', 48, 'grey'); [bx_(A, s*3.3, D1, -56.9, .9, .8, 1.3, 0) for s in S2_]


# ---- the long block behind Bruno, her conning tower in it, the gallery down its sides ------------------------------------------------------------
HO = [(5.05, 4.9), (5.05, 19.0), (5.9, 20.4), (5.9, 28.75), (2.4, 35.4), (0, 35.47)]
GA = [(6.45, 22.6), (6.62, 21.4), (6.85, 19.0), (8.05, 11.8), (8.1, 6.2), (7.5, 5.15), (5.05, 5.1)]
def block(out):
    B = P('Bridge'); out.append(B); B.crease = 26; o = whole(HO); body(B, o, lambda x, z: MD(x, z)-.05, D3-.1, lid=False); deck_(B, o, D3, .12, 'deck')
    f = [(5.9, 27.4), (5.9, 28.75), (2.4, 35.4)]; f = f+[(-x, z) for x, z in f[::-1]]; plate_(B, f, D3-.14, 13.24, th=.1); [B.side([(0, D3), (0, 13.1), (-.42, D3)], .05, 0, mat='grey') for _ in ()]
    A_, C_, W_ = (2.4, 35.4), (5.9, 28.75), (5.9, 20.4)
    for s in S2_:
        X = 'x+' if s > 0 else 'x-'; bars(B, C_, A_, (12.3, 10.75, 9.2, 7.55), s); bars(B, W_, C_, (9.6, 8.1), s)
        x, z, w = wallspot(C_, A_, .1); B.push(T(s*x, 0, z) @ RY(s*w)); B.cube(.52, 12.1-D1, .04, 0, (12.1+D1)/2, .005, 'deck'); B.rungs(0, D1+.2, 12.0, .03, 'z+', .44, .3, .08); B.pop()
        rail_(B, [(s*5.82, 27.4), (s*5.82, 23.2)], D3, 1.35, .85); ringbuoy(B, s*5.95, 12.6, 25.2, 'x'); B.box(.1, .28, 2.5, s*5.97, D3+.22, 25.9, .02, 'red')
        # the gallery: its deck, the long bulwark in its three runs, open stagings under it
        g = [(5.0, 22.6)]+GA; q = side(g, s); deck_(B, q, D3, .16, 'deck'); tp = lambda x, z: lerp(12.42, 12.92, (z-5.1)/17.5)
        a = [(5.9, 22.6), (6.45, 22.6), (6.62, 21.4)]; b = [(6.62, 21.4), (6.85, 19.0), (8.05, 11.8), (8.1, 6.2), (7.5, 5.15), (5.05, 5.1)]; plate_(B, side(a, s), 10.9, tp, th=.09); B.prism(side([(5.85, 22.57), (6.42, 22.57), (6.58, 21.4), (6.6, 20.6), (5.85, 20.6)], s), 10.92, 11.0, 'grey'); plate_(B, side([(6.6, 21.4), (6.62, 20.6), (5.9, 20.6)], s), 10.9, D3-.4, th=.06); plate_(B, side(b, s), D3-.55, tp, th=.09); B.prism(side([(5.0, 22.5)]+[(x-.04, z) for x, z in a[1:]]+[(x-.04, z) for x, z in b[1:-1]]+[(5.0, 5.2)], s), D3-.54, D3-.44, 'grey')
        B.box(.9, .42, 1.3, s*6.9, 12.05, 19.9, .04, 'grey') if False else None; B.cube(.05, .34, 1.1, s*7.27, 12.35, 16.9, 'red'); B.lathe([(.24, 0), (.3, .1), (.3, .5), (.22, .56), (.22, .7), (.3, .76), (0, .85)], s*7.3, 11.95, 16.1, 'y', 18, 'smooth')
        for z, x1, d in ((21.6, 6.5, 2.1), (17.6, 6.9, 2.0), (26.3, 6.9, 1.7)):
            x0 = 5.9 if z > 20 else 5.05; yb = D3-.5-d; [B.rod((s*x1, D3-.5, z+e), (s*x1, yb, z+e), .035, 6, 'rail') for e in (-.8, .8)]; B.cube(x1-x0, .05, 1.6, s*(x0+x1)/2, yb, z, 'grey'); [B.rod((s*x1, yb+v, z-.8), (s*x1, yb+v, z+.8), .025, 5, 'rail') for v in (.5, 1.0)]; [B.rod((s*x0, yb+v, z+e), (s*x1, yb+v, z+e), .025, 5, 'rail') for v in (.5, 1.0) for e in (-.8, .8)]; B.rod((s*x0, yb-.7, z), (s*x1, yb, z), .035, 6, 'rail')
        pipe(B, [(s*5.95, 9.3, 27.9), (s*6.6, 10.4, 25.5), (s*6.65, 11.2, 23.2)], .045); B.cube(.8, .05, 3.2, s*6.3, D3-.08, 25.2, 'grey')
        for z in (15.2, 11.6, 7.6): pipe(B, [(s*5.05, D3-2.1, z), (s*(min(7.7, 6.5+(19.0-z)*.2)), D3-.55, z)], .07)
        # the director's stalk comes up through it; the inner screen, two sights in it
        q = side([(4.35, 24.9), (4.75, 24.85), (5.05, 24.55), (5.15, 24.0), (5.3, 21.6), (5.95, 18.3), (6.2, 17.2)], s); plate_(B, q, D3-.02, lambda x, z: lerp(13.45, 13.72, (z-17.2)/7.5), th=.08); aldis(B, s*4.6, D3+.55, 23.6, s*.9); aldis(B, s*4.85, D3+.55, 21.3, s*1.1); aldis(B, s*6.2, D3+.4, 21.9, s*.9); aldis(B, s*6.5, D3+.4, 18.5, s*1.2); [B.box(.5, .55, .5, s*x, D3+.27, z, .04, 'grey') for x, z in ((4.6, 23.6), (4.85, 21.3), (6.2, 21.9), (6.5, 18.5))]
        # the lower tier of lights, and the doors
        if s > 0:
            along(B, C_, 11.2, ()) if False else None
            along(B, (C_, A_), 11.35, (.72,)); along(B, (C_, A_), 9.95, (.3, .55, .77, .9)); along(B, (C_, A_), 8.25, (.5, .6, .7), .15); along(B, (W_, C_), 10.1, (.14, .34, .56, .86)); along(B, (W_, C_), 8.6, (.1, .2, .5, .7)); along(B, (W_, C_), 5.3, (.16, .5)); along(B, (W_, C_), 7.1, (.3, .9), .15)
            along(B, ((5.05, 5.0), (5.05, 19.0)), 9.9, (.12, .28, .36, .47, .55, .63, .74, .84, .93)); along(B, ((5.05, 5.0), (5.05, 19.0)), 8.1, (.3, .52, .74, .92)); [vent(B, (5.05, 5.0), (5.05, 19.0), a, b, 7.2, 7.75, 2, 1) for a, b in ((.1, .3),)]; [vent(B, (-5.05, 5.0), (-5.05, 19.0), a, b, 7.2, 7.75, 2, 1) for a, b in ((.1, .3),)]
            along(B, ((2.4, 35.4), (0, 35.47)), 11.45, (.3, .6, .86), .14); along(B, ((2.4, 35.4), (0, 35.47)), 9.9, (.35, .8)); doors(B, W_, C_, D1+.9, (.18,), .6, 1.1)
        pipe(B, [(s*5.1, D1+.35, 30.6), (s*2.85, D1+.35, 34.25)], .17, 'smooth')
        # the tall locker-house at her side, a ladder up its after face
        q = side([(5.85, 24.35), (6.05, 24.3), (7.05, 21.95), (5.85, 21.9)], s); B.prism(q, MD(6, 23)-.05, 6.72, 'grey', bottom=False); B.prism([(x*1.004, z) for x, z in q], 6.72, 6.8, 'deck'); x, z, w = wallspot((7.05, 21.95), (6.05, 24.3), .22); B.push(T(s*x, 0, z) @ RY(s*w)); B.rungs(0, 3.95, 6.9, .02, 'z+', .42, .33, .12); B.pop()
        # the gun stand before her tower
        ladder(B, s*4.72, D3+.1, D5, 14.9, X); steps(B, (s*5.4, D3, 19.7), (s*4.35, D5, 17.0), .6); [pipe(B, [(s*(5.0+.0), D3+.3, 18.3-e), (s*5.05, 14.9, 16.6-e)], .13, 'smooth') for e in (0, .5)]; seat_(B, s*GUNS['tower'][0], D5, GUNS['tower'][1], .95)
        [bx_(B, s*x, D3, z, .8, .8, 1.3, 0) for x, z in ((3.9, 21.2), (4.5, 7.0), (3.5, 6.2))]; B.box(1.0, .7, 2.1, s*3.2, D3+.36, 19.6, .05, 'smooth')
        # the winch for her derrick on its flared column at the gallery's end
        x, z = s*6.5, 6.5; B.lathe([(.62, D3-.9), (.62, D3+.5), (.72, D3+.75), (1.05, D3+1.35), (1.05, D3+1.42)], x, 0, z, 'y', 30, 'grey'); B.box(1.7, .2, 3.6, x, D3+1.5, z, .05, 'grey'); body_(B, [[(x+a, v, z+b) for a, b in ((-.8, -1.7), (.8, -1.7), (.8, 1.1), (-.8, 1.1))] for v in (D3+1.6, D3+2.5)], caps=True) if False else None; B.side([(1.5, D3+1.6), (1.5, D3+2.1), (.5, D3+2.7), (-.1, D3+2.7), (-.1, D3+1.6)], 1.4, x, mat='grey') if False else B.box(1.4, 1.05, 1.5, x, D3+2.1, z+.75, .1, 'grey'); B.box(.5, .5, .5, x-.1*s, D3+2.85, z+.8, .04, 'grey')
        for e in (-.5, .1): B.lathe([(0, -.28), (.62, -.28), (.66, -.2), (.5, -.16), (.5, .16), (.66, .2), (.62, .28), (0, .28)], x, D3+2.55, z-.75+e*1.0, 'z', 30, 'smooth')
        B.rod((x, D3+2.5, z-1.5), (x+s*.2, D3+2.6, z-2.5), .09, 10, 'smooth')
    # the stand itself, its front wall slit with lights, its bulwark falling away from the tower
    k = whole([(4.3, 11.9), (4.72, 12.6), (4.72, 17.0), (4.15, 17.72), (0, 17.9)]); B.prism(k, D3-.02, D5-.06, 'grey', bottom=False); deck_(B, k, D5, .12, 'deck'); w = [(4.72, 15.9), (4.72, 17.0), (4.15, 17.72), (1.3, 17.84)]; plate_(B, w+[(-x, c) for x, c in w[::-1]], D5-.1, lambda x, z: D5+2.15-1.25*min(1, max(0, (abs(x)-1.3)/2.9)), th=.08); [eye(B, x, 12.65, 17.92, 0, .17) for x in (-3.3, -1.1, 1.1, 3.3)]; along(B, ((4.72, 12.6), (4.72, 17.0)), 12.6, (.2, .5, .82))
    # her conning tower: an angular fore part with a pale eave, the round after part a step higher under a fat eave of its own
    zc = 24.45; R = 3.45; c = [(0, 33.62), (1.55, 33.6), (3.3, 30.3), (3.32, 27.9)]; af = [(R*math.sin(t), zc+R*math.cos(t)) for t in [lerp(.35, pi, i/30) for i in range(31)]]
    o = whole(c+[(3.3, 24.6), (0, 24.5)]); fy = lambda x, z: lerp(14.45, 14.0, min(1, max(0, (z-28.4)/5.2)))
    B.prism(o, D3, lambda x, z: fy(x, z)-.28, 'grey', bottom=False, top=False); q = [(x, fy(x, z), z) for x, z in o]; B.loft([[(x*1.0, v-.28, z) for x, v, z in q], [(x*1.03, v-.18, 27+(z-27)*1.02) for x, v, z in q], [(x*1.03, v-.04, 27+(z-27)*1.02) for x, v, z in q], [(x*.97, v+.02, 27+(z-27)*.985) for x, v, z in q]], 'smooth', caps=False); B.loft([[(x*.975, v+.02, 27+(z-27)*.99) for x, v, z in q], [(x*.3, v+.14, 27+(z-27)*.5) for x, v, z in q]], 'deck', caps=True)
    m = whole([(x, z) for x, z in af][::-1]); B.prism(m, D3, 14.5, 'grey', bottom=False, top=False); r = lambda v, f: [(x*f, v, zc+(z-zc)*f) for x, z in m]; B.loft([r(14.3, 1.0), r(14.36, 1.045), r(14.56, 1.05), r(14.74, 1.0), r(14.8, .93)], 'smooth', caps=False); B.loft([r(14.79, .935), r(14.88, .6)], 'deck', caps=True)
    B.loft([[(x, v, z) for x, z in q] for v, q in ((13.72, [(-1.58, 33.66), (1.58, 33.66), (1.56, 33.5), (-1.56, 33.5)]), (13.86, [(-1.66, 33.86), (1.66, 33.86), (1.6, 33.3), (-1.6, 33.3)]), (14.02, [(-1.64, 33.8), (1.64, 33.8), (1.6, 33.2), (-1.6, 33.2)]), (14.16, [(-1.5, 33.35), (1.5, 33.35), (1.5, 33.0), (-1.5, 33.0)]))], 'smooth', caps=True)
    for s in S2_:
        for z in (26.0, 27.0, 28.0): B.box(.3, .26, .5, s*3.36, 14.2, z+.6, .05, 'smooth')
        for t in (.3, .72): x, z, w_ = wallspot((3.3, 30.3), (1.55, 33.6), t); B.push(T(s*x, 13.0, z) @ RY(s*w_)); B.cube(.7, .26, .06, 0, 0, .02, 'grey'); B.cube(.56, .13, .04, 0, 0, .05, 'black'); B.pop()
        x = s*3.4; B.push(T(x, 0, 29.1) @ RY(s*pi/2)); B.box(.8, 1.5, .3, 0, 12.9, .05, .04, 'grey'); [B.cube(.22, .5, .05, e, 13.1, .22, 'black') for e in (-.2, .2)]; B.pop(); B.door(s*(R+.02), D3+.1, 25.6, 'x+' if s > 0 else 'x-', .7, 1.6)
        [B.box(.45, .4, .4, s*a, v, z, .05, 'smooth') for a, v, z in ((1.1, 14.42, 30.9), (2.35, 14.5, 29.2), (2.6, 14.9, 26.2))]; B.lathe([(.16, 0), (.16, .2), (.1, .3), (0, .34)], s*.9, 14.2, 32.0, 'y', 16, 'smooth')
    [B.cube(.55, .13, .05, x, 13.0, 33.64, 'black') for x in (-.9, 0, .9)]
    z = 23.58; B.lathe([(1.62, 0), (1.62, .12), (1.5, .16), (1.5, 2.1), (1.55, 2.14), (1.55, 2.2), (1.4, 2.26), (0, 2.34)], 0, 14.72, z, 'y', 60, 'grey'); arms(B, 0, 15.75, z+.1, 4.0, 1.45); ladder(B, .0, 14.9, 16.9, z-1.5, 'z-'); mush(B, -.35, 17.0, z-.1, .78); B.rod((.45, 17.0, z), (.45, 18.5, z), .05, 7, 'grey'); B.beam((.45, 18.5, z-.9), (.45, 18.5, z+.9), .06, .06, 'grey')
    dome_(B, 'fore')
def arms(p, x, y, z, half, root, r=.27, yaw=0.0):
    "a rangefinder's two arms: a boss at each root, a plain tube, a fat end with its glass"
    with p.at(T(x, y, z) @ RY(yaw)):
        for s in S2_: p.lathe([(.55, root-.3), (.55, root+.06), (.46, root+.14), (r, root+.2), (r, half-.95), (r*1.32, half-.88), (r*1.32, half-.06), (r*1.2, half), (0, half)], 0, 0, 0, 'x' if s > 0 else '-x', 26, 'grey'); p.lathe([(r*.7, 0), (r*.7, r*1.4), (0, r*1.4)], s*(half-.46), 0, 0, 'z', 18, 'black'); p.tube([(s*root, r+.06, 0), (s*(half-1.0), r+.06, 0)], .04, 6, 'grey')
def dome_(p, which):
    "a flak director in a great ball on a round stalk: a girdle under it, seams over its crown, a hollow cut fore and aft that its finder looks out of"
    x, z, c, foot = (6.0, 10.5, 15.62, D1) if which == 'fore' else (7.45, -10.05, 11.45, D1)
    r, R = (1.52, 2.08) if which == 'fore' else (1.28, 2.04); y1 = c-1.5
    for s in S2_:
        p.lathe([(r+.12, foot), (r+.06, foot+.1), (r, foot+1.2), (r, y1-1.3), (r+.05, y1-1.26), (r+.05, y1-1.2), (r, y1-1.14), (r, y1-.1), (r+.06, y1), (r+.1, y1+.1)]+[(R*math.cos(t), c+R*math.sin(t)) for t in [lerp(-.62, pi/2, i/26) for i in range(27)]], s*x, 0, z, 'y', 64, 'grey'); p.lathe([(r+.03, y1-1.0), (r+.05, y1-.95), (r+.12, y1-.1)], s*x, 0, z, 'y', 64, 'deck')
        p.lathe([(R-.03, -.04), (R+.03, -.03), (R+.03, .03), (R-.03, .04)], s*x, c, z, 'y', 64, 'grey'); [p.tube([(s*x+(R+.006)*math.cos(t)*math.sin(a), c+(R+.006)*math.sin(t), z+(R+.006)*math.cos(t)*math.cos(a)) for t in [lerp(.03, 1.42, i/10) for i in range(11)]], .016, 4, 'grey') for a in (pi/2, -pi/2, .75, -.75, 2.4, -2.4)]
        p.lathe([(.2, 0), (.2, .1), (.1, .14), (.1, .42), (.17, .46), (.17, .56), (0, .6)], s*x, c+R-.02, z, 'y', 18, 'grey')
        for q in (0, pi):
            with p.at(T(s*x, c+.5, z) @ RY(q)): p.loft([[(a, b, math.sqrt(max(.01, R*R-a*a-(b+.5)**2))+.014) for a, b in [(k*1.02*math.cos(t), .05+k*.72*math.sin(t)**.85) for t in [pi*i/18 for i in range(19)]]] for k in (1, .6, .1)], 'deck', caps=False); p.lathe([(.27, R-.6), (.27, R+.1), (.32, R+.14), (.32, R+.42), (.22, R+.47), (0, R+.47)], 0, .3, 0, 'z', 24, 'grey'); p.lathe([(.18, 0), (.18, .02), (0, .02)], 0, .3, R+.47, 'z', 16, 'black')


# ---- her tower ------------------------------------------------------------------------------------------------------------------------------
TW = (2.05, 3.22, .4)                                    # the trunk: half broad, half long, how square
def tower_(out):
    B = P('Tower'); out.append(B); B.crease = 30; z = ZT; hw, hl, sq = TW; y = D3
    stack(B, [(y, hw*1.04, hl*1.02, 0), (18.5, hw, hl, 0), (TB, hw, hl, 0)], z, sq=sq, caps=False); [hoop(B, hw, hl, z, v, .03, sq) for v in (16.3, 22.3, 23.7)]
    for s in S2_:
        for v, q in ((23.0, .9), (23.0, .35), (13.3, .35), (16.0, .3), (16.9, .0), (16.0, -.85)): x, c, w_ = spot(hw, hl, z, sq, q); eye(B, s*x, v, c, s*w_, .18)
        x, c, w_ = spot(hw, hl, z, sq, .1); B.push(T(s*x, D3+.1, c) @ RY(s*w_)); B.door(0, 0, 0, 'z+', .74, 1.7); B.pop()
        x, c, w_ = spot(hw, hl, z, sq, -.32); B.push(T(s*x, 0, c) @ RY(s*w_)); B.cube(.52, 4.2, .05, 0, 22.3, .0, 'deck'); B.rungs(0, 20.1, 24.3, .03, 'z+', .44, .33, .08); B.pop()
    # the lookouts' pod under her bridge: round before with a rolled rim, a wedge back to the tower, a round-topped shelter open at its ends
    zc = 18.05; q = ring_of(0, zc, 1.0, n=44); B.loft([[(x*r, v, zc+(c-zc)*r) for x, c in q] for v, r in ((16.62, 1.25), (16.72, 1.36), (17.52, 1.58), (17.64, 1.72), (17.74, 1.74), (17.76, 1.6), (17.6, 1.56))], 'grey', caps=True)
    B.prism([(1.3, 14.0), (1.45, 17.6), (-1.45, 17.6), (-1.3, 14.0)], 16.66, 17.72, 'grey'); h = [(19.2, 17.6), (19.28, 18.0), (19.16, 18.4), (18.85, 18.62), (18.4, 18.72), (17.2, 18.72), (17.0, 18.5), (17.0, 17.6)]; B.side(h, 2.4, 0, mat='smooth'); [B.side([(18.1+(a-18.1)*1.02, 18.1+(b-18.1)*1.05) for a, b in h], .08, x, mat='smooth') for x in (-1.18, -.4, .4, 1.18)]
    for s in S2_:
        pane(B, s*1.24, 18.15, 18.3, s*pi/2, .42, .5, False) if False else B.cube(.05, .5, .42, s*1.21, 18.15, 18.2, 'black'); B.lathe([(.24, 0), (.24, .55), (.3, .6), (.3, .9), (0, .92)], s*1.2, 17.95, 17.5, 'x' if s > 0 else '-x', 18, 'smooth')
        for a, b in (((.95, 19.1), (.5, 16.2)), ((.95, 16.9), (.9, 18.4)), ((.7, 17.3), (1.3, 15.9))): B.rod((s*a[0], 16.66, a[1]), (s*b[0], 14.0, b[1]), .055, 7, 'grey')
        rail_(B, [(s*1.5, 17.4), (s*2.2, 16.9), (s*2.2, 15.6)], 16.7, 1.0, .7)
    # her bridge, flat-sided: a broad front bowed a little, a hard corner each side; five square windows before, two a side, a pale eased roof
    BY, BE = 18.56, 20.8; F = [(3.1, 12.74), (3.1, 16.3), (3.02, 16.42), (1.6, 16.95), (.6, 17.08), (0, 17.1)]; o = whole(F); k = lambda v, e, f=1.0: [(x*f, v, 14.0+(c-14.0)*f) for x, c in outset(o, e, True)]
    B.prism(o, BY+.1, BE, 'grey', bottom=False, top=False); B.loft([k(BY, -.08), k(BY+.1, 0)], 'grey', caps=True); B.tube(k(BY+.42, .0), .035, 5, 'grey', closed=True); B.tube(k(19.62, .0), .02, 5, 'grey', closed=True) if False else None
    B.loft([k(BE-.02, 0), k(BE, .07), k(BE+.1, .07), k(BE+.16, .0), k(BE+.5, 0, .9), k(BE+.58, 0, .7)], 'smooth', caps=True)
    def light(x, c, way): B.push(T(x, 20.08, c) @ RY(way)); B.cube(.98, .84, .03, 0, 0, 0, 'black'); B.tube([(a*.49, b*.42, .01) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], .035, 6, 'grey', closed=True); B.cube(.62, .5, .02, .05, 0, .02, 'dark'); B.pop()
    fz = table([(0, 17.1), (.6, 17.08), (1.6, 16.95), (3.02, 16.42)])
    for x in (-2.42, -1.21, 0, 1.21, 2.42): d = (fz(abs(x)+.1)-fz(max(0, abs(x)-.1)))/.2 if x else 0; light(x, fz(abs(x))+.02, -math.atan(d)*(1 if x > 0 else -1))
    for s in S2_:
        [light(s*3.12, c, s*pi/2) for c in (15.72, 14.42)]; pipe(B, [(s*1.15, 21.75, 17.3), (s*1.1, 23.9, 14.8)], .05)
        # the open walk round the tower abaft it, and the wing: a flat-sided box hung out over the gallery
        q = side([(2.0, 12.74), (3.1, 12.74), (3.1, 9.0), (2.7, 8.2), (.9, 8.0), (.9, 9.2)], s); deck_(B, q, BY+.2, .14, 'deck'); w = side([(3.1, 12.74), (3.1, 12.1)], s); plate_(B, side([(3.1, 12.74), (3.1, 9.0), (2.7, 8.2), (1.9, 8.05)], s), BY-.02, 19.99, th=.08)
        V = [(s*a, v, c) for v in (BY-.05, 19.99) for a, c in ((3.06, 12.6), (5.3, 11.3), (5.3, 9.5), (3.06, 8.3))]; solid(B, V, [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (0, 1, 2, 3)]); B.prism(side([(3.0, 12.5), (5.24, 11.25), (5.24, 9.55), (3.0, 8.4)], s), BY+.1, BY+.24, 'deck'); [B.beam(tuple(V[4+i]), tuple(V[4+j]), .1, .1, 'grey') for i, j in ((0, 1), (1, 2), (2, 3))]
        sight(B, s*4.35, BY+.24, 10.5, s*1.2, 1.0); B.lathe([(.2, 1.3), (.2, 1.9), (.32, 1.95), (.32, 2.5), (0, 2.55)], s*4.4, BY-.0, 9.9, 'x' if s > 0 else '-x', 18, 'smooth') if False else None; B.cube(.8, 1.0, .06, s*4.2, 19.3, 11.98, 'grey') if False else None; B.box(.62, .8, .6, s*3.5, 19.1, 9.2, .05, 'grey')
        pipe(B, [(s*2.15, 17.0, 12.0), (s*4.6, BY-.05, 10.8)], .07)
    # the lamp's stage over it: a round shelf with wires, a deep wedge behind it back to the tower
    zl = 18.1; m = whole([(1.3, 15.0), (1.25, 17.0)]+[(1.55*math.cos(t), zl+1.55*math.sin(t)) for t in [lerp(-.5, pi/2, i/16) for i in range(17)]]); deck_(B, m, 21.75, .16, 'deck'); [B.beam((s*1.0, 21.6, 14.9), (s*.9, 21.6, 18.9), .1, .18, 'grey') for s in S2_]; [B.rod((s*1.0, 21.55, 18.4), (s*1.1, BE+.5, 16.6), .05, 7, 'grey') for s in S2_]; rail_(B, [(x*.97, c) for x, c in m if c > 15.6], 21.75, 1.05, .6); LAMPS.append((0, 21.75, zl)); B.lathe([(.95, -.02), (.95, .08), (0, .08)], 0, 21.75, zl, 'y', 32, 'grey'); B.beam((-.8, 21.68, 18.9), (-1.8, 21.72, 19.8), .3, .1, 'grey'); B.lathe([(.14, 0), (.14, .3), (0, .34)], -1.75, 21.74, 19.75, 'y', 14, 'smooth')
    # her foretop: a wide round gallery with a flared lip, dark aerial panels let into its side, notched where its after wings begin, a low house on it
    zt, R = 11.55, 5.05; g = [(1.6, 7.3), (3.1, 7.25), (3.95, 8.1), (4.35, 9.5), (4.4, 10.15), (4.75, 10.2)]+[(R*math.cos(t), zt+(R-.15)*math.sin(t)) for t in [lerp(-.24, pi/2, i/26) for i in range(27)]]; m = whole(g); k = lambda v, e, f=1.0: [(a*f, v, zt+(b-zt)*f) for a, b in outset(m, e, True)]
    deck_(B, m, TB, .14, 'deck'); B.loft([k(TB-.3, -.05, .74), k(TB-.12, 0, .97), k(TB+.12, 0), k(TB+1.06, .02), k(TB+1.22, .15), k(TB+1.3, .15), k(TB+1.3, .05), k(TB+1.0, -.07), k(TB, -.07)], 'grey', caps=False); B.add(k(TB-.3, -.05, .74), [tuple(range(len(m)))[::-1]], 'grey'); B.tube(k(TB+1.28, .16), .05, 6, 'dark', closed=True)
    for a in (.28, 1.2, -.28, -1.2):
        x, c = R*math.sin(a), zt+(R-.15)*math.cos(a)
        with B.at(T(x*1.004, TB+.56, c+.02) @ RY(a)): B.cube(1.5, .96, .05, 0, 0, .0, 'dark'); [B.lathe([(.3, 0), (.28, .05), (0, .07)], e*.3, e*.17, .02, 'z', 20, 'smooth') for e in (-1, 1)]; B.beam((-.2, -.14, .05), (.2, .14, .05), .08, .05, 'smooth'); B.tube([(a_*.75, b*.48, .02) for a_, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], .03, 5, 'grey', closed=True)
    h = [(1.5, 8.15), (2.1, 9.0), (2.2, 12.0), (1.9, 14.0), (1.2, 14.6), (0, 14.66)]; h = whole(h); HK = lambda v, e: [(a, v, b) for a, b in outset(h, e, True)]; B.prism(h, TB, TB+2.3, 'grey', bottom=False, top=False); B.loft([HK(TB+2.28, 0), HK(TB+2.3, .05), HK(TB+2.42, .05), HK(TB+2.46, -.04), HK(TB+2.52, -1.2)], 'deck', caps=True); B.tube(HK(TB+2.36, .06), .045, 6, 'grey', closed=True)
    for s in S2_:
        for a, b, ts in (((2.2, 12.0), (1.9, 14.0), (.2, .8)), ((2.1, 9.0), (2.2, 12.0), (.3, .8))): [(B.push(T(s*x, TB+1.65, c) @ RY(s*w_)), B.cube(.5, .13, .05, 0, 0, .02, 'black'), B.pop()) for x, c, w_ in [wallspot(a, b, t) for t in ts]]
        x, c, w_ = wallspot((2.2, 12.0), (1.9, 14.0), .5); B.push(T(s*x, TB+.1, c) @ RY(s*w_)); B.cube(.34, .95, .05, 0, .6, .02, 'dark'); B.pop(); B.box(.5, .45, .5, s*1.25, TB+2.7, 13.5, .05, 'smooth'); B.box(.5, .4, .5, s*1.65, TB+2.65, 10.0, .05, 'smooth')
        for x, c, a in ((3.35, 14.2, .8), (4.0, 12.6, 1.1), (1.9, 15.4, .3), (3.3, 8.6, 2.2)): aldis(B, s*x, TB+.55, c, s*a); B.box(.5, .55, .5, s*x, TB+.27, c, .04, 'grey')
        pipe(B, [(s*2.6, 23.85, 9.9), (s*6.0, 23.0, 6.15)], .07, 'smooth'); pipe(B, [(s*1.1, 24.6, 5.5), (s*6.2, 24.95, 1.7)], .06, 'smooth')
    pipe(B, [(-2.6, 25.3, 15.6), (-4.0, 25.8, 20.3)], .07, 'smooth')
    # the girder abaft it that holds the foremast, a railed walk on it
    for s in S2_: B.side([(8.6, 23.55), (8.9, 24.4), (5.2, 24.55), (5.2, 24.25)], .08, s*.85, mat='grey'); [B.cube(.1, .32, .3, s*.86, 24.2-.0*i, 8.1-.75*i, 'dark') for i in range(3)]
    deck_(B, [(.95, 8.6), (.95, 5.0), (-.95, 5.0), (-.95, 8.6)], 24.6, .08); rail_(B, [(.9, 7.2), (.9, 5.05), (-.9, 5.05), (-.9, 7.2)], 24.6, 1.1, .75); B.box(1.5, .5, 1.0, 0, TB+2.65, 8.3, .05, 'grey')
    # her main director: a round neck, the finder's arms in square roots, the tall plain box with its flared lip, the mattress hung before it
    z = 10.96; b = [(1.32, z-1.5), (1.37, z-1.45), (1.37, z+1.5), (1.32, z+1.55)]; bx = lambda v, e=0: [(x, v, c) for x, c in outset(whole(b), e, True)]
    B.lathe([(1.42, 0), (1.42, .12), (1.3, .2), (1.3, 1.6)], 0, TB+2.45, z, 'y', 52, 'grey'); B.loft([bx(28.3, -.2), bx(28.5, -.14), bx(29.5, -.14)], 'grey', caps=True); B.lathe([(1.3, 26.9), (1.3, 28.4)], 0, 0, z, 'y', 52, 'grey')
    B.loft([bx(29.49), bx(33.0), bx(33.12, .17), bx(33.3, .2)], 'grey', caps=False); B.add(bx(29.49), [(0, 1, 2, 3, 4, 5, 6, 7)[:len(bx(0))][::-1]], 'grey'); B.add(bx(33.08, 0), [tuple(range(len(bx(0))))], 'grey'); B.tube(bx(33.3, .17), .04, 6, 'grey', closed=True); B.tube(bx(31.9, .0), .025, 5, 'grey', closed=True); [B.lathe([(.2, 0), (.2, .22), (0, .25)], e*.6, 33.08, z+.4*e, 'y', 16, 'dark') for e in S2_]
    for s in S2_: B.box(1.1, 1.15, 1.25, s*1.55, 28.72, z+.25, .08, 'smooth')
    arms(B, 0, 28.6, z+.35, 5.8, 2.05, .23)
    x0 = 1.98; zf = z+2.1
    for y0, y1, n in ((31.1, 33.28, 3), (28.72, 31.0, 2)):
        B.cube(2*x0, y1-y0, .05, 0, (y0+y1)/2, zf, 'black'); [B.beam((lerp(-x0, x0, i/8), y0, zf+.05), (lerp(-x0, x0, i/8), y1, zf+.05), .06, .05, 'dark') for i in range(9)]; [B.beam((-x0, lerp(y0, y1, j/n), zf+.06), (x0, lerp(y0, y1, j/n), zf+.06), .07, .06, 'dark') for j in range(n+1)]
        if n == 2: [B.lathe([(.2, 0), (.18, .04), (0, .05)], lerp(-x0, x0, (i+.5)/7), v, zf+.06, 'z', 14, 'slate') for i in range(7) for v in (30.72, 30.0, 29.55, 29.0)]
    for s in S2_: [B.beam((s*1.35, v, z+1.45), (s*1.35, v, zf), .09, .1, 'grey') for v in (30.0, 31.3, 32.9)]
    ladder(B, .6, 29.6, 33.1, z-1.55, 'z-'); B.box(.5, .5, .7, -.4, 29.3, z-1.75, .06, 'smooth')
    # abaft her trunk: a tall shelter, a railed stage for the mast's heel, and the pole foremast
    body_(B, [[(x, v, c) for x, c in whole([(1.15, 6.5), (1.2, 6.7), (1.2, 9.2)])] for v in (18.5, 21.0)]); B.cube(2.5, .06, 2.7, 0, 21.0, 7.9, 'deck'); q = [(2.3, 8.3), (2.3, 6.0), (1.6, 5.05), (-1.6, 5.05), (-2.3, 6.0), (-2.3, 8.3)]; deck_(B, q, 18.7, .18); rail_(B, q, 18.7, 1.15, .75); reel(B, 1.7, 18.7, 6.3, .55, .8, 'z'); B.box(2.0, 1.2, 1.2, 0, 17.9, 8.8, .05, 'grey')
    for s in S2_: B.side([(8.9, 16.9), (8.9, 18.52), (5.3, 18.52), (5.3, 18.3)], .08, s*.8, mat='grey')
    q = [(2.3, 9.0), (2.3, 5.6), (-2.3, 5.6), (-2.3, 9.0)]; deck_(B, q, 15.3, .1); rail_(B, q, 15.3, 1.0, .9); [B.rod((s*2.2, D3, 5.7), (s*2.2, 15.25, 5.7), .06, 7, 'grey') for s in S2_]; steps(B, (1.4, D3, 4.9+1.2), (1.4, 15.3, 8.6), .6) if False else ladder(B, 1.2, D3+.1, 18.6, 8.95, 'z-')
    z = 5.3; B.lathe([(.34, 17.6), (.34, 18.5), (.26, 18.7), (.22, 24.5), (.17, 34.2), (.13, 38.3), (.17, 38.32), (.17, 38.42), (0, 38.45)], 0, 0, z, 'y', 20, 'grey'); B.lathe([(.34, 24.3), (.34, 24.75)], 0, 0, z, 'y', 20, 'grey'); B.tube([(0, 34.4, z-.1), (0, 37.95, z-2.55)], .05, 7, 'grey'); [B.tube([(s*.1, 34.2, z), (s*1.8, 34.2, z)], .05, 7, 'grey') for s in S2_]; [B.tube([(s*1.75, 34.2, z), (s*1.5, 33.7, z), (s*.45, 33.7, z), (s*.45, 34.2, z)], .03, 5, 'grey') for s in S2_]; [B.rod((s*1.05, 34.2, z), (s*1.05, 33.7, z), .03, 5, 'grey') for s in S2_]; [B.lathe([(.03, 0), (.1, .03), (.1, .1), (.05, .13), (.1, .16), (.1, .24), (.05, .27), (.1, .3), (.1, .37), (0, .4)], s*.3, v, z, 'y', 12, 'smooth') for s in S2_ for v in (37.2, 36.2)]; [B.beam((-.3, v, z), (.3, v, z), .05, .04, 'grey') for v in (37.18, 37.62, 36.18, 36.62)]


# ---- her funnel -----------------------------------------------------------------------------------------------------------------------------
FW, FH = 2.5, 4.45
def funnel(out):
    U = P('Funnel'); out.append(U); U.crease = 32; z = ZF
    o = [(3.5, -12.3), (3.95, -11.9), (3.95, -.6), (3.3, .8), (0, .95)]; body(U, whole(o), D1-.01, 9.35); deck_(U, whole(o), 9.4, .1)
    if True: along(U, ((3.95, -11.9), (3.95, -.6)), 8.0, (.1, .28, .72, .9)); [vent(U, (3.95, -11.9), (3.95, -.6), a, b, 6.95, 7.5, 3, s) for s in S2_ for a, b in ((.34, .44), (.54, .64))]; doors(U, (3.95, -11.9), (3.95, -.6), D1+.1, (.2, .82), .74, 1.7)
    stack(U, [(9.3, FW+.75, FH+1.25, .7), (10.1, FW+.5, FH+.95, .55), (11.0, FW+.2, FH+.45, .28), (11.9, FW+.04, FH+.1, .05), (12.5, FW, FH, 0), (19.3, FW, FH, 0)], z, n=76, caps=False); [hoop(U, FW+.012, FH+.012, z, v, .035) for v in (12.4, 14.6, 17.7, 18.7)]
    # the blue-grey lip round her head, its small cowls, and the dark cap inside it cut off on a slant
    stack(U, [(19.15, FW, FH, 0), (19.38, FW+.3, FH+.3, 0), (19.5, FW+.36, FH+.36, 0), (19.72, FW+.36, FH+.36, 0), (19.78, FW+.28, FH+.28, 0), (19.8, FW-.45, FH-.5, 0)], z, 'smooth', n=76, caps=False); rail_(U, oval_(FW+.33, FH+.33, z, n=52), 19.78, .5, 1.0, True)
    for k in range(34):
        t = 2*pi*(k+.5)/34
        if k % 6 != 2: U.lathe([(.11, 0), (.11, .38), (.19, .42), (.19, .6), (.1, .7), (0, .72)], (FW+.06)*math.sin(t), 19.78, z+(FH+.06)*math.cos(t), 'y', 12, 'smooth')
    cw, ch, zc = FW-.28, FH-.38, z-.1; top = lambda c: lerp(20.72, 22.22, (c-(zc-ch))/(2*ch)); q = oval_(cw, ch, zc, n=76); i_ = oval_(cw-.1, ch-.1, zc, n=76)
    U.loft([at_(q, 19.7), [(x, top(c), c) for x, c in q], [(x, top(c), c) for x, c in i_], at_(i_, 15.0)], 'dark', caps=False); U.tube([(x, top(c), c) for x, c in q], .06, 7, 'dark', closed=True); U.add(at_(i_, 15.0), [tuple(range(len(i_)))], 'black')
    for e in (-.55, 0, .55): c = zc+e*ch; w = cw*math.sqrt(1-e*e)-.08; U.side([(c-.04, 17.0), (c+.04, 17.0), (c+.04, top(c)-.5), (c-.04, top(c)-.5)], 2*w, 0, mat='dark')
    for x in (-.75, 0, .75): w = ch*math.sqrt(1-(x/cw)**2)-.1; U.add([(x+d, top(zc+e*w)-.5-g, zc+e*w) for d in (-.04, .04) for g in (0, 2.6) for e in (-1, 1)], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6)], 'dark')
    # the platform round it: a walk, a round out to each side for a lamp, a broad tongue aft for the fourfolds
    hull_ = [(0, -.72), (1.8, -.8), (3.1, -1.7), (3.85, -3.1), (4.3, -4.6)]+[(5.0+1.45*math.cos(t), -7.3+1.75*math.sin(t)) for t in [lerp(1.75, -1.1, i/16) for i in range(17)]]+[(4.75, -10.2), (4.3, -12.2), (3.2, -13.9), (2.2, -14.5), (0, -14.6)]; m = whole(hull_)
    deck_(U, m, FL, .2, 'deck'); U.loft([[(x*.66, FL-.95, max(-11.0, z+(c-z)*.8)) for x, c in m], at_(m, FL-.18)], 'grey', caps=False); r = [(x-.09, c) for x, c in hull_[2:]]; rail_(U, r+[(-x, c) for x, c in r[::-1][1:]], FL, 1.1, .95); [plate_(U, side([(4.15, -12.95), (3.05, -15.15), (2.2, -15.85)], s), FL, FL+.0+.95, th=.05) for s in ()]
    for s in S2_:
        LAMPS.append((s*4.95, FL, -7.35)); U.lathe([(.95, -.02), (.95, .1), (0, .1)], s*4.95, FL, -7.35, 'y', 30, 'grey'); ladder(U, s*FW, 9.5, FL-.2, -5.2, 'x+' if s > 0 else 'x-'); x, c, w_ = spot(FW, FH, z, 0, .18); U.push(T(s*x, 0, c) @ RY(s*w_)); U.rungs(0, FL+.1, 19.1, .03, 'z+', .42, .33, .1); U.pop()
        pipe(U, [(s*(FW+.06), 9.6, -7.6), (s*(FW+.06), FL-.3, -7.6)], .09); seat_(U, s*GUNS['funnel'][0], FL, GUNS['funnel'][1], .95); bx_(U, s*3.35, FL, -4.3, .8, .7, 1.2, 0); aldis(U, s*4.25, FL+.5, -9.4, s*1.4); [U.box(1.3, .3, .5, s*3.25, FL+.72, c, .05, 'smooth') for c in (-8.9,)]; chest(U, s*2.5, FL, -14.2, .9, .7, .5) if False else None
        x, c, w_ = spot(FW, FH, z, 0, -.55); U.push(T(s*x, 10.0, c) @ RY(s*w_)); U.door(0, 0, 0, 'z+', .7, 1.7); U.pop(); x, c, w_ = spot(FW, FH, z, 0, -.12); U.push(T(s*x, 13.4, c) @ RY(s*w_)); U.box(1.5, 1.9, .5, 0, .6, .12, .06, 'grey') if s > 0 else None; U.pop()
        # the derrick's jib laid up against the platform: two plated cheeks, rungs between
        a, b = Vector((s*6.6, 13.25, 5.0)), Vector((s*6.45, 16.75, -5.9)); boom(U, [a, a+(b-a)*.5, b], (.24, .36, .17), .5, .9); U.lathe([(.36, -.16), (.36, .16), (.2, .18), (0, .18)], b.x, b.y-.05, b.z, 'x', 20, 'smooth')
    seat_(U, 0, FL, GUNS['funnel'][2], .95); q = [(.8, -14.5), (.8, -15.6), (-.8, -15.6), (-.8, -14.5)]; deck_(U, q, FL-.25, .08, 'dark'); rail_(U, q, FL-.25, 1.05, .8); [U.beam((e, FL-.35, -15.5), (e, FL-.9, -13.6), .08, .1, 'grey') for e in (-.7, .7)]; U.side([(-14.9, 15.95), (-15.9, 15.95), (-16.7, 16.6), (-16.7, 16.5), (-15.95, 15.8)], .9, 0, mat='grey') if False else None
    # the round-headed trunk up her starboard quarter
    U.loft([[(x, v, c) for x, c in [(-3.9+(.95*k)*math.cos(t), -10.9+(.95*k)*math.sin(t)) for t in [2*pi*i/28 for i in range(28)]]] for v, k in ((9.3, 1), (13.9, 1), (14.5, .93), (14.95, .74), (15.2, .42), (15.25, .1))], 'smooth', caps=True)
    dome_(U, 'aft')


# ---- her launches, boats, the big cranes -----------------------------------------------------------------------------------------
def boats(out):
    A = P('Boats'); out.append(A); A.crease = 32; on = MD
    for s in S2_:
        # a launch in its cradle on a long shelf out from the funnel's house, a gas engine and lockers in the shade under it
        x, z = s*7.9, -2.0; cutter(A, x, 9.95, z, 12.0, 3.1, 1.7); cutter(A, s*5.35, 10.1, -3.0, 9.6, 1.95, 1.45)
        for q, w in ((-1.9, 1.22), (-2.7, 1.2), (-3.5, 1.12), (-4.3, 1.02)): A.tube([(x+w*math.cos(t), 11.75+1.15*max(0, math.sin(t))**.55, z+q) for t in [pi*i/16 for i in range(17)]], .035, 6, 'white')
        A.box(2.0, .18, 11.4, s*7.2, 9.1, z, .05, 'grey'); [(A.side([(z+e-.16, 9.15), (z+e+.16, 9.15), (z+e+.1, 10.4), (z+e-.1, 10.4)], 2.0, x, mat='grey')) for e in (-3.4, 0, 3.2)]; [A.rod((s*8.0, D1, z+e), (s*8.0, 9.05, z+e), .08, 9, 'grey') for e in (-4.4, -.8, 2.8, 5.2)]; [A.beam((s*3.95, 9.0, z+e), (s*8.1, 9.0, z+e), .14, .2, 'grey') for e in (-4.4, -.8, 2.8, 5.2) if z+e < .6]
        A.lathe([(.55, 0), (.45, .3), (.36, 1.2), (.5, 1.35), (.5, 1.7), (0, 1.75)], s*7.1, D1+.03, 3.3, 'y', 24, 'smooth'); A.box(.7, .8, 1.3, s*7.1, D1+1.95, 3.5, .12, 'smooth'); [bx_(A, s*a, D1, b, .9, .8, 1.4, 0) for a, b in ((6.0, -1.5), (5.2, 6.2))]
        # two pulling boats one over the other on brackets off the hangar's side, a third before them
        A.whaleboat(s*6.75, 9.75, -22.9, 8.3, 2.15, 1.0, yaw=0, cover=False, mat='white', gripes=(-2.4, 2.4)); A.whaleboat(s*6.6, 10.95, -22.6, 6.5, 1.8, .75, yaw=0, cover=False, mat='white'); [(A.beam((s*5.0, 9.65, -22.9+e), (s*7.7, 9.65, -22.9+e), .14, .2, 'grey'), pipe(A, [(s*5.0, 8.3, -22.9+e), (s*7.4, 9.55, -22.9+e)], .07)) for e in (-2.5, 2.5)]
        A.whaleboat(s*6.6, 8.95, -15.0, 4.6, 1.6, .75, yaw=0, cover=False, mat='white'); [A.cube(1.9, .05, 4.4, s*6.3, D1+1.0+.45*i, -15.0, 'grey') for i in range(3)]; [A.beam((s*e, D1, -15.0+f), (s*e, 8.9, -15.0+f), .08, .08, 'grey') for e in (5.45, 7.2) for f in (-2.1, 0, 2.1)]
        [reel(A, s*5.75, 9.85, z_, .62, 1.2, 'z') for z_ in (-16.3, -18.3)]; A.box(1.3, .08, 4.3, s*5.6, 9.8, -17.3, .02, 'grey'); [pipe(A, [(s*5.0, 8.9, z_), (s*6.1, 9.75, z_)], .05) for z_ in (-15.6, -19.0)]
def cranes(out):
    C = P('Cranes'); out.append(C); C.crease = 30; on = MD
    for s in S2_:
        x, z = 10.5, -31.3; y = on(x, z); C.box(2.5, .25, 3.1, s*x, y+.14, z, .05, 'grey'); C.lathe([(.95, .25), (.95, .45), (.7, .6), (.62, 1.0), (0, 1.0)], s*x, y, z, 'y', 32, 'grey')
        # the frame: a plated triangle each side with a gap cut in it, the winding house between, the stay post aft
        for e in (-.72, .72): q = [(z+1.1, y+.9), (z+.9, y+1.0), (z+.2, y+3.1), (z-.25, y+3.1), (z-1.1, y+1.0), (z-1.1, y+.9)]; C.side(q, .09, s*(x+e), mat='grey'); C.side([(z+.45, y+1.15), (z-.55, y+1.15), (z-.05, y+2.3)], .11, s*(x+e), mat='deck')
        C.box(1.2, 1.1, 1.2, s*x, y+1.5, z-.55, .06, 'smooth'); [C.lathe([(.42, -.5), (.42, -.44), (.3, -.42), (.3, .42), (.42, .44), (.42, .5), (0, .5)], s*x, y+1.35, z+.6, 'x', 24, 'grey') for _ in (0,)]
        t = Vector((s*x, 9.25, z-.55)); [C.beam((s*(x+e), y+2.9, z+.1), tuple(t+Vector((e*.35, -.25, 0))), .16, .2, 'grey') for e in (-.6, .6)]; [C.beam((s*(x+e), y+.6, z-1.3), tuple(t+Vector((e*.35, -.25, 0))), .14, .16, 'grey') for e in (-.6, .6)]; [C.beam((s*(x-.45), v, z-.0-(v-y-2.9)*.17), (s*(x+.45), v, z-.0-(v-y-2.9)*.17), .1, .1, 'grey') for v in (7.4, 8.2)]; C.lathe([(0, -.36), (.3, -.34), (.38, -.2), (.38, .2), (.3, .34), (0, .36)], t.x, t.y, t.z, 'x', 22, 'grey')
        boom(C, [Vector((s*10.9, 6.3, -30.0)), Vector((s*9.9, 8.3, -24.6)), Vector((s*8.5, 10.75, -18.0)), Vector((s*8.1, 11.3, -15.6)), Vector((s*7.9, 11.2, -13.7)), Vector((s*7.8, 10.75, -12.4))], (.42, .5, .42, .34, .24, .15), .7, 1.9); C.tube([tuple(t), (s*8.5, 11.25, -17.8)], .03, 5, 'rail'); C.tube([tuple(t+Vector((0, .1, .1))), (s*9.9, 8.85, -24.4)], .03, 5, 'rail')
        rail_(C, [(s*(x-1.2), z-1.5), (s*(x+1.2), z-1.5), (s*(x+1.2), z+.6)], y+.27, 1.0, .9)


# ---- her hangar, the floats along its roof, the track on top -------------------------------------------------------------------------------------
HG, HF, HA, HB = 5.0, -12.3, -34.05, -39.45
def float_(p, m, w=1.56, l=3.05):
    "one of her floats stood on edge: a fat pale oblong ring, a close net in it, the gear lashed in its middle"
    r = .2; a, b = w/2-r, l/2-r; c = a*.94; q = [(sx*(a-c)+c*math.cos(t), sz*(b-c)+c*math.sin(t)) for sx, sz, t0 in ((1, 1, 0), (-1, 1, pi/2), (-1, -1, pi), (1, -1, 3*pi/2)) for t in [t0+pi/2*k/7 for k in range(8)]]
    with p.at(m):
        p.tube([(x, 0, z) for x, z in q], r, 12, 'smooth', closed=True); p.prism([(x*.94, z*.95) for x, z in q], -.02, .02, 'canvas'); h = lambda u, A_, B_: A_ if abs(u) < B_-c else A_-c+math.sqrt(max(0, c*c-(abs(u)-B_+c)**2))
        for i in range(-8, 9): u = i*.165; k = h(u, a, b); [p.beam((-k, e, u), (k, e, u), .03, .03, 'dark') for e in (-.03, .03)] if abs(u) < b-.02 else None
        for i in range(-3, 4): u = i*.165; k = h(u, b, a); [p.beam((u, e, -k), (u, e, k), .03, .03, 'dark') for e in (-.03, .03)] if abs(u) < a-.02 else None
        [p.beam((-.1+.12*i, .08, -.35), (-.1+.12*i, .08, .35), .07, .07, 'canvas') for i in range(2)]
def hangar(out):
    A = P('Hangar'); out.append(A); A.crease = 26; o = [(4.7, HA), (HG, HA+.3), (HG, HF-.2), (4.8, HF)]; body(A, whole(o), D1-.01, HR, lid=False); hh = lambda x, h: HR+(h-HR)*max(0, 1-(abs(x)/HG)**2.6)
    xs = [HG, 4.97, 4.85, 4.6, 4.2, 3.7, 3.0, 2.2, 1.2]; xs = xs+[0]+[-x for x in xs[::-1]]; A.loft([[(x, hh(x, h), c) for x in xs] for c, h in ((HA, HT), (-25.6, HT), (-25.59, HT+.16), (HF, HT+.16))], 'deck', caps=False); A.add([(x, hh(x, HT), HA) for x in xs], [tuple(range(len(xs)))], 'grey'); A.add([(x, hh(x, HT+.16), HF) for x in xs], [tuple(range(len(xs)))[::-1]], 'grey')
    A.tube([(x, hh(x, HT+.16)+.01, -25.58) for x in xs], .05, 6, 'grey'); A.tube([(x, hh(x, HT+.16)+.01, -17.0) for x in xs], .05, 6, 'grey'); [A.beam((s*HG, HR-.05, HF), (s*HG, HR-.05, HA+.3), .12, .16, 'grey') for s in S2_]
    # the narrower block abaft it that her mainmast's legs stand astride of: an eave round its roof, rails on that, a float each side
    b = [(1.9, HB), (2.35, HB+.45), (2.4, HA-.01)]; body(A, whole(b), D1-.01, 11.2, lid=False); k = lambda v, e: [(x, v, c) for x, c in outset(whole(b), e, True)]; A.loft([k(11.15, 0), k(11.22, .1), k(11.42, .1), k(11.5, 0), k(11.85, -.45)], 'grey', caps=False); A.add(k(11.85, -.45), [tuple(range(len(whole(b))))], 'deck'); r_ = [(2.3, HA-.4), (2.28, HB+.45), (1.85, HB+.08)]; rail_(A, r_+[(-x, c) for x, c in r_[::-1]], 11.5, 1.05, .9)
    for s in S2_:
        X = 'x+' if s > 0 else 'x-'
        for z in ((-16.75, -19.9, -23.02, -26.16, -29.3) if s > 0 else (-13.57, -16.9, -20.05, -23.2, -26.35)): float_(A, T(s*5.02, HR+.47, z) @ RZ(s*-(pi/2-.12))); [A.beam((s*4.9, HR-.36, z+e), (s*5.25, HR-.34, z+e), .09, .12, 'grey') for e in (-.8, .8)]
        float_(A, T(s*2.0, 12.5, -36.85) @ RZ(s*-(pi/2-.16))); rail_(A, [(s*4.9, -31.0), (s*4.9, HA+.1), (s*2.6, HA+.08)], HR+.1, 1.05, 1.0); rail_(A, [(s*4.9, HF-.05), (s*4.9, -15.2 if s > 0 else -12.4)], HR+.1, 1.05, 1.0) if s > 0 else None
        rail_(A, [(s*5.35, HF-.2), (s*5.35, -19.5)], 10.1, 1.0, 1.1) if False else None
        if s > 0: along(A, ((HG, HA+.3), (HG, HF-.2)), 10.5, (.1, .2, .56, .72, .9)); along(A, ((HG, HA+.3), (HG, HF-.2)), 8.5, (.33, .46, .62, .82)); doors(A, (HG, HA+.3), (HG, HF-.2), D1+.1, (.34, .9), .74, 1.7); along(A, ((2.35, HB+.45), (2.4, HA-.01)), 10.55, (.3, .72)); doors(A, (2.35, HB+.45), (2.4, HA-.01), D1+.1, (.5,), .9, 2.0)
        ladder(A, s*2.37, D1+.3, 9.9, -38.2, X)
        # the round-headed trunk in the corner between the two
        q = [(HA-.02, D1), (HA-.02, 10.3), (HA-.1, 10.55), (HA-.3, 10.68), (HA-1.5, 10.68), (HA-1.5, D1)]; A.side(q, 1.0, s*2.9, mat='grey'); A.cube(.72, 1.5, .06, s*2.9, 9.7, HA-1.51, 'black')
        [A.box(1.5, .5, 1.1, s*2.0, HT+.12, z, .14, 'smooth') for z in (-27.6, -24.1) if s > 0 or z > -26]
        # the light gun's round stand on its stalk beside her, lockers by it, slanting props
        x, z, v = GUNS['side']; r = 1.95; A.lathe([(.9, D1), (.78, D1+.1), (.78, v-1.1), (1.2, v-.5), (r, v-.1), (r+.03, v-.02), (r, v), (0, v)], s*x, 0, z, 'y', 48, 'deck'); A.prism(side([(HG, z-1.6), (x, z-1.6), (x, z+1.6), (HG, z+1.6)], s), v-.14, v-.005, 'deck'); c = [(s*x+(r-.08)*math.sin(t), z+(r-.08)*math.cos(t)) for t in [s*lerp(-.3, 3.44, k/28) for k in range(29)]]; rail_(A, c, v, 1.0, .9); [A.beam((s*(HG+.1), 10.6, z+e), (s*(HG+1.6), v-.05, z+e*1.3), .14, .2, 'grey') for e in (-2.0, 2.0)]; [locker_(A, s*(HG+.65), v, z+e, 1.0, .75, .7, s*pi/2) for e in (-1.5, 1.5)]
        steps(A, (s*5.6, D1, -40.9), (s*5.55, 8.0, -39.6), .6) if False else None
    # the turntable the track stands on, its winch and the recoil tubes under it: the track itself is the game's own
    z = -30.9; A.lathe([(2.5, HT-.15), (2.5, HT+.12), (2.3, HT+.22), (1.7, HT+.3), (1.5, HT+.55), (1.5, 13.3), (1.75, 13.4), (0, 13.42)], 0, 0, z, 'y', 52, 'grey'); A.loft([[(a*1.0, v, z+b) for a, b in ((1.9, -4.2), (1.9, 2.2), (-1.9, 2.2), (-1.9, -4.2))] for v in (HT-.3, HT+.14)], 'grey', caps=True); [A.lathe([(.0, -1.9), (.2, -1.85), (.22, -1.4), (.16, -1.35), (.16, 1.35), (.22, 1.4), (.2, 1.85), (0, 1.9)], s*1.55, 13.05, z-.4, 'z', 20, 'smooth') for s in S2_]; rail_(A, [(1.9, z-4.1), (-1.9, z-4.1)], HT+.14, 1.0, .9)


# ---- her mainmast, tripod ------------------------------------------------------------------------------------------------------------------------
def mainmast(out):
    N = P('Mainmast'); out.append(N); N.crease = 30; z = ZM; N.lathe([(.85, D1), (.85, D1+.1), (.62, D1+.2), (.56, 14.0), (.5, 25.7), (.5, 25.85), (.3, 25.95), (.24, 36.0), (.16, 44.0), (.07, 49.0), (0, 49.05)], 0, 0, z, 'y', 28, 'grey'); ladder(N, 0, D1+.6, 36.0, z-.42, 'z-'); ladder(N, .0, 26.2, 44.0, z-.26, 'z-')
    for s in S2_: a, b = Vector((s*3.84, D1, -36.05)), Vector((s*.35, 25.1, z+.72)); N.tube([a, b], .27, 18, 'grey'); N.lathe([(.5, 0), (.5, .08), (.35, .16), (.32, .45)], a.x, D1, a.z, 'y', 22, 'grey')
    N.cube(1.5, .16, .7, 0, 23.9, z+.6, 'grey')
    # the lamps' stage: a bulwark dead straight across its fore edge and a little way down each side, open rails abreast its lamps, a shield aft
    o = [(4.9, -38.38), (4.5, -39.95), (2.55, -43.0), (1.9, -43.6)]; m = whole(o); deck_(N, m, MA, .2); tp = MA+1.25; f = o[:2][::-1]
    plate_(N, f+[(-x, c) for x, c in f[::-1]], MA-.16, tp, th=.09); g = o[2:]; plate_(N, g+[(-x, c) for x, c in g[::-1]], MA-.16, tp, th=.09); N.loft([[(x*.2, MA-1.2, z+(c-z)*.3) for x, c in m], [(x*.9, MA-.18, z+(c-z)*.92) for x, c in m]], 'grey', caps=False)
    for s in S2_: rail_(N, [(s*4.42, -39.95), (s*2.6, -42.9)], MA, 1.1, .65); LAMPS.append((s*2.5, MA+.55, -40.6)); N.lathe([(1.0, -.02), (1.0, .08), (.7, .14), (.6, .55), (0, .55)], s*2.5, MA, -40.6, 'y', 32, 'grey')
    N.tube([(0, 15.7, -43.5), (0, 20.55, -45.15)], .065, 8, 'smooth'); q = [(1.0, -42.9), (1.0, -41.1), (-1.0, -41.1), (-1.0, -42.9)]; deck_(N, q, 13.3, .08, 'dark'); rail_(N, q, 13.3, 1.05, .75, True); [N.rod((s*.95, 13.3, -42.8), (s*.95, 15.7, -42.8), .03, 5, 'rail') for s in S2_]; reel(N, 0, MA, -39.1, .5, .8, 'x')
    # the nest, railed all round with out-leaned stanchions, and the small stage over it with its aerials
    o = [(1.3, -38.0), (2.1, -38.9), (2.1, -41.2), (1.3, -42.2)]; m = whole(o); deck_(N, m, MB_, .2); rail_(N, [(x*1.03, c) for x, c in m], MB_, 1.25, .7, True); N.loft([[(x*.28, MB_-.95, z+(c-z)*.28) for x, c in m], [(x*.9, MB_-.18, z+(c-z)*.9) for x, c in m]], 'grey', caps=False); aldis(N, 1.1, MB_+.3, -41.2, 2.6)
    q = [(.8, -42.2), (.8, -40.5), (-.8, -40.5), (-.8, -42.2)]; deck_(N, q, 22.1, .1); rail_(N, q, 22.1, 1.0, .7, True); [N.side([(z-.4, 21.3), (z-.4, 22.0), (-42.1, 22.0)], .06, s*.5, mat='grey') for s in S2_]; N.lathe([(.1, 0), (.1, 1.5), (.28, 1.55), (.3, 1.75), (.2, 1.8), (0, 1.8)], 0, 22.1, -41.6, 'y', 14, 'smooth'); N.box(.62, .62, .5, 0, 24.15, -41.6, .1, 'smooth'); N.ring(.62, .07, 0, 22.95, -42.5, 'z', 30, 8, 'smooth'); [N.beam((-.6*math.cos(t), 22.95-.6*math.sin(t), -42.5), (.6*math.cos(t), 22.95+.6*math.sin(t), -42.5), .06, .06, 'smooth') for t in (pi/2, pi/6, 5*pi/6)]
    # a short yard athwart her before the pole, two arms raked back from it in a V; a light bar slung under each on droppers
    v = 35.15; N.lathe([(.38, v-.5), (.38, v+.2), (.28, v+.25)], 0, 0, z, 'y', 20, 'grey'); G = [(Vector((-5.6, v-.03, -39.78)), Vector((5.6, v-.03, -39.78)), 8)]+[(Vector((s*.15, v, z-.2)), Vector((s*5.4, v+.05, -45.48)), 6) for s in S2_]
    for a, b, n in G:
        d = b-a; u = Vector((0, .55, 0)); N.tube([tuple(a), tuple(b)], .075, 9, 'grey'); N.tube([tuple(a+d*.01-u), tuple(b-d*.015-u)], .035, 6, 'grey'); [N.rod(tuple(a+d*t), tuple(a+d*t-u), .03, 5, 'grey') for t in [lerp(.015, .985, i/n) for i in range(n+1)]]
        if n == 6: g = a+d*.78; N.rod(tuple(g), tuple(g+Vector((0, .5, 0))), .035, 6, 'grey'); N.beam(tuple(g+Vector((-.28, .48, 0))), tuple(g+Vector((.28, .48, 0))), .07, .07, 'grey')
    [N.tube([(s*.15, 47.3, z), (s*.9, 47.3, z)], .035, 6, 'grey') for s in S2_]


# ---- her after house and the director on it ---------------------------------------------------------------------------------------------------------
def after_house(out):
    A = P('After_House'); out.append(A); A.crease = 26; o = [(1.1, -52.75), (1.95, -52.25), (3.7, -49.7), (3.7, -42.2), (3.3, -40.0)]; body(A, whole(o), D1-.01, L2-.1, lid=False); A.tube(at_(whole(o), D1+.1), 1, mat='dark', sq=(.05, .2), closed=True)
    d = [(1.15, -52.9), (2.05, -52.4), (3.85, -49.8), (3.9, -46.5), (4.0, -42.4), (3.5, -39.9)]; deck_(A, whole(d), L2, .16, 'deck'); q = d[2:]+[(3.0, -39.75)]; [plate_(A, side(q, s), L2-.55, L2+1.05, th=.09) for s in S2_]; rail_(A, [(3.0, -39.8), (-3.0, -39.8)], L2, 1.0, 1.0); plate_(A, [(3.85, -49.8), (2.05, -52.4), (1.15, -52.9), (-1.15, -52.9), (-2.05, -52.4), (-3.85, -49.8)], L2-.16, L2+.75, th=.08)
    A.loft([[(x*.86, L2-.95, -45+(c+45)*.9) for x, c in whole(d)], at_(whole(d), L2-.5)], 'grey', caps=False)
    for s in S2_:
        for a, b, t0, t1 in (((3.7, -49.7), (1.95, -52.25), .08, .92),):
            x0, z0, w = wallspot(a, b, t0); x1, z1, _ = wallspot(a, b, t1); l = math.dist((x0, z0), (x1, z1)); A.push(T(s*(x0+x1)/2, 0, (z0+z1)/2) @ RY(s*w)); [A.side([(0, 6.95+.34*i), (.24, 6.95+.34*i), (.24, 7.02+.34*i), (.03, 7.14+.34*i), (0, 7.14+.34*i)], l, 0, mat='smooth') for i in range(4)]; A.cube(l, 1.35, .04, 0, 7.55, .0, 'dark'); A.pop()
        eye(A, s*1.55, 7.6, -52.52, s*.53, .18)
        seat_(A, s*GUNS['after'][0], L2, GUNS['after'][1], .95); [locker_(A, s*a, L2, b, 1.2, .8, .8, s*c) for a, b, c in ((3.45, -44.9, pi/2), (2.9, -40.6, .2))]; aldis(A, s*3.3, L2+.5, -46.6, s*1.5); A.box(.5, .5, .5, s*3.3, L2+.25, -46.6, .04, 'grey'); aldis(A, s*1.9, L2+.5, -52.0, s*2.6); A.lathe([(.42, D1), (.42, L2-.5)], s*3.8, 0, -43.4, 'y', 20, 'grey'); bx_(A, s*5.0, D1, -45.0, .8, .9, 1.4, 0) if False else None
    along(A, ((3.7, -49.7), (3.7, -42.2)), D1+1.3, (.2, .85)); doors(A, (3.7, -49.7), (3.7, -42.2), D1+.1, (.5,), .72, 1.7)
    # the after conning tower: round before, drawn to an angular tail aft, a flat eased roof
    c = [(0, -51.45), (1.1, -51.3), (2.1, -49.3), (2.3, -47.2)]+[(2.3*math.cos(t), -46.6+2.3*math.sin(t)) for t in [lerp(.1, pi/2, i/16) for i in range(17)]]; m = whole(c); r = lambda v, f: [(x*f, v, -47.5+(q+47.5)*f) for x, q in m]; body_(A, [r(L2, 1), r(L2+1.85, 1), r(L2+2.0, .985)], 'grey'); A.loft([r(L2+1.97, .99), r(L2+2.1, .6)], 'deck', caps=True); A.tube(r(L2+1.9, 1.004), .035, 6, 'grey', closed=True)
    [(A.push(T(s*x, L2+1.3, q) @ RY(s*w)), A.cube(.5, .13, .05, 0, 0, .02, 'black'), A.pop()) for s in S2_ for a, b, t in (((2.3, -47.2), (2.1, -49.3), .3), ((2.3, -47.2), (2.1, -49.3), .8), ((2.1, -49.3), (1.1, -51.3), .5)) for x, q, w in [wallspot(a, b, t)]]; [A.box(.4, .35, .4, s*1.5, L2+2.2, -49.0, .05, 'smooth') for s in S2_]
    # its director: two drums one on the other, the finder's arms, the bedspring aft, a small mattress on a post overhead
    z = -46.32; yb = L2+2.05; A.lathe([(1.5, 0), (1.5, .1), (1.38, .2), (1.38, 2.45), (1.42, 2.5), (1.42, 2.6), (1.3, 2.66), (1.3, 4.38), (1.24, 4.48), (0, 4.56)], 0, yb, z, 'y', 60, 'grey'); arms(A, 0, yb+1.15, z-.1, 4.35, 1.4, .27, .12)
    for s in S2_: A.box(.9, .95, 1.0, s*1.45, yb+1.15, z-.1, .07, 'smooth')
    zf = z-2.45; w, y0, y1 = 2.15, 13.35, 15.5; [A.beam((lerp(-w, w, i/8), y0, zf-.05), (lerp(-w, w, i/8), y1, zf-.05), .05, .06, 'grey') for i in range(9)]; [A.beam((-w, lerp(y0, y1, i/4), zf-.05), (w, lerp(y0, y1, i/4), zf-.05), .05, .06, 'grey') for i in range(5)]; [A.beam((s*.8, v, z-.95), (s*.9, v, zf), .07, .08, 'grey') for s in S2_ for v in (13.7, 15.1)]; [A.rod((s*.9, 13.7, z-1.0), (s*2.0, 15.1, zf), .03, 5, 'grey') for s in S2_]
    v = yb+4.5; rail_(A, [(1.15*math.sin(t), z+1.15*math.cos(t)) for t in [2*pi*i/20 for i in range(14)]], v, .7, .9); mush(A, -.55, v, z-.35, .6); A.lathe([(.14, 0), (.1, .5), (.1, .9)], .15, v, z+.1, 'y', 14, 'grey')
    with A.at(T(.15, v+1.65, z+.1) @ RY(-.5)): [A.beam((lerp(-.95, .95, i/4), -.75, .05), (lerp(-.95, .95, i/4), .75, .05), .04, .05, 'grey') for i in range(5)]; [A.beam((-.95, e, .05), (.95, e, .05), .04, .05, 'grey') for e in (-.75, 0, .75)]; A.cube(.12, 1.3, .3, 0, -.05, -.18, 'grey')


# ---- what stands on her weather deck beside them -------------------------------------------------------------------------------------------------------
def deckgear(out):
    F = P('Deck_Gear'); out.append(F); F.crease = 30; on = MD
    for s in S2_:
        # the swan-necked air trunk up Bruno's barbette, and the long low breakwater it feeds
        a = [Vector((s*5.15, v, c)) for v, c in ((3.9, 43.5), (4.7, 43.4), (5.5, 43.2), (6.25, 42.75), (6.75, 42.0), (7.0, 41.0), (7.05, 39.6), (7.05, 38.6))]; R = []
        for i, c in enumerate(a): d = (a[min(len(a)-1, i+1)]-a[max(0, i-1)]).normalized(); up = d.cross(Vector((1, 0, 0))).normalized(); R.append([tuple(c+Vector((q*.6, 0, 0))+up*(e*.55)) for q, e in ((-.8, -1), (.8, -1), (1, -.8), (1, .8), (.8, 1), (-.8, 1), (-1, .8), (-1, -.8))])
        F.loft(R, 'grey', caps=True); F.cube(.85, .8, .04, s*5.15, 7.05, 38.58, 'black'); F.box(1.5, .9, 1.9, s*5.15, 4.5, 43.5, .1, 'grey')
        q = [(6.0, 42.8), (8.2, 39.8), (14.0, 34.6)]; top = lambda x, z: on(min(abs(x), 13), z)+lerp(1.25, 1.0, (abs(x)-6)/8); F.wall([(s*x, z) for x, z in q], lambda x, z: on(min(abs(x), 13), z)-.05, top, .08); F.tube(at_([(s*x, z) for x, z in q], top), .06, 6, 'grey'); [plate3(F, [(s*x, top(x, z)-.1, z), (s*x, on(x, z), z), (s*(x-.5), on(x, z), z-.62)], .05) for x, z in [(lerp(8.2, 14.0, t), lerp(39.8, 34.6, t)) for t in (.1, .3, .5, .7, .9)]]
        # the screen round the fourfold by it, its lockers, the steps over the breakwater
        x, z = GUNS['fore']; seat_(F, s*x, on(x, z), z, .95); r = [(10.3, 37.9), (11.2, 36.5), (11.55, 34.6), (10.9, 32.9), (9.2, 31.3)]; plate_(F, [(s*a, b) for a, b in r], lambda x, z: on(abs(x), z)-.03, lambda x, z: on(abs(x), z)+1.05, th=.07); [locker_(F, s*a, on(a, b), b, 1.4, 1.0, 1.0, s*c) for a, b, c in ((9.1, 32.0, 2.6), (10.7, 35.5, 1.5))]
        steps(F, (s*12.0, on(12, 38.4), 38.4), (s*11.5, on(11.5, 36.9)+1.15, 36.9), .7)
        # the long box let into her side abreast Caesar's fore end, a rail before it
        o = [(ME_(-34.5), -34.5), (ME_(-34.9)+.0, -34.9), (ME_(-42.7), -42.7)]; I = [(x-1.35, z) for x, z in o]; q = o+I[::-1]; F.prism([(s*x, z) for x, z in q][::s], 3.4, 5.0, 'grey', bottom=False); F.prism([(s*x, z) for x, z in q][::s], 5.0, 5.05, 'smooth'); F.tube([(s*9.6, on(10, -32.6)+.9, -32.6), (s*(ME_(-34.5)-.5), on(13, -34.5)+1.0, -34.4)], .05, 7, 'grey')
        x, z = GUNS['quarter']; seat_(F, s*x, on(x, z), z, .95)
        for x, z, w, h, l in ((7.3, -62.9, 1.3, 1.15, 1.6), (4.9, -58.0, .8, .9, .9), (3.9, -59.8, .8, .9, .9)): F.box(w, h, l, s*x, on(x, z)+h/2-.02, z, .07, 'grey')
        F.box(.35, .5, 2.6, s*4.9, on(5, -56.7)+.35, -56.6, .04, 'smooth') if False else None; F.push(T(s*6.25, on(6, -46.0), -46.0)); [F.beam((0, v, -3.9), (0, v, 3.9), .07, .07, 'smooth') for v in (.45, 1.15)]; [F.beam((0, .45, -3.8+.38*i), (0, 1.15, -3.8+.38*i), .05, .07, 'smooth') for i in range(21)]; [F.cube(.3, .45, .12, 0, .2, e, 'dark') for e in (-3.0, 3.0)]; F.pop()
        F.box(1.5, .14, 2.2, s*8.5, on(8.5, -46.8)+.05, -46.9, .03, 'dark'); F.box(1.2, .2, 1.9, s*8.5, on(8.5, -46.8)+.1, -46.9, .04, 'deck')
        bottles(F, s*6.6, on(6.6, 20.9), 20.9, 3, 'blue', h=1.7, yaw=s*pi/2); F.box(.9, 1.3, 1.6, s*12.9, on(12.9, -18.0)+.66, -17.2, .05, 'smooth') if False else None
def ME_(z): return EDGE(z)
EDGE = None
