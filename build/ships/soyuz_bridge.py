"""The Sovetsky Soyuz's bridge works, traced plate by plate: the house under her bridge, the wheelhouse and conning tower,
the planked house, her tower with its galleries, her yards. Each corner, slit, scuttle and fitting stands where three pictures of a model of her, looked at from
known places, agree it does; nothing is here that they do not show. Flat plates with the corners they have, never rounded off."""
from soyuz_guns import *
from soviet_big import *
from kriegsmarine import wall_gear
import usn_cruiser as us
from decks import *
from ijn import glasses
import math

U = lambda x, z: 6.6                                                                       # her deck, set by soyuz.py
SX = (1, -1)
port_ = lambda o: [(x, z) for x, z in o]


def at_(o, x, y, z, s=1):
    """On the wall of outline `o` (port side) nearest to (x, z): a frame there, its z out of the plate."""
    b = None
    for (a, c), (d, e) in zip(o, o[1:]):
        L = math.hypot(d-a, e-c)
        if L < 1e-6: continue
        t = max(0, min(1, ((x-a)*(d-a)+(z-c)*(e-c))/L/L)); X, Z = a+(d-a)*t, c+(e-c)*t; q = math.hypot(X-x, Z-z)
        if b is None or q < b[0]: b = (q, X, Z, -(e-c)/L, (d-a)/L)
    _, X, Z, nx, nz = b; cx, cz = 0, sum(p[1] for p in o)/len(o)
    if nx*(X-cx)+nz*(Z-cz) < 0: nx, nz = -nx, -nz
    return T(s*X, y, Z) @ RY(s*math.atan2(nx, nz))


def put(A, M, f): A.push(M); f(); A.pop()
def scut(A, r=.2): A.port(0, 0, 0, 'z+', r); A.lathe([(r+.065, 0), (r+.065, .045), (r+.03, .06), (r+.02, .03)], ax='z', seg=18, mat='brass')
def cut(A, w=.62): A.box(w+.1, .19, .035, 0, 0, .0, .01, 'grey'); A.cube(w, .11, .03, 0, 0, .012, 'black')
def door_(A, w=.66, h=1.6):
    """A plain steel door with rounded corners standing proud of its wall, two hinges down one edge, its handle at the other."""
    A.front(rrect(-w/2, 0, w/2, h, .13, 4), .07, .035, mat='grey'); [A.box(.1, .07, .05, w/2+.02, v, .05, .01, 'grey') for v in (.3, h-.3)]; A.box(.03, .2, .05, -w/2+.12, h*.55, .09, .01, 'dark'); A.box(.03, .12, .04, -w/2+.12, .2, .085, .01, 'dark')
def rod_(A, a, b, r=.018): A.rod(a, b, r, 4, 'grey')
def buoy(A, r=.36): A.ring(r, .085, 0, 0, .1, 'z', 24, 8, 'white')
def fan(A, s=1):
    """Where a stay comes home: three short legs of insulators brought to one eye."""
    for a, b in ((-.72, .76), (-.68, .4), (-.98, .32)): A.tube([(s*a, b, .03), (0, 0, .09)], .022, 5, 'white')
    A.ring(.05, .018, 0, 0, .1, 'z', 10, 5, 'dark')
def vent_(A, h=1.0, r=.085): A.lathe([(r, 0), (r, h-.3), (r*2, h-.26), (r*2, h-.06), (r*1.5, h), (0, h+.03)], ax='y', seg=12, mat='grey')
def rail_(A, q, y, h=.84, wires=2, every=1.3):
    """Her rails: slight round posts, `wires` bars between them and no stays."""
    f = [y+h*(k+1)/wires for k in range(wires)]; n = [0]
    for (a, c), (b, d) in zip(q, q[1:]):
        m = max(1, round(math.hypot(b-a, d-c)/every)); [A.rod((lerp(a, b, k/m), y, lerp(c, d, k/m)), (lerp(a, b, k/m), y+h, lerp(c, d, k/m)), .021, 5, 'rail') for k in range(0 if n[0] == 0 else 1, m+1)]; n[0] = 1
    for v in f: A.tube([(a, v, c) for a, c in q], .016, 4, 'rail')
def cowl_trunk(A, w, d, h):
    """A square trunk up a wall, its head laid back in one slope."""
    A.side([(0, 0), (d, 0), (d, h-.42), (d*.72, h-.1), (0, h)], w, 0, mat='grey', c=.03)
def loop_(A, x, y, z, R=.6, h=.62):
    A.lathe([(.2, 0), (.2, .05), (.1, .1), (.09, h), (.17, h+.04), (.17, h+.2), (.09, h+.26), (0, h+.26)], x, y, z, 'y', 14, 'grey'); n = 32; v = y+h+.2+R
    for k in (0, 1): A.tube([(x+R*math.cos(2*pi*i/n)*(1-k), v+R*math.sin(2*pi*i/n), z+R*math.cos(2*pi*i/n)*k) for i in range(n)], .034, 6, 'grey', closed=True)
def breast(A, o, y0, y1, th=.07, closed=False):
    """A bulwark of flat plates, a square coping along its head, its corners sharp."""
    A.wall(o, y0, y1, th); A.tube([(x, y1, z) for x, z in o], 1, mat='grey', sq=(.07, .055), closed=closed)
def tier(A, B, T_, y0, y1, mat='grey'):
    """Plates from one outline to another a height up, no lids."""
    A.loft([[(x, y0, z) for x, z in mirror(B)], [(x, y1, z) for x, z in mirror(T_)]], mat, caps=False)
def plate_(A, o, y, mat='grey', down=False):
    q = [(x, y, z) for x, z in o]; A.prism([(x, z) for x, _, z in q], y-.012, y, mat, top=not down, bottom=down)
