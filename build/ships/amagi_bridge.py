"""Steel Currents: Naval Battles. The tower bridge of the Amagi. Every storey of it is laid out on a picture the owner gave of a
detailed model of her: the camera that took it was worked out from her casemates and turrets, and each deck's height and each
corner's place read back through it. Shapes were looked at only; every plate, window and fitting is drawn here.

From below: a deckhouse in two steps, her fore pair of high-angle guns on the lower; a round column against its fore end with a
flat-sided block two storeys high hung on it, a walled gallery between the storeys; behind it a thick mast and three pairs of legs,
the aftermost cased in plate at its foot; a walkway that runs aft on to the light guns' deck round her funnel; the signal deck; a
railed deck for the after rangefinder and a high-angle sight on a post either side; the lamp deck, with the column's glazed lookout
let into it; the yard deck; the foretop with its ribbed windows; the main director over all.
Metres: x to port, z ahead of her middle, y over her waterline. Outlines run up her port side, aft forward. The tower is drawn where
the picture has it and set back by DZ, as the game's turrets are longer behind their rings than that model's."""
import mutsu_bridge as mb
from mutsu_bridge import *
import fuso_bridge as fb
import fine as fn

DZ = -3.2
FK, GP, HD, WK, SG, RD, LD, YD, FT, FR, DT = 6.55, 9.55, 11.9, 16.5, 19.55, 23.1, 26.2, 30.6, 33.9, 36.95, 41.2
SH = 36.5                                                                               # the thick mast
pat = fb.pat
def whole(o): o = [(x if abs(x) > 1e-6 else 0.0, z) for x, z in o]; return o+[(-x, z) for x, z in reversed(o) if x]


def seamed(B, o, y0, y1, every=1.3, laps=(), row=.3):
    for s in (1, -1):
        L_ = Line(S_(o, s)); n = max(1, round(L_.L/every))
        for i in range(1, n):
            with B.at(L_.frame(L_.L*i/n, 0, .008)): strap(B, .13, y1-y0-.1, 0, (y0+y1)/2, -.01, .018); [stud(B, e, y, .006, .012, .012) for y in run_(y0+.12, y1-.1, row) for e in (-.045, .045)]
        for y in laps: B.tube([(x, y, z) for x, z in outset(S_(o, s), .006)], .016, 4, 'grey')


def arc(w, za, zf, n=7, p=.82):
    """The round nose of a wall `w` either side: from its last corner at za to her middle at zf, in flat faces."""
    return [(w*math.cos(a)**p, za+(zf-za)*math.sin(a)) for a in [pi/2*i/n for i in range(n)]]+[(0, zf)]


LV, BR, WF = 16.4, 19.4, 18.85                                                       # the block's upper floor, its roof, the wings' floor


# where her legs run: the cased pair aft, a pair abreast the mast, a pair ahead of it that leans out to carry the wings
LG = [((4.0, 33.6), (1.5, 35.4)), ((3.5, 36.3), (1.6, 37.3)), ((3.6, 39.7), (4.6, 38.7))]
def leg_(i, y): (a, b), (c, d) = LG[i]; t = (y-HD)/((YD if i < 2 else RD-1)-HD); return lerp(a, c, t), lerp(b, d, t)


def legs(B, y0, y1, which=(0, 1), r=.42):
    for i in which:
        for s in (1, -1):
            p = lambda y: (s*leg_(i, y)[0], y, leg_(i, y)[1]); B.tube([p(y0), p(y1)], r, 20, 'grey'); [B.tube([p(y-.06), p(y+.06)], r+.022, 20, 'grey') for y in run_(y0+.5, y1-.3, 1.4)]
            B.tube([(p(y0)[0]+s*(r+.04), y0, p(y0)[2]), (p(y1)[0]+s*(r+.04), y1, p(y1)[2])], .035, 5, 'dark')
    B.lathe([(1.15, y0), (1.15, y1)], 0, 0, SH, 'y', 36, 'grey'); [B.ring(1.165, .024, 0, y, SH, 'y', 36, 5, 'grey') for y in run_(y0+.3, y1-.3, 1.3)]
    for a, rr in ((2.6, .05), (2.75, .03), (-2.6, .06)): x, z = 1.22*math.sin(a), SH+1.22*math.cos(a); B.tube([(x, y0, z), (x, y1, z)], rr, 7, 'dark' if rr < .05 else 'grey')


def between(o, a, b):
    """The run of an outline that lies between two stations, its ends cut on them."""
    r = []
    for (x0, z0), (x1, z1) in zip(o, o[1:]):
        for t in sorted({0.0, 1.0}|({(a-z0)/(z1-z0), (b-z0)/(z1-z0)} if abs(z1-z0) > 1e-6 else set())):
            z = lerp(z0, z1, t)
            if 0 <= t <= 1 and a-1e-6 <= z <= b+1e-6 and (not r or math.dist(r[-1], (lerp(x0, x1, t), z)) > .02): r.append((lerp(x0, x1, t), z))
    return r


def plate_(B, o, y, th=.1): deckp(B, o, y, th, .64)
def wall(B, o, y, h, s, down=.1, every=.8): screen(B, S_(o, s), y-down, y+h, every, plates=True)


# ---- the deckhouse, in two steps ----------------------------------------------------------------------------------------------------------------------
LO = [(2.6, 21.9), (6.4, 21.6), (8.6, 22.7), (9.6, 24.9), (9.55, 31.2), (7.4, 34.8)]                                # the lower step
HO = [(2.4, 23.6), (3.3, 24.5), (3.3, 27.2), (4.6, 28.9), (6.6, 30.6), (7.7, 33.0), (7.7, 35.0), (6.4, 38.6), (4.4, 42.8), (2.9, 43.1)]     # the upper
GUN = (8.7, 28.0)


