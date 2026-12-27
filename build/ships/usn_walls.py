"""Steel Currents: Naval Battles. What stood on the walls and the decks of the United States Navy's big
ships, drawn piece by piece off close photographs of them: the plates and their butts, doors, scuttles,
hose racks, cable runs, spare barrels in their racks, floats, ladders, ventilators and ducts, searching
lamps, sight pits, funnel hoods. `Wall` walks one wall of a deckhouse, port side aft to forward, keeps
count of what already hangs where, and does the same to starboard."""
import random
from usn_fine import *
from usn_cruiser import *
from usn_battleship import side
from decks import *
from fine import *
from fine import grid as sheet
from usn_fine import lockers_


def lobes(o, rounds, x=None):
    """An outline (aft to forward) bulged out round each of `rounds` (x, z, r) along its straight run at `x`."""
    out = []
    for a, b in zip(o, o[1:]):
        out.append(a)
        for cx, cz, r in rounds:
            if min(a[1], b[1])-.01 <= cz <= max(a[1], b[1])+.01:
                X = lerp(a[0], b[0], (cz-a[1])/((b[1]-a[1]) or 1)); A = math.acos(max(-1, min(1, (X-cx)/r))); n = max(6, int(A*7)); out += [(cx+r*math.cos(t), cz+r*math.sin(t)) for t in [lerp(-A, A, i/n) for i in range(n+1)]]
    return out+[o[-1]]


def chamfer(o, r=.35, n=3):
    """An outline with its corners rounded."""
    q = bend([(x, 0, z) for x, z in o], r, n); return [(a, c) for a, _, c in q]


# ---- things on a wall, each made at +z in its own frame, its middle at the origin -------------------------------------------------
def hung_float(p, w=1.35, l=2.6):
    """A Carley float hung flat on a wall by its two hooks, its line round it, a paddle lashed across it."""
    p.push(RX(pi/2) @ RY(pi/2)); raft_flat(p, 0, .24, 0, w, l, .18); p.pop(); [p.beam((q*l*.3, -w/2-.06, 0), (q*l*.3, -w/2-.06, .46), .06, .06, 'grey') for q in (-1, 1)]; [p.beam((q*l*.3, w/2+.02, 0), (q*l*.3, w/2+.02, .4), .05, .03, 'grey') for q in (-1, 1)]


def spares(p, l=2.6, n=3, r=.055):
    """Spare barrels in their wall rack: `n` of them one over the other, clamped in two straps."""
    for k in range(n): y = (k-(n-1)/2)*.2; p.lathe([(0, -l/2), (r*1.35, -l/2), (r*1.35, -l/2+.35), (r, -l/2+.4), (r*.8, l/2-.2), (r*1.3, l/2-.15), (r*1.3, l/2), (0, l/2)], 0, y, .13, 'x', 8, 'dark')
    for q in (-.62, .1, .74): p.box(.09, n*.2+.12, .2, q*l/2, 0, .1, .01, 'grey')


def pipes(p, h=1.7, n=2, r=.04):
    """Cable or steam pipes up a wall, their heads bent over into it, straps across them."""
    for k in range(n): x = (k-(n-1)/2)*r*3; p.tube(bend([(x, -h/2, .02+r*1.2), (x, h/2-.1*k, .02+r*1.2), (x+.24, h/2+.14-.1*k, .02+r*1.2), (x+.24, h/2+.14-.1*k, -.02)], .12, 3), r, 6, 'grey')
    for y in (-h*.32, h*.12): p.cube(r*3*n+.04, .045, r*2.6+.03, 0, y, r*1.3, 'grey')


def hoserack(p):
    """A fire hose flaked over its saddle, its valve and nozzle."""
    p.box(.56, .06, .2, 0, .32, .1, .01, 'grey')
    for k in range(5): x = -.2+.1*k; p.tube([(x, -.3, .1), (x, .33, .16), (x, .36, .1), (x, .33, .05), (x, -.26, .05)], .032, 5, 'canvas')
    p.lathe([(.05, 0), (.05, .16), (.08, .17), (.08, .22), (0, .22)], .42, .3, 0, 'z', 10, 'red'); p.handwheel(.09, .42, .3, .25, ax='z', mat='red', knob=False); p.tube([(.42, .3, .1), (.42, -.4, .1)], .035, 6, 'grey')


