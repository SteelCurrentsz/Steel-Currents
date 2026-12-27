"""Steel Currents: Naval Battles. What the United States Navy of the missile age carries, shared by the battleship Missouri of 1991, the Arleigh Burke, the Ticonderoga, the Nimitz and the Gerald R. Ford:
the Phalanx, the armoured box a Tomahawk is fired from, the Harpoon in its canisters, decoy mortars, the boxes that listen for radars, dishes under their domes, the big radars of her masts.

Outer shapes for a game, read by eye off photographs of the ships; nothing inside them drawn. A mounting stands foot at the origin and is laid along +Z: `b` trains, `g` elevates."""
from kitship import *
from common import *
from usn_fine import lid
from fine import put, stud, louvre, knee, cage, bend, steam, grating
import fine
from pt import surf


# ---- the Phalanx ----------------------------------------------------------------------------------------------------------------------------------------------------------
def phalanx(b, g):
    """The Mk 15: a square foot with its lockers, a turning base, two cheeks; between them the drum, the six barrels in their clamps, the plate of its tracking dish and the tall domed cover of its search one, all laid as one."""
    ty, tz = 2.02, -.02
    b.box(2.0, .14, 2.0, 0, .07, 0, .02, 'grey'); b.box(1.72, .62, 1.72, 0, .44, 0, .04, 'grey'); [b.cyl(.05, .06, sx*.9, .17, sz*.9, 'y', 8, .01, 'dark') for sx in (-1, 1) for sz in (-1, 1)]
    for a in range(4):
        with b.at(RY(pi/2*a) @ T(0, .44, .862)): [b.box(.7, .46, .03, q*.4, 0, .01, .02, 'grey') for q in (-1, 1)]; [b.cube(.1, .03, .03, q*.4, -.02, .04, 'dark') for q in (-1, 1)]; [stud(b, q*.4+e*.31, f*.19, .026, .013, .01) for q in (-1, 1) for e in (-1, 1) for f in (-1, 1)]
    b.lathe([(.92, .74), (.92, .8), (.84, .84), (.84, .94), (.9, .96), (.9, 1.04), (0, 1.04)], ax='y', seg=44, mat='grey'); b.bolts(28, .88, 0, .8, 0, r=.018)
    b.box(1.66, .12, 1.36, 0, 1.08, -.04, .03, 'grey')
    for q in (-1, 1):                                                                   # her two cheeks, their webs, the drive on the port one, cabinets low on either side
        b.side([(-.6, 1.12), (.46, 1.12), (.4, 1.6), (.22, 2.18), (.1, 2.3), (-.16, 2.3), (-.3, 2.18), (-.56, 1.55)], .13, q*.76, mat='grey'); b.side([(-.34, 1.24), (.26, 1.24), (.16, 1.62), (-.28, 1.62)], .02, q*.835, mat='dark')
        b.lathe([(.23, 0), (.23, .07), (.19, .11), (.08, .11), (.08, .15), (0, .15)], q*.82, ty, tz, 'x' if q > 0 else '-x', 24, 'grey')
        b.box(.2, .5, .86, q*.98, 1.36, -.1, .03, 'grey'); [b.box(.015, .4, .34, q*1.085, 1.36, z, .01, 'grey') for z in (-.32, .12)]; [b.cube(.03, .03, .1, q*1.1, 1.36, z, 'dark') for z in (-.2, .24)]; b.tube(bend([(q*.98, 1.6, -.44), (q*.98, 1.86, -.44), (q*.86, 2.0, -.3)], .08, 3), .028, 6, 'dark'); b.tube(bend([(q*.92, 1.6, .24), (q*.92, 1.76, .24), (q*.84, 1.86, .16)], .06, 3), .02, 5, 'dark')
    b.box(1.3, .36, .3, 0, 1.32, -.62, .03, 'grey'); [b.cube(.5, .02, .02, q*.32, 1.4, -.78, 'dark') for q in (-1, 1)]; b.box(1.1, .16, .24, 0, 1.22, .5, .03, 'grey')
    # what elevates: the drum and its chutes, the gun
    g.lathe([(0, -.86), (.36, -.86), (.42, -.82), (.42, -.5), (.44, -.48), (.44, -.4), (.42, -.38), (.42, .1), (.44, .12), (.44, .2), (.42, .22), (.42, .4), (.38, .46), (0, .46)], 0, ty-.36, tz, 'z', 30, 'grey'); [g.beam((.43*math.cos(a), ty-.36+.43*math.sin(a), tz-.36), (.43*math.cos(a), ty-.36+.43*math.sin(a), tz+.1), .05, .03, 'grey') for a in [pi*k/6 for k in range(-6, 1)]]
    g.box(1.2, .3, .5, 0, ty+.02, tz-.06, .04, 'grey'); g.box(.44, .4, .7, 0, ty+.02, tz+.18, .05, 'grey'); g.box(.24, .26, .5, .3, ty-.06, tz+.42, .04, 'grey'); g.tube(bend([(-.2, ty-.1, tz+.3), (-.34, ty-.06, tz+.5), (-.34, ty-.36, tz+.46)], .1, 4), .09, 8, 'dark')
    g.lathe([(0, .4), (.19, .4), (.19, .62), (.15, .66), (.15, .84), (0, .84)], 0, ty+.02, tz, 'z', 22, 'gun')
    for k in range(6): a = pi/3*k; g.lathe([(0, .8), (.03, .8), (.03, 2.36), (.012, 2.36), (.012, 2.2), (0, 2.2)], .078*math.cos(a), ty+.02+.078*math.sin(a), tz, 'z', 8, 'gun')
    for z, r, w in ((1.12, .125, .07), (1.62, .122, .05), (2.2, .13, .09)): g.lathe([(0, -w/2), (r-.01, -w/2), (r, -w/2+.01), (r, w/2-.01), (r-.01, w/2), (0, w/2)], 0, ty+.02, tz+z, 'z', 20, 'gun')
    [g.beam((q*.17, ty+.06, tz+.4), (q*.13, ty+.04, tz+1.6), .03, .05, 'grey') for q in (-1, 1)]; g.beam((-.15, ty+.05, tz+1.58), (.15, ty+.05, tz+1.58), .05, .04, 'grey')
    # the housing over it: the electronics' box, the round plate of the tracking dish in front, the domed cover, its band and seams
    g.box(.94, .52, .86, 0, ty+.44, tz-.1, .07, 'grey'); [g.box(.02, .36, .6, q*.48, ty+.44, tz-.1, .02, 'grey') for q in (-1, 1)]; [g.cube(.02, .05, .1, q*.5, ty+.44, tz+.1, 'dark') for q in (-1, 1)]; g.box(.5, .4, .2, 0, ty+.44, tz-.6, .04, 'grey')
    g.lathe([(0, .0), (.35, .0), (.35, .14), (.32, .19), (.2, .25), (0, .27)], 0, ty+.62, tz+.3, 'z', 28, 'grey'); g.ring(.352, .014, 0, ty+.62, tz+.42, 'z', 28, 5, 'dark')
    g.lathe([(.4, .66), (.47, .7), (.47, .82), (.455, .84), (.455, 1.82), (.44, 1.98), (.39, 2.12), (.3, 2.23), (.17, 2.29), (0, 2.31)], 0, ty, tz-.1, 'y', 36, 'grey'); g.tube([(.458*math.cos(t), ty+1.8, tz-.1+.458*math.sin(t)) for t in [2*pi*i/36 for i in range(36)]], .01, 4, 'dark', closed=True)
    for a in (pi/2+.5, pi/2-.5, -pi/2): g.beam((.457*math.cos(a), ty+.86, tz-.1+.457*math.sin(a)), (.457*math.cos(a), ty+1.78, tz-.1+.457*math.sin(a)), .02, .012, 'grey')
    [g.tube([(q*.2, ty+2.24, tz-.1), (q*.2, ty+2.34, tz-.1), (q*.1, ty+2.38, tz-.1)], .012, 4, 'rail') for q in (-1, 1)]
    return ty, tz