rv = lambda o: o[::-1]


# ---- the house under her bridge ------------------------------------------------------------------------------------------------------------------
W0, W1, RD = 11.12, 10.2, 13.45                                                              # the shelf beside her red deck, its lower step aft, the red deck
WR, CR, DH = 15.55, 16.45, 15.66
BD = 10.6
HF = [(0.0, 26.5), (1.3, 26.4), (2.4, 25.7), (3.1, 25.0), (3.7, 24.1), (4.05, 23.0), (4.1, 18.8)]
RE = [(4.05, 18.55), (4.15, 13.3), (3.2, 10.66), (3.05, 8.6), (4.35, 6.55), (7.2, 6.8), (7.8, 6.25), (7.74, 4.5), (7.35, 1.9), (6.8, .9)]
CAT = [(4.0, 18.55), (4.4, 18.55), (4.42, 13.25), (4.05, 13.0)]
HL = [(4.05, 19.0), (4.5, 19.0), (5.05, 16.95), (6.2, 14.55), (7.4, 12.05), (8.05, 10.1), (8.1, 6.4)]
HA_ = [(8.4, 10.1), (8.42, 7.1), (8.42, 3.9), (7.95, .4), (7.58, -.5), (5.17, -4.5)]


def fore_house(out):
    A = P('Deckhouse'); out.append(A); A.crease = 30; dk = lambda x, z: U(x, z)
    full, lower = HF+RE, HL; low = lambda x, z: dk(x, z)-.05
    A.prism(mirror(rv(HF+[(4.05, 18.55)])), low, RD-.1, 'grey', top=False, bottom=False); A.prism(mirror(rv(full)), W1-.05, RD-.1, 'grey', top=False, bottom=False)
    A.prism(mirror(rv(lower)), low, W0-.06, 'grey', top=False, bottom=False); A.prism(mirror(rv([(7.5, 10.1)]+HA_)), low, W1-.06, 'grey', top=False, bottom=False)
    for s in SX: q = [(s*x, z) for x, z in ((8.04, 10.05), (8.09, 6.4))]; A.wall(q if s > 0 else q[::-1], W1-.1, W0-.05, .03)
    deck_plate(A, mirror(rv([(x, z) for x, z in lower])), W0, .1, mat='grey', edge=False); deck_plate(A, mirror(rv([(7.5, 10.1)]+HA_)), W1, .1, mat='grey', edge=False)
    rim = mirror(rv([(x*1.015, z+.05) for x, z in full])); deck_plate(A, rim, RD, .14, mat='lino', edge=False); A.tube([(x, RD-.05, z) for x, z in rim], .125, 9, 'grey', closed=True)
    for o, y in ((lower[1:], W0), (HA_, W1)):
        for s in SX: A.tube([(s*x, y-.03, z) for x, z in o], .055, 6, 'grey')
    A.tube([(x*1.004, dk(x, z)+.07, z) for x, z in mirror(rv(HF+[(4.05, 19.0)]+lower[1:-1]+HA_))], .05, 5, 'grey')
    for s in SX:
        on = lambda o, x, y, z, f: put(A, at_(o, x, y, z, s), f)
        # her scuttles: three rows round her front, two more on the lower house
        for y, Q in ((12.35, ((.99, 26.42), (2.44, 25.66), (3.74, 23.97), (4.06, 22.18), (4.08, 20.46))), (10.3, ((2.46, 25.64), (3.76, 23.92), (4.06, 22.13), (4.08, 20.43))), (8.05, ((4.06, 22.11), (4.08, 20.41)))):
            for x, z in Q: on(HF, x, y, z, lambda: scut(A))
        for x, y, z in ((4.86, 10.42, 17.67), (5.62, 10.42, 15.76)): on(lower, x, y, z, lambda: scut(A))
        # the trunk up her corner and the one abaft it, both with their heads laid back
        put(A, T(s*4.1, dk(4.3, 19.6)-.05, 19.68) @ RY(s*pi/2), lambda: cowl_trunk(A, 1.15, .62, 3.72)); on(lower, 6.02, dk(6, 14.9)-.05, 14.93, lambda: cowl_trunk(A, .5, .5, 2.28))
        on(lower, 5.02, dk(5, 17)+.14, 17.05, lambda: door_(A, .64, 1.55)); on(lower, 7.63, dk(7.6, 11.4)+.14, 11.36, lambda: door_(A, .64, 1.55)); on(lower, 6.56, 7.3, 13.81, lambda: buoy(A, .33))
        on(lower, 7.14, dk(7.1, 12.6), 12.6, lambda: (A.box(1.15, .5, .42, 0, .3, .3, .05, 'grey'), A.box(1.2, .05, .46, 0, .56, .3, .015, 'grey'), [A.ring(.05, .015, e, .6, .3, 'z', 8, 4, 'dark') for e in (-.35, .35)]))
        for x, z in ((5.61, 15.78),): on(lower, x, dk(x, z), z, lambda: put(A, T(0, 0, .3), lambda: vent_(A, .98)))
        for z in (8.71, 7.41, 6.11): on(HA_, 8.4, dk(8.4, z), z, lambda: put(A, T(0, 0, .14), lambda: vent_(A, .98)))
        for x, z in ((4.63, 18.52), (4.7, 18.27)): on(lower, x, dk(x, z), z, lambda: (A.tube([(0, 0, .18), (0, 1.1, .18)], .03, 6, 'grey'), A.lathe([(0, -.07), (.06, -.03), (.06, .03), (0, .07)], 0, 1.14, .18, 'y', 8, 'white')))
        on(HA_, 8.4, .15, 5.62, lambda: A.rungs(0, dk(8.4, 5.6)+.25, W1-.1, .0, 'z+', .5, .31, .1)); on([(8.04, 10.1), (8.09, 6.4)], 8.06, 0, 7.55, lambda: (A.rungs(0, W1+.1, W0-.05, .0, 'z+', .5, .24, .12), [A.tube([(q*.25, W0, -.05), (q*.25, W0+.13, -.12), (q*.25, W0+.13, -.45), (q*.25, W0, -.5)], .018, 4, 'rail') for q in (-1, 1)]))
        for a, b in (((4.15, 11.76, 17.0), (4.15, 11.76, 14.6)), ((7.78, 10.55, 5.6), (7.55, 10.55, 3.0))): rod_(A, (s*(a[0]+.06), a[1], a[2]), (s*(b[0]+.06), b[1], b[2]))                            # the hand lines along her walls
        # the walk hung outside her red deck, grey, a rail either side of it
        q = [(s*x, z) for x, z in CAT]; deck_plate(A, q if s < 0 else q[::-1], RD+.005, .13, mat='grey', edge=False); A.tube([(s*x, RD-.05, z) for x, z in CAT[1:3]], .12, 9, 'grey'); A.box(.24, .42, .22, s*4.25, RD-.34, 18.4, .03, 'grey')
        f = lambda Q: [(s*x, z) for x, z in Q]; rail_(A, f([(3.95, 18.2), (4.0, 13.5), (4.2, 13.2)]), RD, 1.05, 4, 1.05); rail_(A, f([(4.36, 18.5), (4.38, 13.3)]), RD, .62, 1, 1.05)
        rail_(A, f([(2.36, 25.72), (2.95, 25.05), (3.55, 24.15), (3.9, 22.9), (3.95, 19.3)]), RD, .84, 2, 1.25); A.tube([(s*3.95, RD, 19.3), (s*3.95, RD+.86, 19.3), (s*3.55, RD+.86, 18.9), (s*3.55, RD, 18.9)], .022, 5, 'rail')
        rail_(A, f([(4.15, 12.95), (3.1, 10.62), (2.96, 8.62), (4.3, 6.68)]), RD, .82, 2, 1.3); rail_(A, f([(4.3, 6.68), (7.1, 6.72), (7.68, 6.2), (7.62, 4.5), (7.25, 2.0), (6.7, 1.05)]), RD, .82, 2, 1.3)
        # the sight at the turn of the walk; a short post by the house
        A.lathe([(.3, 0), (.3, .05), (.16, .1), (.13, .2), (.12, 1.1), (.2, 1.22), (.26, 1.3), (.26, 1.44), (.2, 1.5), (0, 1.5)], s*3.0, RD, 11.68, 'y', 18, 'white'); A.box(.3, .1, .12, s*3.0, RD+1.55, 11.68, .03, 'white'); A.tube([(s*1.98, RD, 11.3), (s*1.98, RD+1.15, 11.3)], .035, 6, 'white')
        # the round seat of the four 37 mm on her shelf
        A.lathe([(2.45, W0-.02), (2.45, W0+.1), (2.3, W0+.16), (0, W0+.16)], s*5.45, 0, 9.35, 'y', 56, 'grey'); boxed(A, s*5.72, RD, 2.4, 0)
        # at the foot of her front: a paravane on its trestle, a little box, a smoke wagon on its wheels
        b = dk(5, 25)
        with A.at(T(s*4.85, b, 25.3) @ RY(s*.62)):
            A.lathe([(0, 1.35), (.14, 1.28), (.21, 1.0), (.22, -.9), (.19, -1.25), (.07, -1.7), (0, -1.7)], 0, 1.72, 0, 'z', 18, 'grey'); A.box(1.5, .04, .42, 0, 1.72, .75, .012, 'grey', RZ(.32)); [A.lathe([(0, -.42), (.09, -.34), (.09, .34), (0, .42)], e*.76, 1.72+e*.27, .75, 'z', 12, 'grey') for e in (-1, 1)]; A.box(.62, .03, .28, 0, 1.72, -1.5, .008, 'grey'); A.box(.03, .62, .28, 0, 1.72, -1.5, .008, 'grey')
            for e in (-.62, .5):
                A.ring(.235, .03, 0, 1.72, e, 'z', 20, 6, 'grey'); [A.tube([(q*.16, 1.5, e), (q*.42, .2, e)], .035, 6, 'grey') for q in (-1, 1)]; A.beam((-.42, .2, e), (.42, .2, e), .07, .07, 'grey')
            for q in (-1, 1): A.beam((q*.42, .2, -.62), (q*.42, .2, .5), .06, .06, 'grey'); A.tube([(q*.42, .22, -.6), (q*.18, 1.35, .48)], .022, 5, 'grey'); [A.lathe([(.1, -.04), (.1, .04), (0, .05)], q*.46, .1, e, 'x', 14, 'dark') for e in (-.62, .5)]
        put(A, T(s*4.95, b, 23.5) @ RY(s*.1), lambda: (A.box(.5, .5, .85, 0, .32, 0, .05, 'grey'), A.box(.54, .05, .9, 0, .58, 0, .015, 'grey')))
        with A.at(T(s*5.85, b, 22.3) @ RY(s*.06)):
            A.loft([[(x*k, y, z*m) for x, z in rrect(-.48, -.98, .48, .98, .07, 2)] for y, k, m in ((.24, .82, .94), (.5, 1, 1), (1.02, 1, 1))], 'grey'); A.tube([(x, .84, z) for x, z in rrect(-.5, -1.0, .5, 1.0, .07, 2)], .025, 5, 'grey', closed=True)
            A.lathe([(.16, -.62), (.16, .62), (0, .63)], 0, 1.2, 0, 'z', 16, 'grey'); [A.ring(.24, .035, 0, 1.2, e, 'z', 18, 6, 'grey') for e in (-.62, .62)]
            [A.tube([(q*.44, 1.0, e), (q*.44, 1.62, e)], .03, 6, 'grey') for q in (-1, 1) for e in (-.9, .9)]; [A.tube([(q*.44, 1.45, -.9), (q*.44, 1.45, .9)], .02, 5, 'grey') for q in (-1, 1)]; [A.lathe([(.14, -.04), (.14, .04), (0, .05)], q*.44, .14, e, 'x', 16, 'dark') for q in (-1, 1) for e in (-.7, 0, .7)]
        # the plates her stays come down to, three insulators in the head of each; a flat hatch beside it
        b = dk(2.1, 27.7); A.box(.95, .04, .5, s*2.1, b+.03, 27.72, .01, 'grey'); put(A, T(s*2.1, b+.04, 27.72), lambda: A.front([(-.14, 0), (.14, 0), (.1, 1.16), (-.1, 1.16)], .3, 0, mat='grey')); [A.lathe([(0, -.1), (.1, -.06), (.1, .06), (0, .1)], s*2.1+e*.2, b+1.24-.12*e*s, 27.72, 'x', 10, 'white') for e in (-1, 0, 1)]
        put(A, T(s*3.5, b, 27.8) @ RY(s*.25), lambda: (A.box(.62, .22, .9, 0, .12, 0, .05, 'grey'), A.ring(.16, .03, 0, .25, 0, 'y', 14, 5, 'grey')))
        on(HF, 3.31, 13.0, 24.69, lambda: fan(A, s))
    # the direction finder before her front, on a half round tray
    A.prism([(-2.3, 26.0), (-1.35, 26.5), (-1.5, 27.0), (-1.9, 27.3), (-2.4, 27.3), (-2.8, 27.0), (-2.95, 26.5), (-2.9, 25.6)], RD-.12, RD-.02, 'grey'); A.tube([(x, RD-.07, z) for x, z in ((-1.35, 26.5), (-1.5, 27.0), (-1.9, 27.3), (-2.4, 27.3), (-2.8, 27.0), (-2.95, 26.5), (-2.9, 25.6))], .06, 7, 'grey'); loop_(A, -2.1, RD, 26.8)


