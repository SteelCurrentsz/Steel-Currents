"""Steel Currents: Naval Battles. Fitting out: everything a yard hangs on a warship's upperworks
once her plates are up. `fit(parts, seats, seed)` walks every wall, screen and overhanging deck she
was built with (kitship.P keeps a note of each), finds by looking where nothing stands yet, and puts
there what the Navy's own close photographs show there: cable runs under the deckheads and the boxes
they feed, pipes and vent trunks up the walls, storm rails, hose racks, lamps, lockers, life rings,
the welded seams of her plating, and the beams and edge girders under every platform. Nothing is laid
over a door, a scuttle, a ladder or a gun's swing, and nothing inside a house where no one looks."""
import json, os, random
from common import *
from mathutils.bvhtree import BVHTree
from usn import pelorus as us_pelorus

SKIN = ('grey', 'hull')
CELL, DEEP = .15, .5                     # the squares a wall is looked over in, and how much room is wanted before it


# ---- what hangs on a wall: each drawn in a frame of its own, +z off the wall, +y up, +x along it ----------------------------
def bx(p, w, h, d, x=0, y=0, z=0, c=.012, mat='grey', r=None):
    """A box against a wall, its face's edges eased, no back to it: z the middle of its depth."""
    with p.at(T(x, y, z) @ (r or Matrix.Identity(4))):
        k = lambda u, v, q: [(-u, -v, q), (u, -v, q), (u, v, q), (-u, v, q)]; p.add(k(w/2, h/2, -d/2)+k(w/2, h/2, d/2-c)+k(w/2-c, h/2-c, d/2), [(i+o, (i+1) % 4+o, (i+1) % 4+o+4, i+o+4) for o in (0, 4) for i in range(4)]+[(8, 9, 10, 11)], mat)


def wheel(p, R, x, y, z, ax='z'):
    """A small handwheel: its rim, its spokes."""
    m = {'z': Matrix.Identity(4), 'y': RX(-pi/2)}[ax]
    with p.at(T(x, y, z) @ m): p.tube([(R*math.cos(2*pi*i/9), R*math.sin(2*pi*i/9), 0) for i in range(9)], R*.13, 3, 'dark', closed=True); p.beam((-R, 0, 0), (R, 0, 0), R*.2, R*.14, 'dark'); p.beam((0, -R, 0), (0, R, 0), R*.2, R*.14, 'dark')


def gland(p, x, y, r=.016, l=.05, s=1): p.beam((x, y, .055), (x, y+s*l, .055), r*2.8, r*2.8, 'dark')


def jbox(p, r, up=0):                    # a watertight junction box, its lid's screws, its conduit up
    w, h = r.choice(((.22, .28), (.3, .24), (.18, .22), (.34, .4))); bx(p, w, h, .11, 0, 0, .055, .012, 'grey'); bx(p, w-.05, h-.05, .02, 0, 0, .118, .006, 'grey')
    n = r.choice((1, 2, 3))
    for i in range(n):
        x = (i-(n-1)/2)*.06
        if up <= h/2+.1: gland(p, x, h/2)
        if up > h/2+.1: p.tube([(x, h/2+.04, .055), (x, up, .055)], .013, 4, 'grey')
    if r.random() < .5: gland(p, 0, -h/2, s=-1)


def switchbox(p, r, up=0):
    bx(p, .2, .3, .13, 0, 0, .065, .014, 'grey'); p.lathe([(.05, .13), (.045, .155), (0, .158)], 0, .04, 0, 'z', 10, 'dark'); p.beam((0, .04, .165), (.05, .09, .165), .016, .018, 'brass'); gland(p, 0, .15)
    if up > .25: p.tube([(0, .19, .055), (0, up, .055)], .014, 4, 'grey')


def phone(p, r, up=0):                   # a sound-powered telephone's box and the jack beside it
    bx(p, .3, .36, .18, 0, 0, .09, .016, 'grey'); p.cube(.26, .02, .2, 0, .19, .1, 'grey'); p.cube(.03, .07, .02, .11, 0, .185, 'brass'); [p.cube(.02, .06, .03, -.15, q, .1, 'dark') for q in (-.1, .1)]
    bx(p, .1, .12, .08, .24, .02, .04, .01, 'dark'); p.lathe([(.03, .08), (.03, .1), (0, .1)], .24, .02, 0, 'z', 8, 'brass')
    if up > .25: p.tube([(0, .17, .05), (0, up, .05)], .013, 4, 'grey')


def lamp(p, r, up=0):                    # a caged bulkhead lamp
    p.lathe([(.085, 0), (.085, .05), (.07, .06)], 0, 0, 0, 'z', 12, 'grey'); p.lathe([(.062, .055), (.06, .11), (.035, .15), (0, .16)], 0, 0, 0, 'z', 10, 'glass')
    for a in (0, pi/2): p.tube([(.075*math.cos(a), .075*math.sin(a), .055), (.07*math.cos(a), .07*math.sin(a), .13), (0, 0, .18), (-.07*math.cos(a), -.07*math.sin(a), .13), (-.075*math.cos(a), -.075*math.sin(a), .055)], .007, 4, 'grey')
    if up > .2: p.tube([(0, .08, .03), (0, up, .03)], .012, 4, 'grey')


def hose(p, r, up=0):                    # a fire hose faked down on its rack, its plug and nozzle
    p.beam((-.3, .27, .02), (.3, .27, .02), .05, .03, 'grey'); p.beam((-.3, .27, .2), (.3, .27, .2), .03, .03, 'grey'); [p.beam((q, .27, 0), (q, .27, .21), .03, .03, 'grey') for q in (-.3, .3)]
    for i in range(6): x = -.24+i*.096; p.tube([(x, .3, .1), (x, -.3-.05*(i % 2), .1)], 1, mat='canvas', sq=(.074, .15))
    p.tube([(.37, -.62, .09), (.37, .05, .09), (.37, .11, .13), (.37, .11, .2)], .038, 7, 'grey'); p.lathe([(.055, -.03), (.055, .03)], .37, 0, .09, 'y', 8, 'grey'); wheel(p, .09, .37, .2, .09, 'y'); p.lathe([(.05, .2), (.05, .25), (0, .25)], .37, .11, 0, 'z', 8, 'brass')
    p.lathe([(.034, -.3), (.028, -.12), (.018, .1), (.026, .12), (0, .12)], -.38, 0, .06, 'y', 8, 'brass'); p.cube(.09, .03, .06, -.38, -.1, .04, 'grey')