def foot(out):
    B = P('Bridge_House'); B.crease = 30; out.append(B); y0 = FK-.1; lo = [LO[0]]+rnd(LO, 2)[1:]; ho = [HO[0]]+rnd(HO, 2)[1:]
    B.prism(mirror(lo), y0, GP-.1, 'grey', top=False, bottom=False); f = mirror(ho); B.prism(f, y0, HD-.1, 'grey', top=False, bottom=False); deckp(B, ho, HD, .1, .66)
    for y, r, o in ((y0+.14, .05, lo), (8.4, .02, lo), (GP-.12, .035, lo), (GP+.08, .035, ho), (HD-.14, .03, ho)): [B.tube([(x, y, z) for x, z in outset(S_(o, s), .01)], r, 5, 'grey') for s in (1, -1)]
    seamed(B, lo, y0+.2, GP-.15, 1.5); seamed(B, ho, GP+.12, HD-.2, 1.5)
    # her column: the round fore end of it all, from her deck up into the block
    c = [(3.0, 40.0)]+arc(3.0, 43.2, 46.0); w = whole(c); L_ = Line(w); B.wall(w, y0, LV-2.3, .05); [B.tube([(x, y, z) for x, z in outset(w, .012)], r, 5, 'grey') for y, r in ((y0+.14, .05), (GP, .022), (HD, .022))]
    for t in run_(.9, L_.L-.8, 1.2): pat(B, L_.frame(t, 0, .0), lambda: strap(B, .12, 14.0-y0, 0, (y0+14.0)/2, .0, .018))
    [pat(B, L_.frame(t, y, .01), lambda: B.port(0, 0, 0, 'z+', .16)) for y in (8.2, 10.8, 12.9) for t in (1.5, 3.9, L_.L/2-1.1, L_.L/2+1.1, L_.L-3.9, L_.L-1.5)]
    for s in (1, -1):
        l, h = Line(S_(lo, s)), Line(S_(ho, s)); g = lambda q, t: t if s > 0 else q.L-t
        for q, y, ts in ((l, 8.05, run_(5.0, l.L-.5, 1.7)), (h, 10.75, (7.8, 9.6, 11.4, 13.2, 15.0, 17.2, 19.0))): [pat(B, q.frame(g(q, t), y, .02), lambda: B.port(0, 0, 0, 'z+', .17)) for t in ts]
        for q, t, y in ((l, 2.4, y0+.18), (l, 7.4, y0+.18), (h, 3.6, GP+.08), (h, 6.4, GP+.08), (h, 18.1, y0+.18)): pat(B, q.frame(g(q, t), y, .01), lambda: B.door(0, 0, 0, 'z+', .72, 1.65))
        for q, t, y in ((l, 4.2, 8.0), (h, 5.0, 10.7), (h, 12.2, 9.9)): pat(B, q.frame(g(q, t), y, .02), lambda: louvre(B, .85, .7))
        pat(B, h.frame(g(h, 20.2), 0, .0), lambda: B.rungs(0, y0+.3, HD+.9, .02, 'z+', .42, .33, .13))
        steam(B, [tuple(h.frame(g(h, 16.0), y, .13) @ Vector((0, 0, 0))) for y in (GP-.2, HD-.2)], .08, .1, 1.0)
        # two paravanes on her side forward, in their crutches
        for z in (35.6, 39.9): fish(B, s, z, ho)
        # the lower step's deck, the gun's round sponson standing out over it on knees, a wall round all
        gx, gz = GUN; R = 3.3; a = [(gx+R*math.sin(t), gz+R*math.cos(t)) for t in [lerp(2.6, .45, i/16) for i in range(17)]]; o = rnd([(3.2, 21.9), (6.4, 21.6), (8.4, 22.6)], 1)+a+[(8.2, 33.4), (7.5, 34.4)]; q = S_([(2.2, 21.9)]+o+[(2.2, 34.4)], s); B.prism(q, GP-.1, GP-.002, 'grey', top=False); B.prism(q, GP-.002, GP, 'deck', bottom=False); tread(B, q, GP, .66); wall(B, o, GP, 1.08, s); B.tube([(s*x, GP-.06, z) for x, z in o], .05, 6, 'grey')
        l0 = Line(lo)
        for x, z in a[2:-1:2]: e = l0.at(min(run_(0, l0.L, .15), key=lambda t: math.dist(l0.at(t), (x, z)))); math.dist(e, (x, z)) > .5 and knee(B, (s*(e[0]-.02), e[1]), (s*x*.995, z), GP-.1, .8, .045, True, .1)
        B.lathe([(2.35, 0), (2.35, .05), (2.2, .06)], s*gx, GP, gz, 'y', 40, 'grey'); B.locker(s*4.6, GP, 22.6, .95, .8, .45, pi, 'grey'); B.locker(s*6.0, GP, 22.4, .95, .8, .45, pi, 'grey'); mushroom(B, s*4.2, GP, 24.6, .3, .85)
        # the wall round the upper roof, low where the legs come down through her side, high again to the block
        wall(B, between(ho, 26.2, 36.2), HD, 1.08, s); wall(B, between(ho, 36.2, 39.4), HD, .28, s, every=2); wall(B, between(ho, 39.4, 50), HD, 1.08, s)
        for i in (0, 1, 2): x, z = leg_(i, HD); B.lathe([(.72, 0), (.72, .05), (.56, .12), (.44, .4)], s*x, HD, z, 'y', 22, 'grey')
        B.locker(s*3.2, HD, 37.9, .95, .85, .5, s*pi/2, 'grey'); B.locker(s*3.0, HD, 41.0, .95, .85, .5, s*pi/2, 'grey'); life = T(s*3.05, HD+1.4, 39.0) @ RY(s*pi/2); B.push(life); B.ring(.34, .075, 0, 0, .1, 'z', 24, 8, 'red'); [B.cube(.17, .17, .16, .34*math.cos(k*pi/2+pi/4), .34*math.sin(k*pi/2+pi/4), .1, 'white') for k in range(4)]; B.pop()
        flags_(B, s*3.6, HD, 27.9, s*2.4); hosereel(B, s*3.0, HD, 32.0, s*pi/2, .4, .62); mushroom(B, s*6.4, HD, 34.0, .3, .8); extinguisher(B, s*3.02, HD+.7, 42.0, s*pi/2)
        B.lathe([(.85, 0), (.85, .05), (.76, .06), (0, .06)], s*A25[0][0], HD-.02, A25[0][2]-DZ, 'y', 30, 'grey')
    # the cased foot of her aftermost legs: a slab of plate either side, narrowing as it climbs
    for s in (1, -1):
        r = lambda y: (lambda t: [(s*lerp(a, c, t), y, lerp(b, d, t)) for (a, b), (c, d) in (((4.35, 32.1), (2.95, 33.3)), ((4.35, 35.6), (2.95, 34.3)), ((3.45, 35.6), (2.1, 34.3)), ((3.45, 32.1), (2.1, 33.3)))][::s])((y-HD)/(SG-HD))
        ys = [HD, 13.6, 15.2, WK-.12, WK, 17.6, SG-.1]; B.loft([r(y) for y in ys], 'grey', caps=False); [B.tube(r(y), .026, 5, 'grey', closed=True) for y in (HD+.05, 13.6, 15.2, 17.6)]; [B.beam(p, q, .06, .04, 'grey') for p, q in zip(r(HD), r(SG-.1))]
        pat(B, T(s*4.2, HD+.1, 33.9) @ RY(s*pi/2) @ RX(-.18), lambda: B.door(0, 0, .04, 'z+', .66, 1.6))
    with B.at(T(0, 0, 21.9) @ RY(pi)): [B.port(x, 8.05, .01, 'z+', .17) for x in (-1.6, 1.6)]; B.door(0, y0+.18, 0, 'z+', .74, 1.65)
    with B.at(T(0, 0, 23.6) @ RY(pi)): B.door(0, GP+.08, 0, 'z+', .72, 1.65)


def fish(B, s, z, o, y=8.15):
    """A paravane hung on her side in its brackets: a fat body, the big plane upright ahead of its middle, a tail with its own plane."""
    l = Line(o); t = min(run_(0, l.L, .1), key=lambda t: abs(l.at(t)[1]-z)); a, b = l.at(t-.6), l.at(t+.6)
    with B.at(T(s*l.at(t)[0], y, l.at(t)[1]) @ RY(s*math.atan2(b[0]-a[0], b[1]-a[1])) @ T(s*.52, 0, 0)):
        B.lathe([(0, -1.62), (.07, -1.55), (.13, -1.2), (.22, -.6), (.27, 0), (.27, .85), (.22, 1.3), (.1, 1.56), (0, 1.6)], 0, 0, 0, 'z', 20, 'grey'); B.box(.045, 1.5, .62, 0, 0, .55, .02, 'grey'); [B.box(.3, .05, .66, 0, q*.74, .55, .02, 'grey') for q in (1, -1)]
        B.box(.04, .62, .34, 0, 0, -1.42, .015, 'grey'); B.box(.7, .04, .3, 0, 0, -1.42, .015, 'grey'); B.ring(.275, .022, 0, 0, -.1, 'z', 20, 5, 'grey'); B.tube([(0, 0, 1.55), (0, -.12, 1.8)], .03, 5, 'dark')
        for q in (-.75, .05, 1.1): B.beam((-s*.5, -.3, q), (0, -.3, q), .07, .09, 'grey'); B.beam((-s*.5, -.75, q), (-s*.06, -.32, q), .05, .06, 'grey'); B.box(.42, .1, .09, 0, -.27, q, .02, 'grey')