# ---- the wheelhouse and the conning tower standing up through it ------------------------------------------------------------------------------------
WH = [(.3, 26.84), (1.1, 26.78), (2.12, 26.5), (2.8, 25.95), (2.8, 25.0), (2.66, 21.4)]
CO = [(0.0, 24.15), (.95, 23.98), (1.7, 23.45), (2.2, 22.55), (2.35, 21.4), (2.4, 20.0), (2.38, 18.72)]


def wheelhouse(out):
    W = P('Wheelhouse'); out.append(W); W.crease = 30; w = mirror(rv(WH)); W.prism(w, RD-.02, WR-.03, 'grey', top=False, bottom=False); plate_(W, w, WR-.1, 'grey'); W.tube([(x, WR, z) for x, z in w], 1, mat='grey', sq=(.09, .07))
    v = 15.19; gl = lambda wd, h=.48: (W.box(wd+.1, h+.1, .05, 0, 0, .0, .015, 'grey'), W.cube(wd, h, .03, 0, 0, .018, 'glass'))
    for s in SX:
        for x, z, w_ in ((.78, 26.8, .46), (1.42, 26.69, .36), (2.01, 26.52, .38), (2.45, 26.22, .36), (2.8, 25.75, .45), (2.8, 25.19, .38)): put(W, at_(WH, x, v, z, s), lambda: gl(w_))      # two on her side, her corner's one, three to each half of her front
    [W.rod((s*2.74, 14.5, 23.35), (s*2.7, 14.5, 22.35), .02, 4, 'grey') for s in SX]
    c = mirror(rv(CO)); W.prism(c, RD-.02, CR-.06, 'grey', top=False, bottom=False); o = [(x*1.05, 21.6+(z-21.6)*1.035) for x, z in c]; deck_plate(W, o, CR, .16, mat='lino', edge=False); W.tube([(x, CR-.05, z) for x, z in o], .13, 9, 'grey', closed=True); rod_(W, (-.0, 1, 0), (-.0, 1.001, 0)) if 0 else None
    for s in SX:
        for x, z in ((.39, 24.08), (1.7, 23.43), (2.23, 22.34), (2.37, 20.89)): put(W, at_(CO, x, 15.66, z, s), lambda: cut(W, .36))
        put(W, at_(CO, 2.39, 14.56, 19.42, s), lambda: buoy(W, .33))
    # the steep ladder down from its roof to her red deck, the frame it hangs in
    a, b = Vector((.7, RD, 17.2)), Vector((.7, 15.35, 17.95)); [W.beam(tuple(a+Vector((q*.34, 0, 0))), tuple(b+Vector((q*.34, 0, 0))), .05, .14, 'white') for q in (-1, 1)]; [W.box(.66, .05, .24, *(a.lerp(b, (k+.5)/6)), .01, 'white') for k in range(6)]; W.box(.9, .06, .8, .7, 15.36, 18.34, .015, 'grey')
    [W.tube([(x, RD, q), (x, CR-.1, q)], .03, 5, 'grey') for x in (.28, 1.12) for q in (17.98, 18.6)]; [W.tube([(a_, y0, q), (b_, y1, q)], .018, 4, 'grey') for q in (17.98, 18.6) for y0, y1 in ((15.4, 16.3),) for a_, b_ in ((.28, 1.12), (1.12, .28))]; W.rungs(.7, 15.4, CR, 18.66, 'z-', .45, .3, .05)
    director(W, 0, CR, 21.65)
    # the hooded sight at her after corner
    W.lathe([(.46, 0), (.46, .08), (.36, .14), (.36, .48), (.3, .54)], 2.2, CR, 19.35, 'y', 20, 'grey'); W.loft([[(2.2+x, CR+.5+y, 19.35+z) for x, z in rrect(-.27*k, -.34*k, .27*k, .34*k, .06, 2)] for y, k in ((0, 1), (.36, .95), (.52, .62))], 'grey'); W.box(.12, .62, .5, 2.2, CR+.72, 19.1, .03, 'grey'); W.box(.3, .2, .03, 2.2, CR+.72, 19.7, .01, 'dark')