def lifering(p, r, up=0):
    p.ring(.3, .062, 0, 0, .075, ax='z', seg=16, sec=5, mat='canvas'); [p.push(RZ(a)) and (p.cube(.15, .1, .135, .3, 0, .075, 'dark'), p.pop()) for a in (pi/4, 3*pi/4, 5*pi/4, 7*pi/4)]; p.cube(.05, .1, .04, 0, .36, .02, 'grey')


def extinguisher(p, r, up=0):
    p.lathe([(0, -.3), (.075, -.29), (.075, .14), (.05, .22), (.022, .25), (.022, .3), (0, .3)], 0, 0, .1, 'y', 8, 'grey'); [p.tube([(-.08, q, .0), (0, q, .185), (.08, q, 0)], 1, mat='dark', sq=(.006, .03)) for q in (-.18, .06)]
    p.beam((0, .3, .08), (0, .33, .2), .025, .02, 'dark'); p.tube([(.02, .28, .1), (.1, .2, .12), (.105, -.1, .12), (.09, -.18, .12)], .011, 4, 'dark')


def bell(p, r, up=0): bx(p, .16, .2, .09, 0, .06, .045, .01, 'grey'); p.lathe([(.095, .05), (.09, .1), (.05, .13), (0, .135)], 0, -.1, 0, 'z', 10, 'dark')


def horn(p, r, up=0):                    # a loudspeaker of her announcing system
    p.beam((0, 0, 0), (0, 0, .14), .05, .05, 'grey'); bx(p, .12, .14, .16, 0, 0, .2, .02, 'grey'); p.push(RX(.22)); p.lathe([(.04, .26), (.06, .34), (.11, .42), (.16, .46), (.17, .465), (.15, .45), (.09, .4), (0, .36)], 0, 0, 0, 'z', 12, 'grey'); p.pop()
    if up > .2: p.tube([(0, .06, .05), (0, up, .05)], .012, 4, 'grey')


def louvre_(p, r, up=0):                 # a vent's screened mouth, its slats
    w, h = r.choice(((.5, .42), (.36, .5), (.62, .36))); [p.beam(a, b, .04, .05, 'grey') for a, b in (((-w/2, -h/2, .02), (w/2, -h/2, .02)), ((-w/2, h/2, .02), (w/2, h/2, .02)), ((-w/2, -h/2, .02), (-w/2, h/2, .02)), ((w/2, -h/2, .02), (w/2, h/2, .02)))]
    p.cube(w-.02, h-.02, .012, 0, 0, .004, 'dark'); n = int(h/.06)
    for i in range(n): p.push(T(0, -h/2+(i+.5)*h/n, .02) @ RX(.7)); p.cube(w-.04, .05, .006, 0, 0, 0, 'grey'); p.pop()


def access(p, r, up=0):                  # a bolted plate over a manhole
    w, h = r.choice(((.55, .42), (.44, .6), (.62, .62))); bx(p, w, h, .022, 0, 0, .011, .006, 'grey')
    for i in range(4):
        for a, b in ((-w/2+.035+i*(w-.07)/3, h/2-.03), (-w/2+.035+i*(w-.07)/3, -h/2+.03), (-w/2+.03, -h/2+.03+(i+.5)*(h-.06)/4), (w/2-.03, -h/2+.03+(i+.5)*(h-.06)/4)): p.lathe([(.016, .02), (.013, .034), (0, .034)], a, b, 0, 'z', 4, 'grey')


def chestlet(p, r, up=0):                # a helmet or signal locker on the wall
    w, h = r.choice(((.7, .5), (.5, .62), (.9, .42))); bx(p, w, h, .26, 0, 0, .13, .016, 'grey'); bx(p, w-.07, h-.07, .02, 0, 0, .268, .006, 'grey'); [p.cube(.03, .06, .02, -w/2+.02, q*h*.3, .275, 'dark') for q in (-1, 1)]; p.tube([(w*.32, -.05, .27), (w*.32, -.05, .305), (w*.32, .05, .305), (w*.32, .05, .27)], .008, 4, 'dark'); p.cube(w+.03, .015, .3, 0, h/2+.005, .14, 'grey')


def coil(p, r, up=0):                    # a line coiled on its hook
    p.tube([(0, .17, 0), (0, .17, .13), (0, .23, .14)], .014, 4, 'grey')
    for i in range(2): R = .13+.02*i; p.tube([(R*math.sin(a)*(1+.1*i), .02+(R+.05)*math.cos(a)-.08, .045+.028*i) for a in [2*pi*k/11 for k in range(11)]], .014, 3, 'canvas', closed=True)


def litter(p, r, up=0):                  # a Stokes stretcher lashed up
    o = [(-1.0, -.1), (-.96, -.19), (.8, -.24), (1.0, -.12), (1.0, .12), (.8, .24), (-.96, .19), (-1.0, .1)]; p.tube([(a, b, .19) for a, b in o], .014, 5, 'grey', closed=True); p.tube([(a*.95, b*.7, .03) for a, b in o], .01, 4, 'grey', closed=True)
    for i in range(9): x = lerp(-.88, .84, i/8); p.tube([(x, -.21, .19), (x, -.15, .035), (x, .15, .035), (x, .21, .19)], .008, 4, 'grey')
    [p.tube([(x, 0, .04), (x+.215, 0, .04)], .006, 3, 'grey') for x in ()]; [p.cube(.05, .56, .02, x, 0, .02, 'dark') for x in (-.6, .6)]


def valve(p, r, up=0):                   # a cut-out valve on its own bit of pipe
    p.tube([(-.24, 0, 0), (-.24, 0, .08), (.24, 0, .08), (.24, 0, 0)], .03, 6, 'grey'); [p.lathe([(.052, -.02), (.052, .02)], q, 0, .08, 'x', 8, 'grey') for q in (-.1, .1)]; p.lathe([(.045, -.02), (.05, .04), (.02, .06), (.015, .13)], 0, 0, .08, 'z', 8, 'grey'); wheel(p, .085, 0, 0, .21, 'z')