def duct(p, w=.62, h=1.7, d=.42):
    """A ventilation trunk up a wall with a mushroomed hood turned down over its mouth."""
    p.box(w, h, d, 0, 0, d/2, .04, 'grey'); [p.box(w+.05, .05, d+.05, 0, y, d/2, .008, 'grey') for y in (-h*.3, h*.12)]; p.push(T(0, h/2-.42, d-.06)); inlet(p, w*.92, .46, .3); p.pop()


def loop_duct(p, w=2.1, h=1.3, r=.17):
    """The fat round trunk that runs along under a deck and down at either end."""
    p.tube(bend([(-w/2, -h/2, r), (-w/2, h/2, r), (w/2, h/2, r), (w/2, -h/2, r)], .42, 5), r, 12, 'grey'); [p.tube([(x-.03, h/2, r), (x+.03, h/2, r)], r*1.16, 12, 'grey') for x in (-w*.22, w*.22)]; [p.tube([(q*w/2, -h*.2-.03, r), (q*w/2, -h*.2+.03, r)], r*1.16, 12, 'grey') for q in (-1, 1)]


def stow(p, w=1.2, h=.8, d=.38):
    """A steel locker on a wall: two lids, their hinges and dogs, its feet."""
    p.box(w, h, d, 0, 0, d/2+.03, .025, 'grey'); [(p.push(T(q*w*.245, .0, d+.03)), lid(p, w*.44, h*.84, .025, ((1, .16), (1, -.16)), -1), p.pop()) for q in (-1, 1)]; p.box(w+.06, .03, d+.06, 0, h/2+.01, d/2+.04, .008, 'grey'); [p.cube(.06, .12, d*.7, q*w*.38, -h/2-.05, d/2, 'grey') for q in (-1, 1)]


def jboxes(p, n=3, seed=1):
    """Switch boxes with their cables run up the wall."""
    R = random.Random(seed)
    for k in range(n): x = (k-(n-1)/2)*.34; h = R.uniform(.2, .36); p.box(.24, h, .12, x, 0, .06, .015, 'grey'); p.cube(.12, .035, .02, x, h*.2, .13, 'dark'); p.tube([(x, h/2, .04), (x, .95, .04)], .014, 4, 'dark'); p.tube([(x+.05, -h/2, .04), (x+.05, -.6, .04)], .014, 4, 'dark')


def buoy(p, r=.36):
    """A ring buoy on its bracket."""
    p.ring(r, .075, 0, 0, .09, 'z', 22, 8, 'white'); [(p.push(T(r*math.cos(a), r*math.sin(a), .09) @ RZ(a)), p.cube(.17, .13, .17, 0, 0, 0, 'red'), p.pop()) for a in (pi/4, 3*pi/4, -pi/4, -3*pi/4)]; p.cube(.06, .06, .1, 0, -r-.02, .04, 'grey'); p.cube(.06, .06, .1, 0, r-.02, .04, 'grey')


def boom(p, l=5.0, r=.075):
    """A spar stowed along a wall on hooks."""
    p.lathe([(0, -l/2), (r*.7, -l/2), (r, -l*.2), (r, l*.2), (r*.7, l/2), (0, l/2)], 0, 0, r+.1, 'x', 9, 'wood'); [p.tube([(x, .02, 0), (x, -r-.03, .06), (x, -r-.04, r*2+.1), (x, r*.4, r*2+.16)], .018, 4, 'grey') for x in (-l*.33, 0, l*.33)]


def lampbracket(p):
    """A shaded deck light on its bent pipe."""
    p.tube([(0, 0, 0), (0, .12, .1), (0, .12, .26)], .02, 5, 'grey'); p.lathe([(.03, .02), (.13, -.06), (.13, -.09), (0, -.09)], 0, .12, .28, 'y', 12, 'grey')


THINGS = {'spares': (spares, 2.7, 1.55), 'pipes': (pipes, .7, 1.15), 'pipes3': (lambda p: pipes(p, 1.6, 3), .8, 1.1), 'hose': (hoserack, 1.2, 1.1), 'duct': (duct, .8, .95), 'stow': (stow, 1.35, .62), 'jbox': (jboxes, 1.1, 1.25), 'float': (hung_float, 2.9, 1.25), 'loop': (loop_duct, 2.5, 1.2), 'buoy': (buoy, .9, 1.45), 'boom': (boom, 5.3, 2.02), 'lamp': (lampbracket, .4, 1.95)}