# ---- the planked house between the two --------------------------------------------------------------------------------------------------------------
PH = [(1.66, 14.55), (1.72, 8.7)]
def planked(out):
    A = P('Lookout_House'); out.append(A); o = [(PH[1][0], 8.7), PH[0]]; A.prism(mirror(o), RD-.02, DH-.1, 'grey', top=False, bottom=False); o2 = [(1.8, 8.7), (1.76, 14.68)]; deck_plate(A, mirror(o2), DH, .13, mat='wood', edge=False); A.tube([(x, DH-.05, z) for x, z in mirror(o2)], 1, mat='grey', sq=(.09, .14), closed=True)
    for s in SX:
        put(A, at_(PH, 1.68, 15.03, 12.95, s), lambda: scut(A)); rod_(A, (s*1.72, 14.32, 14.24), (s*1.75, 14.32, 11.82)); [A.tube([(s*1.78, RD, z), (s*1.78, DH-.1, z)], .03, 5, 'grey') for z in (10.36, 9.98)]
        rail_(A, [(s*1.5, 9.9), (s*1.52, 9.1)], DH, .92, 2, .8)
    # the rail about its sight: across before it, aft down either side
    rail_(A, [(-1.5, 10.6), (-1.5, 12.6), (1.5, 12.75), (1.52, 10.5)], DH, .92, 2, 1.0)
    A.lathe([(.48, 0), (.48, .03), (.43, .06), (.33, 1.24), (.35, 1.3), (.22, 1.34), (.2, 1.42)], 0, DH, 12.2, 'y', 22, 'grey'); A.lathe([(0, -.44), (.2, -.38), (.27, -.2), (.27, .2), (.2, .38), (0, .44)], 0, DH+1.62, 12.2, 'x', 18, 'grey'); A.cyl(.07, .3, .3, DH+1.66, 12.34, 'z', 10, .01, 'dark'); A.box(.1, .2, .1, -.1, DH+1.95, 12.2, .02, 'grey')
    # the second direction finder, on a round ended tray off the house's fore corner
    q_ = [(-1.3, 14.66), (-1.25, 14.95), (-1.45, 15.1), (-1.9, 15.0), (-2.2, 14.75), (-2.3, 14.4), (-2.2, 14.05), (-1.66, 13.9)]; A.prism(q_, 14.78, 14.9, 'grey'); A.tube([(x, 14.84, z) for x, z in q_], .065, 7, 'grey'); loop_(A, -1.72, 14.9, 14.5)