def rack(p, r, up=0):                    # battle lanterns on a shelf
    p.cube(.66, .02, .2, 0, -.1, .1, 'grey'); [p.side([(0, -.1), (.18, -.1), (0, -.26)], .012, q, mat='grey') for q in (-.28, .28)]
    for q in (-.2, .02, .22): bx(p, .13, .18, .13, q, 0, .1, .015, 'dark'); p.lathe([(.045, 0), (.05, .03), (0, .031)], q, .03, .165, 'z', 8, 'glass'); p.tube([(q-.05, .09, .1), (q-.05, .14, .1), (q+.05, .14, .1), (q+.05, .09, .1)], .007, 4, 'dark')


# (what, how wide, how high, at what height off the deck its middle hangs, how often, whether its conduit runs up)
HUNG = ((jbox, .42, .46, 1.55, 9, 1), (switchbox, .28, .36, 1.5, 5, 1), (phone, .62, .42, 1.45, 5, 1), (lamp, .24, .4, 2.0, 5, 1), (hose, .95, 1.0, 1.2, 4, 0), (lifering, .8, .84, 1.3, 3, 0), (extinguisher, .3, .7, 1.15, 4, 0), (bell, .24, .4, 1.95, 2, 0),
        (horn, .4, .4, 2.05, 3, 1), (louvre_, .7, .56, 1.75, 5, 0), (access, .7, .68, .95, 4, 0), (chestlet, .98, .68, 1.2, 4, 0), (coil, .46, .56, 1.25, 4, 0), (litter, 2.1, .56, 1.5, 1.4, 0), (valve, .56, .3, .8, 3, 0), (rack, .74, .5, 1.6, 2, 0))
SCREEN = ((jbox, .42, .46, .66, 5, 0), (phone, .62, .42, .68, 5, 0), (coil, .46, .56, .66, 3, 0), (extinguisher, .3, .7, .5, 3, 0), (chestlet, .98, .68, .5, 3, 0), (switchbox, .28, .36, .68, 4, 0), (valve, .56, .3, .45, 1, 0))
PLAIN = ((jbox, .42, .46, 0, 4, 0), (access, .7, .68, 0, 3, 0), (louvre_, .7, .56, 0, 3, 0), (lamp, .24, .4, 0, 2, 0), (valve, .56, .3, 0, 1, 0))


# ---- what stands on an open bridge, behind its screen: +z inboard, off the screen; y = 0 its deck ---------------------------
def repeater(p, r): us_pelorus(p, 0, 0, 0); p.tube([(0, .02, -.18), (0, .02, -.5)], .02, 5, 'dark')


def telegraph(p, r):                     # an engine telegraph: its column, its dial's drum, its lever
    p.lathe([(.19, 0), (.19, .04), (.1, .08), (.085, .86), (.12, .92)], ax='y', seg=10, mat='grey'); p.lathe([(.0, -.1), (.2, -.1), (.215, -.08), (.215, .08), (.2, .1), (.0, .1)], 0, 1.08, 0, 'x', 14, 'grey'); [p.lathe([(.17, 0), (.17, .012), (0, .012)], q*.1, 1.08, 0, 'x' if q > 0 else '-x', 12, 'white') for q in (-1, 1)]
    for q in (-1, 1): p.lathe([(.2, .1), (.185, .115), (.17, .11)], 0, 1.08, 0, 'x' if q > 0 else '-x', 12, 'brass'); p.beam((q*.125, 1.08, 0), (q*.125, 1.36, .1), .018, .03, 'brass')
    p.tube([(-.13, 1.37, .1), (.13, 1.37, .1)], .018, 6, 'wood')


def chart(p, r):                         # the chart table under its hood
    p.box(.95, .05, .62, 0, .98, 0, .012, 'wood'); p.box(.95, .16, .62, 0, .87, 0, .012, 'grey'); [p.beam((a*.42, 0, b*.25), (a*.42, .8, b*.25), .045, .045, 'grey') for a in (-1, 1) for b in (-1, 1)]; p.cube(.8, .006, .5, 0, 1.01, .02, 'white')
    p.side([(-.31, 1.0), (.2, 1.0), (.1, 1.42), (-.31, 1.5)], .025, -.47, mat='grey'); p.side([(-.31, 1.0), (.2, 1.0), (.1, 1.42), (-.31, 1.5)], .025, .47, mat='grey'); p.add([(-.48, 1.5, -.31), (.48, 1.5, -.31), (.48, 1.42, .1), (-.48, 1.42, .1), (-.48, 1.52, -.31), (.48, 1.52, -.31), (.48, 1.44, .1), (-.48, 1.44, .1)], [(0, 1, 2, 3), (7, 6, 5, 4), (3, 2, 6, 7), (0, 3, 7, 4), (1, 5, 6, 2), (0, 4, 5, 1)], 'canvas')


def voices(p, r):                        # voice pipes, bell mouthed, side by side
    for i in range(3): x = (i-1)*.17; p.tube([(x, 0, -.12), (x, 1.02, -.12), (x, 1.1, -.08), (x, 1.13, 0)], .03, 6, 'grey'); p.push(T(x, 1.13, 0) @ RX(-.25)); p.lathe([(.03, 0), (.04, .05), (.075, .1), (.08, .11), (.06, .09), (0, .05)], 0, 0, 0, 'z', 8, 'brass'); p.pop()
    [p.cube(.46, .035, .05, 0, h, -.12, 'grey') for h in (.35, .85)]


def chair(p, r):                         # the captain's chair
    p.lathe([(.24, 0), (.24, .04), (.07, .09), (.06, .74), (.16, .8), (0, .8)], ax='y', seg=12, mat='grey'); p.box(.5, .08, .48, 0, .86, 0, .02, 'canvas'); p.box(.5, .52, .07, 0, 1.16, .24, .02, 'canvas', RX(.12)); [p.tube([(q*.27, .84, .2), (q*.27, 1.06, .18), (q*.27, 1.06, -.2), (q*.27, .84, -.16)], .017, 5, 'grey') for q in (-1, 1)]; p.tube([(-.2, .32, -.24), (.2, .32, -.24)], .018, 5, 'grey'); [p.beam((q*.17, .32, -.24), (q*.05, .42, 0), .02, .03, 'grey') for q in (-1, 1)]