class Wall:
    """One wall (port side, aft to forward), and its twin to starboard."""
    def __init__(s, p, o, y0, y1, taken=()):
        s.p, s.o, s.y0, s.y1, s.L = p, o, y0, y1, Line(o); s.took = [tuple(t) for t in taken]
    def free(s, t, w):
        """Whether `w` metres about `t` along it are clear and lie on one flat."""
        if t-w/2 < .08 or t+w/2 > s.L.L-.08 or any(abs(t-a) < (w+b)/2 for a, b in s.took): return False
        return abs(math.remainder(s.L.yaw(t-w/2+.06, .04)-s.L.yaw(t+w/2-.06, .04), 2*pi)) < .06
    def put(s, t, y, fn, *a, w=.8, sides=(1, -1), off=.0, **k):
        s.took.append((t, w)); x, z = s.L.at(t); q = s.L.yaw(t)
        for sg in sides:
            with s.p.at(T(sg*x, y, z) @ RY(sg*q) @ T(0, 0, off)): fn(s.p, *a, **k)
    def z(s, z): t = s.L.where(lambda a, b: b >= z); return s.L.L if t is None else t
    def door(s, *ts, w=.7, h=1.6, sill=.15, sides=(1, -1)):
        for t in ts: s.put(t*s.L.L if isinstance(t, float) and t <= 1 else t, s.y0+sill, lambda p: p.door(0, 0, 0, 'z+', w, h), w=1.05, sides=sides)
    def ports(s, y, every=2.4, r=.17, w=.42):
        """A row of scuttles `y` over the wall's foot, a drip lip over each."""
        n = max(1, round(s.L.L/every))
        for i in range(n):
            t = s.L.L*(i+.5)/n
            if s.free(t, w): s.put(t, s.y0+y, lambda p: (p.port(0, 0, .004, 0, r), p.tube([(r*1.5*math.cos(a), r*1.5*math.sin(a)+.01, .03) for a in [lerp(.25, pi-.25, k/6) for k in range(7)]], .016, 4, 'grey')), w=w)
    def ladder(s, t, up=.1): s.put(t, 0, lambda p: p.rungs(0, s.y0+.35, s.y1+up, 0, 'z+', .42, .33, .11), w=.55)
    def plates(s, every=2.3, laps=(), rivet=.55, foot=True):
        """The butts and laps of its plating both sides, cut where a thing hangs; the angle at its foot and its head."""
        n = max(1, round(s.L.L/every)); p = s.p
        for i in range(1, n):
            t = s.L.L*i/n
            if any(abs(t-a) < b/2+.08 for a, b in s.took): continue
            m = max(2, round((s.y1-s.y0)/rivet)); x, z = s.L.at(t); q = s.L.yaw(t)
            for sg in (1, -1):
                with p.at(T(sg*x, 0, z) @ RY(sg*q)): strap(p, .12, s.y1-s.y0-.06, 0, (s.y0+s.y1)/2, -.004, .018); [stud(p, e, lerp(s.y0+.1, s.y1-.1, k/m), .013, .011, .01) for k in range(m+1) for e in (-.036, .036)]
        for sg in (1, -1):
            o = outset(s.o, .01); [p.tube([(sg*x, y, z) for x, z in o], .014, 4, 'grey') for y in laps]; p.tube([(sg*x, s.y0+.04, z) for x, z in o], .045, 4, 'grey') if foot else None; p.tube([(sg*x, s.y1-.03, z) for x, z in o], .03, 4, 'grey')
    def fill(s, seed, what=('stow', 'hose', 'pipes', 'jbox', 'spares', 'duct', 'buoy', 'float', 'pipes3', 'lamp'), gap=.45, share=.8):
        """Hangs things along what is left of it, no two alike side by side."""
        R = random.Random(seed); t = .3; last = ''
        while t < s.L.L-.3:
            k = R.choice([w for w in what if w != last] or what); fn, w, y = THINGS[k]
            if s.y0+y+.55 > s.y1 and k not in ('stow', 'hose'): k = 'stow'; fn, w, y = THINGS[k]
            if R.random() < share and s.free(t+w/2, w): s.put(t+w/2, s.y0+y, fn, w=w); last = k; t += w+gap*R.uniform(.5, 1.6)
            else: t += .35