# ---- missiles ----------------------------------------------------------------------------------------------------------------------------------------------------------------
def abl(b, g):
    """The armoured box a Tomahawk is fired from, four in each: stowed flat, its hinge at the origin and its lid at the far end. `b` is all of it: the game lifts it by its hinge."""
    L, W, y0, y1 = 6.03, 1.7, .16, 1.62
    o = lambda k, d=0: [(x, y) for x, y in ((-W/2*k, y0-d+.14), (-W/2*k+.14, y0-d), (W/2*k-.14, y0-d), (W/2*k, y0-d+.14), (W/2*k, y1+d-.32), (W/2*k-.3, y1+d), (-W/2*k+.3, y1+d), (-W/2*k, y1+d-.32))]
    ring = lambda k, z, d=0: [(x, y, z) for x, y in o(k, d)]
    b.loft([ring(.94, -.34, -.05), ring(1, -.26), ring(1, L-.46), ring(.97, L-.4, -.02)], 'grey')
    for z in (-.1, .72, 1.56, 2.4, 3.24, 4.08, 4.92, 5.42): b.tube([(x*1.006, y+(.006 if y > .9 else -.006), z) for x, y, _ in ring(1, 0)], .036, 5, 'grey', closed=True)
    for q in (-1, 1):
        b.beam((q*(W/2+.02), .55, -.2), (q*(W/2+.02), .55, L-.5), .05, .09, 'grey'); b.beam((q*(W/2+.02), 1.06, -.2), (q*(W/2+.02), 1.06, L-.5), .04, .06, 'grey')
        b.box(.05, .34, .6, q*(W/2+.03), .8, 1.14, .015, 'grey'); b.box(.05, .34, .44, q*(W/2+.03), .8, 3.66, .015, 'grey'); b.tube(bend([(q*(W/2+.06), .8, 1.5), (q*(W/2+.06), .8, 2.9), (q*(W/2+.06), .5, 3.1), (q*(W/2+.06), .36, 3.3)], .1, 3), .024, 5, 'dark')
        [b.side([(z-.1, .5), (z+.1, .5), (z+.1, .32), (z-.1, .32)], .09, q*(W/2+.03), mat='dark') for z in (.3, 4.5)]
    [b.box(.62, .05, .7, q*.0, y1+.02, z, .02, 'grey') for q in (0,) for z in (1.14, 3.66)]; [b.tube([(q*.24, y1, z), (q*.24, y1+.1, z), (q*.24, y1+.1, z+.3), (q*.24, y1, z+.3)], .014, 4, 'rail') for q in (-1, 1) for z in (.2, 2.0, 4.4)]
    # the lid, the four round covers behind it, their cells on a plate
    b.loft([ring(.95, L-.42, -.04), ring(.95, L-.02, -.04)], 'grey'); b.tube([(x, y, L-.1) for x, y, _ in ring(.97, 0, -.02)], .03, 5, 'grey', closed=True)
    for x, y in ((-.36, 1.22), (.36, 1.22), (-.36, .56), (.36, .56)): b.lathe([(.29, 0), (.29, .05), (.26, .08), (.1, .1), (0, .1)], x, y, L-.04, 'z', 24, 'grey'); b.ring(.292, .014, x, y, L+.0, 'z', 24, 5, 'dark'); [b.beam((x-.24*math.cos(a), y-.24*math.sin(a), L+.05), (x+.24*math.cos(a), y+.24*math.sin(a), L+.05), .02, .02, 'dark') for a in (.6, 2.2)]
    b.lathe([(.1, -W/2-.02), (.1, W/2+.02)], 0, .12, 0, 'x', 14, 'dark'); b.box(1.5, .2, .5, 0, .1, .0, .03, 'grey')
    return 0, 0