def flags_(B, x, y, z, yaw):
    """A flag locker: pigeon holes of rolled bunting under a sloped lid."""
    with B.at(T(x, y, z) @ RY(yaw)):
        B.box(1.9, 1.15, .5, 0, .62, 0, .02, 'grey'); [B.cube(.17, .2, .03, -.77+.22*i, .3+.27*j, .25, 'black') for i in range(8) for j in range(3)]; [B.cyl(.07, .06, -.77+.22*i, .3+.27*j, .25, 'z', 8, .01, ('red', 'canvas', 'white', 'canvas', 'dark')[(i*3+j) % 5]) for i in range(8) for j in range(3)]; B.box(2.0, .05, .58, 0, 1.22, 0, .015, 'grey')


# ---- the block on her column: two storeys, a gallery between them, an open deck over all ------------------------------------------------------------------------
BU = [(4.75, 40.3), (4.95, 41.0), (4.4, 41.9), (4.4, 46.3), (0, 47.55)]                          # the upper storey: a flat side, a sharp corner, a blunt prow
BL = [(4.5, 39.9), (5.4, 40.25), (5.85, 41.1), (5.95, 42.0), (5.95, 44.7), (5.6, 45.6), (4.42, 46.32), (0, 47.6)]      # the lower, bellied out to carry the gallery
WG = [(4.4, 37.6), (5.6, 37.7), (6.4, 38.5), (6.5, 40.0), (6.1, 41.2), (4.45, 42.3)]                                 # the wings of the roof


def ramp(B, o, y0, tops, th=.05):
    """A plate wall whose head climbs from corner to corner, both its faces and the bead along its top."""
    a = [(x, y0, z) for x, z in o]; b = [(x, t, z) for (x, z), t in zip(o, tops)]; q = outset(o, -th); c = [(x, y0, z) for x, z in q]; d = [(x, t, z) for (x, z), t in zip(q, tops)]
    grid(B, [a, b], 'grey'); grid(B, [d, c], 'grey'); grid(B, [b, d], 'grey'); B.tube(b, .035, 5, 'grey'); [B.add([a[i], b[i], d[i], c[i]], [(0, 1, 2, 3), (3, 2, 1, 0)], 'grey') for i in (0, -1)]


def block(out):
    B = P('Fighting_Bridge'); B.crease = 26; out.append(B); lo, f = whole(BL), whole(BU); L_ = Line(f); G = Line(lo); r = lambda k, y: [(x*k, y, 42.6+(z-42.6)*k) for x, z in lo]
    # the lower storey: a foot drawn in, a row of windows, the gallery's deck as its roof
    B.loft([r(.84, LV-2.3), r(.93, LV-2.1), r(1, LV-1.55)], 'grey', caps=False); B.prism([(x, z) for x, y, z in r(.84, 0)], LV-2.32, LV-2.3, 'grey'); B.wall(lo, LV-1.55, LV-1.05, .05); fb.panes(B, lo, LV-1.05, .72, .74, .0, 3); B.wall(lo, LV-.33, LV-.08, .05)
    [B.tube([(x, y, z) for x, z in outset(lo, .015)], q, 5, 'grey') for y, q in ((LV-1.55, .028), (LV-.05, .05))]; fb.back(B, 4.5, 39.9, LV-2.3, BR-.1, 0.0); B.prism(lo, LV-.1, LV, 'deck')
    for s in (1, -1):
        # the gallery: walled aft with a step in the wall, two wires ahead
        e = [(5.75, 41.0), (5.9, 42.0), (5.9, 43.1)]; q = S_(e, s); t = [LV+1.12, LV+1.0, LV+1.0]; ramp(B, q, LV, t if s > 0 else t[::-1]); B.wall([(s*5.9, 43.1), (s*4.5, 43.1)][::-s], LV, LV+.95, .05); lines_on(B, S_([(5.88, 43.2), (5.88, 44.7), (5.52, 45.55), (4.45, 46.2)], s), LV, every=.95, wires=2)
        B.lathe([(.1, 0), (.1, .5), (.17, .54), (.17, .84), (0, .9)], s*5.3, LV, 45.4, 'y', 14, 'grey'); lookout(B, s*5.2, LV, 42.3, s*1.4)
        # the plated side that ties the walkway's wall to the wing over it
        a, b = (5.55, 37.8), (4.75, 40.3); q = S_([a, (5.35, 39.0), b], s); B.wall(q, WK, WF, .05); [B.tube([(x, y, z) for x, z in q], .026, 5, 'grey') for y in (WK+1.1, WF-.08)]; l = Line(q); [pat(B, l.frame(t, 0, .0), lambda: strap(B, .1, WF-WK-1.3, 0, (WF+WK+1.1)/2, .0, .016)) for t in (.75, 1.7)]
        x, z = 5.62, 37.2; pat(B, T(s*x, WK+.4, z) @ RY(s*1.75), lambda: (B.box(1.25, .05, .3, 0, -.3, .14, .01, 'grey'), B.box(1.25, .05, .3, 0, .3, .14, .01, 'grey'), B.box(.05, .6, .3, -.62, 0, .14, .01, 'grey'), B.cube(1.2, .56, .02, 0, 0, .02, 'white'), B.cyl(.17, .5, -s*.38, 0, .16, 'y', 14, .02, 'blue' if s < 0 else 'red')))
    # the upper storey: tall windows of a chart room and a bridge, a flat roof with a lip
    B.wall(f, LV, LV+1.42, .05); fb.panes(B, f, LV+1.42, 1.12, .92, .0, 2, bar=.1); B.wall(f, LV+2.54, BR-.1, .05); [B.tube([(x, y, z) for x, z in outset(f, .015)], q, 5, 'grey') for y, q in ((LV+.05, .04), (LV+.75, .018))]; fn.seams(B, L_, LV+.06, LV+1.36, .95, rivet=.24)
    for s in (1, -1): pat(B, T(s*4.42, LV+.1, 43.6) @ RY(s*pi/2), lambda: B.door(0, 0, .02, 'z+', .66, 1.3)); voicepipes(B, s*1.3, LV, 46.2, 0, 3, 1.0); big_glasses(B, s*2.6, LV, 45.6, s*.5, .1)
    tb.compass_stand_(B, 0, LV, 45.2)
    # its roof, railed; the walled wings a step down abaft, a light gun in each
    A = P('Fighting_Bridge_Roof'); A.crease = 30; out.append(A); e = [(4.5, 40.2), (4.5, 46.37), (0, 47.65)]; plate_(A, e, BR)
    for s in (1, -1):
        w = [WG[0]]+rnd(WG, 1)[1:-1]+[WG[-1]]; q = S_(w, s); A.prism(q, WF-.1, WF-.002, 'grey', top=False); A.prism(q, WF-.002, WF, 'deck', bottom=False); tread(A, q, WF, .66); h = [max(.92, .92+(z-41.0)*.58) if z > 41 else .92+max(0, (38.2-z)*.12) for x, z in w]; ramp(A, q, WF-.12, [WF+v for v in (h if s > 0 else h[::-1])]); A.tube([(x, WF-.12, z) for x, z in q], .032, 5, 'grey')
        A.wall([(s*4.45, 40.2), (s*4.45, 42.3)][::s], WF, BR, .05); [knee(A, (s*4.9, z), (s*x, z), WF-.1, .7, .045, True, .1) for z, x in ((38.4, 6.2), (39.6, 6.4))]
        lines_on(A, S_([(4.44, 42.35), (4.44, 46.3), (0, 47.58)], s), BR, every=1.45, wires=2); A.lathe([(.7, 0), (.7, .05), (.62, .06), (0, .06)], s*A25[1][0], WF-.02, A25[1][2]-DZ, 'y', 30, 'grey'); A.locker(s*4.85, WF, 38.1, .8, .7, .42, pi, 'grey')
        # the upright house against the column's face, its lid sloped back, a window either way
        A.push(T(s*3.2, BR, 43.95)); A.prism([(-.75, -.62), (.75, -.62), (.75, .62), (-.75, .62)], 0, 2.05, 'grey', top=False, bottom=False); A.loft([[(x, y+.18*(z < 0), z) for x, y, z in ((-u, 2.05+v, -.62-d), (u, 2.05+v, -.62-d), (u, 2.05+v, .62+d), (-u, 2.05+v, .62+d))] for u, v, d in ((.75, 0, 0), (.82, .0, .07), (.82, .06, .07))], 'grey', caps=True)
        pat(A, T(s*.75, 1.15, .1) @ RY(s*pi/2), lambda: (A.box(.62, .74, .05, 0, 0, .02, .02, 'grey'), A.cube(.48, .6, .02, 0, 0, .05, 'glass'))); pat(A, T(0, 1.15, .62), lambda: [(A.box(.56, .74, .05, x, 0, .02, .02, 'grey'), A.cube(.42, .6, .02, x, 0, .05, 'glass')) for x in (-.36, .36)]); A.pop()
        pat(A, T(s*3.7, 0, 39.9) @ RY(pi), lambda: A.rungs(0, HD+1.2, BR+.9, .05, 'z+', .42, .33, .14))