# ---- her tower ----------------------------------------------------------------------------------------------------------------------------------------
BX, BR_, TP, LH, LR = 22.58, 24.66, 29.37, 18.05, 20.38
L0 = [(2.12, 9.25), (3.12, 7.68), (3.4, 4.0), (3.5, 3.0)]; L1 = [(1.49, 8.42), (2.78, 7.34), (3.1, 4.0), (2.84, 3.1)]
U0_ = [(1.3, 7.95), (2.4, 6.88), (2.31, 3.91), (1.69, 3.0)]; U1_ = [(1.06, 7.65), (1.99, 6.78), (2.09, 4.0), (1.3, 3.1)]
TUB = [(1.52, 8.66), (1.66, 8.68), (1.66, 9.6), (1.5, 10.25), (1.3, 10.47)]
AH = [(3.05, 5.05), (3.5, 4.87), (3.79, 4.52), (4.08, 3.89), (4.14, 3.0), (4.2, 1.8), (4.17, .72)]
NOSE = [(.6, 11.6), (3.33, 9.03), (3.77, 8.05)]
WG = [(3.72, 7.98), (4.07, 6.89), (4.47, 5.73), (4.92, 4.35), (5.15, 3.39), (5.06, 2.86), (4.75, 2.45), (4.06, 1.98)]
OF, OS = [(1.71, 9.21), (3.02, 7.99)], [(3.02, 7.99), (3.31, 7.72), (3.35, 5.0), (3.37, 2.67)]
TF = [(1.7, 8.9), (3.01, 7.68), (3.02, 2.5), (2.7, 2.1)]