def target(p, r):                        # a target bearing transmitter: glasses on their stand
    p.lathe([(.22, 0), (.22, .04), (.11, .09), (.1, 1.0), (.17, 1.05), (.17, 1.16), (0, 1.18)], ax='y', seg=10, mat='grey'); p.box(.12, .1, .2, 0, 1.24, 0, .015, 'grey')
    for q in (-1, 1): p.cyl(.048, .34, q*.075, 1.34, 0, 'z', 10, .006, 'dark'); p.lathe([(.05, -.17), (0, -.172)], q*.075, 1.34, 0, 'z', 10, 'glass'); p.beam((q*.1, 1.16, .05), (q*.26, 1.12, .2), .02, .03, 'grey')


def binnacle(p, r):
    p.lathe([(.3, 0), (.3, .05), (.21, .1), (.2, .95), (.29, 1.03), (.31, 1.2), (.2, 1.38), (0, 1.42)], ax='y', seg=14, mat='grey'); [p.lathe([(0, -.13), (.095, -.09), (.13, 0), (.095, .09), (0, .13)], q*.42, 1.08, 0, 'y', 9, 'dark') for q in (-1, 1)]; [p.beam((q*.22, 1.04, 0), (q*.4, .98, 0), .05, .04, 'grey') for q in (-1, 1)]; p.cube(.16, .1, .02, 0, 1.3, .2, 'glass')


STANDS = ((repeater, .55, 5), (telegraph, .55, 2.5), (chart, 1.15, 2), (voices, .7, 4), (chair, .75, 2), (target, .6, 4.5), (binnacle, 1.2, 1))


# ---- looking her over ---------------------------------------------------------------------------------------------------
class Yard:
    def __init__(s, parts, seats, seed, bridges):
        s.bridges = bridges; V, F = [], []; s.cyl = []; s.r = random.Random(seed); s.claimed = set(); s.n = {}; s.m = []; s.stood = []
        for p in parts:
            o = len(V); V += [tuple(v) for v in p.V]; F += [tuple(i+o for i in f) for f in p.F]; s.m += [p.mats[m] for m in p.M]
        s.bvh = BVHTree.FromPolygons(V, F, all_triangles=False)
        for x, y, z, r, y0, y1 in seats: s.cyl.append((x, z, r, y0, y1))
        for p in parts:                                   # room is kept round every scuttle
            for k in getattr(p, 'rec', ()):
                if k[0] == 'hole': n = int(k[2]/CELL)+1; c = s.key(k[1]); s.claimed |= {(c[0]+i, c[1]+j, c[2]+m) for i in range(-n, n+1) for j in range(-n, n+1) for m in range(-n, n+1) if (i*i+j*j+m*m)*CELL**2 < k[2]**2+.02}

    def key(s, q): return (round(q[0]/CELL), round(q[1]/CELL), round(q[2]/CELL))

    def swung(s, q): return any(y0 < q[1] < y1 and (q[0]-x)**2+(q[2]-z)**2 < r*r for x, z, r, y0, y1 in s.cyl)

    def open_air(s, q, n):
        """Whether anyone outside could look at this place: some way out of it that meets nothing."""
        t = Vector((n.z, 0, -n.x))
        for a in (0, .5, -.5, 1.05, -1.05, 1.4, -1.4):
            for e in (.04, .3, .8, 1.3):
                d = (n*math.cos(a)+t*math.sin(a))*math.cos(e)+Vector((0, math.sin(e), 0))
                if s.bvh.ray_cast(q, d, 120)[0] is None: return True
        return False


class Run:
    """A length of wall with no sharp corner in it: `at(s)` its place, what way it looks."""
    def __init__(s, q, closed): s.q, s.closed = q, closed; s.S = [0]; [s.S.append(s.S[-1]+math.hypot(b[0]-a[0], b[2]-a[2])) for a, b in zip(q, q[1:])]; s.L = s.S[-1]
    def at(s, t):
        t = min(max(t, 0), s.L-1e-6); i = 0
        while i < len(s.S)-2 and s.S[i+1] <= t: i += 1
        a, b = s.q[i], s.q[i+1]; l = s.S[i+1]-s.S[i]; k = (t-s.S[i])/l; tx, tz = (b[0]-a[0])/l, (b[2]-a[2])/l; return Vector((lerp(a[0], b[0], k), 0, lerp(a[2], b[2], k))), Vector((-tz, 0, tx)), lerp(a[1], b[1], k), lerp(a[3], b[3], k)
    def knots(s, a, b): return [a]+[t for t in s.S if a+.02 < t < b-.02]+[b]


def runs_of(lo, hi, closed, sharp=.6):
    """Walls from an outline's foot and head, their outer face on the left as they are walked: broken at her corners."""
    n = len(lo); E = [(i, (i+1) % n) for i in range(n if closed else n-1) if math.hypot(lo[(i+1) % n][0]-lo[i][0], lo[(i+1) % n][2]-lo[i][2]) > .012]; out = []; cur = []
    if not E: return []
    ang = lambda e: math.atan2(lo[e[1]][2]-lo[e[0]][2], lo[e[1]][0]-lo[e[0]][0]); turn = lambda a, b: abs((ang(b)-ang(a)+pi) % (2*pi)-pi)
    if closed:
        k = next((i for i in range(len(E)) if turn(E[i-1], E[i]) > sharp), None)
        if k is not None: E = E[k:]+E[:k]
    for e in E:
        if cur and (turn(cur[-1], e) > sharp or cur[-1][1] != e[0]): out.append(cur); cur = []
        cur.append(e)
    out.append(cur); P_ = lambda i: (lo[i][0], lo[i][1], lo[i][2], hi[i][1]); return [Run([P_(c[0][0])]+[P_(b) for a, b in c], False) for c in out]