# ---- the column over it, up to the yard deck ----------------------------------------------------------------------------------------------------------------------
def nose(k=1.0): return [(2.55*k, 38.4), (2.6*k, 41.4)]+arc(2.6*k, 41.6, 44.05, 7)
def column(out):
    B = P('Tower'); B.crease = 26; out.append(B); f = whole(nose()); L_ = Line(f); r = lambda k, y, dz=0.0: [(x*k, y, 41+(z-41)*k+dz) for x, z in f]; g1, g2 = 25.0, 28.75
    # flared a little at its foot, two rows of small windows, plumb above
    B.loft([r(1.06, BR), r(1.06, 22.35), r(1.0, 23.2), r(1.0, g1)], 'grey', caps=False); [B.tube(r(k, y), t, 5, 'grey') for k, y, t in ((1.063, BR+.05, .045), (1.063, 22.35, .026), (1.003, 23.25, .026), (1.004, g1, .04))]; Q = Line([(p[0], p[2]) for p in r(1.06, 0)])
    for y in (20.75, 21.7):
        for t in run_(1.0, Q.L-.95, .72): pat(B, Q.frame(t, y, .0), lambda: (B.box(.54, .5, .06, 0, 0, .01, .02, 'grey'), B.cube(.4, .36, .02, 0, 0, .05, 'glass'), B.box(.6, .03, .14, 0, .27, .05, .01, 'grey')))
    fn.seams(B, L_, 23.3, g1-.06, .95, rivet=.24)
    # a lookout let through it: the nose carried on up as a narrow wall, slim posts either side, the sill's deck, the glasses within
    def gap(a, b, sill, deckmat='deck'):
        k = [p for p in f if p[1] > 43.0]; B.wall(k, a-.02, b, .05); [B.tube([(x, y, z) for x, z in outset(k, .012)], .022, 5, 'grey') for y in (a+.7, b-.4)]
        B.prism(f, a-.05, a-.01, deckmat); [B.tube([(s*x, a, z), (s*x, b, z)], .05, 9, 'grey') for s in (1, -1) for x, z in ((2.56, 39.6), (2.6, 41.1), (2.45, 42.1))]
        for s in (1, -1): grid(B, [[(s*k[0][0], a+(b-a)*t, k[0][1]) for t in (0, .12, .3, .7, .88, 1)], [(s*(k[0][0]+.36*e), a+(b-a)*t, k[0][1]-.75*e) for t, e in ((0, 1), (.12, .5), (.3, .12), (.7, .12), (.88, .5), (1, 1))]], 'grey', flip=s > 0); [big_glasses(B, s*x, a, z, s*q, .12) for x, z, q in ((1.75, 41.2, 1.5), (1.7, 39.6, 1.6))]
        B.wall([(-2.55, 38.4), (2.55, 38.4)], a, b, .05); pat(B, T(-1.6, a+.05, 38.4) @ RY(pi), lambda: B.door(0, 0, .02, 'z+', .56, min(1.5, b-a-.2)))
    gap(g1, 26.95, g1)
    B.loft([r(1.0, 26.95), r(1.0, g2)], 'grey', caps=False); fn.seams(B, L_, LD+.1, g2-.06, .95, rivet=.24); [B.tube(r(1.004, y), t, 5, 'grey') for y, t in ((26.95, .035), (g2, .04))]
    gap(g2, YD-.1, g2); B.prism(f, YD-.14, YD-.1, 'grey')
    B.wall([(-2.55, 38.4), (2.55, 38.4)], BR, g1, .05); B.wall([(-2.55, 38.4), (2.55, 38.4)], 26.95, g2, .05); pat(B, T(-1.7, BR+.08, 38.4) @ RY(pi), lambda: B.door(0, 0, .02, 'z+', .66, 1.6))
    for s in (1, -1):
        [pat(B, T(s*2.6, y, z) @ RY(s*pi/2), lambda: B.port(0, 0, .03, 'z+', .15)) for y, z in ((23.8, 39.3), (23.8, 40.8))]; pat(B, T(s*2.6, 0, 40.0) @ RY(s*pi/2), lambda: B.rungs(0, BR+.3, g1, .04, 'z+', .4, .33, .13))
    B.box(.5, .5, .34, 0, 24.3, 44.2, .03, 'grey'); [B.cube(.36, .06, .02, 0, 24.15+.13*i, 44.38, 'dark') for i in range(3)]