def tower(out):
    A = P('Tower'); out.append(A); A.crease = 24; on = lambda o, x, y, z, s, f: put(A, at_(o, x, y, z, s), f); f0 = lambda O: rv(O)
    # two lengths of her shaft, five plates a side, leaning in as they climb; the line down the edge of her corner plate
    mid = lambda a, b, t: [(lerp(p[0], q[0], t), lerp(p[1], q[1], t)) for p, q in zip(a, b)]; tl = lambda y: mid(L0, L1, (y-RD)/(22.5-RD)); tu = lambda y: mid(U0_, U1_, (y-26.0)/(29.35-26.0))
    tier(A, f0(tl(RD-.02)), f0(tl(24.7)), RD-.02, 24.7); tier(A, f0(tu(24.7)), f0(tu(29.4)), 24.7, 29.4)
    for s in SX:
        a, b = L0[1], tl(BX)[1]; A.tube([(s*(a[0]+.07), RD, a[1]+.07), (s*(b[0]+.07), BX, b[1]+.07)], .05, 7, 'grey')
        for y in (27.0, 29.02):
            o = tu(y); d = (y-27.0)/2.02; [on([(0, o[0][1])]+o, x, y, z, s, lambda: cut(A, w)) for x, z, w in ((lerp(.73, .6, d), o[0][1], .34), ((o[0][0]+o[1][0])/2, (o[0][1]+o[1][1])/2, .6), (o[1][0], 6.07, .42), (o[1][0], 4.87, .42))]
        for x, y, z in ((2.61, 15.0, 8.24), (2.35, 19.85, 7.96)): on(tl(y), x, y, z, s, lambda: put(A, T(0, 0, .05), lambda: cut(A, .46)))
        for x, y, z in ((3.17, 17.12, 5.29), (3.25, 15.04, 5.23)): on(tl(y), x, y, z, s, lambda: scut(A, .22))
        on(tl(RD+.5), 3.3, RD+.3, 6.23, s, lambda: door_(A, .62, 1.55)); on(tl(17.94), 3.1, 17.94, 5.76, s, lambda: fan(A, s))
    # before her, in the shadow of the tub: a ladder, two red lamp boxes, a lamp
    z = lambda y: tl(y)[0][1]; A.tube([(-.1, RD+2.2, z(15.7)+.16), (-.1, 19.6, z(19.6)+.16)], .022, 5, 'grey'); A.tube([(.22, RD+2.2, z(15.7)+.16), (.22, 19.6, z(19.6)+.16)], .022, 5, 'grey'); [A.rod((-.1, y, z(y)+.16), (.22, y, z(y)+.16), .014, 4, 'rail') for y in [15.9+.33*i for i in range(11)]]; [A.tube([(x, y, z(y)), (x, y, z(y)+.16)], .016, 4, 'grey') for x in (-.1, .22) for y in (15.9, 17.6, 19.3)]
    for x in (-1.27, -.78): A.box(.28, .26, .1, x, 17.14, z(17.14)+.05, .03, 'lino')
    A.lathe([(.1, 0), (.1, .12), (.07, .18), (0, .2)], -1.02, 16.57, z(16.57), 'z', 12, 'brass'); A.lathe([(.06, 0), (.07, .12), (0, .2)], -.23, 27.42, tu(27.4)[0][1]+.03, 'z', 10, 'grey'); A.box(.24, .34, .16, -.23, 27.5, tu(27.4)[0][1]+.08, .03, 'grey')
    # the little tub half way up her front: flat before, its corners eased, its foot drawn in a little
    B = P('Bridge'); out.append(B); B.crease = 26; o = mirror(TUB); R_ = lambda k, y, g=0.0: [(x*k, y, 8.66+(z-8.66)*(k-g)) for x, z in o]
    B.loft([R_(.975, 19.78), R_(1, 21.06)], 'grey', caps=False); B.loft([R_(1, 21.06), R_(.95, 21.06), R_(.9, 19.95)], 'grey', caps=False); B.tube([(x*.975, 21.06, 8.66+(z-8.66)*.975) for x, z in o], .05, 6, 'grey'); B.prism([(x, z) for x, _, z in R_(.92, 0)], 19.93, 19.95, 'grey', bottom=False); B.prism([(x, z) for x, _, z in R_(.975, 0)], 19.77, 19.79, 'grey', top=False)
    glasses(B, -.55, 19.95, 9.75, -.2)
    # the planked roof abaft her shaft and the house under it: two flat plates round its fore corners, three slits, a door; a square tub for a lamp outside it
    q = rv(AH); lo = [(x*.965, 2+(z-2)*.95) for x, z in q]; B.loft([[(x, LH+.12, z) for x, z in mirror(lo)], [(x, LR, z) for x, z in mirror(q)]], 'grey', caps=False); plate_(B, mirror(lo), LH+.13, 'grey', True); deck_plate(B, mirror([(x*1.006, z) for x, z in q]), LR, .1, mat='wood', edge=False); B.tube([(x*1.006, LR-.05, z) for x, z in mirror(q)], 1, mat='grey', sq=(.04, .1), closed=True)
    for s in SX:
        for x, y, z in ((3.62, 19.85, 4.74), (4.0, 19.85, 4.07), (4.1, 19.85, 3.5)): put(B, at_(AH, x, y, z, s), lambda: cut(B, .4))
        put(B, at_(AH, 4.16, LH+.35, 2.45, s), lambda: door_(B, .54, 1.62)); rail_(B, [(s*3.1, 4.95), (s*3.45, 4.78), (s*3.72, 4.45), (s*4.0, 3.85), (s*4.07, 3.0), (s*4.13, 1.8), (s*4.1, .8)], LR, .9, 2, 1.05)
        x0, x1, z0, z1 = 4.02, 5.86, .88, 3.0; w = [(s*x0, z1), (s*x1, z1), (s*x1, z0), (s*x0, z0)]; B.wall(w if s < 0 else w[::-1], 18.02, 19.04, .05, closed=True); B.tube([(a, 19.04, b) for a, b in w], 1, mat='grey', sq=(.07, .05), closed=True); B.box(x1-x0, .06, z1-z0, s*(x0+x1)/2, 18.05, (z0+z1)/2, .01, 'grey'); B.beam((s*3.2, 18.0, 1.94), (s*4.6, 18.0, 1.94), .9, .12, 'grey'); B.beam((s*3.2, 17.1, 1.94), (s*5.2, 17.98, 1.94), .1, .12, 'grey')
        B.lathe([(.16, 0), (.16, .04), (.12, .08), (.12, 1.55), (.2, 1.62), (.2, 1.84), (.13, 1.9), (.13, 2.2)], s*3.85, LR, 3.7, 'y', 16, 'grey'); B.box(.3, .42, .26, s*3.5, LR+.22, 3.95, .03, 'brass'); B.tube([(s*3.0, RD, .8), (s*3.0, LH+.12, .8)], .09, 9, 'grey')
    rail_(B, [(-4.1, .8), (4.1, .8)], LR, .9, 2, 1.1); B.prism([(-2.6, 3.2), (2.6, 3.2), (2.3, 1.4), (-2.3, 1.4)], LR-.02, BX, 'grey', top=False, bottom=False); put(B, T(0, LR+.12, 1.4) @ RY(pi), lambda: door_(B, .66, 1.55))
    bridge(B); crown(B, out)