class Panel:
    """A stretch of wall between a deck and what is over it, with what of it is bare."""
    def __init__(s, Y, run, c0, c1, floor, top, walk, deep):
        s.Y, s.run, s.walk = Y, run, walk; s.s0 = c0*CELL; s.nc = c1-c0; s.fl = floor; s.tp = top; s.H = min(t-f for f, t in zip(floor, top)); s.nr = max(0, int(s.H/CELL)); s.L = s.nc*CELL; s.free = []
        for c in range(s.nc):
            q, n, _, _ = run.at(s.s0+(c+.5)*CELL); col = []
            for r in range(s.nr):
                a = Vector((q.x, floor[c]+(r+.5)*CELL, q.z)); o = a+n*deep; h = Y.bvh.ray_cast(o, -n, deep+.06); col.append(h[0] is not None and -.042 < h[3]-deep < .02 and Y.m[h[2]] in SKIN and not Y.swung(a+n*.3) and Y.key(a+n*.08) not in Y.claimed)
            s.free.append(col)
        s.bare = [list(c) for c in s.free]; s.lift = 0

    def spot(s, t, v):
        """Its frame `t` along it and `v` over its deck."""
        q, n, _, _ = s.run.at(s.s0+t); c = min(max(int(t/CELL), 0), s.nc-1); return T(q.x, s.fl[c]+v+s.lift, q.z) @ RY(math.atan2(n.x, n.z))

    def clear(s, t0, t1, v0, v1, g=None):
        a, b, c, d = int(t0/CELL+.001), math.ceil(t1/CELL-.001), int(v0/CELL+.001), math.ceil(v1/CELL-.001); g = g or s.free; return a >= 0 and b <= s.nc and c >= 0 and d <= s.nr and all(g[i][j] for i in range(a, b) for j in range(c, d))

    def take(s, t0, t1, v0, v1):
        for i in range(max(0, int(t0/CELL+.001)), min(s.nc, math.ceil(t1/CELL-.001))):
            q, n, _, _ = s.run.at(s.s0+(i+.5)*CELL)
            for j in range(max(0, int(v0/CELL+.001)), min(s.nr, math.ceil(v1/CELL-.001))): s.free[i][j] = False; s.Y.claimed.add(s.Y.key(Vector((q.x, s.fl[i]+(j+.5)*CELL, q.z))+n*.08))

    def spans(s, v0, v1, least, g=None):
        """The lengths of it bare from v0 to v1 up it."""
        g = g or s.free; a, b = int(v0/CELL+.001), min(s.nr, math.ceil(v1/CELL-.001)); ok = [all(c[a:b]) and b > a for c in g]; out = []; i = 0
        while i < s.nc:
            if not ok[i]: i += 1; continue
            j = i
            while j < s.nc and ok[j]: j += 1
            if (j-i)*CELL >= least: out.append((i*CELL, j*CELL))
            i = j
        return out

    def line(s, t0, t1, v, off): return [tuple(s.spot(t, v) @ Vector((0, 0, off))) for t in [s.run_t(k) for k in s.run.knots(s.s0+t0, s.s0+t1)]]
    def run_t(s, k): return k-s.s0


def panels(Y, run, deep=DEEP, least=1.0):
    """A run's wall cut up where decks meet it: storeys, each a deck to walk on under it or a sheer drop."""
    n = int(run.L/CELL); cols = []
    for c in range(n):
        q, m, y0, y1 = run.at((c+.5)*CELL); y = y1-.02; o = Vector((q.x, 0, q.z))+m*.24; st = []; seen = False
        lo = []
        while y > y0+.05:
            h = Y.bvh.ray_cast(Vector((o.x, y, o.z)), Vector((0, -1, 0)), y-y0+.4); f = h[0].y if h[0] is not None else y0
            if y-max(f, y0) > .75: lo.append((max(f, y0), y, h[0] is not None))
            if h[0] is None: break
            y = f-.03
        for f, t, hit in lo:
            walk = False
            if hit: g = Y.bvh.ray_cast(Vector((q.x, f+.8, q.z))+m*.62, Vector((0, -1, 0)), 1.0); walk = g[0] is not None and abs(g[0].y-f) < .14
            st.append((f, t, walk))
        cols.append(st)
    out = []; open_ = []
    for c in range(n+1):
        st = cols[c] if c < n else []; nx = []
        for o in open_:
            m_ = next((k for k in st if abs(k[0]-o[2][-1]) < .2 and abs(k[1]-o[3][-1]) < .5 and k[2] == o[4]), None)
            if m_: o[2].append(m_[0]); o[3].append(m_[1]); nx.append(o); st = [k for k in st if k is not m_]
            elif len(o[2])*CELL >= least: out.append((o[0], c, o[2], o[3], o[4]))
        open_ = nx+[[c, None, [k[0]], [k[1]], k[2]] for k in st]
    P_ = []
    for a, b, f, t, w in out:
        k = (a+b)//2; q, m, _, _ = run.at((k+.5)*CELL); i = k-a
        if any(Y.open_air(Vector((q.x, lerp(f[i], t[i], e), q.z))+m*.3, m) for e in (.8, .4)): P_.append(Panel(Y, run, a, b, f, t, w, deep))
    return P_


# ---- fitting her out ----------------------------------------------------------------------------------------------------------
def straps(p, w, t0, t1, v, width, every=.55):
    n = max(1, round((t1-t0)/every))
    for i in range(n): t = lerp(t0, t1, (i+.5)/n); p.push(w.spot(t, v)); p.cube(.022, width, .034, 0, 0, .017, 'grey'); p.pop()


def cables(p, w, r):
    """The cable run under her deckhead, turned up through it at its ends."""
    v = w.H-.2; k = r.choice((3, 3, 4)); hw = k*.034
    for a, b in w.spans(v-.1, v+.08, .9):
        a, b = a+.05, b-.05
        for i in range(k): u = v+(i-(k-1)/2)*.034; q = w.line(a+.05*i, b-.05*i, u, .02); p.tube([(q[0][0], q[0][1]+.2-u+v, q[0][2])]+q+[(q[-1][0], q[-1][1]+.2-u+v, q[-1][2])], .0125, 4, 'grey')
        straps(p, w, a+.1, b-.1, v, hw+.03); w.take(a, b, v-.1, v+.08)