# ---- the platforms round her legs ------------------------------------------------------------------------------------------------------------------------------
QW = [(0, 30.2), (4.4, 30.2), (6.4, 31.4), (6.7, 33.4), (6.2, 36.2), (5.6, 38.4), (4.9, 40.0)]                             # the walkway
QS = [(0, 30.0), (3.0, 30.0), (5.0, 30.4), (6.0, 31.7), (5.8, 33.8), (5.9, 35.8), (6.2, 37.4), (5.0, 38.0)]                         # the signal deck
QR = [(0, 30.8), (3.4, 30.8), (4.9, 31.8), (5.0, 34.2), (4.6, 36.8), (2.55, 38.5)]                                            # the railed deck
QL = [(0, 29.8), (3.2, 29.8), (4.8, 30.5), (5.3, 32.0), (5.2, 35.0), (5.45, 37.6), (5.1, 38.7), (5.2, 40.4), (4.6, 41.8), (3.2, 43.2), (1.98, 43.3)]         # the lamp deck
A25 = [(5.0, HD, 38.1+DZ), (5.45, WF, 39.9+DZ), (4.4, SG, 32.1+DZ)]
PB, SL = SG, (3.9, 34.7+DZ)


def platforms(out):
    B = P('Lower_Platforms'); B.crease = 34; out.append(B); o = [QW[0], QW[1]]+rnd(QW[1:], 2)[1:]; plate_(B, o, WK, .14); under(B, o, WK, .6, 35.0, 1.1, .5, (.8,)); [wall(B, [p for p in o if p[1] > 31.5], WK, 1.1, s) for s in (1, -1)]; legs(B, HD, SG-.05, (0, 1, 2))
    for s in (1, -1):
        lamp60(B, s*5.6, WK, 36.4, s*1.5); big_glasses(B, s*5.1, WK, 38.4, s*1.4, .12); voicepipes(B, s*2.0, WK, 38.4, s*.2, 2, 1.05); B.locker(s*3.2, WK, 35.9, .8, .7, .42, 0, 'grey')
        B.rungs(s*2.0, HD+.1, WK+.05, 38.3, 'z-', .42, .33, .12); ladderway(B, s*2.0, 31.0, WK, 33.1, SG, .56) if s < 0 else None
        pat(B, T(s*1.25, HD+2.3, SH-.9), lambda: B.box(.24, .4, .2, 0, 0, 0, .02, 'grey'))
    A = P('Signal_Deck'); A.crease = 34; out.append(A); o = [QS[0], QS[1]]+rnd(QS[1:], 2)[1:]; plate_(A, o, SG); under(A, o, SG, .5, 35.0, 1.05, .5, (.72,)); bulwark(A, o, SG, 1.12, closed=False); legs(A, SG, RD-.05, (0, 1, 2))
    for s in (1, -1):
        A.lathe([(.85, 0), (.85, .05), (.76, .06), (0, .06)], s*A25[2][0], SG-.02, A25[2][2]-DZ, 'y', 30, 'grey'); x, z = SL; A.lathe([(.66, 0), (.66, .08), (.52, .14), (.52, .5), (.66, .58), (.66, .68), (0, .68)], s*x, SG, z-DZ, 'y', 30, 'grey'); flags_(A, s*2.0, SG, 30.6, pi); tb.lamp_sight(A, s*5.2, SG, 36.6, s*1.5); voicepipes(A, s*1.9, SG, 34.0, s*pi/2, 2, 1.05); jbox(A, s*2.0, SG+1.2, 37.2, s*pi/2)
    ladderway(A, 1.6, 32.4, SG, 34.6, RD, .52)


def sight_drum(B, s, x, z, r, y0, y1, face, arms=0.0, open_=False, post=None, foot=.0):
    """A sight's round house as she carries them about her decks: a plated drum in two laps, windows cut in its upper one, a flat lid; or open topped, the instrument seen in it."""
    m = lerp(y0, y1, .42); fb.drum(B, s*x, z, r, y0, m, 40, (y0+.08, m-.06), 10); N = 30; W = [face-pi+2*pi*i/N for i in range(N+1)]; c = lambda a, q=r: (s*x+q*math.sin(s*a), z+q*math.cos(a))
    holes = (0, .62, -.62) if not open_ else (0, .5, -.5, 1.0, -1.0); lit_ = lambda a: any(abs((a-face-h+pi) % (2*pi)-pi) < .17 for h in holes); B.lathe([(0, y0-foot), (r*.35, y0-foot+.02), (r, y0), (r, y0+.02)], s*x, 0, z, 'y', 40, 'grey') if foot else B.lathe([(0, y0), (r, y0)], s*x, 0, z, 'y', 40, 'grey')
    for a, b in zip(W, W[1:]):
        if lit_((a+b)/2): B.wall([c(a), c(b)][::s], m, lerp(m, y1, .2), .04); B.wall([c(a), c(b)][::s], lerp(m, y1, .82), y1, .04)
        else: B.wall([c(a), c(b)][::s], m, y1, .04)
    for h in holes: pat(B, T(s*x, lerp(m, y1, .51), z) @ RY(s*(face+h)), lambda: ([B.box(.06, (y1-m)*.66, .1, q*.17*r*1.02, 0, r, .01, 'grey') for q in (1, -1)], [B.box(.4*r, .05, .12, 0, q*(y1-m)*.31, r+.01, .01, 'grey') for q in (1, -1)], B.cube(.3*r, (y1-m)*.6, .02, 0, 0, r*.72, 'black') if not open_ else None))
    if open_: big_glasses(B, s*x, y1-1.52, z, s*face, .06); [B.box(.34, .26, .4, s*x+e*.62, y1-.75, z, .04, 'grey') for e in (-1, 1)]; B.tube([(*(lambda p: (p[0], y1, p[1]))(c(a)),) for a in W[:-1]], .04, 6, 'grey', closed=True); B.lathe([(r-.03, y1-1.52), (0, y1-1.52)], s*x, 0, z, 'y', 40, 'deck')
    else: B.lathe([(r, y1-.02), (r+.05, y1), (r+.05, y1+.08), (r*.6, y1+.17), (0, y1+.2)], s*x, 0, z, 'y', 40, 'grey'); B.ring(r+.02, .02, s*x, y1-.02, z, 'y', 40, 5, 'grey')
    pat(B, T(s*x, y0+.1, z) @ RY(s*face+pi), lambda: B.door(0, 0, r-.01, 'z+', .5, min(1.45, y1-y0-.2)))
    if arms: [pat(B, T(s*x, lerp(m, y1, .45), z) @ RY(s*face+q*pi/2), lambda: B.lathe([(.3, r-.15), (.3, r+.12), (.21, r+.2), (.21, r+arms*.72), (.27, r+arms*.74), (.27, r+arms), (.16, r+arms+.03), (0, r+arms+.03)], 0, 0, 0, 'z', 20, 'grey')) for q in (1, -1)]