def bridge(B):
    """Her closed bridge: an arrow's head of plate, its nose a yard across, a flat face swept back on either side of it; each face a breast of armour
    with the wall and its slits set back behind, a pillar at its end. Open wings outside, each with its lamp; the after house across their ends."""
    floor = mirror(rv(NOSE+[(3.35, 7.95), (3.35, 3.3), (4.05, 3.3), (4.06, 1.93)])); plate_(B, floor, BX, 'grey', True); plate_(B, floor, BX+.1, 'lino'); B.tube([(x, BX+.02, z) for x, z in mirror(rv(NOSE))], .045, 6, 'grey')
    k = .7/math.sqrt(2); inner = [(.28, 10.93), (3.33-k, 9.03-k)]; n = mirror([(.6, 11.6)]); B.wall([(.6, 11.6), (-.6, 11.6)], BX, BR_, .07)
    for s in SX:
        f = lambda q: [(s*x, z) for x, z in (q if s > 0 else q[::-1])]; W = lambda q, y0, y1, th=.07: B.wall(f(rv(q)) if 1 else q, y0, y1, th)
        W(NOSE[:2], BX, 24.04); B.tube([(s*x, 24.04, z) for x, z in NOSE[:2]], 1, mat='grey', sq=(.09, .06)); W(NOSE[1:], BX, BR_); W([(.6, 11.6), (.78, 11.4)], BX, BR_); W([(.72, 11.45), (.28, 10.93)], BX, BR_, .05); W([(3.33, 9.03), (3.33-k, 9.03-k)], BX, BR_, .05)                      # nose, breast, pillar
        W(inner, BX, BR_); B.box(.62, .95, .1, s*.82, 23.95, 10.65, .03, 'grey', RY(s*pi/4))
        for x, z in ((1.08, 10.2), (1.7, 9.62), (2.33, 9.0)): put(B, at_(inner, x, 24.27, z, s), lambda: cut(B, .4))
        W([(3.77, 8.05), (3.35, 7.95), (3.35, 3.3), (4.05, 3.3), (4.06, 1.93), (2.5, 1.93)], BX, BR_)
        # her wing: a low breast in flat lengths, a rail over it, the walk between
        fl = [(3.35, 7.95)]+WG+[(4.05, 3.3), (3.35, 3.3)]; g = f(fl); plate_(B, g[::-1], BX, 'grey', True); plate_(B, g[::-1], BX+.1, 'lino'); w = [(s*x, z) for x, z in WG]; B.wall(w[::-1] if s > 0 else w, BX-.02, 23.5, .07); B.tube([(x, 23.5, z) for x, z in w], 1, mat='grey', sq=(.09, .06)); B.tube([(x, BX, z) for x, z in w], .04, 6, 'grey')
        rail_(B, [(s*x, z) for x, z in ((3.78, 7.7), (4.03, 6.89), (4.42, 5.73), (4.87, 4.35), (5.1, 3.39), (5.0, 2.9), (4.7, 2.52))], 23.5, .34, 1, .95)
        put(B, T(s*3.35, BX+.12, 5.1) @ RY(s*pi/2), lambda: door_(B, .62, 1.55)); put(B, T(s*3.37, 24.1, 7.1) @ RY(s*pi/2), lambda: B.box(.42, .42, .2, 0, 0, .1, .03, 'grey')); [B.tube([(s*3.39, BX+.1, z), (s*3.39, BR_-.05, z)], .025, 5, 'grey') for z in (6.42, 6.06)]; put(B, T(s*3.37, 24.05, 5.6) @ RY(s*pi/2), lambda: (B.box(.2, .42, .09, 0, 0, .04, .02, 'lino'), B.lathe([(.07, 0), (.07, .1), (0, .12)], .03, -.05, .08, 'z', 10, 'brass')))
        put(B, at_(NOSE[1:], 3.74, 22.97, 8.1, s), lambda: fan(B, s)); [bracket(B, (s*3.0, z), (s*x, z), BX, 1.0, .06) for z, x in ((6.4, 4.1), (4.4, 4.75), (2.8, 4.9))]; bracket(B, (s*1.2, 8.3), (s*1.2, 10.9), BX, .9, .06)
    # its roof: over the nose, the inner wall, the pillars and the after house, with the brass rings of the lights let into it
    r = [(.6, 11.6), (.66, 11.3), (.36, 10.98), (3.33-k+.06, 9.03-k+.08), (3.38, 9.0), (3.8, 8.05), (3.4, 7.95), (3.4, 3.35), (4.1, 3.35), (4.1, 1.88)]; deck_plate(B, mirror(rv(r)), BR_, .1, mat='grey', edge=False); B.tube([(x, BR_-.04, z) for x, z in mirror(rv(r))], 1, mat='grey', sq=(.05, .09), closed=True)
    for s in SX:
        for x, z in ((.76, 9.84), (3.25, 8.49), (3.5, 2.15)): B.lathe([(.27, 0), (.27, .05), (.21, .07), (.21, .03), (0, .03)], s*x, BR_, z, 'y', 20, 'brass')
    B.box(.14, .5, .44, -.68, 22.95, 11.35, .03, 'dark'); B.lathe([(.1, 0), (.1, .16), (0, .22)], -.74, 23.0, 11.4, '-x', 12, 'glass'); loop_(B, -.42, BR_, 11.1, .62, .48)
    # the open bridge over it: a flat front at a man's waist, its corners cut off, its sides a man's height, a low breast across behind
    y0 = BR_+.03; o = mirror(rv(OF[:1]+OS+[(3.0, 2.3)])); plate_(B, o, y0, 'grey', True); plate_(B, o, y0+.08, 'lino'); B.tube([(x, y0+.02, z) for x, z in o], .045, 6, 'grey', closed=True); fr = mirror(rv(OF)); breast(B, fr, y0, 25.81, .08)
    breast(B, [(-3.37, 2.67), (-3.0, 2.3), (3.0, 2.3), (3.37, 2.67)], y0, 25.84, .07); B.box(.36, 1.05, .4, 2.5, 25.4, 2.05, .04, 'grey')
    for s in SX:
        w = [(s*x, z) for x, z in OS]; w = w[::-1] if s > 0 else w; B.wall(w, y0, 26.82, .13); B.tube([(x, 26.82, z) for x, z in w], 1, mat='grey', sq=(.17, .09)); B.tube([(s*OS[0][0], 25.7, OS[0][1]), (s*OS[0][0], 26.82, OS[0][1])], 1, mat='grey', sq=(.13, .13))
        for z in (6.67, 5.43): put(B, at_(OS, 3.34, 26.23, z, s), lambda: cut(B, .44))
        put(B, at_(OS, 3.36, 26.25, 3.25, s), lambda: fan(B, s))
    # its instruments: the sight on its box before her shaft, one more at the corner to starboard
    B.box(.44, .42, .36, 1.4, 25.95, 8.6, .04, 'white'); B.tube([(1.4, y0, 8.6), (1.4, 25.8, 8.6)], .07, 8, 'grey'); B.lathe([(.14, 0), (.18, .1), (.18, .3), (.1, .42), (0, .44)], 1.4, 26.16, 8.6, 'y', 14, 'white'); B.lathe([(.16, 0), (.16, .22), (0, .24)], 1.68, 25.95, 8.55, 'x', 12, 'grey')
    glasses(B, -2.55, y0+.08, 7.75, -.5); B.box(.5, .05, .1, -2.55, 26.25, 7.8, .01, 'grey')