def abl_bed(p, x, y, z, yaw, L=6.03):
    """What the box lies on: two rails, the hinge's blocks, the ram's housing and the chock under its lid."""
    with p.at(T(x, y, z) @ RY(yaw)):
        for q in (-1, 1): p.beam((q*.62, .07, -.5), (q*.62, .07, L-.7), .16, .14, 'grey'); p.box(.2, .3, .5, q*.78, .13, 0, .03, 'grey'); p.beam((q*.62, .02, L-1.0), (q*1.0, .02, L-1.0), .2, .05, 'grey')
        p.box(1.5, .13, .3, 0, .07, L-1.0, .02, 'grey'); p.box(1.5, .13, .3, 0, .07, 2.4, .02, 'grey'); p.box(.5, .14, 1.6, 0, .075, 1.3, .03, 'grey'); [p.cube(.3, .05, .3, q*.95, .03, zz, 'dark') for q in (-1, 1) for zz in (-.3, 2.4, L-1.0)]


def harpoon(p, x, y, z, yaw, el=.576, tiers=2, gap=.67, L=5.1, up=1.5, hatch=True):
    """Four Harpoon canisters on their frame, two over two, cocked up `el` and pointed along `yaw`. Returns each mouth and the ribs' own frame, so the game knows where a missile leaves."""
    m = T(x, y, z) @ RY(yaw); mouths = []
    with p.at(m):
        for q in (-1, 1):                                                               # the frame: two sloping rails on struts, tied across
            s, c = math.sin(el), math.cos(el); a = lambda t, d: (q*(gap/2+.12), up+t*s+d*c, t*c-d*s)
            p.beam(a(-1.9, -.44), a(1.7, -.44), .12, .16, 'grey'); [p.beam(a(t, -.5), (q*(gap/2+.42), 0, a(t, -.5)[2]+e), .1, .1, 'grey') for t, e in ((-1.5, -.1), (-1.5, .5), (1.4, .35), (1.4, -.55))]; [p.cube(.34, .05, .34, q*(gap/2+.42), .025, a(t, -.5)[2]+e, 'grey') for t, e in ((-1.5, -.1), (-1.5, .5), (1.4, .35), (1.4, -.55))]
        for t in (-1.7, -.2, 1.5): p.beam((-gap/2-.15, up+t*s-.44*c, t*c+.44*s), (gap/2+.15, up+t*s-.44*c, t*c+.44*s), .1, .12, 'grey')
    for i in range(2):
        for j in range(tiers):
            with p.at(m @ T(0, up, 0) @ RX(-el) @ T((i-.5)*gap, j*.66-.02, 0)):
                p.lathe([(0, -L/2), (.27, -L/2), (.3, -L/2+.05), (.3, -L/2+.16), (.265, -L/2+.2), (.265, L/2-.2), (.3, L/2-.16), (.3, L/2-.05), (.27, L/2), (.22, L/2+.02), (0, L/2+.05)], seg=24, mat='grey')
                for zz in (-1.5, -.5, .5, 1.5): p.ring(.27, .022, 0, 0, zz, 'z', 24, 5, 'grey')
                p.box(.1, .1, L-.9, 0, .27, 0, .02, 'grey'); [p.box(.16, .14, .22, 0, -.28, zz, .02, 'dark') for zz in (-1.5, 1.5)]; p.tube(bend([(.18, -.2, -L/2+.4), (.24, -.3, -L/2+.5), (.24, -.42, -L/2+.9)], .06, 3), .025, 5, 'dark')
            v = m @ T(0, up, 0) @ RX(-el) @ Vector(((i-.5)*gap, j*.66-.02, L/2+.04)); mouths.append(tuple(round(c_, 3) for c_ in v))
    return mouths