# ---- decks and pits ---------------------------------------------------------------------------------------------------------------
def pit(p, x, y, z, yaw=0.0, r=1.02, h=1.12, stem=0.0, floor=.1):
    """A light gun director's round pit with its man-aimed sight; `stem`: how tall the drum under it is."""
    if stem: p.lathe([(.62, -stem), (.62, -.42), (r-.03, -floor)], x, y, z, 'y', 28, 'grey')
    p.lathe([(r, -floor), (r, 0), (0, 0)], x, y, z, 'y', 28, 'grey'); g = D(38); screen(p, ring_of(x, z, r, yaw_(yaw)+g/2, yaw_(yaw)+2*pi-g/2, 24), y-floor, y+h, every=1.1, plates=False); mk51(p, x, y+.02, z, yaw)


def yaw_(a): return -a


def quad_pit(p, x, z, v, r, gap, base=None, h=1.42, n=10, knees=(), ladder=None, floor=.12, wood=False):
    """A quad Bofors' tub: its plate, screen, lockers and seat. gap: (the bearing its way in looks, its width). `base`: a drum under it down to there; `knees`: bearings of the plate knees under its rim."""
    sg = 1 if x > 0 else -1; a, d = gap; a = pi-sg*a; a0, a1 = a+d/2, a+2*pi-d/2
    if base is not None: p.lathe([(r-.02, base-v), (r-.02, 0), (0, 0)], x, v, z, 'y', 44, 'grey')
    else: deck_plate(p, ring_of(x, z, r, n=44), v, floor)
    p.lathe([(r-.06, .005), (0, .005)], x, v, z, 'y', 44, 'deck'); screen(p, ring_of(x, z, r, a0, a1, 34), v-floor, v+h, every=.95); lockers_(p, x, v, z, r, n, a0+.15, a1-.15); seat4(p, x, v, z)
    for k in knees: p.push(T(x, v-floor, z) @ RY(sg*k)); web(p, [(.9, 0), (r-.04, 0), (r-.04, -.08), (.9, -.75)], .05); p.pop()
    if ladder is not None: p.push(T(x, 0, z) @ RY(sg*ladder[0])); p.rungs(0, ladder[1], v+h, r, 'z+', .4, .33, .1); p.pop()


def low_screen(p, pts, v, h=1.15, every=1.05, knee_=.42):
    """The light guns' screen on an open deck: its plate, rolled rim, and the triangular stays that stand inside it. v(x, z): how the deck lies."""
    f = v if callable(v) else (lambda a, b: v); q = outset(pts, .012); p.wall(q, lambda a, b: f(a, b)-.03, lambda a, b: f(a, b)+h, .03); p.tube([(x, f(x, z)+h, z) for x, z in q], .036, 5, 'grey'); L = Line(q); n = max(2, round(L.L/every))
    for i in range(n+1):
        t = lerp(.08, L.L-.08, i/n); x, z = L.at(t)
        with p.at(L.frame(t, f(x, z))): web(p, [(-.03, 0), (-.03-knee_, 0), (-.03-knee_, .05), (-.06, h-.1), (-.03, h-.04)], .035); strap(p, .09, h-.1, 0, h/2, .004, .014)


def stair(p, a, b, w=.66): p.stairs(a, b, w)