def crown(B, out):
    # the tub at her head: a flat front, its corners cut, straight sides; the one hooded port in its face, her main director within
    o = mirror(rv(TF)); plate_(B, o, TP, 'grey', True); plate_(B, o, TP+.12, 'lino'); B.wall(o, TP, 30.76, .08, closed=True); B.tube([(x, 30.76, z) for x, z in o], 1, mat='grey', sq=(.1, .06), closed=True); B.tube([(x, TP+.02, z) for x, z in o], .04, 6, 'grey', closed=True)
    with B.at(T(-.3, 30.14, 8.9)): B.front([(-.17, -.3), (.17, -.3), (.17, .1), (.1, .28), (-.1, .28), (-.17, .1)], .08, 0, mat='grey'); B.cube(.2, .2, .04, 0, -.02, .1, 'black'); B.box(.34, .2, .12, 0, -.34, .06, .02, 'dark')
    for s in SX: put(B, at_(TF, 3.01, 29.58, 6.22 if s > 0 else 7.6, s), lambda: fan(B, s))
    director(B, 0, 29.9, 5.02, deep=.5, glass=False)
    # her yards: one athwart behind her director with her aerials along it, two more splayed aft from her shaft for signals
    M = P('Foreyards'); out.append(M); y_ = (31.0, 1.31); M.tube([(-4.0, y_[0], y_[1]), (4.0, y_[0], y_[1])], .055, 7, 'grey'); [M.ring(.075, .02, x, y_[0], y_[1], 'x', 8, 4, 'grey') for x in (-3, -2, -1, 1, 2, 3)]
    for s in SX:
        for v in (30.56, 30.36): M.tube([(s*2.95, v, 2.3), (s*3.75, 30.96, 1.4)], .035, 6, 'grey')
        M.tube([(s*1.4, 30.9, 3.1), (s*1.1, y_[0], y_[1])], .045, 6, 'grey'); R_, N, E = (s*2.0, 28.22, 4.05), (s*3.95, 28.67, 1.72), (s*5.91, 29.11, -.6); M.tube([R_, N], .095, 8, 'grey'); M.tube([N, E], .065, 8, 'grey'); M.tube([(s*2.05, 28.73, 4.14), (s*3.8, 28.72, 1.9)], .035, 6, 'grey'); M.tube([(s*2.15, 27.48, 3.86), (s*3.75, 28.58, 1.95)], .04, 6, 'grey')
        for t in (.28, .52, .74, .93): a = tuple(lerp(u, v, t) for u, v in zip(N, E)); M.lathe([(.03, -.26), (.05, -.18), (.03, -.05)], *a, 'y', 7, 'dark'); M.rod((a[0], a[1]-.2, a[2]), (s*(4.35+.22*t), 18.3, lerp(1.2, -.2, t)), .013, 4, 'rail')