def riser(p, w, t, r, top):
    """Pipes up a wall from its deck to its deckhead: their clips, a flange, now and then a valve."""
    k = r.choice(((.045,), (.03, .03), (.055, .03), (.022, .022, .022), (.075,), (.03, .022, .03))); W = sum(k)*2+.03*(len(k)+1); x = -W/2
    with p.at(w.spot(t, 0)):
        for R in k:
            x += .03+R; z = R+.03; p.tube([(x, -.03, z), (x, top, z)], R, 7 if R > .03 else 5, 'grey'); p.lathe([(R*1.7, 0), (R*1.7, .03), (R*1.1, .05)], x, 0, z, 'y', 8, 'grey')
            if R > .04 and r.random() < .5: e = r.uniform(.9, 1.3); [p.lathe([(R*1.6, -.016), (R*1.6, .016)], x, e+q, z, 'y', 10, 'grey') for q in (-.02, .02)]
            if R == .055: p.lathe([(R*1.3, -.07), (R*1.45, 0), (R*1.3, .07)], x, 1.15, z, 'y', 8, 'grey'); wheel(p, .1, x, 1.15, z+.17, 'z'); p.cyl(.015, .12, x, 1.15, z+.1, 'z', 6, 0, 'dark')
            x += R
        n = max(2, round(top/.95)); [p.cube(W+.05, .035, .05, 0, top*(i+.5)/n, .02, 'grey') for i in range(n)]
    return W


def trunk(p, w, t, r, top):
    """A vent trunk up the wall, flanged at its joints, its mouth turned out near her deck."""
    a, b = r.choice(((.34, .24), (.28, .28), (.46, .24)))
    with p.at(w.spot(t, 0)):
        p.box(a, top-.5, b, 0, .5+(top-.5)/2, b/2, .02, 'grey'); [p.cube(a+.06, .025, b+.03, 0, .5+(top-.5)*e, b/2+.015, 'grey') for e in (.03, .5, .97)]; p.cube(a-.05, .3, .02, 0, .72, b, 'dark'); [p.cube(a-.05, .012, .03, 0, .6+.06*i, b+.01, 'grey') for i in range(5)]


def tray(p, w, t, r, top):
    """A broad tray of cables up a tower's side, its rungs, its feeders' boxes."""
    k = r.choice((5, 6, 8)); W = k*.045+.08
    with p.at(w.spot(t, 0)):
        [p.beam((q*W/2, 0, .035), (q*W/2, top, .035), .018, .07, 'grey') for q in (-1, 1)]; [p.tube([((i-(k-1)/2)*.045, .0, .05), ((i-(k-1)/2)*.045, top, .05)], .016, 5, 'grey' if i % 3 else 'dark') for i in range(k)]
        n = max(2, round(top/.6)); [p.cube(W+.03, .04, .018, 0, top*(i+.5)/n, .072, 'grey') for i in range(n)]
    return W


def storm_rail(p, w, v=1.05):
    for a, b in w.spans(v-.05, v+.05, .75):
        a, b = a+.1, b-.1; q = w.line(a, b, v, .085); e = [tuple(w.spot(t, v) @ Vector((0, 0, 0))) for t in (a, b)]; p.tube([e[0]]+q+[e[1]], .0165, 5, 'rail'); n = max(0, round((b-a)/1.1)-1)
        for i in range(n): t = lerp(a, b, (i+1)/(n+1)); p.push(w.spot(t, v)); p.tube([(0, 0, 0), (0, 0, .085)], .012, 4, 'rail'); p.lathe([(.032, 0), (.032, .008)], 0, 0, 0, 'z', 6, 'rail'); p.pop()
        w.take(a, b, v-.05, v+.05)


def seams(p, w, r, every=2.4):
    """Her plating's welded butts up the wall, and the strakes' laps along a tall one."""
    t = r.uniform(.5, every)
    while t < w.L-.3:
        c = min(int(t/CELL), w.nc-1); a = 0
        while a < w.nr:
            if not w.bare[c][a]: a += 1; continue
            b = a
            while b < w.nr and w.bare[c][b]: b += 1
            if b-a > 2:
                with p.at(w.spot(t, 0)): p.cube(.035, (b-a)*CELL-.02, .018, 0, (a+b)/2*CELL, .004, 'grey')
            a = b
        t += every*r.uniform(.85, 1.2)
    if w.H > 3.2:
        v = 2.3
        while v < w.H-.8:
            for a, b in w.spans(v-.02, v+.02, .6, w.bare): p.tube(w.line(a, b, v, .002), 1, mat='grey', sq=(.012, .028))
            v += 2.25


def hang(p, w, r, kinds, every, head, over=0):
    """Things hung on what is left of it, about one every so many metres."""
    n = max(1, round(w.L/every*w.Y.dense)); tot = sum(k[4] for k in kinds); last = None
    for _ in range(n):
        for _try in range(9):
            x = r.uniform(0, tot); K = kinds[-1]
            for k in kinds:
                x -= k[4]
                if x < 0: K = k; break
            fn, W, H, v, _w, up = K
            if fn is last or W > w.L-.1: continue
            if not v: v = r.uniform(H/2+.2+over, max(H/2+.25+over, w.H-H/2-.2))
            t = r.uniform(W/2+.05, w.L-W/2-.05)
            if v+H/2 > w.H-.05 or not w.clear(t-W/2, t+W/2, v-H/2, v+H/2): continue
            u = head-v if up and w.clear(t-.08, t+.08, v+H/2, min(head-.12, w.H)) else 0
            with p.at(w.spot(t, v)): fn(p, r, u)
            w.take(t-W/2, t+W/2, v-H/2, v+H/2); u and w.take(t-.08, t+.08, v+H/2, head-.12); last = fn; w.Y.n[fn.__name__] = w.Y.n.get(fn.__name__, 0)+1; break