def srboc(p, x, y, z, yaw):
    """The Mk 36 decoy mortar: six short tubes in two rows laid out over her side, on a box, a locker of rounds beside it."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.box(1.3, .34, .86, 0, .17, 0, .03, 'grey'); p.box(1.36, .05, .92, 0, .025, 0, .01, 'grey')
        for j, e in ((0, .8), (1, 1.05)):
            for i in (-1, 0, 1):
                with p.at(T(i*.36, .3, -.2+.38*j) @ RX(-e)): p.lathe([(0, 0), (.1, 0), (.1, .06), (.082, .08), (.082, 1.02), (.092, 1.04), (.092, 1.1), (.07, 1.1), (.07, .9), (0, .9)], seg=16, mat='grey')
        p.box(1.24, .1, .1, 0, .62, .32, .02, 'grey')


def srboc_locker(p, x, y, z, yaw):
    with p.at(T(x, y, z) @ RY(yaw)): p.box(1.6, .92, .72, 0, .46, 0, .03, 'grey'); p.box(1.66, .06, .78, 0, .94, 0, .02, 'grey'); [p.box(.7, .76, .03, q*.39, .46, .37, .02, 'grey') for q in (-1, 1)]; [p.cube(.04, .2, .04, q*.1, .5, .4, 'dark') for q in (-1, 1)]


# ---- what listens and what looks ----------------------------------------------------------------------------------------------------------------------------------------------------
def slq32(p, x, y, z, yaw, big=True):
    """One face of the SLQ-32: a tall box on a bracket, its two canted aerial faces in frames, the row of horns under them."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.box(2.0, 2.0 if big else 1.4, 1.3, 0, 1.15 if big else .85, -.2, .05, 'grey'); h = 1.05 if big else .7
        for q in (-1, 1):
            with p.at(T(q*.5, (1.55 if big else 1.1), .46) @ RY(q*.0) @ RX(.0)): p.box(.86, h*.86, .1, 0, 0, 0, .03, 'grey'); p.box(.74, h*.72, .03, 0, 0, .06, .02, 'dark'); [p.cube(.7, .025, .02, 0, h*.72*(k/4-.5), .08, 'grey') for k in (1, 2, 3)]; p.cube(.025, h*.72, .02, 0, 0, .08, 'grey')
        [p.box(.26, .3, .12, q*.32, .45, .48, .02, 'grey') for q in (-2.2, -1.1, 0, 1.1, 2.2)]; [p.box(.16, .2, .03, q*.32, .45, .55, .01, 'dark') for q in (-2.2, -1.1, 0, 1.1, 2.2)]
        for q in (-1, 1): p.box(.04, 1.2 if big else .8, .8, q*1.01, 1.1 if big else .8, -.2, .02, 'grey'); p.beam((q*.8, .1, -.7), (q*.8, .1, .4), .1, .2, 'grey')


