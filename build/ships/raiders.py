"""What the Hagen and the Hildebrand have in common: two raiders of the same hand, a funnel on a long house either side
of a waist with a catapult laid across it and their boats on a grid of beams over that. Each part is drawn at the
places its ship gives it. `shifted` draws a part of another ship's on this hull, so far along her and so far up."""
import copy
from common import *
from usn_cruiser import pole, yard_on
from usn_battleship import side
from decks import Deck
from kriegsmarine import *
import random
import bismarck as bk, kurfurst as kf, hipper
from bismarck import fit, footband, knees, platform, shield, wall_at, arc_in
from hipper import raft, X_


def shifted(out, mods, fn, L, cam, dz, dy=0.0, cut=()):
    """Draw `fn(out)` of another ship's module as if this hull lay under it `dz` metres aft and `dy` lower, then set what it drew
    back in its place. `cut`: boxes (x0, x1, y0, y1, z0, z1), in this ship's metres, whose faces are left out."""
    M = copy.copy(L); M.f0 = L.f0-dz/L.space; M.base = L.base-dy; M.sheer = lambda z: L.sheer(z+dz)-dy; K = Deck(M, cam); on = lambda x, z: K.MD(x, z); keep = []
    for m in mods:
        for k, v in (('L', M), ('K_', K), ('MD', K.MD), ('ME', K.ME), ('on', on), ('FR', lambda z: L.f0-(z+dz)/L.space), ('LAMPS', [])):
            if hasattr(m, k): keep.append((m, k, getattr(m, k))); setattr(m, k, v)
    n = len(out); fn(out); lamps = [q for m in mods if hasattr(m, 'LAMPS') for q in m.LAMPS]
    for m, k, v in keep: setattr(m, k, v)
    for p in out[n:]:
        p.V[:] = [(v[0], v[1]+dy, v[2]+dz) for v in p.V]
        if cut:
            bad = [any(b[0] <= v[0] <= b[1] and b[2] <= v[1] <= b[3] and b[4] <= v[2] <= b[5] for b in cut) for v in p.V]; ok = [i for i, f in enumerate(p.F) if not all(bad[j] for j in f)]
            p.F[:] = [p.F[i] for i in ok]; p.M[:] = [p.M[i] for i in ok]
    return [(x, y+dy, z+dz, s) for x, y, z, s in lamps]


def louvres(p, x, y0, y1, z0, z1, sg, rows=6, cols=3):
    """A wall of long shutters let into a casing's side: the frame, its mullions, each blade raked."""
    X = sg*x; h, w = y1-y0, z1-z0
    with p.at(T(X, (y0+y1)/2, (z0+z1)/2) @ RY(sg*pi/2)):
        p.box(w+.16, h+.16, .06, 0, 0, .02, .02, 'grey'); p.cube(w-.02, h-.02, .02, 0, 0, .045, 'dark')
        for c in range(cols+1): p.cube(.07, h, .1, -w/2+w*c/cols, 0, .07, 'grey')
        for r in range(rows): v = -h/2+h*(r+.5)/rows; p.push(T(0, v, .08) @ RX(.62)); p.cube(w-.04, h/rows*.8, .025, 0, 0, 0, 'grey'); p.pop()


def house(A, o, y0, y1, y2, w, on, plan='', roof='dark'):
    """A long house under a funnel, its shoulders sloped in to breadth `w` between y1 and y2: `o` its port outline."""
    H = mirror(o); r = lambda v, k: [(max(-k, min(k, x)), v, z) for x, z in H]
    A.loft([[(x, on(x, z)-.08 if y0 is None else y0, z) for x, z in H], r(y1, 99), r(y2-.1, w)], 'grey', caps=False); f = on if y0 is None else y0; footband(A, H, f); g = (lambda x, z: on(x, z)+.05) if y0 is None else (lambda x, z: y0+.05)
    A.tube([(x*1.002, g(x, z), z) for x, z in H], .05, 5, 'dark', closed=True); A.tube(r(y1, 99), .035, 5, 'grey', closed=True); fit(A, o, f, y1-.1, plan)
    c = [(max(-w, min(w, x)), z) for x, z in H]; q = [c[0]]+[b for a, b in zip(c, c[1:]) if math.dist(a, b) > .02]; q = q[:-1] if math.dist(q[0], q[-1]) < .02 else q
    deck_plate(A, q, y2, .1, roof)


def float_racks(A, x0, y0, x1, y1, zs, sg, l=2.5):
    """Life floats on the slope of a shoulder from (x0, y0) up to (x1, y1), each on two bearers and strapped down."""
    a = math.atan2(y1-y0, x0-x1); cx, cy = (x0+x1)/2, (y0+y1)/2
    for z in zs:
        with A.at(T(sg*cx, cy, z) @ RZ(-sg*a)):
            [A.cube(math.dist((x0, y0), (x1, y1))*.92, .1, .09, 0, .06, e, 'grey') for e in (-l*.27, l*.27)]; raft(A, 0, .11, 0, math.dist((x0, y0), (x1, y1))*.86, l*.8)
            [A.tube([(-1.1, .1, e), (-1.0, .62, e), (1.0, .62, e), (1.1, .1, e)], .022, 4, 'dark') for e in (-l*.2, l*.2)]