def hood(p, z0, z1, w, y0, lid_, zt, m0, m1, ribs=7, open_=.72):
    """A funnel's hood: her sides carried up to a lid that climbs from lid_[0] at z0 to lid_[1] at zt and is rounded over down to y0 at z1; along the lid from m0 to m1 the uptakes' mouth, sunk between its
    coamings, bars across it."""
    pl = tear(z0, z1, w, 16, .5, .8); W = lambda z: next((lerp(a[0], b[0], (z-a[1])/max(1e-9, b[1]-a[1])) for a, b in zip(pl, pl[1:]) if a[1] <= z <= b[1]), 0.0)
    top = lambda z: lerp(lid_[0], lid_[1], (z-z0)/(zt-z0)) if z <= zt else y0+(lid_[1]-y0)*math.sqrt(max(0, 1-((z-zt)/(z1-zt))**2.2))
    S = [z0+(zt-z0)*t for t in (.005, .02, .05, .1, .17, .26, .36, .47, .58, .69, .8, .9, 1)]+[lerp(zt, z1, math.sin(pi/2*i/10)) for i in range(1, 10)]+[lerp(zt, z1, .998)]; R = []; deep = 1.3
    zz = [lerp(m0, m1, i/ribs) for i in range(ribs+1)]; mw = lambda z: max(.2, W(min(m1, max(m0, z)))*open_); S = sorted([z for z in S if not m0-.05 < z < m1+.05]+[m0-.012, m1+.012]+zz)
    for z in S:
        h, x = top(z), max(.03, W(z)); r = min(.34, x*.5, max(.02, (h-y0)*.45)); g = deep if m0-.001 <= z <= m1+.001 else .0; e = min(mw(z), (x-r)*.96); half = [(x, y0)]+[(x-r+r*math.cos(t), h-r+r*math.sin(t)) for t in [pi/2*i/5 for i in range(6)]]+[(e, h), (e*.998, h-g)]; R.append([(u, v, z) for u, v in half]+[(-u, v, z) for u, v in reversed(half)])
    p.loft(R, 'grey')
    for i in range(2, len(R)-2, 2): [p.tube([(q*x, y, z) for x, y, z in R[i][:8]], .018, 4, 'grey') for q in (1, -1)]
    # the mouth's coaming, its throat, its bars
    e = [(mw(z), z) for z in zz]; o = mirror(e); up = .42; f = lambda z, d: top(z)+d
    p.add([(x*s, f(z, d), z) for s, d in ((1.06, -.03), (1.06, up), (1.0, up), (.99, -deep+.05)) for x, z in o], [(k*len(o)+i, k*len(o)+(i+1) % len(o), (k+1)*len(o)+(i+1) % len(o), (k+1)*len(o)+i) for k in range(2) for i in range(len(o))], 'grey'); p.add([(x*s, f(z, d), z) for s, d in ((.995, up-.02), (.99, -deep+.05)) for x, z in o], [(i, (i+1) % len(o), len(o)+(i+1) % len(o), len(o)+i) for i in range(len(o))], 'dark')
    n = len(e); p.add([(x*.99, f(z, .06-deep), z) for x, z in o], [(i, i+1, 2*n-2-i, 2*n-1-i) for i in range(n-1)], 'black'); p.tube([(x*1.06, f(z, up), z) for x, z in o], .045, 6, 'grey', closed=True)
    for (x, z) in e[1:-1]: p.beam((-x, f(z, up-.1), z), (x, f(z, up-.1), z), .045, .2, 'dark')
    for q in (-.5, 0, .5): p.tube([(x*q, f(z, up-.1), z) for x, z in e], 1, mat='dark', sq=(.045, .18))
    for x, z in e[::2]: [web_(p, s*x*1.06, f(z, 0), z, s) for s in (1, -1)]
    return top, W


def web_(p, x, y, z, s): p.push(T(x, y, z) @ RY(s*pi/2)); web(p, [(0, .42), (.24, .0), (0, .0)][::-1], .03); p.pop()


def casing(p, pts, y0, y1, every=1.3, laps=()):
    """A casing's walls with the round-headed joints of its plates shown."""
    p.prism(pts, y0, y1, 'grey', bottom=False, top=False); L = Line(pts+[pts[0]]); n = max(3, round(L.L/every))
    for i in range(n):
        with p.at(L.frame(L.L*i/n, 0)): strap(p, .1, y1-y0-.05, 0, (y0+y1)/2, -.006, .018)
    [p.tube([(x, y, z) for x, z in outset(pts, .01, True)], .02, 4, 'grey', closed=True) for y in laps]


def skeg(K, L, x, R, sg):
    """A deep fin under her run: R [(z, foot y, top y, half-breadth at its foot, at its top)]."""
    Q = []
    for z, h0, h1, w0, w1 in R:
        hh = [lerp(h0, h1, t) for t in (0, .02, .1, .28, .5, .72, 1)]; w = [lerp(w0, w1, t**1.2) for t in (0, .02, .1, .28, .5, .72, 1)]; w[0] *= .7
        Q.append([(sg*x(z)+a, h, z) for a, h in zip(w, hh)]+[(sg*x(z)-a, h, z) for a, h in reversed(list(zip(w, hh)))])
    K.loft(Q, 'hull')