def dome(p, x, y, z, r, foot=.5, bands=True):
    """A round dome on its ring and short drum: a satellite dish under cover."""
    p.lathe([(r*.7, 0), (r*.7, foot-.1), (r*.86, foot-.06), (r*.86, foot+.04), (r*.72, foot+.06)]+[(r*math.cos(t), foot+r*.74+r*math.sin(t)) for t in [-.75+(pi/2+.75)*i/14 for i in range(15)]], x, y, z, 'y', 32, 'grey')
    if bands: [p.tube([(x+r*1.003*math.cos(e)*math.cos(t), y+foot+r*.74+r*1.003*math.sin(e), z+r*1.003*math.cos(e)*math.sin(t)) for t in [2*pi*i/32 for i in range(32)]], .012, 4, 'grey', closed=True) for e in (.0, .62)]; p.bolts(16, r*.82, x, y+foot+.04, z, r=.016)


def wsc3(p, x, y, z, yaw=0.0, r=1.05):
    """The WSC-3's dish: a drum on two arms over a squat pedestal, tipped back at the sky."""
    p.lathe([(.34, 0), (.34, .06), (.26, .1), (.24, .6), (.36, .66), (.36, .8), (0, .8)], x, y, z, 'y', 22, 'grey')
    with p.at(T(x, y+.8, z) @ RY(yaw)):
        for q in (-1, 1): p.side([(-.2, 0), (.2, 0), (.1, .9), (-.1, .9)], .07, q*.46, mat='grey')
        with p.at(T(0, .8, 0) @ RX(-.7)): p.lathe([(0, -.34), (.4, -.34), (.4, -.1), (r*.94, 0), (r, .04), (r, .3), (r*.97, .34), (0, .36)], seg=30, mat='grey'); p.ring(r+.004, .016, 0, 0, .18, 'z', 30, 5, 'grey'); [p.beam((r*.5*math.cos(a), r*.5*math.sin(a), .37), (r*.9*math.cos(a), r*.9*math.sin(a), .36), .03, .02, 'grey') for a in [pi/3*k for k in range(6)]]