def upper(out):
    B = P('Director_Platform'); B.crease = 34; out.append(B); o = [QR[0], QR[1]]+rnd(QR[1:], 2)[1:]; plate_(B, o, RD); under(B, o, RD, .4, 35.4, 1.05, .45, (.7,)); lines_on(B, S_(o[1:], 1), RD, every=.95, wires=3); lines_on(B, S_(o[1:], -1), RD, every=.95, wires=3); lines_on(B, [(-3.4, 30.8), (3.4, 30.8)], RD, every=.95, wires=3); legs(B, RD, LD-.05)
    for s in (1, -1):
        # the high-angle sight's drum on the foremost leg, the wing under it; the rangefinder's tapered house aft
        sight_drum(B, s, 5.1, 38.6, 1.25, 22.4, 25.1, 1.45, foot=.34); B.lathe([(.44, 21.5), (.44, 22.12)], s*4.62, 0, 38.68, 'y', 20, 'grey')
        [B.beam((s*3.0, RD-.12, z), (s*4.2, RD-.12, z+.5), .1, .2, 'grey') for z in (37.4,)]
        x, z = 3.45, 32.7; B.lathe([(1.2, RD), (1.2, RD+.1), (1.06, RD+.16), (1.06, RD+1.45), (1.13, RD+1.5), (1.13, RD+1.62), (.98, RD+1.68), (.78, RD+2.55), (.6, RD+2.68), (0, RD+2.72)], s*x, 0, z, 'y', 38, 'grey'); [B.ring(1.07, .02, s*x, RD+v, z, 'y', 38, 5, 'grey') for v in (.4, 1.0)]; pat(B, T(s*x, RD+2.05, z) @ RY(s*1.2), lambda: [B.lathe([(.3, .7), (.3, 1.15), (.24, 1.22), (.24, 1.55), (.3, 1.57), (.3, 1.85), (0, 1.87)], 0, 0, 0, a, 18, 'grey') for a in ('x', '-x')]); pat(B, T(s*x, RD+.18, z) @ RY(s*1.2+pi), lambda: B.door(0, 0, 1.04, 'z+', .5, 1.2)); pat(B, T(s*x, RD+2.2, z) @ RY(s*1.2), lambda: (B.box(.4, .3, .1, 0, 0, .86, .02, 'grey'), B.cube(.27, .18, .02, 0, 0, .92, 'glass')))
        big_glasses(B, s*4.3, RD, 35.6, s*1.5, .15); B.locker(s*1.6, RD, 31.3, .8, .7, .42, pi, 'grey')
    ladderway(B, -1.7, 32.0, RD, 34.2, LD, .52)
    A = P('Lamp_Deck'); A.crease = 34; out.append(A); o = [QL[0], QL[1]]+rnd(QL[1:], 2)[1:]; plate_(A, o, LD); under(A, o, LD, .5, 36.0, 1.05, .45, (.72,)); [wall(A, o[1:], LD, 1.08, s) for s in (1, -1)]; screen(A, [(-3.2, 29.8), (3.2, 29.8)], LD-.1, LD+1.08, .85); legs(A, LD, YD-.05)
    # the lookouts' house on it: a walled floor a step up, an open slot all round, a flat lid
    h = [(0, 32.6), (2.7, 32.6), (3.4, 33.2), (3.5, 35.6), (3.35, 37.8), (2.5, 38.4)]; w = [(x, z) for x, z in rnd(h[1:], 1)]; y = LD+.55; ro = [(0, 32.3), (2.9, 32.3), (3.75, 33.0), (3.85, 35.6), (3.7, 38.4), (2.6, 38.6)]; A.prism(mirror(h), LD, y, 'grey', bottom=False)
    for s in (1, -1): wall(A, w, y, 1.05, s, .5, .7); [A.tube([(s*x, y+1.0, z), (s*x, 29.36, z)], .045, 8, 'grey') for x, z in ((2.75, 32.7), (3.4, 33.6), (3.45, 35.6), (3.35, 37.6))]; [big_glasses(A, s*x, y, z, s*a, .15) for x, z, a in ((2.8, 34.0, 1.6), (2.85, 35.6, 1.5), (2.75, 37.1, 1.35))]
    screen(A, [(-2.7, 32.6), (2.7, 32.6)], LD+.1, y+1.05, .8); f = mirror(ro); A.prism(f, 29.36, 29.44, 'grey'); A.tube([(x, 29.4, z) for x, z in f], .05, 6, 'grey', closed=True); [A.beam((-x, 29.33, z), (x, 29.33, z), .06, .1, 'grey') for x, z in ((3.6, 33.4), (3.75, 34.8), (3.75, 36.2), (3.65, 37.6))]
    for s in (1, -1):
        for x, z, a in ((3.9, 31.2, 2.2), (4.6, 40.3, 1.2)): fb.tub_(A, x, z, .62, LD, 1.15, s, a, .15)
        [big_glasses(A, s*x, LD, z, s*a, .15) for x, z, a in ((4.7, 33.2, 1.6), (4.75, 36.4, 1.5), (3.6, 42.0, .9))]; A.locker(s*1.4, LD, 30.4, .8, .7, .42, pi, 'grey'); lamp60(A, s*4.5, LD, 38.6, s*1.4)
        A.push(T(s*5.32, LD+.5, 35.6) @ RY(s*1.9)); A.tube([(-.55, .02, .3), (.55, .02, .3)], .05, 7, 'white'); A.tube([(0, .0, 0), (0, .02, .3)], .03, 6, 'grey'); A.pop()