def bollard_rail(C, z, g, X, y, on):
    """The catapult laid across her waist, low on her deck: two rails on their chairs, the shuttle's rope between them, a turntable
    let into the deck at either end for the car that brings the plane."""
    n = 26; xs = [lerp(-X, X, i/n) for i in range(n+1)]
    for s in (-1, 1):
        for a, b in zip(xs, xs[1:]): m = (a+b)/2; C.beam((a, y-.09, z+s*g), (b, y-.09, z+s*g), .17, .14, 'grey')
        C.beam((-X, y, z+s*g), (X, y, z+s*g), .09, .06, 'dark')
        for a in xs: v = on(a, z); C.box(.34, max(.1, y-.14-v+.05), .4, a, (v-.05+y-.14)/2, z+s*g, .015, 'grey'); [C.lathe([(.022, 0), (0, .025)], a+e, v+.02, z+s*(g+.27), 'y', 5, 'grey') for e in (-.1, .1)]
    for a in xs[1::2]: C.beam((a, y-.2, z-g), (a, y-.2, z+g), .1, .08, 'grey')
    for q in (-1, 1):
        C.box(.5, .5, 2*g+.5, q*(X+.12), y-.16, z, .05, 'grey'); C.lathe([(.2, -g*.8), (.2, g*.8)], q*(X-.6), y-.16, z, 'z', 16, 'dark'); [C.cyl(.14, .5, q*(X-.35), y+.02, z+s*g, 'x', 12, .02, 'dark') for s in (-1, 1)]
        C.cable([(q*.8, y-.12, z), (q*(X-.7), y-.06, z)], .03)
    C.box(1.7, .42, 1.1, 0, y-.1, z, .05, 'grey'); C.lathe([(.3, -.42), (.3, .42)], 0, y-.05, z, 'x', 18, 'dark')


def turntable(C, x, z, r, on, legs=((1, 0), (-1, 0))):
    """A turntable in the planked deck: its rim, the plate, the two rails over it and the tracks that lead to it."""
    v = on(x, z); C.lathe([(r, -.12), (r, .05), (r-.14, .07), (r-.14, .05), (0, .05)], x, v, z, 'y', 44, 'grey'); C.bolts(24, r-.07, x, v+.07, z, r=.022); [C.beam((x-r*.86, v+.09, z+e), (x+r*.86, v+.09, z+e), .08, .06, 'dark') for e in (-.55, .55)]


def boat_grid(A, z0, z1, xs, y, hangers, d=.26):
    """The grid of beams her boats lie on, high over the catapult: long I-beams house to house, ties across them, chocks' rails."""
    for x in xs:
        A.beam((x, y-.04, z0), (x, y-.04, z1), .2, .05, 'grey'); A.beam((x, y-d, z0), (x, y-d, z1), .2, .05, 'grey'); A.beam((x, y-d/2, z0), (x, y-d/2, z1), .05, d, 'grey')
    n = 5
    for i in range(n+1): z = lerp(z0, z1, (i+.5)/(n+1)); A.beam((xs[0], y-d*.6, z), (xs[-1], y-d*.6, z), .1, .14, 'grey')
    for x in hangers: A.beam((x, y+.02, z0+.1), (x, y+.02, z1-.1), .5, .04, 'dark')


def launch(A, x, y, z, l, b, yaw=0.0):
    """One of her motor boats on its chocks."""
    seabee(A, x, y+.5, z, l, b, 1.4, yaw); cradle(A, x, y, z, l, .55)


def pinnace(A, x, y, z, l, b, cover): A.whaleboat(x, y+.62, z, l, b, 1.0, yaw=0, cover=cover, gripes=(-l*.28, l*.28)); [A.side([(z+e-.09, y), (z+e+.09, y), (z+e+.07, y+.8), (z+e-.07, y+.8)], b*.72, x, mat='grey') for e in (-l*.27, l*.27)]


def drum_stand(A, x, z, r, v, on, seat, face=pi/2, door=True):
    """The drum of plate a secondary turret stands on, a door and a ladder in it, scuttles between."""
    A.lathe([(r, on(x, z)-.1), (r, v-.75), (r+.42, v-.16), (r+.42, v), (0, v)], x, 0, z, 'y', 48, 'grey'); A.ring(r+.01, .028, x, lerp(on(x, z), v, .5), z, 'y', 48, 4, 'grey'); A.lathe([(r+.05, on(x, z)-.05), (r+.05, on(x, z)+.22), (r, on(x, z)+.22)], x, 0, z, 'y', 48, 'dark'); s = 1 if x >= 0 else -1
    for t in (.5, 1.1, 1.9, 2.5): A.push(T(x, 0, z) @ RY(s*t)); A.port(0, lerp(on(x, z), v, .52), r, 'z+', .16); A.pop()
    if door: A.push(T(x, on(x, z)+.14, z) @ RY(s*face)); A.door(0, 0, r-.005, 'z+', .66, min(1.6, v-on(x, z)-.6)); A.pop(); A.push(T(x, 0, z) @ RY(s*(face+1.0))); A.rungs(0, on(x, z)+.3, v, r, 'z+', .42, .33, .3); A.pop()
    ring_seat(A, x, z, v, seat)


def ring_seat(A, x, z, v, seat): A.lathe([(2.2, v-.02), (2.2, seat-.26), (2.1, seat-.18), (2.1, seat-.12), (0, seat-.12)], x, 0, z, 'y', 48, 'grey'); A.bolts(30, 2.15, x, v+.03, z, r=.026)