def climb(p, w, r):
    """Pipes and cable trays up a tall wall, as far as it is bare."""
    n = round(w.L/2.2+.4)
    for i in range(n):
        for _ in range(4):
            t = r.uniform(.3, max(.31, w.L-.3)); c0, c1 = max(0, int((t-.27)/CELL)), min(w.nc, int((t+.27)/CELL)+1); rows = [all(w.free[c][k] for c in range(c0, c1)) for k in range(w.nr)]; best = (0, 0); k = 0
            while k < w.nr:
                if not rows[k]: k += 1; continue
                m = k
                while m < w.nr and rows[m]: m += 1
                if m-k > best[1]-best[0]: best = (k, m)
                k = m
            v0, v1 = best[0]*CELL, best[1]*CELL
            if v1-v0 < 1.6: continue
            if best[0] <= 1: v0 = 0
            if best[1] >= w.nr-1: v1 = w.H
            fn = tray if v1-v0 > 2.6 and i % 3 == 0 else riser; w.lift = v0; fn(p, w, t, r, v1-v0); w.lift = 0; w.take(t-.27, t+.27, v0, v1); break


def wall(p, w, r, full):
    if w.nr < 4 or w.L < .9: return
    seams(p, w, r)
    if w.walk and w.H > 1.75:
        if full: cables(p, w, r)
        if w.H > 3.4: climb(p, w, r); hang(p, w, r, PLAIN, 3.0, w.H, 2.5)
        head = w.H-.2; n = 0 if w.H > 3.4 else round(w.L/2.6*w.Y.dense+r.uniform(-.2, .4))
        for i in range(n):
            for _ in range(5):
                t = r.uniform(.3, max(.31, w.L-.3)); W = .5
                if w.clear(t-W/2, t+W/2, .16, w.H-.32):
                    if w.H < 3.4 and r.random() < .22: trunk(p, w, t, r, w.H); w.take(t-.3, t+.3, 0, w.H)
                    else: riser(p, w, t, r, w.H); w.take(t-.16, t+.16, 0, w.H)
                    break
        hang(p, w, r, HUNG, 1.2, head); storm_rail(p, w)
    elif w.H > 1.1:
        climb(p, w, r)
        hang(p, w, r, PLAIN, 2.4, w.H)


def conned(p, w, r):
    """Behind an open bridge's screen: the teak grating its watch stands on, and what they con and signal her with."""
    Y, down = w.Y, Vector((0, -1, 0)); st = .3; n = int(w.L/st); ok, wide = [], []
    for i in range(n):
        M = w.spot((i+.5)*st, 0); good = True
        for z in (.2, .5, .85):
            for u in (.0,):
                q = M @ Vector((u, 1.7, z)); h = Y.bvh.ray_cast(q, down, 3)
                if h[0] is None or abs(h[0].y-(q.y-1.7)) > .035 or Y.swung(q-Vector((0, 1, 0))): good = False
        ok.append(good); room = good
        for z in (1.15, 1.45, 1.75):                      # an instrument leaves room to walk by behind it
            q = M @ Vector((0, 1.7, z)); h = Y.bvh.ray_cast(q, down, 3)
            if h[0] is None or abs(h[0].y-(q.y-1.7)) > .035: room = False
        wide.append(room)
    i = 0
    while i < n:
        if not ok[i]: i += 1; continue
        j = i
        while j < n and ok[j]: j += 1
        a, b = i*st+.03, j*st-.03; i = j
        if b-a < .85: continue
        for z in (.16, .28, .4, .52, .64, .76): p.tube([tuple(w.spot(t, .055) @ Vector((0, 0, z))) for t in [w.run_t(k) for k in w.run.knots(w.s0+a, w.s0+b)]], 1, mat='wood', sq=(.045, .035))
        m = max(2, round((b-a)/.34))
        for k in range(m+1): p.push(w.spot(lerp(a+.02, b-.02, k/m), .02)); p.cube(.05, .04, .68, 0, 0, .46, 'wood'); p.pop()
        t = a+r.uniform(.3, .9); last = None
        while t < b-.35:
            x = r.uniform(0, sum(k[2] for k in STANDS)); K = STANDS[0]
            for k in STANDS:
                x -= k[2]
                if x < 0: K = k; break
            if K[0] is not last and t+K[1]/2 < b and t-K[1]/2 > a and all(wide[max(0, int((t-K[1]/2)/st)):int((t+K[1]/2)/st)+1]):
                with p.at(w.spot(t, .07) @ T(0, 0, .46)): K[0](p, r)
                w.Y.stood.append([round(v, 2) for v in (w.spot(t, .07) @ T(0, 0, .46)).translation]+[K[1]/2])
                last = K[0]; w.Y.n[last.__name__] = w.Y.n.get(last.__name__, 0)+1; t += K[1]/2+r.uniform(.9, 1.7)
            else: t += .15


def screen(p, w, r, inside):
    """A splinter shield: outside, the straps of its butts and a grab rod; inside, what its men keep to hand."""
    if w.L < .9 or w.nr < 4: return
    if inside:
        if w.Y.bridges and p.name in w.Y.bridges and w.walk: conned(p, w, r)
        hang(p, w, r, SCREEN, 2.2, w.H); return
    t = r.uniform(.4, 1.2)
    while t < w.L-.15:
        if w.clear(t-.05, t+.05, .16, w.H-.17, w.bare):
            with p.at(w.spot(t, 0)): p.cube(.07, w.H-.02, .02, 0, w.H/2, 0, 'grey')
        t += r.uniform(1.5, 2.1)
    for a, b in w.spans(w.H*.62-.03, w.H*.62+.03, 1.6):
        if r.random() < .5: continue
        a, b = a+.3, min(b-.3, a+2.6); v = w.H*.62; q = w.line(a, b, v, .07); p.tube([tuple(w.spot(a, v) @ Vector((0, 0, 0)))]+q+[tuple(w.spot(b, v) @ Vector((0, 0, 0)))], .013, 5, 'rail'); w.take(a, b, v-.05, v+.05)
    hang(p, w, r, PLAIN[:2], 6.0, w.H)