def sps49(p, x, y, z, yaw=0.0, W=7.3, H=4.3):
    """The SPS-49's big air-search aerial: a curved lattice of slats in a cut-cornered frame, its boom and horn thrown out before it, on its turning head."""
    p.lathe([(.62, 0), (.62, .08), (.5, .14), (.44, .7), (.6, .78), (.6, .98), (.42, 1.04), (.36, 1.5), (0, 1.5)], x, y, z, 'y', 28, 'grey'); p.box(.6, .5, .5, x+.5, y+.45, z, .04, 'grey')
    with p.at(T(x, y+1.35, z) @ RY(yaw)):
        f = lambda u: -.5+u*u*.075; o = [(-W/2, H*.26), (-W/2, H*.72), (-W/2+1.2, H), (W/2-1.2, H), (W/2, H*.72), (W/2, H*.26), (W/2-1.2, 0), (-W/2+1.2, 0)]; pts = []
        for (a, b_), (c, d) in zip(o, o[1:]+o[:1]): n = 6; pts += [(lerp(a, c, i/n), lerp(b_, d, i/n), f(lerp(a, c, i/n))) for i in range(n)]
        p.tube(pts, .05, 6, 'grey', closed=True)
        edge = lambda v: W/2-1.2*max(0, 1-v/(H*.26)) if v < H*.26 else W/2-1.2*max(0, (v-H*.72)/(H*.28))
        for k in range(1, 22): v = H*k/22; w = edge(v)-.02; p.tube([(w*(i/5-1), v, f(w*(i/5-1))) for i in range(11)], .013, 3, 'rail')
        for u in (-2.9, -2.0, -1.0, 0, 1.0, 2.0, 2.9): lo, hi = (0, H) if abs(u) < W/2-1.2 else (H*.26*(1-(W/2-abs(u))/1.2), H*.72+H*.28*(W/2-abs(u))/1.2); p.beam((u, lo, f(u)-.05), (u, hi, f(u)-.05), .06, .09, 'grey')
        for v in (H*.3, H*.7): p.tube([((W/2-.15)*(i/6-1), v, f((W/2-.15)*(i/6-1))-.16) for i in range(13)], .045, 6, 'grey')
        for q in (-1, 1): p.beam((0, .15, -.1), (q*2.0, H*.3, f(2)-.16), .1, .1, 'grey'); p.beam((0, .15, -.3), (q*1.0, H*.7, f(1)-.16), .08, .08, 'grey'); p.beam((q*.5, .1, .1), (q*.2, .7, 2.9), .08, .1, 'grey')
        p.box(1.5, .5, .5, 0, .95, 3.0, .06, 'grey', RX(-.3)); p.box(1.3, .34, .04, 0, 1.02, 2.76, .02, 'dark', RX(-.3)); p.box(.9, .4, 1.0, 0, .2, -.2, .05, 'grey')


def sps67(p, x, y, z, yaw=0.0, w=2.7):
    """A flat surface-search bar: a slim trough on a motor's drum."""
    p.lathe([(.26, 0), (.26, .06), (.2, .1), (.18, .46), (.24, .5), (.24, .62), (0, .62)], x, y, z, 'y', 20, 'grey')
    with p.at(T(x, y+.62, z) @ RY(yaw)): p.side([(-.16, .1), (.1, .04), (.2, .16), (.2, .4), (.08, .48), (-.16, .4)], w, 0, mat='grey'); p.box(w-.16, .22, .03, 0, .28, .2, .01, 'dark'); [p.cube(.03, .42, .4, q*w/2, .26, .02, 'grey') for q in (-1, 1)]; p.box(.4, .1, .3, 0, .05, 0, .02, 'grey')