# ---- the yard deck ----------------------------------------------------------------------------------------------------------------------------------------------
QY = [(0, 31.4), (3.0, 31.4), (3.6, 31.9), (3.7, 33.6), (2.9, 34.4), (2.8, 38.0), (3.6, 38.4), (4.0, 39.4), (3.9, 41.4), (3.1, 43.0), (1.7, 44.1), (0, 44.45)]
def yard_deck(out):
    B = P('Yard_Deck'); B.crease = 30; out.append(B); o = [QY[0]]+rnd(QY, 1)[1:]; plate_(B, o, YD); under(B, [p for p in o], YD, .5, 36.8, .95, .5, (.7,)); a = [p for p in o if p[1] < 34.45 and p[0] > 2.7]; c = [p for p in o if p[1] > 37.95]; e = whole(c)
    [wall(B, a, YD, 1.0, s) for s in (1, -1)]; screen(B, [(-3.0, 31.4), (3.0, 31.4)], YD-.1, YD+1.0, .85); [lines_on(B, S_([p for p in o if 34.3 < p[1] < 38.1], s), YD, every=.9, wires=3) for s in (1, -1)]
    # her nose: a deep lip with ribs under it, the lookouts' stools in a row behind
    B.wall(e, YD-.05, YD+.95, .05); m = lambda k, y, d=0.0: [(x*k, y, 40.5+(z-40.5)*k) for x, z in outset(e, d)]; [B.tube(m(1, y, .02), r, 5, 'grey') for y, r in ((YD-.05, .04), (YD+.95, .045), (YD+.5, .022))]; l = Line(e)
    for t in run_(.5, l.L-.4, .62): pat(B, l.frame(t, YD+.42, .0), lambda: web(B, [(0, -.42), (.09, -.36), (.3, .42), (0, .5)], .035))
    B.loft([m(1, YD+.86, .30), m(1, YD+.95, .32)], 'grey', caps=False); w = outset(e, .31); [B.add([(p[0], YD+.95, p[1]), (q[0], YD+.95, q[1]), (q2[0], YD+.95, q2[1]), (p2[0], YD+.95, p2[1])], [(0, 1, 2, 3), (3, 2, 1, 0)], 'grey') for p, q, p2, q2 in zip(e, e[1:], w, w[1:])]
    for s in (1, -1):
        [big_glasses(B, s*x, YD, z, s*q, .2) for x, z, q in ((.55, 43.5, .1), (1.5, 43.1, .35), (2.4, 42.3, .7), (3.05, 41.2, 1.1), (3.2, 39.9, 1.4))]; [big_glasses(B, s*x, YD, z, s*q, .15) for x, z, q in ((2.9, 32.6, 1.7),)]; lamp60(B, s*2.2, YD, 32.0, s*2.6)
        # the signal yard: a walkway of plate run out on her quarter, narrowing, with the halyards' blocks under it
        p, q = Vector((s*2.9, YD+.0, 32.4)), Vector((s*9.0, YD+.3, 26.2)); d = q-p; n = d.length; d.normalize(); B.push(T(*p) @ RY(math.atan2(d.x, d.z)) @ RX(-math.asin(d.y)))
        for x in (-.38, .38): B.side([(0, -.75), (0, .02), (n, .02), (n, -.1)], .035, x, [[(n*t+.13*(1-.5*t)*math.cos(v), -.24+.12*t+.13*(1-.5*t)*math.sin(v)) for v in [2*pi*j/10 for j in range(10)]] for t in (.08, .19, .3, .41, .52, .63, .74)], mat='grey')
        grating(B, -.36, .36, .05, n-.05, .02, .2, 'x', 'dark', .03); [B.tube([(x, .02, n*t), (x, .95, n*t)], .018, 5, 'rail') for t in (.04, .27, .5, .73, .985) for x in (-.38, .38)]; [B.tube([(x, v, n*.04), (x, v, n*.985)], .014, 4, 'rail') for x in (-.38, .38) for v in (.5, .95)]; B.lathe([(.12, .02), (.12, .5), (.08, .62), (.08, .74), (0, .78)], 0, 0, n*.62, 'y', 14, 'grey')
        for t in (.3, .44, .58, .72, .86, .98): B.lathe([(.035, 0), (.07, -.05), (.07, -.15), (0, -.2)], 0, -.62*(1-t)-.1, n*t, 'y', 8, 'dark')
        B.pop()
    # her air sight: a fat drum across a pedestal, a glass at either end
    x, z = 0.0, 41.0; B.lathe([(.9, 0), (.9, .1), (.55, .2), (.5, .95), (.75, 1.1), (0, 1.12)], x, YD, z, 'y', 30, 'grey'); [B.lathe([(0, 0), (.62, 0), (.64, .1), (.64, .9), (.5, 1.0), (.5, 1.5), (.6, 1.55), (.6, 1.95), (.44, 2.02), (.0, 2.02)], x, YD+1.75, z, q, 28, 'grey') for q in ('x', '-x')]; B.box(1.5, 1.05, 1.1, x, YD+1.75, z+.1, .12, 'grey'); [B.lathe([(.17, 0), (.17, .7), (.21, .72), (.21, .9), (0, .9)], q*.42, YD+1.8, z+.55, 'z', 14, 'grey') for q in (1, -1)]; B.tube([(.3, YD+2.2, z-.3), (.3, YD+3.0, z-.3)], .035, 7, 'grey')
    B.rungs(1.0, YD+.1, FT+.1, 35.3, 'z-', .4, .33, .14)