def under(p, Y, o, y, r, gap=1.05):
    """The beams under a deck that stands out over nothing: deep at the wall, fining to its edge, their flanges; a girder round its edge."""
    x0, x1, z0, z1 = min(q[0] for q in o), max(q[0] for q in o), min(q[1] for q in o), max(q[1] for q in o); n = len(o); st = .15; down = Vector((0, -1, 0))
    def inside(x, z):
        c = False
        for i in range(n):
            (ax, az), (bx, bz) = o[i-1], o[i]
            if (az > z) != (bz > z) and x < (bx-ax)*(z-az)/(bz-az)+ax: c = not c
        return c
    def bare(x, z):
        q = Vector((x, y-.012, z))
        if not inside(x, z): return 'out'
        h = Y.bvh.ray_cast(q, down, 1.3)
        if h[0] is not None: return 'full'
        return 'bare'
    m = max(1, round((z1-z0)/gap)); made = 0
    for k in range(m):
        z = lerp(z0, z1, (k+.5)/m); nx = int((x1-x0)/st)+2; S = [bare(x0-st/2+i*st, z) for i in range(nx)]; i = 0
        while i < nx:
            if S[i] != 'bare': i += 1; continue
            j = i
            while j < nx and S[j] == 'bare': j += 1
            a, b = x0-st/2+i*st-.05, x0-st/2+(j-1)*st+.05; L_, R_ = S[i-1] if i else 'out', S[j] if j < nx else 'out'; i = j
            if b-a < .45: continue
            c = Vector(((a+b)/2, y-.12, z))
            if not (Y.open_air(c+Vector((0, -.3, 0)), Vector((1 if R_ == 'out' else -1, 0, 0))) or Y.open_air(c+Vector((0, -.3, 0)), Vector((0, 0, 1)))): continue
            e = next((d for d in (.09,) if Y.bvh.ray_cast(Vector((a+.08, y-d, z)), Vector((1, 0, 0)), b-a-.16)[0] is None), None)
            if e is None or Y.swung(c): continue
            dp = min(.34, .1+.07*(b-a)); da, db = (dp if L_ == 'full' else .07), (dp if R_ == 'full' else .07); da, db = (dp, dp) if L_ == R_ == 'out' else (da, db); f = .02
            p.add([(a, y-.004, z-f/2), (b, y-.004, z-f/2), (b, y-db, z-f/2), (a, y-da, z-f/2), (a, y-.004, z+f/2), (b, y-.004, z+f/2), (b, y-db, z+f/2), (a, y-da, z+f/2)], [(0, 1, 2, 3), (7, 6, 5, 4), (0, 3, 7, 4), (1, 5, 6, 2)], 'grey'); p.tube([(a, y-da, z), (b, y-db, z)], 1, mat='grey', sq=(.09, .014)); made += 1
    # the girder inside its edge, wherever it hangs clear
    A = sum(o[i][0]*o[(i+1) % n][1]-o[(i+1) % n][0]*o[i][1] for i in range(n)); sgn = 1 if A > 0 else -1; run = []
    for i in range(n):
        (ax, az), (bx, bz) = o[i], o[(i+1) % n]; l = math.hypot(bx-ax, bz-az)
        if l < .02: continue
        nx_, nz_ = -(bz-az)/l*sgn, (bx-ax)/l*sgn; q = [(lerp(ax, bx, t)+nx_*.13, lerp(az, bz, t)+nz_*.13) for t in (.04, .5, .96)]
        if l > .3 and all(bare(*v) == 'bare' for v in q) and Y.bvh.ray_cast(Vector((q[0][0], y-.05, q[0][1])), Vector((q[2][0]-q[0][0], 0, q[2][1]-q[0][1])).normalized(), l*.9)[0] is None: p.beam((q[0][0], y-.055, q[0][1]), (q[2][0], y-.055, q[2][1]), .016, .105, 'grey'); made += 1
    return made


def swings(b, x, y, z): R = max(math.hypot(v[0]-x, v[2]-z) for v in b.V); return (x, y, z, R+.12, min(v[1] for v in b.V)-.05, max(v[1] for v in b.V)+.2)


def fit(parts, seats=(), seed=1, skip=(), full=True, no=(), bridges=(), dense=1.0):
    """Fit her out: `seats` her guns' swings (x, y, z, radius, foot, head), `skip` the pieces to leave be, `no` boxes (x0, x1, y0, y1, z0, z1) to keep clear, `bridges` the pieces whose screens a watch is stood behind."""
    ps = [p for p in parts if getattr(p, 'rec', None) and p.name not in skip]; Y = Yard(parts, seats, seed, bridges); r = Y.r; Y.dense = dense; before = sum(len(p.F) for p in parts); nb = 0
    boxed = lambda q: any(a <= q[0] <= b and c <= q[1] <= d and e <= q[2] <= f for a, b, c, d, e, f in no)
    for p in ps:
        rec, p.rec = p.rec, []
        for k in rec:
            if k[0] == 'prism':
                _, lo, hi, mat, top, bottom, tm = k; per = sum(math.hypot(a[0]-b[0], a[2]-b[2]) for a, b in zip(lo, lo[1:]+lo[:1])); H = min(b[1]-a[1] for a, b in zip(lo, hi))
                if per < 3 or boxed(lo[0]): continue
                if H >= .75 and mat == 'grey':
                    for u in runs_of(lo, hi, True):
                        if u.L < .9: continue
                        for w in panels(Y, u): wall(p, w, r, full)
                elif H < .2 and bottom and max(q[1] for q in lo)-min(q[1] for q in lo) < .02: nb += under(p, Y, [(a[0], a[2]) for a in lo], lo[0][1], r)
            elif k[0] == 'wall':
                _, lo, hi, closed = k[:4]; H = min(b[1]-a[1] for a, b in zip(lo, hi))
                if H < .6 or boxed(lo[0]): continue
                for u in runs_of(lo[::-1], hi[::-1], closed):
                    if u.L >= .9: [screen(p, w, r, False) for w in panels(Y, u, .3)]
                lo, hi = k[4], k[5]
                for u in runs_of(lo, hi, closed):
                    if u.L >= .9: [screen(p, w, r, True) for w in panels(Y, u, .42)]
            elif k[0] == 'tube':
                _, lo, hi = k
                if boxed(lo[0]): continue
                for u in runs_of(lo[::-1], hi[::-1], True):
                    for w in panels(Y, u): wall(p, w, r, full)
    if os.environ.get('STOOD'): open(os.environ['STOOD'], 'w').write(json.dumps(Y.stood))          # where a watch's instruments stand, for her bridge spots
    print('fitted out:', sum(len(p.F) for p in parts)-before, 'polygons;', nb, 'beams;', ', '.join(f'{a.strip("_")} {b}' for a, b in sorted(Y.n.items())))