def dish25(p, x, y, z, yaw=0.0, r=.78):
    """The round dish of the Mk 25 on the roof of a director: a shallow bowl on two arms, its feed on three legs."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(.26, 0), (.26, .1), (.18, .16), (.18, .3), (0, .3)], ax='y', seg=18, mat='grey'); [p.side([(-.12, .2), (.12, .2), (.07, .92), (-.07, .92)], .05, q*.36, mat='grey') for q in (-1, 1)]; p.box(.8, .1, .3, 0, .24, 0, .02, 'grey')
        with p.at(T(0, .86, .06)): p.lathe([(0, -.3), (.28, -.3), (.3, -.03), (0, -.03)], seg=20, mat='grey'); p.lathe([(0, -.05)]+[(r*t, .26*t*t-.05) for t in (.4, .7, .98)]+[(r+.02, .22), (r+.02, .28)]+[(r*t, .26*t*t) for t in (1, .7, .4)]+[(0, 0)], seg=30, mat='grey'); [p.rod((r*.62*math.cos(a), r*.62*math.sin(a), .1), (0, 0, .66), .016, 4, 'rail') for a in (pi/2, pi/2+2.1, pi/2-2.1)]; p.lathe([(0, .56), (.08, .56), (.08, .74), (0, .78)], seg=12, mat='dark')


def discone(p, x, y, z, h=6.4, r=2.3):
    """The broad-band aerial in her eyes: a spike in a cage of wires hung from its top ring to the ring about its foot, four legs, a hut."""
    for a in range(4): t = pi/4+pi/2*a; c, s = math.cos(t), math.sin(t); p.beam((x+r*c, y, z+r*s), (x+.35*c, y+2.1, z+.35*s), .1, .1, 'grey'); p.beam((x+r*.62*c, y+.85, z+r*.62*s), (x+r*.62*math.cos(t+pi/2), y+.85, z+r*.62*math.sin(t+pi/2)), .06, .06, 'grey'); p.cube(.3, .06, .3, x+r*c, y+.03, z+r*s, 'grey')
    p.lathe([(.5, 2.05), (.62, 2.1), (.62, 2.2), (.34, 2.24), (.3, 2.5), (.2, 2.56), (.13, h*.6), (.09, h), (0, h+.1)], x, y, z, 'y', 18, 'grey'); [p.tube([(x+R*math.cos(t), y+v, z+R*math.sin(t)) for t in [2*pi*i/20 for i in range(20)]], .03, 5, 'rail', closed=True) for v, R in ((h*.94, .42), (2.7, r*.92), (h*.6, r*.62))]
    for k in range(12): t = 2*pi*k/12; c, s = math.cos(t), math.sin(t); p.rod((x+.42*c, y+h*.94, z+.42*s), (x+r*.62*c, y+h*.6, z+r*.62*s), .014, 3, 'rail'); p.rod((x+r*.62*c, y+h*.6, z+r*.62*s), (x+r*.92*c, y+2.7, z+r*.92*s), .014, 3, 'rail')
    [p.beam((x, y+h*.6, z), (x+r*.62*math.cos(t), y+h*.6, z+r*.62*math.sin(t)), .05, .05, 'grey') for t in [pi/2*k for k in range(4)]]


def whip(p, x, y, z, h=10.7, rake=(0, 0)):
    """A 35-foot whip on its white insulator and mount."""
    p.box(.36, .1, .36, x, y+.05, z, .02, 'grey'); p.lathe([(.1, .1), (.13, .16), (.09, .24), (.13, .32), (.09, .4), (.12, .48), (.05, .54), (0, .56)], x, y, z, 'y', 12, 'grey'); p.tube([(x, y+.5, z), (x+rake[0]*.5, y+h*.5, z+rake[1]*.5), (x+rake[0], y+h, z+rake[1])], .03, 5, 'rail')


def lifeboat(p, x, y, z, yaw=0.0, n=1):
    """A raft in its round white canister on a cradle, `n` side by side."""
    with p.at(T(x, y, z) @ RY(yaw)):
        for k in range(n):
            e = (k-(n-1)/2)*.82
            with p.at(T(e, .48, 0)): p.lathe([(0, -.74), (.22, -.74), (.3, -.68), (.33, -.58), (.33, -.03), (.35, -.02), (.35, .02), (.33, .03), (.33, .58), (.3, .68), (.22, .74), (0, .74)], seg=20, mat='grey'); [p.ring(.336, .014, 0, 0, zz, 'z', 20, 4, 'dark') for zz in (-.36, .36)]
            [(p.side([(zz-.04, 0), (zz+.04, 0), (zz+.04, .26), (zz-.04, .26)], .62, e, mat='grey')) for zz in (-.36, .36)]


def helo_marks(p, x, MD, z, r=5.6, w=.16):
    """A helicopter's circle and lines, painted on her deck: thin plates laid a finger over it."""
    n = 48; v = lambda a, b_: MD(a, b_)+.012; R0, R1 = r-w, r; pts = [(math.cos(2*pi*i/n), math.sin(2*pi*i/n)) for i in range(n)]
    p.add([(x+R0*c, v(x+R0*c, z+R0*s), z+R0*s) for c, s in pts]+[(x+R1*c, v(x+R1*c, z+R1*s), z+R1*s) for c, s in pts], [(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)], 'white')


KINDS = {'cwp': (phalanx, 6), 'abl': (abl, 0)}