# ---- the foretop, the main director ---------------------------------------------------------------------------------------------------------------------------------
QF = [(0, 30.7), (2.6, 30.7), (3.1, 31.2), (3.2, 35.2), (3.3, 38.0), (3.35, 41.0), (2.6, 42.3), (0, 42.6)]
DZ_ = 36.5
def foretop(out):
    B = P('Foretop'); B.crease = 28; out.append(B); plate_(B, QF, FT); o = QF
    # the neck: her legs and mast gathered into one skirt of plate
    B.lathe([(2.0, YD+2.1), (1.85, YD+2.5), (1.45, FT-.1)], 0, 0, DZ_, 'y', 40, 'grey'); [B.ring(r, .03, 0, y, DZ_, 'y', 40, 5, 'grey') for r, y in ((2.0, YD+2.1), (1.47, FT-.14))]; legs(B, YD, YD+2.3, (0, 1), .4); under(B, o, FT, .42, 36.5, 1.05, .8, (.72,))
    b = [p for p in o if p[1] < 38.1 and p[0] > 0]; [wall(B, b, FT, 1.35, s, .1, .75) for s in (1, -1)]; screen(B, [(-2.6, 30.7), (2.6, 30.7)], FT-.1, FT+1.35, .8)
    # the control room forward: a plated foot, a lip flared out over ribs, windows leaned in under a roof that oversails them
    c = [(3.3, 38.0), (3.35, 41.0), (2.6, 42.3), (0, 42.6)]; w = whole(c); L_ = Line(w); m = lambda k, y: [(x*k, y, 38.0+(z-38.0)*k) for x, z in w]; s1, s2 = FT+1.0, FT+1.85
    B.wall(w, FT-.08, s1, .05); k = 1.09; B.loft([m(1.0, s1-.05), m(k, s1), m(k, s1+.12), m(1.0, s2-.1), m(1.0, s2)], 'grey', caps=False); [B.tube(m(q, y), r, 5, 'grey') for q, y, r in ((1.004, FT-.06, .04), (k, s1+.02, .032), (k, s1+.12, .028), (1.004, s2-.08, .028))]
    for t in run_(.3, L_.L-.2, .62): pat(B, L_.frame(t, FT, .0), lambda: web(B, [(0, .04), (.05, .04), (.27, .98), (0, .98)], .035))
    fb.panes(B, w, s2, .78, .56, .06, 3); B.wall(w, s2+.78, FR-.1, .05); r = whole([(3.75, 37.8), (3.8, 41.3), (2.95, 42.8), (0, 43.15)]); B.prism(r, FR-.1, FR-.02, 'grey'); B.tube([(x, FR-.06, z) for x, z in r], .05, 6, 'grey'); [B.beam((s*x, FR-.13, z), (s*(x+.36), FR-.13, z), .05, .1, 'grey') for s in (1, -1) for x, z in ((3.32, 38.6), (3.33, 39.6), (3.34, 40.6))]; fb.back(B, 3.3, 38.0, FT, FR-.1, 2.6)
    for s in (1, -1): [big_glasses(B, s*x, FT, z, s*a, .1) for x, z, a in ((2.6, 39.4, 1.5), (2.5, 41.0, 1.0), (.9, 41.8, .2))]; [big_glasses(B, s*x, FT, z, s*a, .16) for x, z, a in ((2.65, 34.6, 1.6), (2.7, 36.4, 1.5))]
    # the searching trumpets on its roof
    for x, y, z, a in ((-2.2, .95, 38.9, -.3), (2.2, .95, 38.9, .3), (-1.3, 1.6, 40.0, -.1), (1.3, 1.6, 40.0, .1)): B.lathe([(.05, 0), (.05, y-.1)], x, FR-.02, z, 'y', 9, 'grey'); B.lathe([(.12, 0), (.12, .06), (.05, .1)], x, FR-.02, z, 'y', 12, 'grey'); pat(B, T(x, FR+y, z-.5) @ RY(a), lambda: (B.lathe([(0, -.16), (.1, -.15), (.1, .12), (.07, .16), (.1, .4), (.34, 1.35), (.36, 1.36), (.33, 1.34), (.06, .36), (0, .35)], 0, 0, 0, 'z', 20, 'white'), B.box(.24, .2, .3, 0, 0, -.06, .02, 'grey')))
    # the shaft on, a landing round it, the main director: a tall flat-lidded drum with a wide window
    z = DZ_; A = P('Main_Director'); A.crease = 30; out.append(A); R = 1.95; y1, y2 = 38.0, DT; A.lathe([(1.45, FT), (1.45, y1-.9), (1.6, y1-.4), (R, y1), (R, y1+.02)], 0, 0, z, 'y', 48, 'grey'); [A.ring(1.465, .024, 0, y, z, 'y', 48, 5, 'grey') for y in (FT+.2, FT+1.5, FR+.05)]
    p = ring_of(0, z, 2.75, 0, 2*pi, 32)[:-1]; A.prism(p, y1-.1, y1, 'deck'); A.tube([(x, y1-.05, q) for x, q in p], .055, 6, 'grey', closed=True); [pat(A, T(0, 0, z) @ RY(2*pi*(i+.5)/9), lambda: web(A, [(1.5, y1-1.0), (2.7, y1-.12), (1.5, y1-.12)], .035)) for i in range(9)]; lines_on(A, ring_of(0, z, 2.68, .5, 2*pi-.5, 30), y1, h=.95, every=.8, wires=3)
    A.lathe([(R+.05, y1), (R+.05, y1+.1), (R, y1+.16), (R, y1+1.35), (R+.03, y1+1.37), (R+.03, y2-.22), (R-.05, y2-.08), (R-.35, y2+.04), (0, y2+.16)], 0, 0, z, 'y', 64, 'grey'); [A.ring(R+.035, .022, 0, y, z, 'y', 64, 5, 'grey') for y in (y1+.2, y1+1.36, y2-.24)]
    for i in range(12): pat(A, T(0, 0, z) @ RY(2*pi*(i+.5)/12), lambda: (strap(A, .1, 1.1, 0, y1+.76, R-.004, .018), strap(A, .1, y2-y1-1.75, 0, (y1+1.4+y2-.3)/2, R+.026, .018), [stud(A, e, v, R+(.014 if v < y1+1.35 else .044), .012, .01) for v in run_(y1+.3, y2-.35, .27) for e in (-.03, .03)]))
    ym = y2-1.0; [pat(A, T(0, ym, z) @ RY(a), lambda: (A.box(w_+.14, .84, .12, 0, 0, R+.01, .025, 'grey'), A.cube(w_, .68, .03, 0, 0, R+.075, 'glass' if a == 0 else 'black'), A.box(w_+.24, .05, .22, 0, .46, R+.08, .012, 'grey'))) for a, w_ in ((0, .9), (.72, .85), (-.72, .85))]; pat(A, T(0, y1+.1, z) @ RY(pi), lambda: A.door(0, 0, R+.04, 'z+', .56, 1.5)); A.rungs(-1.0, y1+.1, y2-.1, z-1.72, 'z-', .36, .33, .12)
    [A.lathe([(.13, 0), (.13, .22), (.2, .26), (.2, .44), (0, .48)], x, y2+.05, z+q, 'y', 14, 'grey') for x, q in ((-.8, .5), (.8, .5), (.0, -.9))]
    # abaft it the wireless office's tower: a square house, a round trunk on it, the great air search aerial on a turning post
    zc = 33.2; hw, hl, t1 = 1.35, 1.3, 38.5; q = [(hw, zc-hl), (hw, zc+hl), (-hw, zc+hl), (-hw, zc-hl)][::-1]; A.prism(q, FT, t1, 'grey', bottom=False); [A.tube([(x, y, z_) for x, z_ in q], r_, 5, 'grey', closed=True) for y, r_ in ((FT+.06, .04), (FT+1.9, .022), (t1-.05, .035))]; [A.beam((x, FT, z_), (x, t1, z_), .06, .06, 'grey') for x, z_ in q]
    for s in (1, -1): pat(A, T(s*hw, 0, zc) @ RY(s*pi/2), lambda: (A.door(-.3, FT+.1, .02, 'z+', .6, 1.55), A.port(.6, FT+1.6, .02, 'z+', .14), A.port(0, t1-.9, .02, 'z+', .14), louvre(pu(A, T(.4, t1-1.9, .02)) and A, .5, .5), A.pop())); A.locker(s*2.3, FT, 31.6, .8, .7, .42, pi, 'grey'); A.beam((s*hw, y1-.05, zc+1.2), (s*1.5, y1-.05, z-1.4), .1, .14, 'grey')
    pat(A, T(0, 0, zc-hl) @ RY(pi), lambda: (A.rungs(0, FT+.2, t1+.3, .02, 'z+', .4, .33, .14), louvre(pu(A, T(-.75, FT+2.6, .02)) and A, .6, .5), A.pop())); [A.beam((s*1.35, FT+2.4, zc+.8), (s*2.4, FT+.1, zc+2.6), .05, .05, 'grey') for s in (1, -1)]
    A.lathe([(.78, t1), (.78, t1+.08), (.68, t1+.14), (.68, t1+1.7), (.74, t1+1.74), (.74, t1+2.1), (.6, t1+2.18), (0, t1+2.2)], 0, 0, zc, 'y', 34, 'grey'); [A.ring(.69, .02, 0, y, zc, 'y', 34, 5, 'grey') for y in (t1+.6, t1+1.15)]; radar21(A, 0, t1+2.2, zc, 2.5, 3.0)
    # the spars for her wireless at the after corners
    for s in (1, -1):
        x, z_ = 2.35, 30.35; A.box(.9, .1, .8, s*x, FT-.05, z_, .02, 'grey'); A.tube([(s*x, FT, z_), (s*x, FT+3.4, z_-.05)], .045, 8, 'grey'); A.rod((s*x, FT+2.4, z_), (s*(x-.7), FT+1.35, z_+.5), .025, 6, 'grey'); A.tube([(s*(x-.6), FT, z_-.1), (s*(x-.6), FT+7.4, z_-.15)], .05, 8, 'grey') if s < 0 else None; A.tube([(s*(x-.6), FT+4.2, z_-.1), (s*1.3, t1-.2, zc-1.2)], .03, 6, 'grey') if s < 0 else None; A.lathe([(.05, 0), (.07, .1), (.07, .3), (0, .36)], s*x, FT+3.4, z_-.05, 'y', 10, 'dark')


def tower(out):
    T_ = []
    for f in (foot, block, column, platforms, upper, yard_deck, foretop): f(T_)
    def back(q):
        if isinstance(q, (tuple, list)): return (q[0], q[1], q[2]+DZ) if len(q) == 3 and all(isinstance(v, (int, float)) for v in q) else type(q)(back(v) for v in q)
        return q
    for p in T_: p.V = [(x, y, z+DZ) for x, y, z in p.V]; p.rec = [(r[0], *map(back, r[1:])) for r in p.rec]
    out.extend(T_)


KINDS, SEATS, SHEET, LAMPS, FIT = {}, [], {}, [], {}
VIEWS = {'photo': ((-46.4, 20.7, 34.2), (-20, 25.4, 34.6), 60), 'front': ((0, 26, 96), (0, 24, 34), 25), 'side': ((94, 24, 35), (0, 24, 35), 26), 'aft': ((26, 32, -2), (0, 24, 32), 46), 'low': ((-14, 13, 64), (0, 22, 36), 50), 'top': ((-16, 46, 58), (0, 33, 34), 40)}


def build():
    out = []; tower(out); return out, {}
